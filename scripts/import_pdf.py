#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = ["pypdf>=6", "pyyaml>=6", "structlog>=25"]
# ///
"""Turn archived posts (PDF/A-3a with the post as HTML attachment) into Hugo posts.

Reads the metadata with commonmeta (Go) from the Schema.org JSON-LD in the HTML and
converts the text with Pandoc. The images are downloaded into the post's directory,
and the references are fetched from Crossref and DataCite as CSL-JSON.

Usage: uv run scripts/import_pdf.py [--force] assets/archive/*.pdf
"""

import argparse
import json
import mimetypes
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.parse
import urllib.request
from html import unescape
from pathlib import Path
from typing import Any

import structlog
import yaml
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
DOI_URL = "https://doi.org/"
ORCID_URL = "https://orcid.org/"
JSON_LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
# The reference list is rendered from the bibliography instead.
REFERENCES = re.compile(r'<h2 id="references">.*?</ol>(\s*<p>\s*</p>)?', re.S)
# Attributes that Markdown can't represent, e.g. of links and images.
ATTRIBUTES = re.compile(r'\s(rel|class|loading|srcset|sizes|width|height)="[^"]*"')
# A Markdown link to a DOI: the text is the first group, the DOI the second.
DOI_LINK = re.compile(r"\[([^\]]*)\]\(https://doi\.org/([^)\s]+)\)")
# Stands for a line break in a table cell: Pandoc writes tables with <br> as HTML.
CELL_BREAK = "\ue000"
# Ghost callout cards, which become GitHub-style alerts, drawn as Hextra callouts
# (layouts/_markup/render-blockquote-alert.html).
CALLOUT = re.compile(
    r'<div class="kg-card kg-callout-card kg-callout-card-(\w+)">\s*'
    r'(?:<div class="kg-callout-emoji">(.*?)</div>\s*)?'
    r'<div class="kg-callout-text">(.*?)</div>\s*</div>',
    re.S,
)
# Alert types by Ghost card colour; other colours are tips, Hextra's default.
CALLOUT_TYPES = {
    "blue": "NOTE",
    "yellow": "WARNING",
    "red": "CAUTION",
    "purple": "IMPORTANT",
}
# Stands for the callout with the number that follows, until Pandoc has run.
CALLOUT_MARK = "\ue001"

log = structlog.get_logger().bind(service="import_pdf")


class ImportFailedError(Exception):
    """A post can't be imported."""


def attached_html(pdf: Path) -> str:
    """Return the HTML file attached to a PDF."""
    for name, files in PdfReader(pdf).attachments.items():
        if name.endswith(".html"):
            return files[0].decode("utf-8")
    raise ImportFailedError(f"{pdf}: no HTML attachment")


def commonmeta(binary: str, *args: str) -> dict[str, Any]:
    """Run `commonmeta convert`, which reports its errors on stdout."""
    result = subprocess.run(
        [binary, "convert", *args], capture_output=True, text=True, check=False
    )
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError as err:
        message = (result.stdout + result.stderr).strip()
        raise ImportFailedError(f"commonmeta {' '.join(args)}: {message}") from err


def fetch_reference(binary: str, doi: str) -> dict[str, Any]:
    """Return a reference as CSL-JSON."""
    url = f"{DOI_URL}ra/{doi}"
    with urllib.request.urlopen(url, timeout=20) as response:
        agency = json.load(response)[0].get("RA", "").lower()
    if agency not in ("crossref", "datacite"):
        raise ImportFailedError(f"{doi}: unknown registration agency {agency!r}")
    time.sleep(1)  # Crossref limits the request rate
    item = commonmeta(binary, doi, "-f", agency, "-t", "csl")
    for key in ("abstract", "keyword", "version"):
        item.pop(key, None)
    for key in ("accessed", "issued", "submitted"):
        parts = item.pop(key, {}).get("date-parts")
        if parts:
            item[key] = {"date-parts": parts}
    return item


def set_keys(references: list[dict[str, Any]]) -> None:
    """Set citation keys such as eden2026, or fenner2026a, fenner2026b, ..."""

    def issued(item: dict[str, Any]) -> list[int]:
        return item.get("issued", {}).get("date-parts", [[0]])[0]

    groups: dict[str, list[dict[str, Any]]] = {}
    for item in sorted(references, key=issued):
        author = item.get("author", [{}])[0]
        name = author.get("family") or author.get("literal") or "anonymous"
        name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
        key = re.sub(r"[^a-z0-9]", "", name.lower()) + str(issued(item)[0] or "nd")
        groups.setdefault(key, []).append(item)
    for key, items in groups.items():
        for n, item in enumerate(items):
            item["id"] = key if len(items) == 1 else f"{key}{chr(ord('a') + n)}"


def cite(markdown: str, references: list[dict[str, Any]]) -> tuple[str, list[str]]:
    """Replace each link to a reference's DOI with its text and a citation.

    As in Pandoc, [text](https://doi.org/...) becomes text [@key]: the citation
    links to the reference, which has the DOI. Punctuation at the end of the
    text goes after the citation. Also returns the keys of the references that
    the text doesn't link to.
    """
    keys = {item["DOI"].lower(): item["id"] for item in references}
    cited = set()

    def add(match: re.Match[str]) -> str:
        key = keys.get(match[2].lower())
        if not key:
            return match[0]
        cited.add(key)
        text, punctuation = re.fullmatch(r"(.*?)([.,;:!?]*)", match[1], re.S).groups()
        return f"{text} [@{key}]{punctuation}" if text else f"[@{key}]{punctuation}"

    markdown = DOI_LINK.sub(add, markdown)
    return markdown, [key for key in keys.values() if key not in cited]


def download(url: str, directory: Path) -> str:
    """Download an image into a directory and return its file name."""
    name = Path(urllib.parse.unquote(urllib.parse.urlparse(url).path)).name
    if not name or urllib.parse.urlparse(url).scheme != "https":
        raise ImportFailedError(f"unexpected image address {url}")
    with urllib.request.urlopen(url, timeout=60) as response:
        if not response.headers.get_content_type().startswith("image/"):
            raise ImportFailedError(f"{url} is not an image")
        # Some addresses, e.g. of Unsplash, have no extension.
        if not Path(name).suffix:
            kind = response.headers.get_content_type()
            name += mimetypes.guess_extension(kind) or ""
        (directory / name).write_bytes(response.read())
    return name


def simplify_table(match: re.Match[str]) -> str:
    """Make a table fit for Markdown: a header row, and cells without paragraphs."""
    table = re.sub(r"</p>\s*<p[^>]*>", CELL_BREAK, match[0])
    table = re.sub(r"</?p(\s[^>]*)?>", "", table)
    if "<th" in table:
        return table
    table = re.sub(r"</?tbody[^>]*>", "", table)
    head, end, rest = table.partition("</tr>")
    head = head.replace("<tr", "<thead><tr", 1)
    head = head.replace("<td", "<th").replace("</td>", "</th>")
    return re.sub(r"</?strong>", "", head) + end + "</thead>" + rest


def pandoc(html: str, shift: int = 0) -> str:
    """Convert HTML to GitHub-flavoured Markdown."""
    args = ["pandoc", "-f", "html", "-t", "gfm", "--wrap=none"]
    result = subprocess.run(
        [*args, f"--shift-heading-level-by={shift}"],
        input=html,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.replace(CELL_BREAK, "<br>").strip()


def callout(match: re.Match[str]) -> str:
    """Return a Ghost callout card as GitHub-style alert, with the emoji as title.

    Unlike the text of a shortcode, the text of an alert is part of the post's
    Markdown, so that goldmark-citeproc renders its citations.
    """
    color, emoji, text = (
        match[1],
        (match[2] or "").strip(),
        ATTRIBUTES.sub("", match[3]),
    )
    # Lists typed as lines starting with "* " become Markdown lists.
    intro, *items = re.split(r"<br\s*/?>\s*\*\s+", text)
    if items:
        text = f"<p>{intro}</p><ul>{''.join(f'<li>{i}</li>' for i in items)}</ul>"
    header = f"> [!{CALLOUT_TYPES.get(color, 'TIP')}]" + (f" {emoji}" if emoji else "")
    lines = [f"> {line}" if line else ">" for line in pandoc(text).split("\n")]
    return "\n".join([header, *lines])


def to_markdown(html: str, directory: Path) -> str:
    """Convert the body of the HTML to Markdown, with local images."""
    body = html.partition("<body>")[2].partition("</body>")[0]
    body = REFERENCES.sub("", body).replace("&nbsp;", " ").replace("\u00a0", " ")
    # Text pasted from Google Docs has its formatting in styled spans.
    body = re.sub(
        r'<span style="[^"]*font-weight:\s*700[^"]*">(.*?)</span>',
        r"<strong>\1</strong>",
        body,
        flags=re.S,
    )
    body = re.sub(r"</?span[^>]*>", "", body)
    body = re.sub(r'(<[a-z0-9]+[^>]*?)\sstyle="[^"]*"', r"\1", body)
    body = re.sub(r"<table.*?</table>", simplify_table, body, flags=re.S)
    callouts = []

    def mark(match: re.Match[str]) -> str:
        callouts.append(callout(match))
        return f"<p>{CALLOUT_MARK}{len(callouts) - 1}</p>"

    body = CALLOUT.sub(mark, body)
    # Links and images as plain Markdown, without rel, srcset, sizes, ...
    body = ATTRIBUTES.sub("", body)
    # Ghost marks up emphasis twice, as in <i><em>...</em></i>.
    body = re.sub(r"<i>\s*(<em>.*?</em>)\s*</i>", r"\1", body, flags=re.S)
    body = re.sub(r"<b>\s*(<strong>.*?</strong>)\s*</b>", r"\1", body, flags=re.S)
    for url in dict.fromkeys(re.findall(r'<img[^>]*\ssrc="([^"]+)"', body)):
        body = body.replace(url, download(url, directory))
    # Pandoc writes figures as HTML; one without caption is just an image.
    body = re.sub(r"<figure>(\s*<img[^>]*>\s*)</figure>", r"<p>\1</p>", body)
    # The title is the only h1, so the top level of the text is h2.
    levels = [int(n) for n in re.findall(r"<h([1-6])", body)]
    shift = 2 - min(levels, default=2)
    body = re.sub(r'(<h[1-6]) id="[^"]*"', r"\1", body)
    markdown = pandoc(body, shift)
    markdown = re.sub(CALLOUT_MARK + r"(\d+)", lambda m: callouts[int(m[1])], markdown)
    return markdown + "\n"


def shorten(description: str, html: str) -> str:
    """Cut a description generated from the text off after the first paragraph."""
    match = re.search(r"<body>\s*<p>(.*?)</p>", html, re.S)
    if not match:
        return description
    text = unescape(re.sub(r"<[^>]+>", "", match[1]))
    first = re.sub(r"\s+", " ", text).strip()
    return first if first and description.startswith(first) else description


def blog_tags(html: str) -> list[str]:
    """Return the blog's own tags: subjects from OpenAlex have an @id."""
    match = JSON_LD.search(html)
    about = json.loads(match[1]).get("about", []) if match else []
    return [term["name"] for term in about if "@id" not in term]


def front_matter(data: dict[str, Any], html: str) -> dict[str, Any]:
    """Map commonmeta metadata to the front matter of a post."""
    authors = []
    for person in data["contributors"]:
        name = f"{person.get('givenName', '')} {person.get('familyName', '')}".strip()
        # Affiliations as in Quarto: name, and the ROR ID if there is one.
        affiliations = [
            {k: v for k, v in {"name": a.get("name"), "ror": a.get("id")}.items() if v}
            for a in person.get("affiliations", [])
            if a.get("name")
        ]
        # As in Quarto: the ORCID as orcid, without https://orcid.org/, and any
        # other address as url.
        address = person.get("id", "")
        orcid = (
            address.removeprefix(ORCID_URL) if address.startswith(ORCID_URL) else None
        )
        author = {
            "name": name or person["name"],
            "orcid": orcid,
            "url": None if orcid else address,
            "affiliations": affiliations,
        }
        authors.append({k: v for k, v in author.items() if v})
    tags = blog_tags(html)
    date = data["date"]
    meta = {
        "title": data["titles"][0]["title"],
        "description": shorten(data["descriptions"][0]["description"], html),
        "date": date["published"],
        "lastmod": date.get("updated"),
        "authors": authors,
        "tags": tags,
        "doi": data["id"].removeprefix(DOI_URL),
        "license": data.get("license", {}).get("id"),
    }
    if meta["lastmod"] == meta["date"]:
        del meta["lastmod"]
    return {k: v for k, v in meta.items() if v}


def import_post(pdf: Path, binary: str, force: bool) -> Path:
    """Write the post archived in a PDF to content/posts/ and return its path."""
    html = attached_html(pdf)
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "post.html"
        source.write_text(html, encoding="utf-8")
        data = commonmeta(binary, str(source), "-f", "schemaorg")

    slug = Path(urllib.parse.urlparse(data["url"]).path).name
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug):
        raise ImportFailedError(f"{pdf}: unexpected address {data['url']}")
    post = ROOT / "content" / "posts" / slug
    if (post / "index.md").exists() and not force:
        raise ImportFailedError(f"{post} exists, use --force to replace it")

    meta = front_matter(data, html)
    references = [
        fetch_reference(binary, r["id"].removeprefix(DOI_URL))
        for r in data.get("references", [])
        if r.get("id", "").startswith(DOI_URL)
    ]
    missing = len(data.get("references", [])) - len(references)
    if missing:
        log.warning("references without DOI left out", post=slug, count=missing)

    post.mkdir(parents=True, exist_ok=True)
    if data.get("featureImage"):
        meta["image"] = download(data["featureImage"], post)
    markdown = to_markdown(html, post)
    # The text can link to DOIs that the metadata doesn't list as references.
    known = {item["DOI"].lower() for item in references}
    for doi in dict.fromkeys(m[2].lower() for m in DOI_LINK.finditer(markdown)):
        if doi in known:
            continue
        try:
            references.append(fetch_reference(binary, doi))
            known.add(doi)
            log.info("reference added for a link in the text", post=slug, doi=doi)
        except (ImportFailedError, OSError, json.JSONDecodeError) as err:
            log.warning(
                "linked DOI left without citation", post=slug, doi=doi, error=str(err)
            )
    if references:
        set_keys(references)
        markdown, uncited = cite(markdown, references)
        path = Path("bibliography") / f"{slug}.json"
        text = json.dumps(references, ensure_ascii=False, indent=2)
        (ROOT / "assets" / path).write_text(text + "\n", encoding="utf-8")
        meta["bibliography"] = path.as_posix()
        if uncited:
            meta["nocite"] = ", ".join(f"@{key}" for key in uncited)
            log.warning("listed without citation", post=slug, keys=uncited)
    header = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=10**6)
    (post / "index.md").write_text(f"---\n{header}---\n\n{markdown}", encoding="utf-8")
    return post


def main() -> int:
    """Import the PDFs given on the command line."""
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("pdf", nargs="+", type=Path)
    parser.add_argument("--commonmeta", default="commonmeta", help="Go binary to use")
    parser.add_argument("--force", action="store_true", help="replace existing posts")
    args = parser.parse_args()
    failed = 0
    for pdf in args.pdf:
        try:
            post = import_post(pdf, args.commonmeta, args.force)
            log.info("imported", pdf=str(pdf), post=str(post.relative_to(ROOT)))
        except (ImportFailedError, OSError, subprocess.CalledProcessError) as err:
            log.error("import failed", pdf=str(pdf), error=str(err))
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
