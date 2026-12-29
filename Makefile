# Runs the site with Hugo built with goldmark-citeproc; stock Hugo can't
# render citations. The version is the one the deploy workflow uses.
VERSION := $(shell sed -n 's/^ *GOLDMARK_CITEPROC_VERSION: *//p' .github/workflows/pages.yaml)
HUGO := .bin/hugo-citeproc-$(VERSION)
CSS := tailwindcss -i assets/css/site.css -o assets/css/tailwind.css

.PHONY: serve build post bibliography mastodon test

# DOI prefix of the blog; commonmeta (Go) encode generates a new DOI with it.
DOI_PREFIX := 10.53731
COMMONMETA_VERSION := v0.35.2
COMMONMETA := .bin/commonmeta-$(COMMONMETA_VERSION)
CITEPROC_VERSION := v0.2.1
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

# Create the draft content/posts/$(NAME)/index.md with a new DOI.
post: $(HUGO) $(COMMONMETA)
	@test -n "$(NAME)" || { echo "usage: make post NAME=my-post" >&2; exit 1; }
	@# commonmeta (Go) prints the DOI on stderr.
	@doi=$$($(COMMONMETA) encode $(DOI_PREFIX) 2>&1) && doi=$${doi#https://doi.org/} && \
	case "$$doi" in $(DOI_PREFIX)/?*) ;; *) echo "commonmeta encode returned '$$doi'" >&2; exit 1;; esac && \
	HUGO_DOI=$$doi $(HUGO) new posts/$(NAME)

# Export the Zotero library to $(BIBLIOGRAPHY). Needs the Zotero app, with
# "Allow other applications on this computer to communicate with Zotero" on.
bibliography: $(CITEPROC)
	$(CITEPROC) zotero export -o $(BIBLIOGRAPHY)

$(CITEPROC):
	@tmp=$$(mktemp -d) && \
	GOBIN="$$tmp" go install github.com/front-matter/citeproc/cmd/citeproc@$(CITEPROC_VERSION) && \
	mkdir -p $(@D) && mv "$$tmp/citeproc" $@

$(COMMONMETA):
	@tmp=$$(mktemp -d) && \
	GOBIN="$$tmp" go install github.com/front-matter/commonmeta@$(COMMONMETA_VERSION) && \
	mkdir -p $(@D) && mv "$$tmp/commonmeta" $@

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
