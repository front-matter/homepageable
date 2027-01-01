"""Tests for scripts/fetch_citations.py. Run them with `make test`."""

import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from fetch_citations import clean, collect, to_commonmeta

POST = "10.53731/cited"


def item(doi: str, title: str, **fields: Any) -> dict[str, Any]:
    """Return a blog post as CSL-JSON."""
    return {
        "DOI": doi,
        "type": "post-weblog",
        "title": title,
        "author": [{"family": "Doe", "given": "Jane"}],
        "container-title": "A Blog",
        "publisher": "Front Matter",
        "issued": {"date-parts": [[2026, 2, 3]]},
        **fields,
    }


def test_clean() -> None:
    """Titles have entities and markup from publishers."""
    title = "<scp>G</scp>oogle &#8211; <i>E. coli</i>\n &amp; a < b"
    assert clean(title) == "Google – <i>E. coli</i> & a < b"


def test_to_commonmeta_blog_post() -> None:
    """A blog post has the name of the blog, but no publisher."""
    assert to_commonmeta(item("10.59350/ABC", "A  title")) == {
        "id": "https://doi.org/10.59350/abc",
        "type": "BlogPost",
        "title": "A title",
        "contributors": [
            {
                "type": "Person",
                "person": {"family_name": "Doe", "given_name": "Jane"},
                "roles": ["Author"],
            }
        ],
        "container": {"title": "A Blog"},
        "date_published": "2026-02-03",
    }


def test_to_commonmeta_chapter() -> None:
    """A chapter has pages and a publisher, and may have a year only."""
    work = to_commonmeta(
        item("10.1/a", "A", type="chapter", page="2-9", issued={"date-parts": [[2016]]})
    )
    assert work["container"] == {"title": "A Blog", "first_page": "2", "last_page": "9"}
    assert work["publisher"] == {"name": "Front Matter"}
    assert work["date_published"] == "2016"


def test_collect() -> None:
    """Own posts are listed without metadata, and old DOIs are left out."""
    own = {POST: ("Cited", "2025-01-01"), "10.53731/own": ("Own", "2026-02-03")}
    citing = [POST, "10.53731/own", "10.53731/old", "10.1/b", "10.1/a", "10.1/unknown"]
    items = [
        item("10.53731/old", "own"),
        item("10.1/b", "Other"),
        item("10.1/a", "Other", version="v1"),
    ]
    data = collect({POST: (citing, items)}, own)
    assert data["citations"] == {POST: ["10.1/a", "10.53731/own"]}
    assert list(data["works"]) == ["10.1/a"]


def test_collect_without_metadata() -> None:
    """A post cited only by unknown works isn't listed."""
    assert collect({POST: (["10.1/a"], [])}, {POST: ("Cited", "2025-01-01")}) == {
        "citations": {},
        "works": {},
    }
