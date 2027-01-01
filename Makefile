# Runs the site with Hugo built with goldmark-citeproc; stock Hugo can't
# render citations. The version is the one the deploy workflow uses.
VERSION := $(shell sed -n 's/^ *GOLDMARK_CITEPROC_VERSION: *//p' .github/workflows/pages.yaml)
HUGO := .bin/hugo-citeproc-$(VERSION)
CSS := tailwindcss -i assets/css/site.css -o assets/css/tailwind.css

.PHONY: serve build post bibliography rogue-scholar-ids openalex-tags citations pdfjs mastodon test

CITEPROC_VERSION := v0.2.2
CITEPROC := .bin/citeproc-$(CITEPROC_VERSION)
# The posts' bibliography: the Zotero library, with Zotero's citation keys.
BIBLIOGRAPHY := assets/bibliography/zotero.json

# Serve the site with drafts at http://localhost:1313, and reload on changes.
serve: $(HUGO)
	$(CSS)
	@trap 'kill $$css 2>/dev/null' EXIT INT TERM; \
	$(CSS) --watch=always & css=$$!; \
	$(HUGO) server -D $(ARGS)

# Build the site for production in public/.
build: $(HUGO)
	$(CSS)
	$(HUGO) --minify $(ARGS)

# Create the draft content/posts/$(NAME)/index.md, with a new DOI from
# archetypes/posts/index.md.
post: $(HUGO)
	@test -n "$(NAME)" || { echo "usage: make post NAME=my-post" >&2; exit 1; }
	$(HUGO) new posts/$(NAME)

# Export the Zotero library to $(BIBLIOGRAPHY). Needs the Zotero app, with
# "Allow other applications on this computer to communicate with Zotero" on.
bibliography: $(CITEPROC)
	$(CITEPROC) zotero export -o $(BIBLIOGRAPHY)

# Add the Rogue Scholar record IDs of newly archived posts to their front matter.
rogue-scholar-ids:
	uv run scripts/add_rogue_scholar_ids.py

# Add the OpenAlex subfields and topics of posts, as classified by Rogue Scholar,
# to their tags, with the links in data/openalex.json.
openalex-tags:
	uv run scripts/add_openalex_tags.py

# Fetch the works citing the posts from Rogue Scholar into data/citations.json.
citations:
	uv run scripts/fetch_citations.py

# Copy pdf.js (Apache-2.0) for the PDF viewer into static/pdfjs, as in dernek:
# from the npm package, checked against its integrity hash, without npm.
PDFJS_VERSION := 6.5.438
PDFJS_INTEGRITY := sha512-vg8Pw1x+AFKy4AMDvhuWl5cOYV8d698UoEANoFFhc79hqXDnZQqnOXoxw3HG907WHOg1JYOvLhP756boddFxpA==
pdfjs:
	@tmp=$$(mktemp -d) && \
	curl -fsSL -o "$$tmp/pdfjs.tgz" https://registry.npmjs.org/pdfjs-dist/-/pdfjs-dist-$(PDFJS_VERSION).tgz && \
	got="sha512-$$(openssl dgst -sha512 -binary "$$tmp/pdfjs.tgz" | base64 | tr -d '\n')" && \
	{ test "$$got" = "$(PDFJS_INTEGRITY)" || { echo "integrity mismatch for pdfjs-dist $(PDFJS_VERSION)" >&2; exit 1; }; } && \
	tar -xzf "$$tmp/pdfjs.tgz" -C "$$tmp" && mkdir -p static/pdfjs && cd "$$tmp/package" && \
	cp -R LICENSE build/pdf.min.mjs build/pdf.worker.min.mjs web/pdf_viewer.mjs web/pdf_viewer.css web/images standard_fonts "$(CURDIR)/static/pdfjs/" && \
	echo "pdfjs-dist $(PDFJS_VERSION) $(PDFJS_INTEGRITY)" > "$(CURDIR)/static/pdfjs/VERSION"

$(CITEPROC):
	@tmp=$$(mktemp -d) && \
	GOBIN="$$tmp" go install github.com/front-matter/citeproc/cmd/citeproc@$(CITEPROC_VERSION) && \
	mkdir -p $(@D) && mv "$$tmp/citeproc" $@

$(HUGO):
	@tmp=$$(mktemp -d) && \
	git -c advice.detachedHead=false clone -q --depth 1 --branch $(VERSION) \
		https://github.com/front-matter/goldmark-citeproc.git "$$tmp/src" && \
	"$$tmp/src/hugo/build.sh" "$(CURDIR)/$@"

# Show which new post would be shared on Mastodon, without sharing it.
mastodon:
	MASTODON_SHARE= uv run --locked --script scripts/share_on_mastodon.py --feed /posts/feed.json

test:
	uv run --no-project --with pytest --with pyyaml --with structlog pytest tests
