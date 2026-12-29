# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6", "structlog>=25"]
# ///
"""Share new blog posts on Mastodon and turn on comments for them.

Reads the published JSON Feed, so only posts that are online are considered. A
post is shared once its DOI is registered, and the id of the Mastodon post is
added to its front matter as ``comments.id``. The account and site come from
hugo.yaml. Nothing is posted or changed unless MASTODON_SHARE is "true".
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import structlog
import yaml

log = structlog.get_logger()

# The default limit of Mastodon. It counts every link as 23 characters.
MAX_CHARACTERS = 500
LINK_CHARACTERS = 23
TIMEOUT = 30


class ShareError(Exception):
    """A post can't be shared, or its front matter can't be changed."""


@dataclass(frozen=True)
class Config:
    """Where to find posts, and which account shares them."""

    root: Path
    feed_url: str
    host: str
    username: str
    token: str | None
    enabled: bool
    max_age: timedelta = timedelta(days=14)


@dataclass(frozen=True)
class Post:
    """A published blog post that isn't linked to a Mastodon post yet."""

    doi: str
    url: str
    title: str
    summary: str
    published: datetime
    path: Path
    text: str | None = None


def request_json(
    url: str,
    data: dict[str, str] | None = None,
    headers: dict[str, str] | None = None,
) -> Any:
    """Return the JSON at a URL. With data, send it as a form with POST."""
    body = urllib.parse.urlencode(data).encode() if data is not None else None
    request = urllib.request.Request(
        url, data=body, headers={"User-Agent": "share-on-mastodon", **(headers or {})}
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        return json.load(response)


def split_front_matter(source: str) -> tuple[str, str]:
    """Return the YAML front matter and the text after it."""
    match = re.match(r"---\n(.*?\n)---\n", source, re.DOTALL)
    if not match:
        raise ShareError("no YAML front matter")
    return match[1], source[match.end() :]


def add_comments_id(path: Path, status_id: str) -> None:
    """Add the id of the Mastodon post to the front matter of a blog post."""
    if not re.fullmatch(r"[0-9]+", status_id):
        raise ShareError(f"unexpected Mastodon id {status_id!r}")
    header, body = split_front_matter(path.read_text(encoding="utf-8"))
    before = yaml.safe_load(header)
    if "comments" in before:
        raise ShareError(f"{path} already has comments")
    header += f'comments:\n  id: "{status_id}"\n'
    if yaml.safe_load(header) != {**before, "comments": {"id": status_id}}:
        raise ShareError(f"can't add comments to the front matter of {path}")
    path.write_text(f"---\n{header}---\n{body}", encoding="utf-8")


def new_posts(config: Config, now: datetime) -> Iterator[Post]:
    """Yield recent posts to share, oldest first.

    Posts with ``comments`` are done, and ``mastodon: false`` opts out. Text in
    ``mastodon`` replaces the title and summary.
    """
    items = request_json(config.feed_url)["items"]
    for item in sorted(
        items, key=lambda i: datetime.fromisoformat(i["date_published"])
    ):
        published = datetime.fromisoformat(item["date_published"])
        if not now - config.max_age <= published <= now:
            continue
        doi = re.fullmatch(r"https://doi\.org/(10\.\d+/\S+)", item["id"])
        slug = re.search(r"/posts/([\w.-]+)/$", item["url"])
        if not doi or not slug:
            log.warning("post has no DOI or an unexpected address", url=item["url"])
            continue
        path = config.root / "content" / "posts" / slug[1] / "index.md"
        if not path.is_file():
            log.warning("post is online, but not in this commit", url=item["url"])
            continue
        meta = yaml.safe_load(split_front_matter(path.read_text(encoding="utf-8"))[0])
        text = meta.get("mastodon")
        if "comments" in meta or text is False:
            continue
        yield Post(
            doi=doi[1],
            url=item["url"],
            title=item["title"],
            summary=item.get("summary") or "",
            published=published,
            path=path,
            text=text if isinstance(text, str) else None,
        )


def is_registered(post: Post) -> bool:
    """Tell whether the DOI resolves to the post."""
    doi = urllib.parse.quote(post.doi)
    try:
        record = request_json(f"https://doi.org/api/handles/{doi}?type=URL")
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return False
        raise
    urls = [value["data"]["value"] for value in record.get("values", [])]
    return post.url.rstrip("/") in [url.rstrip("/") for url in urls]


def compose(post: Post) -> str:
    """Return the text to share: title, summary and DOI."""
    intro = post.text or "\n\n".join(filter(None, [post.title, post.summary]))
    limit = MAX_CHARACTERS - LINK_CHARACTERS - len("\n\n")
    if len(intro) > limit:
        intro = intro[: limit - 1].rsplit(maxsplit=1)[0].rstrip(".,;:") + "…"
    return f"{intro}\n\nhttps://doi.org/{post.doi}"


def recent_statuses(config: Config) -> list[dict[str, Any]]:
    """Return the latest public posts of the account, without replies."""
    api = f"https://{config.host}/api/v1/accounts"
    account = request_json(f"{api}/lookup?acct={urllib.parse.quote(config.username)}")
    query = "limit=40&exclude_reblogs=true&exclude_replies=true"
    return request_json(f"{api}/{account['id']}/statuses?{query}")


def find_status(statuses: list[dict[str, Any]], doi: str) -> str | None:
    """Return the id of the first Mastodon post that links to the DOI, if any."""
    link = re.compile(rf"doi\.org/{re.escape(doi)}(?![\w/-])", re.IGNORECASE)
    ids = [
        status["id"]
        for status in statuses
        if link.search(status["content"])
        or link.search((status.get("card") or {}).get("url") or "")
    ]
    return min(ids, key=int) if ids else None


def share(config: Config, post: Post) -> str:
    """Post on Mastodon and return the id."""
    headers = {"Authorization": f"Bearer {config.token}"}
    api = f"https://{config.host}/api/v1"
    # With the token of another account, posts wouldn't be found by the next
    # run, and would be shared again.
    account = request_json(f"{api}/accounts/verify_credentials", headers=headers)
    if account["username"].lower() != config.username.lower():
        raise ShareError(f"the token is for @{account['username']}")
    status = request_json(
        f"{api}/statuses",
        data={"status": compose(post), "visibility": "public", "language": "en"},
        headers={**headers, "Idempotency-Key": post.doi},
    )
    return status["id"]


def run(config: Config, now: datetime) -> int:
    """Share at most one post, link those already shared, and return how many
    blog posts were changed."""
    posts = list(new_posts(config, now))
    if not posts:
        log.info("no new posts")
        return 0
    statuses = recent_statuses(config)
    changed = 0
    shared = False
    for post in posts:
        bound = log.bind(url=post.url, doi=post.doi)
        status_id = find_status(statuses, post.doi)
        if status_id:
            bound.info("already on Mastodon", status_id=status_id)
        elif not is_registered(post):
            bound.info("waiting for the DOI to be registered")
            continue
        elif shared:
            bound.info("left for the next run")
            continue
        elif config.enabled:
            status_id = share(config, post)
            shared = True
            bound.info("shared on Mastodon", status_id=status_id)
        else:
            shared = True
            bound.info("test mode, would share", text=compose(post))
        if status_id and config.enabled:
            add_comments_id(post.path, status_id)
            changed += 1
    return changed


def main() -> int:
    """Read the settings and share new posts."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--feed", required=True, help="path of the JSON Feed")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    site = yaml.safe_load((root / "hugo.yaml").read_text(encoding="utf-8"))
    account = site["params"]["comments"]
    config = Config(
        root=root,
        feed_url=urllib.parse.urljoin(site["baseURL"], args.feed),
        host=account["host"],
        username=account["username"],
        token=os.environ.get("MASTODON_TOKEN") or None,
        enabled=os.environ.get("MASTODON_SHARE") == "true",
    )
    if config.enabled and not config.token:
        log.error("MASTODON_SHARE is on, but MASTODON_TOKEN is missing")
        return 1
    try:
        run(config, datetime.now(UTC))
    except (ShareError, OSError, KeyError, ValueError) as error:
        log.error("sharing failed", error=str(error), kind=type(error).__name__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
