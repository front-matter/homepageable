## Front Matter Homepage

The site is built with [Hugo](https://gohugo.io/) and the [Hextra](https://imfing.github.io/hextra/) theme, with page layouts styled using [Tailwind CSS](https://tailwindcss.com/).

### Local development

Requirements: Hugo 0.146 or later, Go (Hextra is loaded as a Hugo module), and the [Tailwind CSS standalone CLI](https://tailwindcss.com/blog/standalone-cli) v4 as `tailwindcss` on your `PATH`, for example with `brew install hugo go tailwindcss`. No Node.js is needed.

```bash
hugo server
```

opens the site at <http://localhost:1313>. `hugo --minify` writes it to `public/`.

### Project layout

- `content/` holds one Markdown file per page. Most pages pick a custom layout with the `layout` front matter key.
- `layouts/` holds the Tailwind-styled page layouts and the overrides for Hextra partials (`_partials/custom/` for the head and footer).
- `assets/css/site.css` is the Tailwind entry point. Hugo builds it with `css.TailwindCSS`, scanning the classes recorded in `hugo_stats.json`. Hextra's own styles use the `hx:` prefix, so the two builds don't collide.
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

`hugo server` refetches the data at most hourly. Set `HUGO_PARAMS_DEFTER_URL` to use another defter server.

### Build the Docker image

Build the image from the repository root:

```bash
docker build -t homepageable .
```

Docker builds for your machine's architecture by default. To build for `linux/amd64` on another architecture, such as Apple Silicon:

```bash
docker build --platform linux/amd64 -t homepageable .
```

Then run it and open <http://localhost:3000>:

```bash
docker run --rm -p 3000:3000 homepageable
```

The build fetches the profile data from defter, so it needs network access. Docker can reuse a cached build layer if no files in the repository have changed, which skips the fetch. To pick up changes made in defter, rebuild without the cache:

```bash
docker build --no-cache -t homepageable .
```

Pushing to `main` or pushing a `v*` tag builds the image and publishes it to `ghcr.io/front-matter/homepageable` through the release workflow.
