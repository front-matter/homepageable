# Runs the site with Hugo built with goldmark-citeproc; stock Hugo can't
# render citations. The version is the one the deploy workflow uses.
VERSION := $(shell sed -n 's/^ *GOLDMARK_CITEPROC_VERSION: *//p' .forgejo/workflows/pages.yaml)
HUGO := .bin/hugo-citeproc-$(VERSION)
CSS := tailwindcss -i assets/css/site.css -o assets/css/tailwind.css

.PHONY: serve build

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

$(HUGO):
	@tmp=$$(mktemp -d) && \
	git -c advice.detachedHead=false clone -q --depth 1 --branch $(VERSION) \
		https://github.com/front-matter/goldmark-citeproc.git "$$tmp/src" && \
	"$$tmp/src/hugo/build.sh" "$(CURDIR)/$@"
