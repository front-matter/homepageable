#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = ["pypdf[image]>=6", "pyyaml>=6", "structlog>=25"]
# ///
"""Turn archived posts (PDF/A-3a with the post as HTML attachment) into Hugo posts.

Reads the metadata with commonmeta (Go) from the Schema.org JSON-LD in the HTML and
converts the text with Pandoc. The images are downloaded into the post's directory.
The references are cited with the citation keys of the Zotero library, exported to
assets/bibliography/zotero.json (make bibliography). A reference that isn't in the
library stops the import, unless --add-to-zotero adds it with Zotero's connector API.

Usage: uv run scripts/import_pdf.py [--force] [--add-to-zotero] assets/archive/*.pdf
"""

import argparse
import json
import mimetypes
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import uuid
from html import unescape
from pathlib import Path
from typing import Any

import structlog
import yaml
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
DOI_URL = "https://doi.org/"
ORCID_URL = "https://orcid.org/"
# The Zotero library that all posts cite from (content/posts/_index.md).
BIBLIOGRAPHY = ROOT / "assets" / "bibliography" / "zotero.json"
# The Zotero app's connector API.
ZOTERO_URL = "http://localhost:23119"
JSON_LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
# The reference list is rendered from the bibliography instead.
REFERENCES = re.compile(r'<h2 id="references">.*?</ol>(\s*<p>\s*</p>)?', re.S)
# Attributes that Markdown can't represent, e.g. of links and images.
ATTRIBUTES = re.compile(r'\s(rel|class|loading|srcset|sizes|width|height)="[^"]*"')
# A citation key as Pandoc reads it after @: letters, digits and _, with
# punctuation inside, or any characters in braces.
CITATION_KEY = r"(?:\{[^}]*\}|\w(?:\w|[:.#$%&\-+?<>~/](?=\w))*)"
# An @ that Pandoc would read as the start of a citation: any that doesn't
# follow a letter, a digit, a period or the backslash that escapes it.
AT_SIGN = re.compile(r"(?<![^\W_])(?<![.\\])@(" + CITATION_KEY + ")")
# Text in which @ stays as it is: fenced blocks, inline code, URLs and HTML tags.
CODE = re.compile(
    r"^```.*?^```|`[^`\n]*`|https?://[^\s<>)]+|</?[a-zA-Z][^>]*>", re.M | re.S
)
# Image formats by content type, for addresses whose extension doesn't match.
IMAGE_TYPES = {
    "image/gif": ".gif",
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/svg+xml": ".svg",
    "image/webp": ".webp",
}
# The start of a code block without a language.
PLAIN_CODE = re.compile(r"<pre>\s*<code>")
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


def plain_identifiers(html: str) -> str:
    """Write the JSON-LD's identifiers as strings, as commonmeta (Go) reads them.

    Some posts have Schema.org PropertyValues, such as {"@type": "PropertyValue",
    "propertyID": "GUID", "value": "https://doi.org/..."}, which commonmeta
    can't read.
    """
    match = JSON_LD.search(html)
    if not match:
        return html
    data = json.loads(match[1])
    identifiers = data.get("identifier")
    if not isinstance(identifiers, list) or all(
        isinstance(i, str) for i in identifiers
    ):
        return html
    data["identifier"] = [
        i.get("value") if isinstance(i, dict) else i
        for i in identifiers
        if isinstance(i, str) or (isinstance(i, dict) and i.get("value"))
    ]
    script = json.dumps(data, ensure_ascii=False)
    return html[: match.start(1)] + script + html[match.end(1) :]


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


def normalize(title: str) -> str:
    """Return a title in lowercase, with only letters and digits."""
    title = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()


class Library:
    """The Zotero library exported to BIBLIOGRAPHY, with its citation keys."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self.load()

    def load(self) -> None:
        """Read the exported library."""
        items = json.loads(self.path.read_text(encoding="utf-8"))
        self.keys = {item["citation-key"] for item in items if item.get("citation-key")}
        self.by_doi: dict[str, list[dict[str, Any]]] = {}
        self.by_title: dict[str, list[dict[str, Any]]] = {}
        for item in items:
            if not item.get("citation-key"):
                continue
            if item.get("DOI"):
                self.by_doi.setdefault(item["DOI"].lower(), []).append(item)
            if item.get("title"):
                self.by_title.setdefault(normalize(item["title"]), []).append(item)

    def key(self, doi: str, title: str | None = None) -> str | None:
        """Return the citation key of a work, found by DOI, else by title.

        Posts can have two DOIs, and Zotero only one of them, so the title is
        the fallback. If Zotero has the work twice, it prefers the item with a
        date, a key with the year, the same DOI prefix, and no letter after the
        year.
        """
        items = self.by_doi.get(doi.lower()) or (
            self.by_title.get(normalize(title)) if title else None
        )
        if not items:
            return None
        prefix = doi.lower().split("/")[0] + "/"

        def rank(item: dict[str, Any]) -> tuple[bool, bool, bool, bool]:
            key = item["citation-key"]
            return (
                bool(item.get("issued")),
                bool(re.search(r"\d{4}[a-z]?$", key)),
                item.get("DOI", "").lower().startswith(prefix),
                not re.search(r"\d{4}[a-z]$", key),
            )

        return max(items, key=rank)["citation-key"]


def add_to_zotero(items: list[dict[str, Any]]) -> None:
    """Add CSL-JSON items to the Zotero app's library, in the selected collection."""
    request = urllib.request.Request(
        f"{ZOTERO_URL}/connector/import?session={uuid.uuid4()}",
        data=json.dumps(items).encode(),
        # The connector's import takes the data as text, in any format Zotero imports.
        headers={"Content-Type": "text/plain"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        if response.status != 201:
            raise ImportFailedError(f"Zotero import returned HTTP {response.status}")


def export_library(citeproc: str) -> None:
    """Export the Zotero app's library to BIBLIOGRAPHY."""
    subprocess.run(
        [citeproc, "zotero", "export", "-o", str(BIBLIOGRAPHY)],
        check=True,
        capture_output=True,
    )


def citation(key: str) -> str:
    """Return @key, with the key in braces if Pandoc needs them, e.g. for a |."""
    return f"@{key}" if re.fullmatch(CITATION_KEY, key) else f"@{{{key}}}"


def escape_at_signs(markdown: str, keys: set[str]) -> str:
    """Escape each @ that Pandoc would read as a citation, unless it cites a key.

    Every post has a bibliography, so a Fediverse address such as @index@... or
    a BibTeX type such as @misc in the text would be a citation otherwise. Code,
    URLs and HTML tags are left as they are.
    """

    def escape(match: re.Match[str]) -> str:
        return match[0] if match[1].strip("{}") in keys else "\\" + match[0]

    parts, last = [], 0
    for code in CODE.finditer(markdown):
        parts.append(AT_SIGN.sub(escape, markdown[last : code.start()]))
        parts.append(code[0])
        last = code.end()
    parts.append(AT_SIGN.sub(escape, markdown[last:]))
    return "".join(parts)


def cite(markdown: str, keys: dict[str, str]) -> tuple[str, list[str]]:
    """Replace each link to a reference's DOI with its text and a citation.

    As in Pandoc, [text](https://doi.org/...) becomes text [@key]: the citation
    links to the reference, which has the DOI. Punctuation at the end of the
    text goes after the citation. keys maps the DOIs of the references, in
    lowercase, to their citation keys. Also returns the keys of the references
    that the text doesn't link to.
    """
    cited = set()

    def add(match: re.Match[str]) -> str:
        key = keys.get(match[2].lower())
        if not key:
            return match[0]
        cited.add(key)
        text, punctuation = re.fullmatch(r"(.*?)([.,;:!?]*)", match[1], re.S).groups()
        cited_key = citation(key)
        return (
            f"{text} [{cited_key}]{punctuation}"
            if text
            else f"[{cited_key}]{punctuation}"
        )

    markdown = DOI_LINK.sub(add, markdown)
    return markdown, list(dict.fromkeys(k for k in keys.values() if k not in cited))


def image_addresses(url: str) -> list[str]:
    """Return the address of an image, then other addresses that may have it.

    Old Flickr addresses work on Flickr's current server, and the Wayback
    Machine may have other captures than the one an address names.
    """
    addresses = [url]
    wayback = re.match(r"https://web\.archive\.org/web/\d+im_/(.*)", url)
    original = wayback[1] if wayback else url
    flickr = re.match(
        r"https?://farm\d+\.static\.flickr\.com/(\d+)/(\w+?)(?:_d)?\.jpg$", original
    )
    if flickr:
        addresses.append(f"https://live.staticflickr.com/{flickr[1]}/{flickr[2]}.jpg")
    if wayback:
        query = urllib.parse.quote(original, safe="")
        cdx = (
            "https://web.archive.org/cdx/search/cdx?output=json&limit=5"
            f"&filter=statuscode:200&url={query}"
        )
        try:
            with urllib.request.urlopen(cdx, timeout=60) as response:
                rows = json.load(response)[1:]
            addresses += [f"https://web.archive.org/web/{r[1]}im_/{r[2]}" for r in rows]
        except (OSError, json.JSONDecodeError) as err:
            log.debug("no Wayback captures", url=original, error=str(err))
    return list(dict.fromkeys(addresses))


def fetch_image(url: str) -> tuple[bytes, str]:
    """Return an image and its content type, from its address or another one."""
    if urllib.parse.urlparse(url).scheme != "https":
        raise ImportFailedError(f"unexpected image address {url}")
    errors = []
    for address in image_addresses(url):
        # The Wayback Machine refuses connections for a while when it gets too
        # many requests.
        for attempt in range(5):
            try:
                with urllib.request.urlopen(address, timeout=60) as response:
                    kind = response.headers.get_content_type()
                    if not kind.startswith("image/"):
                        raise ImportFailedError(f"{address} is not an image")
                    return response.read(), kind
            except urllib.error.HTTPError as err:
                errors.append(f"{address}: {err}")
                break
            except (OSError, ImportFailedError) as err:
                errors.append(f"{address}: {err}")
                if isinstance(err, ImportFailedError):
                    break
                time.sleep(10 * 2**attempt)
    raise ImportFailedError("; ".join(errors))


# The first bytes of image formats, for servers that send another format than
# they say, e.g. WebP as image/png.
IMAGE_MAGIC = [
    (b"\x89PNG", "image/png"),
    (b"\xff\xd8\xff", "image/jpeg"),
    (b"GIF8", "image/gif"),
]


def image_type(data: bytes, kind: str) -> str:
    """Return the content type of an image from its first bytes, else kind."""
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "image/webp"
    return next((t for magic, t in IMAGE_MAGIC if data.startswith(magic)), kind)


def image_name(url: str, kind: str) -> str:
    """Return the file name for an image, with the extension of its format."""
    name = Path(urllib.parse.unquote(urllib.parse.urlparse(url).path)).name
    if not name:
        raise ImportFailedError(f"unexpected image address {url}")
    # Some addresses, e.g. of Unsplash, have no extension, and some have the
    # wrong one, e.g. .png for a WebP image.
    if not Path(name).suffix:
        return name + (IMAGE_TYPES.get(kind) or mimetypes.guess_extension(kind) or "")
    if kind in IMAGE_TYPES and Path(name).suffix.lower() not in (
        IMAGE_TYPES[kind],
        ".jpeg" if kind == "image/jpeg" else IMAGE_TYPES[kind],
    ):
        return Path(name).stem + IMAGE_TYPES[kind]
    return name


def download(url: str, directory: Path) -> str:
    """Download an image into a directory and return its file name."""
    data, kind = fetch_image(url)
    name = image_name(url, image_type(data, kind))
    (directory / name).write_bytes(data)
    return name


def pdf_images(pdf: Path) -> list[tuple[bytes, str]]:
    """Return the images embedded in a PDF, each once, in order."""
    images: dict[str, tuple[bytes, str]] = {}
    for page in PdfReader(pdf).pages:
        for image in page.images:
            kind = mimetypes.guess_type(image.name)[0] or "image/png"
            images.setdefault(image.name, (image.data, kind))
    return list(images.values())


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
    """Convert HTML to GitHub-flavoured Markdown, with fenced code blocks.

    Pandoc indents code without a language, which Hextra doesn't style.
    """
    html = PLAIN_CODE.sub(r'<pre class="text"><code>', html)
    args = ["pandoc", "-f", "html", "-t", "gfm", "--wrap=none"]
    result = subprocess.run(
        [*args, f"--shift-heading-level-by={shift}"],
        input=html,
        capture_output=True,
        text=True,
        check=True,
    )
    markdown = re.sub(r"^``` ?text$", "```", result.stdout, flags=re.M)
    return markdown.replace(CELL_BREAK, "<br>").strip()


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


def to_markdown(html: str, directory: Path, pdf: Path | None = None) -> str:
    """Convert the body of the HTML to Markdown, with local images.

    An image that can't be downloaded is taken from the PDF, if the PDF has as
    many images as the HTML (so that they can be matched by their order), and
    is left out otherwise.
    """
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
    urls = list(dict.fromkeys(re.findall(r'<img[^>]*\ssrc="([^"]+)"', body)))
    embedded: list[tuple[bytes, str]] | None = None
    for n, url in enumerate(urls):
        try:
            body = body.replace(url, download(url, directory))
            continue
        except (ImportFailedError, OSError) as err:
            error = str(err)
        if embedded is None:
            embedded = pdf_images(pdf) if pdf else []
        if len(embedded) == len(urls):
            data, kind = embedded[n]
            name = image_name(url, image_type(data, kind))
            (directory / name).write_bytes(data)
            body = body.replace(url, name)
            log.warning("image taken from the PDF", url=url, name=name)
        else:
            body = re.sub(r'<img[^>]*\ssrc="' + re.escape(url) + r'"[^>]*>', "", body)
            log.warning("image left out", url=url, error=error)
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


def plain_text(description: str) -> str:
    """Remove the HTML from a description: tags, footnote numbers and entities.

    The tags have spaces around them, which don't belong before punctuation or
    inside brackets.
    """
    text = re.sub(r"<sup>(?:\s|\d|</?strong>)*</sup>", "\x01", description)
    text = re.sub(r"</[a-zA-Z][^>]*>", "\x01", text)
    text = re.sub(r"<[a-zA-Z][^>]*>", "\x02", text)
    text = unescape(text)
    text = re.sub(r"\s*\x01[\s\x01]*(?=[.,;:!?)\]”’…]|['\"](?:\W|s\b))", "", text)
    text = re.sub(r"(?<=[(\[“‘])\s*\x02[\s\x02]*", "", text)
    return re.sub(r"\s*[\x01\x02][\s\x01\x02]*", " ", text).strip()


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
        "description": plain_text(
            shorten(data["descriptions"][0]["description"], html)
        ),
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


def citation_keys(
    dois: list[str], library: Library, binary: str, citeproc: str, add: bool, slug: str
) -> dict[str, str]:
    """Return the citation keys of the works with these DOIs (in lowercase).

    A work that isn't in the library by DOI is fetched from Crossref or DataCite
    and looked up by title. A work that isn't in the library at all is added to
    Zotero if add is set, and stops the import otherwise.
    """
    keys: dict[str, str] = {}
    missing: dict[str, dict[str, Any]] = {}
    for doi in dois:
        key = library.key(doi)
        if not key:
            try:
                item = fetch_reference(binary, doi)
            except (ImportFailedError, OSError, json.JSONDecodeError) as err:
                log.warning(
                    "DOI left without citation", post=slug, doi=doi, error=str(err)
                )
                continue
            key = library.key(doi, item.get("title"))
            if not key:
                missing[doi] = item
        if key:
            keys[doi] = key
    if not missing:
        return keys
    if not add:
        raise ImportFailedError(
            f"{slug}: not in Zotero: {', '.join(missing)}. Add them to Zotero and run "
            "make bibliography, or use --add-to-zotero"
        )
    add_to_zotero(list(missing.values()))
    # Better BibTeX sets the citation keys of new items shortly after they are saved.
    for attempt in range(5):
        export_library(citeproc)
        library.load()
        found = {d: library.key(d, i.get("title")) for d, i in missing.items()}
        if all(found.values()):
            log.info("added to Zotero", post=slug, keys=list(found.values()))
            return keys | found
        time.sleep(2**attempt)
    raise ImportFailedError(f"{slug}: added to Zotero, but without citation keys")


def import_post(
    pdf: Path, binary: str, force: bool, library: Library, citeproc: str, add: bool
) -> Path:
    """Write the post archived in a PDF to content/posts/ and return its path."""
    html = attached_html(pdf)
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "post.html"
        source.write_text(plain_identifiers(html), encoding="utf-8")
        data = commonmeta(binary, str(source), "-f", "schemaorg")

    slug = Path(urllib.parse.urlparse(data["url"]).path).name
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug):
        raise ImportFailedError(f"{pdf}: unexpected address {data['url']}")
    post = ROOT / "content" / "posts" / slug
    if (post / "index.md").exists() and not force:
        raise ImportFailedError(f"{post} exists, use --force to replace it")

    meta = front_matter(data, html)
    dois = [
        r["id"].removeprefix(DOI_URL).lower()
        for r in data.get("references", [])
        if r.get("id", "").startswith(DOI_URL)
    ]
    missing = len(data.get("references", [])) - len(dois)
    if missing:
        log.warning("references without DOI left out", post=slug, count=missing)

    # The post is written to a temporary directory first, so that a failed
    # import leaves nothing behind in content/posts/.
    with tempfile.TemporaryDirectory() as tmp:
        staging = Path(tmp)
        if data.get("featureImage"):
            meta["image"] = download(data["featureImage"], staging)
        markdown = escape_at_signs(to_markdown(html, staging, pdf), library.keys)
        # The text can link to DOIs that the metadata doesn't list as references.
        dois += [m[2].lower() for m in DOI_LINK.finditer(markdown)]
        keys = citation_keys(
            list(dict.fromkeys(dois)), library, binary, citeproc, add, slug
        )
        if keys:
            markdown, uncited = cite(markdown, keys)
            if uncited:
                meta["nocite"] = ", ".join(citation(key) for key in uncited)
                log.warning("listed without citation", post=slug, keys=uncited)
        header = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=10**6)
        (staging / "index.md").write_text(
            f"---\n{header}---\n\n{markdown}", encoding="utf-8"
        )
        post.mkdir(parents=True, exist_ok=True)
        for f in staging.iterdir():
            shutil.move(f, post / f.name)
    return post


def main() -> int:
    """Import the PDFs given on the command line."""
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("pdf", nargs="+", type=Path)
    parser.add_argument("--commonmeta", default="commonmeta", help="Go binary to use")
    parser.add_argument("--citeproc", default="citeproc", help="citeproc binary to use")
    parser.add_argument("--force", action="store_true", help="replace existing posts")
    parser.add_argument(
        "--add-to-zotero",
        action="store_true",
        help="add references that aren't in Zotero, then export the library again",
    )
    args = parser.parse_args()
    library = Library(BIBLIOGRAPHY)
    failed = 0
    for pdf in args.pdf:
        try:
            post = import_post(
                pdf,
                args.commonmeta,
                args.force,
                library,
                args.citeproc,
                args.add_to_zotero,
            )
            log.info("imported", pdf=str(pdf), post=str(post.relative_to(ROOT)))
        except (ImportFailedError, OSError, subprocess.CalledProcessError) as err:
            log.error("import failed", pdf=str(pdf), error=str(err))
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
