#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6", "structlog>=25"]
# ///
"""Add the OpenAlex subfields and topic of each post to its tags.

Rogue Scholar classifies the posts: the subfields and the topic of a record go in
the front matter of the post after its own tags, matched by DOI. The subfield of the
blog, which all posts have, is left out, and with a topic the subfield it belongs to. The OpenAlex IDs, which the tag pages link to,
are saved in data/openalex.json. The tags from OpenAlex are never changed for a
record that has no topic, as the classification may be missing for a while.

Usage: uv run scripts/add_openalex_tags.py [--community front_matter]
"""

import argparse
import json
import re
import sys
from collections.abc import Container
from pathlib import Path
from typing import Any

import structlog
import yaml
from download_archive import DownloadFailedError, records

ROOT = Path(__file__).resolve().parent.parent

# The subfield of the blog.
BLOG_SUBFIELD = "Information Systems"

log = structlog.get_logger().bind(service="add_openalex_tags")


def openalex_tags(record: dict[str, Any]) -> dict[str, str]:
    """Return the OpenAlex ID of each subfield and topic by name, subfields first.

    Rogue Scholar lists the subfield of the blog, and then that of the topic if it
    is another one. Both are left out.
    """
    found: dict[str, dict[str, str]] = {"Subfields": {}, "Topics": {}}
    for subject in record["metadata"].get("subjects", []):
        if subject.get("scheme") in found:
            found[subject["scheme"]][subject["subject"]] = subject["id"]
    subfields = found["Subfields"]
    if found["Topics"] and subfields:
        subfields.popitem()
    subfields.pop(BLOG_SUBFIELD, None)
    return subfields | found["Topics"]


def has_topic(record: dict[str, Any]) -> bool:
    """Return whether Rogue Scholar has classified the post."""
    return any(s.get("scheme") == "Topics" for s in record["metadata"]["subjects"])


def with_tags(
    text: str, tags: list[str], known: Container[str], *, replace: bool = True
) -> str:
    """Return a post with the OpenAlex tags after its own.

    ``known`` has the names of all OpenAlex tags, to tell them from its own.
    Without ``replace``, a post that has OpenAlex tags is returned as it is.
    """
    parts = re.match(r"(---\n)(.*?\n)(---\n.*)\Z", text, re.DOTALL)
    if not parts or not tags:
        return text
    start, front, rest = parts.groups()
    block = re.compile(r"^tags:.*\n(?:[ ]*- .*\n)*", re.MULTILINE)
    existing = block.search(front)
    old = (yaml.safe_load(existing[0])["tags"] or []) if existing else []
    own = [tag for tag in old if tag not in known]
    if old == own + tags or (not replace and old != own):
        return text
    lines = [
        t if re.fullmatch(r"[A-Za-z(][\w ,()&/'-]*", t) else json.dumps(t)
        for t in own + tags
    ]
    new = "tags:\n" + "".join(f"- {line}\n" for line in lines)
    if existing:
        front = block.sub(lambda _: new, front, count=1)
    else:
        front = re.sub(
            r"^doi:", lambda _: f"{new}doi:", front, count=1, flags=re.MULTILINE
        )
    return start + front + rest


def main() -> int:
    """Add the tags to the posts."""
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("--community", default="front_matter")
    parser.add_argument("--posts", type=Path, default=ROOT / "content" / "posts")
    parser.add_argument("--data", type=Path, default=ROOT / "data" / "openalex.json")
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
    tags = {doi: openalex_tags(record) for doi, record in found.items()}
    for named in tags.values():
        ids |= named
    known = {*ids, BLOG_SUBFIELD}
    changed = topics = 0
    for path in sorted(args.posts.glob("*/index.md")):
        text = path.read_text(encoding="utf-8")
        doi = re.search(r"^doi: *[\"']?([^\s\"']+)", text, re.MULTILINE)
        key = doi[1].lower() if doi else ""
        if not tags.get(key):
            log.info("not classified yet", post=path.parent.name)
            continue
        classified = has_topic(found[key])
        topics += classified
        new = with_tags(text, list(tags[key]), known, replace=classified)
        if new != text:
            path.write_text(new, encoding="utf-8")
            changed += 1
    data = json.dumps(dict(sorted(ids.items())), ensure_ascii=False, indent=2)
    args.data.write_text(f"{data}\n", encoding="utf-8")
    log.info("done", records=len(found), changed=changed, with_topic=topics)
    return 0


if __name__ == "__main__":
    sys.exit(main())
