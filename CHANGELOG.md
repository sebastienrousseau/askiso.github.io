# Changelog

All notable changes to askiso.io are documented here. The format is
based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- `make verify`, and CI jobs that check the README's shape, lint Markdown and
  hold third-party dependencies to a baseline that only shrinks.
- An OpenSSF Scorecard workflow, issue forms, a pull request template,
  contributing, conduct, architecture and agent guides.

### Changed

- The README follows the portfolio template.

- The Cloudflare Workers say what they are: `askiso` is now `askiso-site` and
  `askiso-preview` is now `askiso-site-preview`. The route and the site are
  unchanged.

## [0.0.2]

### Added

- The layouts are the anonymous workspace theme from ssg-themes
  (`themes/workspace`): the brand, origins, images, form host,
  Developers panel, footer columns and legal line come from
  `site-keys.toml`, which `scripts/site-keys.py` writes into every page
  and `make build` checks. The workspace and playground app scripts
  moved from `_layouts/` to `static/`, at the same URLs, and the pages
  name them in front matter. The pages render as before.

- askiso.io in its own repository, built with ssg 0.0.77 on the askiso
  theme (derived from the camt053.com and pain001.com themes): every page
  the library's GitHub Pages site published, at the same URLs, with the
  workspace and the playground running the AskISO engine (WebAssembly)
  built from askiso at a pinned commit, and the 2,845 message reference
  pages generated from it.
- Hosting on Cloudflare Workers static assets: `askiso-preview` on
  workers.dev for feature branches and `askiso` on `askiso.io/*` from
  `main`, held back until `ASKISO_APEX_CUTOVER` is `true`.
- Build checks: colour-token contrast, ssg's quality gate and audit,
  fragment and SRI checks, canonical URL checks and the
  no-specification-content gate; on pull requests, askiso's browser
  checks of the workspace and the playground against the Worker; CodeQL
  and Dependabot for the workflows' actions.

### Changed

- `scripts/post-build.py` is idempotent: a second run no longer adds a
  second `dateModified` to every page or puts `/404/` back into the
  sitemap.
- The build scripts are formatted with ruff.

- The contact form's confirmation page moved from `/contact/sent/` to
  `/thanks/` (ssg's form check treats any page under `/contact/` as the
  form); the old address answers with a 301.
- The business-area links at the top of `/messages/` now reach their
  sections (they pointed at ids no element had).
- The `.well-known/mcp.json` and `ai-plugin.json` manifests are no longer
  published: they described an HTTP MCP endpoint and an OpenAPI file the
  site does not have. AskISO's MCP server runs locally.
- Images (the logo and social card) load from cloudcdn.pro; the banner
  photographs served from the site itself are gone with the old theme.

## [0.0.1]

### Added

- The repository: README, licences and VERSION.
