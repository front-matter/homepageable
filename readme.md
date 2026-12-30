## Front Matter Homepage

The homepage and blog of Front Matter. The site is built with [Hugo](https://gohugo.io/) and the [Hextra](https://imfing.github.io/hextra/) theme, with page layouts styled using [Tailwind CSS](https://tailwindcss.com/).

### Local development

Requirements: Go 1.27 (Hextra is loaded as a Hugo module) and the [Tailwind CSS standalone CLI](https://tailwindcss.com/blog/standalone-cli) v4 as `tailwindcss` on your `PATH`, for example with `brew install go tailwindcss`. No Node.js is needed.

```bash
make serve   # http://localhost:1313, with drafts; reloads on changes
make build   # production build in public/
```

Use these instead of running `hugo` directly. Blog posts and profile pages have bibliographies formatted by [goldmark-citeproc](https://github.com/front-matter/goldmark-citeproc), which stock Hugo doesn't include; it stops with an error at posts that have a bibliography. The first run builds Hugo 0.170 with goldmark-citeproc into `.bin/`, which takes about 30 seconds. To move to a newer release, change `GOLDMARK_CITEPROC_VERSION` in `.github/workflows/pages.yaml`, which the `Makefile` also reads.

Hugo publishes the CSS that the Tailwind CLI compiles to `assets/css/tailwind.css` (Hugo 0.161 and later only run Tailwind installed with npm). Both commands run the Tailwind CLI for you.

### Project layout

- `content/` holds one Markdown file per page, and the blog in `posts/`, one directory per post. Most pages pick a custom layout with the `layout` front matter key.
- `layouts/` holds the Tailwind-styled page layouts and the overrides for Hextra partials (`_partials/custom/` for the head and footer).
- `assets/css/site.css` is the Tailwind entry point. Tailwind scans `layouts/` and `content/` for class names. Hextra's own styles use the `hx:` prefix, so the two builds don't collide. The compiled `assets/css/tailwind.css` is not committed.
- `data/` holds team members (`people.yaml`), extra icons (`icons.yaml`), and the committed copies of the defter profiles (`defter/`).
- `assets/bibliography/zotero.json` is the Zotero library as CSL-JSON, which blog posts cite from and profile pages take their featured works from.
- `assets/archive/` holds blog posts archived as PDF/A-3a, the source for `scripts/import_pdf.py`. The PDFs, like the images in `content/`, are stored with [Git LFS](https://git-lfs.com): run `git lfs install` before cloning, as the site doesn't build without the images; `scripts/download_archive.py` downloads new ones from [Rogue Scholar](https://rogue-scholar.org).

### Writing blog posts

```bash
make post NAME=my-post
```

creates the draft `content/posts/my-post/index.md`, published at `/posts/my-post/` once `draft` is `false`. The post gets a new DOI with the prefix 10.53731, generated with `commonmeta encode 10.53731`, using the Go version of [commonmeta](https://github.com/front-matter/commonmeta) that the first run installs into `.bin/` (set by `COMMONMETA_VERSION` in the `Makefile`). The DOI is only generated, not registered. Images go in the same directory; `image` in the front matter names the cover shown on the blog page. `imageAlt` describes it, and `imageCaption` (Markdown) is shown below it, with its title, source and license.

The blog has an RSS feed at `/posts/index.xml` with the latest 50 posts, and these [JSON Feeds](https://jsonfeed.org/version/1.1) with the full text (`layouts/_partials/jsonfeed/`):

- `/posts/feed.json`: the latest 50 posts, with `next_url` leading to the older ones
- `/posts/archive.json`: all posts, which Rogue Scholar harvests
- `/posts/<slug>/feed.json`: a single post, also linked in the head of its page

The head of each post has metadata for search engines and reference managers, from `layouts/_partials/post-metadata.html`: Schema.org `BlogPosting` as JSON-LD (`schema-org.html`), `citation_*` meta tags for Google Scholar and Zotero, and Open Graph tags. It is taken from the front matter by the template of the JSON Feed, so there is nothing to add to a post. The DOI and ISSN of the blog are in `content/posts/_index.md`.

In the JSON Feeds, `_references` lists the works a post cites, each with `id` (the DOI as URL, or else the URL) and `reference` (the formatted reference as plain text), and `_affiliations` lists the affiliations of an author, each with `name` and, if known, `id` (the ROR ID as URL).

Grants go in the front matter as `funding`, and are listed as `_funding` in the JSON Feed, in the structure of [Egon Willighagen's extension](https://github.com/egonw/JSONFeed-extensions):

```yaml
funding:
  - award:
      title: The Virtual Human Platform for Safety Assessment
      acronym: VHP4Safety
      number: nwa129219272
      uri: drc.filenumber:nwa129219272
    funder:
      name: Dutch Research Council
      id: https://ror.org/04jsz6e67
```

The name of the funder is required, and the `title` or `uri` of the award. `uri` is best the DOI of the grant as URL, and `id` is the funder's ROR ID as URL.

All posts cite from one bibliography, the Zotero library, using the citation keys that Better BibTeX sets in Zotero, such as `fennerIntroducingPIDGraph2019b`. To cite a work, add it to Zotero, and export the library to `assets/bibliography/zotero.json`:

```bash
make bibliography
```

This uses `citeproc zotero export` from [citeproc](https://github.com/front-matter/citeproc), which the first run installs into `.bin/` (set by `CITEPROC_VERSION` in the `Makefile`). It reads from the Zotero app, which must be running with "Allow other applications on this computer to communicate with Zotero" turned on (Zotero → Settings → Advanced). Then use [Pandoc's citation syntax](https://pandoc.org/MANUAL.html#citations), such as `[@fennerIntroducingPIDGraph2019b, p. 2]` or `@fennerIntroducingPIDGraph2019b`. The reference list is added at the end of the post, with only the works it cites. The bibliography, the style (APA) and its heading are set for all posts in `content/posts/_index.md`, and a post can override them with `bibliography`, `csl` and `reference-section-title`.

### Comments

Replies on Mastodon are shown as comments below a post. The workflow below does this for new posts. By hand: publish the post, share it from [@mfenner@hachyderm.io](https://hachyderm.io/@mfenner), then add the number at the end of the Mastodon post's address to the front matter:

```yaml
comments:
  id: "115009169485329450"
```

`host` and `username` can be added for a post shared from another account; the defaults are in `hugo.yaml`. The visitor's browser loads the replies from the Mastodon server when they press the button (`assets/js/comments.js`), at most 60 of them. They are moderated on Mastodon, and are not part of the feeds.

### Sharing on Mastodon

`.github/workflows/mastodon.yaml` shares new posts from [@mfenner@hachyderm.io](https://hachyderm.io/@mfenner) every hour, with `scripts/share_on_mastodon.py`. It takes posts of the last 14 days that are online and whose DOI is registered, one per run, and posts the title, summary and DOI. It then adds `comments.id` to the post on `main`, which turns on comments, and publishes the site again. Run `git pull` before the next push.

A post shared by hand is only linked, not shared again. In the front matter, `mastodon: false` skips a post, and `mastodon: "Some text"` replaces the title and summary.

One-time setup:

1. In the Mastodon account, create an application under Preferences → Development with only the scopes `profile` and `write:statuses`.
2. Save its access token as the repository secret `MASTODON_TOKEN` (Settings → Secrets and variables → Actions).
3. Until the repository variable `MASTODON_SHARE` is `true`, the workflow only logs what it would share. `make mastodon` does the same locally.

`make test` runs the tests of the script.

### Importing archived blog posts

`scripts/import_pdf.py` turns posts archived as PDF/A-3a, with the post as HTML attachment, into Hugo posts:

```bash
uv run scripts/download_archive.py
make bibliography
uv run scripts/import_pdf.py --commonmeta path/to/commonmeta --citeproc .bin/citeproc-v0.2.1 assets/archive/*.pdf
```

The front matter comes from the Schema.org JSON-LD in the attachment, read with the Go version of [commonmeta](https://github.com/front-matter/commonmeta). The text is converted with [Pandoc](https://pandoc.org), and images are downloaded into the post's directory. An image that is gone is looked for on Flickr's current server and in other captures of the Wayback Machine, then in the PDF; if it isn't found, the post is imported without it, with a warning. An `@` in the text that isn't a citation is escaped as `\@`, since every post has a bibliography. The references are looked up in the exported Zotero library by DOI. Older Front Matter posts have two DOIs, and Zotero may have the other one, so a reference that isn't found by DOI is fetched from Crossref or DataCite and looked up by its title. If a reference isn't in Zotero at all, the import stops, unless `--add-to-zotero` is given: that adds it to the Zotero library (in the selected collection) and exports the library again. As in Pandoc, each link to the DOI of a reference is replaced by its text and a citation: `[text](https://doi.org/…)` becomes `text [@edenHowGetDOI2026]`, and the citation links to the reference, which has the DOI. goldmark-citeproc generates the reference list from these. A link to a DOI that the metadata doesn't list as reference is cited as well. References that the text doesn't link to are listed with `nocite`. Ghost callout cards become GitHub-style alerts such as `> [!NOTE] 💡`, which `layouts/_markup/render-blockquote-alert.html` draws as Hextra callouts. Unlike the text of the callout shortcode, the text of an alert is part of the post's Markdown, so its citations are rendered and listed. Existing posts are kept unless `--force` is given.

### Profile data from defter

The profile page of a team member with an `orcid` in `data/people.yaml` shows the biography of their [defter](https://defter.front-matter.de) profile, and their featured works from Zotero:

- The person, `https://defter.front-matter.de/<orcid>` with `Accept: application/vnd.commonmeta+json`, is fetched as [commonmeta](https://commonmeta.org) JSON at build time. If defter is unavailable, the build prints a warning and uses the copy in `data/defter/<person>/person.json`. `hugo server` refetches it at most hourly.
- The featured works come from the Zotero library in `assets/bibliography/zotero.json` (see [Writing blog posts](#writing-blog-posts)). The page lists their citation keys with `nocite`, and goldmark-citeproc formats them in APA style where the page has `<div id="refs"></div>` (see `content/mfenner.md`).

To refresh the committed copy:

```bash
orcid=0000-0003-1419-2405
curl -sf -H 'Accept: application/vnd.commonmeta+json' "https://defter.front-matter.de/$orcid" > data/defter/mfenner/person.json
```

Set `HUGO_PARAMS_DEFTER_URL` to use another defter server.

### Deployment

The site is published to [GitHub Pages](https://docs.github.com/en/pages) at <https://front-matter.de/> by the GitHub Actions workflow in `.github/workflows/pages.yaml`. It downloads Hugo with goldmark-citeproc from the [releases of goldmark-citeproc](https://github.com/front-matter/goldmark-citeproc/releases), builds the site and publishes `public/`, on every push to `main`, daily (to pick up changes in defter), and when started by hand from the Actions tab. GitHub stops the daily runs after 60 days without activity in the repository.

The images in `content/` and the PDFs in `assets/archive/` are stored with Git LFS. The workflow caches the images, because LFS downloads count towards a monthly quota.

To update goldmark-citeproc, set `GOLDMARK_CITEPROC_VERSION` in the workflow, and `HUGO_CITEPROC_SHA256` to the checksum in the release's `checksums.txt`. Do the same in the workflow for Codeberg.

One-time setup:

1. Turn on Pages for the repository: Settings → Pages → Source: GitHub Actions.
2. Point the domains at GitHub Pages: `front-matter.de` with [GitHub's A and AAAA records](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) (it has MX records, so it cannot use a CNAME), and `www.front-matter.de` with a `CNAME` to `front-matter.github.io.`, which GitHub redirects to `front-matter.de`.
3. Set the custom domain to `front-matter.de` in Settings → Pages, and turn on Enforce HTTPS once the certificate is issued. If GitHub doesn't request one, remove the domain and add it again.

The DNS records for front-matter.de are managed with OpenTofu in the `configurable` repository (`hetzner/front-matter.tf`).

#### Codeberg

The repository is also on [Codeberg](https://codeberg.org/front-matter/homepageable). On every push there, and daily, the Forgejo Actions workflow in `.forgejo/workflows/pages.yaml` builds the same site and publishes it to [Codeberg Pages](https://docs.codeberg.org/codeberg-pages/), with the redirects in `www/` and `blog/`. Visitors only see that copy if DNS points to Codeberg: `front-matter.de` with `A 217.197.84.141` and `AAAA 2a0a:4580:103f:c0de::2`, and `www.front-matter.de` with a `CNAME` to `codeberg.page.` To allow the repository to publish, `_git-pages-forge-allowlist.front-matter.de`, and the same for `www` and `blog`, are TXT records with the value `https://codeberg.org/front-matter/homepageable.git`.

### Redirecting blog.front-matter.de

The blog is at <https://front-matter.de/posts/>. `blog.front-matter.de`, its address on Ghost, redirects here from a small Caddy service on the server Irma, because GitHub Pages has no redirects. Posts and tags have the same paths as on Ghost; the other pages have rules of their own. The service and its rules are in the `configurable` repository (`coolify/blog-redirect.tf` and `coolify/blog-redirect/Caddyfile`). `blog/` has the same rules for Codeberg Pages.
