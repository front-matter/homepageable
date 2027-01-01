#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = ["structlog>=25"]
# ///
"""Download the archived posts of a Rogue Scholar community as PDF.

Each record of the community has one PDF/A-3a file, such as 10.53731_t5qvs-sw351.pdf,
the source for scripts/import_pdf.py. Files that are already there are kept.

Usage: uv run scripts/download_archive.py [--community front_matter] [--out assets/archive]
"""

import argparse
import json
import sys
import time
import urllib.request
from pathlib import Path
from typing import Any

import structlog

API = "https://rogue-scholar.org/api"
ROOT = Path(__file__).resolve().parent.parent

log = structlog.get_logger().bind(service="download_archive")


class DownloadFailedError(Exception):
    """A file can't be downloaded."""


def get(url: str, attempts: int = 4, accept: str = "*/*") -> bytes:
    """Return the body of a URL, retrying after network errors."""
    headers = {"User-Agent": "front-matter.de", "Accept": accept}
    request = urllib.request.Request(url, headers=headers)
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read()
        except OSError as err:
            if attempt == attempts - 1:
                raise DownloadFailedError(f"{url}: {err}") from err
            log.warning("retrying", url=url, error=str(err))
            time.sleep(5 * (attempt + 1))
    raise DownloadFailedError(url)


def records(community: str) -> list[dict[str, Any]]:
    """Return all records of a community."""
    found: list[dict[str, Any]] = []
    page = 1
    while True:
        url = f"{API}/communities/{community}/records?size=100&page={page}&sort=newest"
        hits = json.loads(get(url))["hits"]
        found += hits["hits"]
        if not hits["hits"] or len(found) >= hits["total"]:
            return found
        page += 1


def main() -> int:
    """Download the PDFs of the community's records."""
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("--community", default="front_matter")
    parser.add_argument("--out", type=Path, default=ROOT / "assets" / "archive")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    downloaded = kept = failed = 0
    for record in records(args.community):
        entries = (record.get("files") or {}).get("entries") or {}
        pdfs = [name for name in entries if name.lower().endswith(".pdf")]
        if len(pdfs) != 1:
            log.warning("no single PDF", record=record["id"], files=list(entries))
            failed += 1
            continue
        target = args.out / pdfs[0]
        if target.exists():
            kept += 1
            continue
        try:
            body = get(f"{API}/records/{record['id']}/files/{pdfs[0]}/content")
        except DownloadFailedError as err:
            log.error("download failed", record=record["id"], error=str(err))
            failed += 1
            continue
        if not body.startswith(b"%PDF"):
            log.error("not a PDF", record=record["id"], file=pdfs[0])
            failed += 1
            continue
        partial = target.with_suffix(".part")
        partial.write_bytes(body)
        partial.rename(target)
        downloaded += 1
        time.sleep(0.5)  # be gentle with the server
    log.info("done", downloaded=downloaded, kept=kept, failed=failed)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
