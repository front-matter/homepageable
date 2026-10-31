## Front Matter Homepage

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

The build runs `pnpm build`, which fetches publications from Zotero and the profile description from commonmeta.org and stores them in `src/lib/`. It needs network access. If a source is unavailable, the build prints a warning and uses the file committed to the repository.

Docker can reuse a cached build layer if no files in the repository have changed, which skips the fetch. To pick up changes made in Zotero or ORCID, rebuild without the cache:

```bash
docker build --no-cache -t homepageable .
```

Pushing to `main` or pushing a `v*` tag builds the image and publishes it to `ghcr.io/front-matter/homepageable` through the release workflow.
