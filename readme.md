## Front Matter Homepage

The site is built with [Hugo](https://gohugo.io/) and the [Hextra](https://imfing.github.io/hextra/) theme, with page layouts styled using [Tailwind CSS](https://tailwindcss.com/).

### Local development

Requirements: Hugo 0.146 or later, Go (Hextra is loaded as a Hugo module), and the [Tailwind CSS standalone CLI](https://tailwindcss.com/blog/standalone-cli) v4 as `tailwindcss` on your `PATH`, for example with `brew install hugo go tailwindcss`. No Node.js is needed.

Hugo publishes the CSS that the Tailwind CLI compiles to `assets/css/tailwind.css` (Hugo 0.161 and later only run Tailwind installed with npm). For development, run the Tailwind CLI in watch mode next to `hugo server`:

```bash
tailwindcss -i assets/css/site.css -o assets/css/tailwind.css --watch
hugo server
```

`hugo server` opens the site at <http://localhost:1313> and reloads it when the CSS changes. For a production build, compile the CSS once without `--watch`, then run `hugo --minify`, which writes the site to `public/`.

### Project layout

- `content/` holds one Markdown file per page. Most pages pick a custom layout with the `layout` front matter key.
- `layouts/` holds the Tailwind-styled page layouts and the overrides for Hextra partials (`_partials/custom/` for the head and footer).
- `assets/css/site.css` is the Tailwind entry point. Tailwind scans `layouts/` and `content/` for class names. Hextra's own styles use the `hx:` prefix, so the two builds don't collide. The compiled `assets/css/tailwind.css` is not committed.
- `data/` holds team members (`people.yaml`), extra icons (`icons.yaml`), and the committed copies of the defter data (`defter/`).

### Profile data from defter

The profile page of a team member with an `orcid` in `data/people.yaml` shows the biography and featured works of their [defter](https://defter.front-matter.de) profile, fetched as [commonmeta](https://commonmeta.org) JSON at build time:

- `https://defter.front-matter.de/<orcid>` with `Accept: application/vnd.commonmeta+json`, the person,
- `https://defter.front-matter.de/<orcid>/export?format=commonmeta&featured=1`, the featured works, formatted in APA style by `layouts/_partials/defter/citation.html`.

If defter is unavailable, the build prints a warning and uses the copies in `data/defter/<person>/`. To refresh them:

```bash
orcid=0000-0003-1419-2405
curl -sf -H 'Accept: application/vnd.commonmeta+json' "https://defter.front-matter.de/$orcid" > data/defter/mfenner/person.json
curl -sf "https://defter.front-matter.de/$orcid/export?format=commonmeta&featured=1" > data/defter/mfenner/works.json
```

Deployed builds fetch it on each run. `hugo server` refetches it at most hourly. Set `HUGO_PARAMS_DEFTER_URL` to use another defter server.

### Deployment

The site is published to [Codeberg Pages](https://docs.codeberg.org/codeberg-pages/) at <https://front-matter.de/> by the Forgejo Actions workflow in `.forgejo/workflows/pages.yaml`. It builds the site with Hugo on Codeberg's hosted runner and uploads `public/` with the [git-pages action](https://codeberg.org/git-pages/action), on every push to `main`, daily (to pick up changes in defter), and when started by hand from the Actions tab. It also publishes the small site in `www/` to <https://www.front-matter.de/>, which only redirects to <https://front-matter.de/>.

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
