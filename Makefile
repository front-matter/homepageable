# Runs the site with Hugo built with goldmark-citeproc; stock Hugo can't
# render citations. The version is the one the deploy workflow uses.
VERSION := $(shell sed -n 's/^ *GOLDMARK_CITEPROC_VERSION: *//p' .forgejo/workflows/pages.yaml)
HUGO := .bin/hugo-citeproc-$(VERSION)
CSS := tailwindcss -i assets/css/site.css -o assets/css/tailwind.css

.PHONY: serve build deploy post bibliography

# DOI prefix of the blog; commonmeta (Go) encode generates a new DOI with it.
DOI_PREFIX := 10.53731
COMMONMETA_VERSION := v0.35.2
COMMONMETA := .bin/commonmeta-$(COMMONMETA_VERSION)
CITEPROC_VERSION := v0.2.1
CITEPROC := .bin/citeproc-$(CITEPROC_VERSION)
# The posts' bibliography: the Zotero library, with Zotero's citation keys.
BIBLIOGRAPHY := assets/bibliography/zotero.json
GIT_PAGES_VERSION := v1.13.2
GIT_PAGES := .bin/git-pages-cli-$(GIT_PAGES_VERSION)
SITE := https://front-matter.de/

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

# Build the last commit and publish it to Codeberg Pages from this computer,
# as the deploy workflow does. Needs a Codeberg access token in GIT_PAGES_TOKEN
# (see readme.md). DEPLOY_ARGS=--dry-run only checks the authorization.
# Builds in a new temporary directory, as public/ can have pages that were
# deleted since; the system cleans it up.
deploy: $(HUGO) $(GIT_PAGES)
	@test -n "$$GIT_PAGES_TOKEN" || { echo "set GIT_PAGES_TOKEN to a Codeberg access token, see readme.md" >&2; exit 1; }
	@test -z "$$(git status --porcelain)" || { echo "commit your changes first, or the next push deploys the site without them" >&2; exit 1; }
	@git fetch -q origin main
	@git merge-base --is-ancestor origin/main HEAD || { echo "pull first, Codeberg has commits that are missing here" >&2; exit 1; }
	$(CSS)
	@out=$$(mktemp -d) && \
	$(HUGO) --minify -d "$$out" && \
	$(GIT_PAGES) $(SITE) --server=codeberg.page --parents \
		--comment="$$(git rev-parse HEAD)" --upload-dir="$$out" $(DEPLOY_ARGS)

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

$(GIT_PAGES):
	@tmp=$$(mktemp -d) && \
	GOBIN="$$tmp" go install codeberg.org/git-pages/git-pages-cli@$(GIT_PAGES_VERSION) && \
	mkdir -p $(@D) && mv "$$tmp/git-pages-cli" $@

$(COMMONMETA):
	@tmp=$$(mktemp -d) && \
	GOBIN="$$tmp" go install github.com/front-matter/commonmeta@$(COMMONMETA_VERSION) && \
	mkdir -p $(@D) && mv "$$tmp/commonmeta" $@

$(HUGO):
	@tmp=$$(mktemp -d) && \
	git -c advice.detachedHead=false clone -q --depth 1 --branch $(VERSION) \
		https://github.com/front-matter/goldmark-citeproc.git "$$tmp/src" && \
	"$$tmp/src/hugo/build.sh" "$(CURDIR)/$@"
