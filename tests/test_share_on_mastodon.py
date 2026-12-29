"""Tests for scripts/share_on_mastodon.py. Run them with `make test`."""

import io
import json
import sys
import urllib.error
import urllib.parse
from datetime import UTC, datetime
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import share_on_mastodon as som

NOW = datetime(2026, 12, 29, 12, tzinfo=UTC)
FEED = "https://blog.example/feed.json"


class FakeWeb:
    """Stands in for the network: the feed, doi.org and a Mastodon server."""

    def __init__(self) -> None:
        self.items: list[dict] = []
        self.registered: dict[str, str] = {}
        self.statuses: list[dict] = []
        self.token_account = "blog"
        self.sent: list[tuple[dict, dict]] = []

    def urlopen(self, request, timeout):
        url = request.full_url
        if url == FEED:
            result = {"items": self.items}
        elif url.startswith("https://doi.org/api/handles/"):
            doi = url.removeprefix("https://doi.org/api/handles/").split("?")[0]
            if doi not in self.registered:
                raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)
            result = {"values": [{"data": {"value": self.registered[doi]}}]}
        elif url.endswith("/accounts/lookup?acct=blog"):
            result = {"id": "7"}
        elif "/accounts/7/statuses?" in url:
            result = self.statuses
        elif url.endswith("/verify_credentials"):
            result = {"username": self.token_account}
        elif url.endswith("/api/v1/statuses") and request.data:
            form = dict(urllib.parse.parse_qsl(request.data.decode()))
            self.sent.append((form, dict(request.header_items())))
            result = {"id": str(1000 + len(self.sent))}
        else:
            raise AssertionError(f"unexpected request: {url}")
        return io.BytesIO(json.dumps(result).encode())


@pytest.fixture
def web(monkeypatch) -> FakeWeb:
    fake = FakeWeb()
    monkeypatch.setattr(som.urllib.request, "urlopen", fake.urlopen)
    return fake


@pytest.fixture
def add_post(tmp_path, web):
    def add(slug="new", date="2026-12-28T10:00:00+01:00", extra="", registered=True):
        doi, url = f"10.1234/{slug}", f"https://blog.example/posts/{slug}/"
        path = tmp_path / "content" / "posts" / slug / "index.md"
        path.parent.mkdir(parents=True)
        path.write_text(f"---\ntitle: '{slug}: a post'\n{extra}---\n\nText\n---\nEnd\n")
        web.items.append(
            {
                "id": f"https://doi.org/{doi}",
                "url": url,
                "title": f"{slug}: a post",
                "summary": "What it says.",
                "date_published": date,
            }
        )
        if registered:
            web.registered[doi] = url
        return path

    return add


def config(root: Path, enabled: bool = True) -> som.Config:
    return som.Config(root, FEED, "social.example", "blog", "secret", enabled)


def test_shares_and_links_a_new_post(tmp_path, web, add_post):
    path = add_post()
    assert som.run(config(tmp_path), NOW) == 1
    form, headers = web.sent[0]
    assert form["status"] == (
        "new: a post\n\nWhat it says.\n\nhttps://doi.org/10.1234/new"
    )
    assert form["visibility"] == "public"
    assert headers["Idempotency-key"] == "10.1234/new"
    assert path.read_text() == (
        "---\ntitle: 'new: a post'\ncomments:\n  id: \"1001\"\n---\n\nText\n---\nEnd\n"
    )
    assert som.run(config(tmp_path), NOW) == 0
    assert len(web.sent) == 1


@pytest.mark.parametrize(
    "post",
    [
        {"extra": 'comments:\n  id: "5"\n'},
        {"extra": "mastodon: false\n"},
        {"date": "2026-12-01T10:00:00Z"},
        {"date": "2026-12-30T10:00:00Z"},
        {"registered": False},
    ],
    ids=["has comments", "opted out", "too old", "in the future", "no DOI yet"],
)
def test_leaves_other_posts_alone(tmp_path, web, add_post, post):
    path = add_post(**post)
    before = path.read_text()
    assert som.run(config(tmp_path), NOW) == 0
    assert web.sent == []
    assert path.read_text() == before


def test_waits_if_the_doi_resolves_elsewhere(tmp_path, web, add_post):
    add_post()
    web.registered["10.1234/new"] = "https://other.example/"
    assert som.run(config(tmp_path), NOW) == 0
    assert web.sent == []


def test_test_mode_changes_nothing(tmp_path, web, add_post):
    path = add_post()
    before = path.read_text()
    assert som.run(config(tmp_path, enabled=False), NOW) == 0
    assert web.sent == []
    assert path.read_text() == before


def test_links_a_post_shared_by_hand(tmp_path, web, add_post):
    path = add_post()
    content = '<a href="https://doi.org/10.1234/new">doi</a>'
    web.statuses = [
        {"id": "30", "content": content, "card": None},
        {"id": "4", "content": "", "card": {"url": "https://doi.org/10.1234/new"}},
        {"id": "3", "content": content.replace("new", "new-er"), "card": None},
    ]
    assert som.run(config(tmp_path), NOW) == 1
    assert web.sent == []
    assert 'id: "4"' in path.read_text()


def test_shares_one_post_per_run_oldest_first(tmp_path, web, add_post):
    add_post("second", date="2026-12-28T10:00:00Z")
    add_post("first", date="2026-12-27T10:00:00Z")
    assert som.run(config(tmp_path), NOW) == 1
    assert ["first: a post" in form["status"] for form, _ in web.sent] == [True]


def test_refuses_the_token_of_another_account(tmp_path, web, add_post):
    add_post()
    web.token_account = "someone"
    with pytest.raises(som.ShareError, match="@someone"):
        som.run(config(tmp_path), NOW)
    assert web.sent == []


def test_uses_custom_text(tmp_path, web, add_post):
    add_post(extra="mastodon: Read this!\n")
    som.run(config(tmp_path), NOW)
    assert web.sent[0][0]["status"] == "Read this!\n\nhttps://doi.org/10.1234/new"


def test_shortens_long_text(tmp_path):
    post = som.Post("10.1234/x", "", "Title", "word " * 200, NOW, tmp_path)
    intro, link = som.compose(post).rsplit("\n\n", 1)
    assert intro.endswith("word…")
    assert len(intro) + 2 + som.LINK_CHARACTERS <= som.MAX_CHARACTERS
    assert link == "https://doi.org/10.1234/x"
