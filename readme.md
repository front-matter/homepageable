## Front Matter Homepage

The homepage and blog of Front Matter. The site is built with [Hugo](https://gohugo.io/) and the [Hextra](https://imfing.github.io/hextra/) theme, with page layouts styled using [Tailwind CSS](https://tailwindcss.com/).

### Local development

Requirements: Go 1.27 (Hextra is loaded as a Hugo module) and the [Tailwind CSS standalone CLI](https://tailwindcss.com/blog/standalone-cli) v4 as `tailwindcss` on your `PATH`, for example with `brew install go tailwindcss`. No Node.js is needed.

```bash
make serve   # http://localhost:1313, with drafts; reloads on changes
make build   # production build in public/
```

Use these instead of running `hugo` directly. Blog posts and profile pages have bibliographies formatted by [goldmark-citeproc](https://github.com/front-matter/goldmark-citeproc), which stock Hugo doesn't include; it stops with an error at posts that have a bibliography. The first run builds Hugo 0.170 with goldmark-citeproc into `.bin/`, which takes about 30 seconds. To move to a newer release, change `GOLDMARK_CITEPROC_VERSION` in `.forgejo/workflows/pages.yaml`, which the `Makefile` also reads.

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

creates the draft `content/posts/my-post/index.md`, published at `/posts/my-post/` once `draft` is `false`. The post gets a new DOI with the prefix 10.53731, generated with `commonmeta encode 10.53731`, using the Go version of [commonmeta](https://github.com/front-matter/commonmeta) that the first run installs into `.bin/` (set by `COMMONMETA_VERSION` in the `Makefile`). The DOI is only generated, not registered. Images go in the same directory; `image` in the front matter names the cover shown on the blog page.

The blog has an RSS feed at `/posts/index.xml` and a [JSON Feed](https://jsonfeed.org/version/1.1) at `/posts/feed.json` (`layouts/posts/list.jsonfeed.json`), both with all posts and their full text.

All posts cite from one bibliography, the Zotero library, using the citation keys that Better BibTeX sets in Zotero, such as `fennerIntroducingPIDGraph2019b`. To cite a work, add it to Zotero, and export the library to `assets/bibliography/zotero.json`:

```bash
make bibliography
```

This uses `citeproc zotero export` from [citeproc](https://github.com/front-matter/citeproc), which the first run installs into `.bin/` (set by `CITEPROC_VERSION` in the `Makefile`). It reads from the Zotero app, which must be running with "Allow other applications on this computer to communicate with Zotero" turned on (Zotero → Settings → Advanced). Then use [Pandoc's citation syntax](https://pandoc.org/MANUAL.html#citations), such as `[@fennerIntroducingPIDGraph2019b, p. 2]` or `@fennerIntroducingPIDGraph2019b`. The reference list is added at the end of the post, with only the works it cites. The bibliography, the style (APA) and its heading are set for all posts in `content/posts/_index.md`, and a post can override them with `bibliography`, `csl` and `reference-section-title`.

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

The site is published to [Codeberg Pages](https://docs.codeberg.org/codeberg-pages/) at <https://front-matter.de/> by the Forgejo Actions workflow in `.forgejo/workflows/pages.yaml`. It downloads Hugo with goldmark-citeproc from the [releases of goldmark-citeproc](https://github.com/front-matter/goldmark-citeproc/releases), builds the site on Codeberg's hosted runner and uploads `public/` with the [git-pages action](https://codeberg.org/git-pages/action), on every push to `main`, daily (to pick up changes in defter), and when started by hand from the Actions tab. It also publishes the small site in `www/` to <https://www.front-matter.de/>, which only redirects to <https://front-matter.de/>, and the one in `blog/` to `https://blog.front-matter.de/` (see [below](#redirecting-blogfront-matterde)).

To publish from your computer instead, for example when Codeberg's runners are busy:

```bash
make deploy DEPLOY_ARGS=--dry-run   # only checks the authorization
make deploy
```

This builds the last commit and uploads it with [git-pages-cli](https://codeberg.org/git-pages/git-pages-cli), which the first run installs into `.bin/` (set by `GIT_PAGES_VERSION` in the `Makefile`). It stops if there are uncommitted changes, or commits on Codeberg that are missing locally. It doesn't push, so push as well: the next run of the workflow publishes what is on Codeberg.

It needs a Codeberg access token in `GIT_PAGES_TOKEN`, from an account that can push to this repository. Create it under Settings → Applications, with the permissions `user: read` and `repository: read and write`. Such a token can change all your repositories, so keep it in the macOS keychain rather than in a file. The first command asks for the token:

```bash
security add-generic-password -a "$USER" -s git-pages-token -w
export GIT_PAGES_TOKEN=$(security find-generic-password -s git-pages-token -w)
```

To update goldmark-citeproc, set `GOLDMARK_CITEPROC_VERSION` in the workflow, and `HUGO_CITEPROC_SHA256` to the checksum in the release's `checksums.txt`.

One-time setup:

1. Enable Actions for the repository: Settings → Units → Overview → Actions.
2. Allow the repository to publish to both domains, with DNS TXT records:

   | Name | Type | Value |
   |---|---|---|
   | `_git-pages-forge-allowlist.front-matter.de` | TXT | `https://codeberg.org/front-matter/homepageable.git` |
   | `_git-pages-forge-allowlist.www.front-matter.de` | TXT | `https://codeberg.org/front-matter/homepageable.git` |

3. Point the domains at Codeberg Pages: `front-matter.de` with `A 217.197.84.141` and `AAAA 2a0a:4580:103f:c0de::2` (it has MX records, so it cannot use a CNAME), and `www.front-matter.de` with a `CNAME` to `codeberg.page.`

The DNS records for front-matter.de are managed with Terraform in the `configurable` repository (`hetzner/front-matter.tf`).

The workflow can publish before step 3; the site is then served from Codeberg Pages once DNS points there. See [Using custom domains](https://docs.codeberg.org/codeberg-pages/using-custom-domain/) for details, such as CAA records.

### Redirecting blog.front-matter.de

The blog is at <https://front-matter.de/posts/>. The workflow also publishes the small site in `blog/` to `https://blog.front-matter.de/`, the blog's address on Ghost, which only redirects here. Posts and tags have the same paths as on Ghost; the other pages have rules of their own in `blog/_redirects`. The order matters when setting it up:

1. Add the TXT record `_git-pages-forge-allowlist.blog.front-matter.de`, with the same value as the ones above. Without it, the last step of the workflow fails.
2. Push to `main` and wait for the workflow to publish the redirects.
3. Change the DNS record `blog` from Ghost to `CNAME codeberg.page.`
