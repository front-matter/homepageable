#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = ["structlog>=25"]
# ///
"""Add the Rogue Scholar record ID of each post to its front matter.

Posts are matched by DOI. The ID goes below the DOI, as rogueScholarId, and turns on
the PDF viewer (layouts/_partials/post-pdf.html). Posts that aren't archived yet are
left alone, and nothing else in the front matter changes.

Usage: uv run scripts/add_rogue_scholar_ids.py [--community front_matter]
"""

import argparse
import re
import sys
from pathlib import Path

import structlog
from download_archive import DownloadFailedError, records

ROOT = Path(__file__).resolve().parent.parent

log = structlog.get_logger().bind(service="add_rogue_scholar_ids")


def with_record_id(text: str, ids: dict[str, str]) -> str:
    """Return a post with the record ID for its DOI below the DOI."""
    parts = re.match(r"(---\n)(.*?\n)(---\n.*)\Z", text, re.DOTALL)
    if not parts:
        return text
    start, front, rest = parts.groups()
    doi = re.search(r"^doi: *[\"']?([^\s\"']+)[\"']?[^\n]*\n", front, re.MULTILINE)
    record_id = ids.get(doi[1].lower()) if doi else None
    if not doi or not record_id:
        return text
    line = f"rogueScholarId: {record_id}\n"
    front, found = re.subn(r"^rogueScholarId:.*\n", line, front, flags=re.MULTILINE)
    if not found:
        front = front[: doi.end()] + line + front[doi.end() :]
    return start + front + rest


def main() -> int:
    """Add the record IDs to the posts."""
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("--community", default="front_matter")
    parser.add_argument("--posts", type=Path, default=ROOT / "content" / "posts")
    args = parser.parse_args()
    try:
        found = records(args.community)
    except DownloadFailedError as err:
        log.error("can't read the records", error=str(err))
        return 1
    ids = {
        record["pids"]["doi"]["identifier"].lower(): record["id"]
        for record in found
        if "doi" in record.get("pids", {})
    }
    changed = missing = 0
    for path in sorted(args.posts.glob("*/index.md")):
        text = path.read_text(encoding="utf-8")
        new = with_record_id(text, ids)
        if new != text:
            path.write_text(new, encoding="utf-8")
            changed += 1
        if "\nrogueScholarId: " not in new:
            log.info("not archived yet", post=path.parent.name)
            missing += 1
    log.info("done", records=len(ids), changed=changed, missing=missing)
    return 0


if __name__ == "__main__":
    sys.exit(main())
