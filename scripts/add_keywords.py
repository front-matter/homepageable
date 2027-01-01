#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = ["structlog>=25"]
# ///
"""Add the OpenAlex subfields and topics of each post to its front matter.

Rogue Scholar classifies the posts: the subfields and the topic of a record go in
the front matter of the post as keywords, matched by DOI. Their OpenAlex IDs, which
the keywords link to, are saved in data/keywords.json. Keywords are never removed for
a record that has no topic, as the classification may be missing for a while.

Usage: uv run scripts/add_keywords.py [--community front_matter]
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import structlog
from download_archive import DownloadFailedError, records

ROOT = Path(__file__).resolve().parent.parent
SCHEMES = ("Subfields", "Topics")

log = structlog.get_logger().bind(service="add_keywords")


def keywords_of(record: dict[str, Any]) -> dict[str, str]:
    """Return the OpenAlex ID of each subfield and topic by name, subfields first."""
    subjects = record["metadata"].get("subjects", [])
    return {
        subject["subject"]: subject["id"]
        for scheme in SCHEMES
        for subject in subjects
        if subject.get("scheme") == scheme
    }


def has_topic(record: dict[str, Any]) -> bool:
    """Return whether Rogue Scholar has classified the post."""
    return any(s.get("scheme") == "Topics" for s in record["metadata"]["subjects"])


def with_keywords(text: str, keywords: list[str], *, replace: bool = True) -> str:
    """Return a post with the keywords above its DOI.

    Without ``replace``, a post that has keywords is returned as it is.
    """
    parts = re.match(r"(---\n)(.*?\n)(---\n.*)\Z", text, re.DOTALL)
    if not parts or not keywords:
        return text
    start, front, rest = parts.groups()
    lines = [
        k if re.fullmatch(r"[\w(][\w ,()&/'-]*", k) else json.dumps(k) for k in keywords
    ]
    block = "keywords:\n" + "".join(f"- {line}\n" for line in lines)
    existing = re.compile(r"^keywords:.*\n(?:[ ]*- .*\n)*", re.MULTILINE)
    if existing.search(front):
        if not replace:
            return text
        front = existing.sub(lambda _: block, front, count=1)
    else:
        front = re.sub(
            r"^doi:", lambda _: f"{block}doi:", front, count=1, flags=re.MULTILINE
        )
    return start + front + rest


def main() -> int:
    """Add the keywords to the posts."""
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("--community", default="front_matter")
    parser.add_argument("--posts", type=Path, default=ROOT / "content" / "posts")
    parser.add_argument("--data", type=Path, default=ROOT / "data" / "keywords.json")
    args = parser.parse_args()
    try:
        found = {
            record["pids"]["doi"]["identifier"].lower(): record
            for record in records(args.community)
        }
    except DownloadFailedError as err:
        log.error("can't read the records", error=str(err))
        return 1
    ids: dict[str, str] = {}
    if args.data.exists():
        ids = json.loads(args.data.read_text(encoding="utf-8"))
    changed = topics = 0
    for path in sorted(args.posts.glob("*/index.md")):
        text = path.read_text(encoding="utf-8")
        doi = re.search(r"^doi: *[\"']?([^\s\"']+)", text, re.MULTILINE)
        record = found.get(doi[1].lower()) if doi else None
        keywords = keywords_of(record) if record else {}
        if not record or not keywords:
            log.info("not classified yet", post=path.parent.name)
            continue
        ids |= keywords
        classified = has_topic(record)
        topics += classified
        new = with_keywords(text, list(keywords), replace=classified)
        if new != text:
            path.write_text(new, encoding="utf-8")
            changed += 1
    data = json.dumps(dict(sorted(ids.items())), ensure_ascii=False, indent=2)
    args.data.write_text(f"{data}\n", encoding="utf-8")
    log.info("done", records=len(found), changed=changed, with_topic=topics)
    return 0


if __name__ == "__main__":
    sys.exit(main())
