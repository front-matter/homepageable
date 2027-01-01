#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = ["structlog>=25"]
# ///
"""Save the works citing the blog's posts, as Rogue Scholar knows them.

Writes data/citations.json for layouts/_partials/post-citations.html, with the keys

- citations: the DOIs of the works citing a post, by the DOI of the post
- works: these works as commonmeta, by DOI. The blog's own posts aren't among them,
  as the site has their metadata

Works that Rogue Scholar has no metadata of are left out.

Usage: uv run scripts/fetch_citations.py [--community front_matter]
"""

import argparse
import html
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import structlog
from download_archive import API, DownloadFailedError, get, records

ROOT = Path(__file__).resolve().parent.parent
CSL = "application/vnd.citationstyles.csl+json"
TYPES = {
    "article": "Preprint",
    "article-journal": "JournalArticle",
    "chapter": "BookChapter",
    "post-weblog": "BlogPost",
}

log = structlog.get_logger().bind(service="fetch_citations")


def clean(title: str) -> str:
    """Return a title without entities, and only the markup that CSL has."""
    text = re.sub(r"</?(?!(?:i|b|sub|sup)>)[a-zA-Z][^>]*>", "", html.unescape(title))
    return " ".join(text.split())


def to_commonmeta(item: dict[str, Any]) -> dict[str, Any]:
    """Return a CSL-JSON item as commonmeta, with what a reference needs."""
    kind = TYPES.get(item["type"], "Other")
    contributors: list[dict[str, Any]] = []
    for author in item.get("author", []):
        names = {"family_name": author.get("family"), "given_name": author.get("given")}
        if names["family_name"]:
            person = {key: value for key, value in names.items() if value}
            entry = {"type": "Person", "person": person}
        else:
            name = author.get("literal") or author.get("given", "")
            entry = {"type": "Organization", "organization": {"name": name}}
        contributors.append({**entry, "roles": ["Author"]})
    first, _, last = item.get("page", "").partition("-")
    container = {
        "title": item.get("container-title"),
        "volume": item.get("volume"),
        "issue": item.get("issue"),
        "first_page": first,
        "last_page": last,
    }
    work = {
        "id": f"https://doi.org/{item['DOI'].lower()}",
        "type": kind,
        "title": clean(item["title"]),
        "contributors": contributors,
        "container": {key: value for key, value in container.items() if value},
        "date_published": "-".join(f"{n:02}" for n in item["issued"]["date-parts"][0]),
    }
    # A blog is often named like its publisher, and a reference to a post or to
    # an article doesn't have the publisher.
    if item.get("publisher") and (kind == "BookChapter" or not work["container"]):
        work["publisher"] = {"name": item["publisher"]}
    return {key: value for key, value in work.items() if value}


def distinct(dois: list[str], known: dict[str, tuple[str, str]]) -> list[str]:
    """Return the DOIs without those of a work that has another one before it.

    ``known`` has the title and date of works. Posts that got a new DOI cite under
    the old one as well.
    """
    found: dict[tuple[str, str], str] = {}
    for doi in dois:
        title, date = known[doi]
        found.setdefault((clean(title).lower(), date), doi)
    return sorted(found.values())


def collect(
    cited: dict[str, tuple[list[str], list[dict[str, Any]]]],
    own: dict[str, tuple[str, str]],
) -> dict[str, Any]:
    """Return the content of the data file.

    ``cited`` has the citing DOIs of each post, and the CSL-JSON of those Rogue
    Scholar has metadata of. ``own`` has the title and date of the blog's posts.
    """
    works: dict[str, dict[str, Any]] = {}
    citations: dict[str, list[str]] = {}
    for doi, (citing, items) in cited.items():
        # A work's current DOI has a version, an old one hasn't.
        items = sorted(items, key=lambda item: not item.get("version"))
        found = {item["DOI"].lower(): to_commonmeta(item) for item in items}
        others = {k: (w["title"], w["date_published"]) for k, w in found.items()}
        mine = [d for d in citing if d in own and d != doi]
        kept = distinct(
            mine + [d for d in others if d not in own and d != doi], others | own
        )
        if kept:
            citations[doi] = kept
            works |= {d: found[d] for d in kept if d not in own}
    return {
        "citations": dict(sorted(citations.items())),
        "works": dict(sorted(works.items())),
    }


def main() -> int:
    """Fetch the citations of the community's records."""
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("--community", default="front_matter")
    parser.add_argument("--out", type=Path, default=ROOT / "data" / "citations.json")
    args = parser.parse_args()

    def citing(record: dict[str, Any]) -> tuple[list[str], list[dict[str, Any]]]:
        url = f"{API}/records/{record['id']}/citations?size=100"
        hits = json.loads(get(url, accept="application/json"))["hits"]
        if hits["total"] > len(hits["hits"]):
            log.warning("only 100 citations", record=record["id"], total=hits["total"])
        dois = [hit["identifier"].lower() for hit in hits["hits"]]
        return dois, json.loads(get(url, accept=CSL))

    try:
        posts = {
            r["pids"]["doi"]["identifier"].lower(): r for r in records(args.community)
        }
        cited = {
            doi: record
            for doi, record in posts.items()
            if record["custom_fields"].get("pidbox:citation_count")
        }
        # Few at a time, as Rogue Scholar limits the number of requests.
        with ThreadPoolExecutor(3) as pool:
            lists = dict(zip(cited, pool.map(citing, cited.values()), strict=True))
    except DownloadFailedError as err:
        log.error("can't read the citations", error=str(err))
        return 1
    own = {
        doi: (r["metadata"]["title"], r["metadata"]["publication_date"])
        for doi, r in posts.items()
    }
    data = collect(lists, own)
    text = json.dumps(data, ensure_ascii=False, indent=1)
    args.out.write_text(f"{text}\n", encoding="utf-8")
    log.info(
        "done",
        posts=len(data["citations"]),
        citations=sum(map(len, data["citations"].values())),
        works=len(data["works"]),
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
