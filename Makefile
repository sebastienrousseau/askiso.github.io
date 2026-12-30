# SPDX-License-Identifier: Apache-2.0 OR MIT
.PHONY: all build verify engine serve theme-sync clean help

# The askiso library the site is built from: the WebAssembly engine the
# workspace and playground run, and the message reference pages. Bump the
# pair together, to a commit on askiso main, in the pull request that
# rebuilds the site. ASKISO_VERSION is the release the footer names.
ASKISO_SHA ?= a613ee6c1fe122682eaf9a8989aa25096f6364f6
ASKISO_VERSION ?= 0.0.8
ASKISO_DIR ?= .askiso
ASKISO_REPO ?= https://github.com/sebastienrousseau/askiso.git

all: build

help:
	@echo "make build  - build the engine and the site into public/, and run every check"
	@echo "make verify - check the README, dependencies, front matter and contrast"
	@echo "make engine - build askiso.wasm and the message pages from askiso at ASKISO_SHA"
	@echo "make serve  - build, then serve public/ on http://127.0.0.1:8000"
	@echo "make theme-sync THEME_DIR=<ssg-themes>/themes/workspace - copy _layouts/ from the theme"
	@echo "make clean  - remove build output"

# The checks that need no build. CI runs them first.
verify:
	python3 scripts/check-readme.py
	python3 scripts/dependency-gate.py
	python3 scripts/site-keys.py --check content
	python3 scripts/validate_contrast.py

$(ASKISO_DIR):
	git clone --quiet --filter=blob:none --no-checkout $(ASKISO_REPO) $(ASKISO_DIR)
	git -C $(ASKISO_DIR) checkout --quiet --detach $(ASKISO_SHA)

engine: $(ASKISO_DIR)
	bash scripts/engine.sh $(ASKISO_DIR) $(ASKISO_SHA) $(ASKISO_VERSION)
	python3 scripts/message-anchors.py content/messages/index.md
	python3 scripts/site-keys.py --write content/messages

# site-keys.py fails when a page lacks the site-wide front matter the
# anonymous theme reads (site-keys.toml); validate_contrast.py gates the colour tokens (WCAG AAA text, 3:1 UI);
# post-build.py finishes the output and fails unless ssg's own quality
# gate passed 10/10; the schema scripts add the structured data the
# askiso.io pages carried; `ssg audit` then checks the final files (WCAG,
# JSON-LD, CSP/SRI, links, metadata, feeds...); check-seo.py checks
# canonical URLs, hreflang, og:url and the sitemap.
build: engine
	rm -rf public
	python3 scripts/site-keys.py --check content
	python3 scripts/validate_contrast.py
	ssg build -f ssg.toml -q
	python3 scripts/anchor_headings.py public
	ASKISO_VERSION=$(ASKISO_VERSION) python3 scripts/post-build.py
	python3 scripts/prune-output.py public
	python3 scripts/faq-schema.py public/faq/index.html
	python3 scripts/faq-schema.py public/messages
	python3 scripts/article-schema.py public
	python3 scripts/seo-enrich.py public
	python3 scripts/gen-news-sitemap.py content/news public/news-sitemap.xml
	python3 scripts/focusable-code.py public
	python3 scripts/fix-manifest.py public/manifest.json
	python3 scripts/check-spec-content.py public
	ssg audit -o public -f ssg.toml --skip-network
	python3 scripts/check-seo.py public https://askiso.io

serve: build
	python3 -m http.server 8000 --bind 127.0.0.1 --directory public

# The layouts come from the anonymous workspace theme in
# ssg-themes.github.io; CI fails when _layouts/ differs from the theme at
# its pinned commit. The app scripts the workspace and the playground name
# in their front matter live in static/, not in the theme.
THEME_DIR ?= .theme/themes/workspace
theme-sync:
	@test -d "$(THEME_DIR)/_layouts" || { echo "theme not found at $(THEME_DIR) (set THEME_DIR)"; exit 1; }
	rm -rf _layouts
	cp -R "$(THEME_DIR)/_layouts" _layouts
	@git --no-pager diff --stat -- _layouts

clean:
	rm -rf public .cache .engine content/messages
