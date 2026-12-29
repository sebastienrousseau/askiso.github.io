<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# askiso.io Website Runbook

Domain: askiso.io · Repository: sebastienrousseau/askiso.github.io ·
Worker: askiso
Last verified: 2026-12-08

Part 2 of `WEBSITE-STANDARD.md` with the placeholders filled:
{{SITE}} askiso.io, {{OUTPUT_DIR}} `public`, {{CONTACT}}
<https://github.com/sebastienrousseau/askiso/security/advisories/new>,
{{POLICY_URL}} <https://github.com/sebastienrousseau/askiso/security/policy>,
{{RETIRED}} `/contact/sent/` (to `/thanks/`). askiso.io was published by
GitHub Pages from the library repository (sebastienrousseau/askiso,
Website workflow) until this site; the library's own documentation is the
`/docs/` page of this site, so there is no separate docs host to move.

## 1. Hosting and deploy

- [x] Workers named by product and type
  (2026-12-29: `askiso` is now `askiso-site` and `askiso-preview` is now
  `askiso-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route askiso.io/*
  (2026-12-08: `wrangler.jsonc`, `askiso-preview` with workers_dev,
  `env.production` `askiso` with route `askiso.io/*`, zone `askiso.io`.)
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (2026-12-08: `wrangler.jsonc`; under `wrangler dev` `/no-such-page`,
  `/404` and `/404/` answered 404, `/workspace` 307 to `/workspace/`,
  `/askiso.wasm` 200 `application/wasm`.)
- [x] Deploy workflow: preview on pull requests, production from main
  (2026-12-08: `deploy-cloudflare.yml`: dry run on pull requests, preview
  on `feat/**` pushes, production from `main` gated on the
  `ASKISO_APEX_CUTOVER` variable.)
- [ ] Deploy token created by the owner and stored as a secret.
  Pending: owner runs `/tmp/askiso.github.io/finish-release.sh`.
- [x] GitHub Pages kept as fallback until one release has shipped.
  Not applicable: this repository never published to GitHub Pages; the
  previous apex origin is the library repository's Pages site, retired
  only after this site serves the apex from its Worker.

## 2. Cloudflare zone

- [ ] DNSSEC on, DS at registrar, AD returned. Pending: owner zone script
  (2026-12-08: no `ad` flag from 1.1.1.1).
- [ ] Apex and www proxied; verification records DNS-only. Pending: owner
  zone script. (2026-12-08: apex, www, docs and doc resolve to Cloudflare
  proxy addresses 172.67.200.92 and 104.21.21.213.)
- [x] SPF -all, DMARC reject, null MX, empty DKIM (2026-12-08: TXT
  `v=spf1 -all`; `_dmarc` `p=reject`; MX `0 .`. DKIM wildcard not
  checked.)
- [ ] CAA. Pending: owner zone script.
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites.
  Pending: owner zone script.
- [ ] HSTS 12 months, includeSubDomains, preload; preload list submitted.
  Pending: owner zone script (2026-12-08: the apex sends
  `max-age=31536000; includeSubDomains; preload`).
- [x] Redirect 1: retired paths, ordered first (2026-12-08:
  `/contact/sent/`, `/contact/sent` and `/contact/sent/index.html` 301 to
  `/thanks/` from `static/_redirects`; checked under `wrangler dev`.)
- [ ] Redirect 2: www to apex, one hop, both schemes. Pending: owner zone
  script (2026-12-08: `http://www.askiso.io/x/?q=1` answers 301 to
  `https://www.askiso.io/x/?q=1`, a second hop).
- [ ] Redirect 3: /index.html to directory. Pending: owner zone script
  (2026-12-08: `/docs/index.html` answers 200).
- [ ] Redirect 4: trailing slash. Pending: owner zone script.
- [ ] Security headers rule, CSP covering every third-party host (the
  pages use cloudcdn.pro for images and formspree.io as a form action).
  Pending: owner zone script.
- [ ] Cache rule for fingerprinted assets. Pending: owner zone script.
- [ ] WAF managed rules and the scanner/method block rule (POST only to
  formspree.io, which is off-site). Pending: owner zone script.
- [ ] Rate limit, log read after one week. Pending: owner zone script.
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off.
  Pending: owner zone script.
- [ ] security.txt: Contact, Policy, Expires. The build publishes
  `/.well-known/security.txt` and `/security.txt` (Contact, Expires
  2027-12-01, Preferred-Languages, Canonical, Policy). Pending: owner
  zone script, because on 2026-12-08 the live `/.well-known/security.txt`
  is Cloudflare's managed file (Contact a personal mailbox, no Policy),
  which shadows the site's.

## 3. Build

- [x] ssg at the latest release, pinned in mise (2026-12-08: latest
  release v0.0.77; `mise.toml` `"cargo:ssg" = "0.0.77"`; CI downloads
  the v0.0.77 musl archive and checks SHA-256
  4e2633b0eb55bdfeac9f585e1b1f32a8f5d4b12fcf6eaaa36593982db5a55452.)
- [x] Post-build script idempotent; drops unpublished outputs
  (2026-12-08: `scripts/post-build.py` and `scripts/prune-output.py`
  run from `make build` on a fresh `public/`; 14,330 nested copies,
  `_headers`, `.ssg/`, the CNAME, ssg's news sitemap and `/404/` are
  removed; the `.well-known/mcp.json` and `ai-plugin.json` manifests,
  which named endpoints the site does not have, are off in `ssg.toml`.)
- [x] No development host in the output (2026-12-08: `check-seo.py`
  reported 0 problems; `grep -rlE '127\.0\.0\.1|localhost' public`
  found none.)

## 4. Pages and SEO

- [x] Canonical, og:url, hreflang, sitemap and links use /x/ (2026-12-08:
  `check-seo.py`: 0 problems.)
- [ ] Titles <= 60, descriptions 110 to 160, unique. Carried over from
  askiso.io unchanged; not re-measured for this release.
- [x] One h1 per page (2026-12-08: `ssg audit` html5 and wcag gates OK.)
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (2026-12-08: `404.html` and `/thanks/` carry `noindex, follow`; the
  sitemap lists 2,865 pages, neither of them.)
- [x] JSON-LD valid (2026-12-08: `ssg audit` jsonld gate OK.)
- [x] llms.txt (2026-12-08: written by `post-build.py`, the written pages
  and the message reference index.)
- [ ] Every external link 200; forms post to real endpoints. The contact
  form posts to the Formspree form askiso.io used; external links were
  not fetched (`ssg audit --skip-network`).
- [ ] Image alt, width and height; social cards. The pages have no
  `<img>`; the logo, favicon and social card load from cloudcdn.pro.
  Pending: `askiso/v1/logos/askiso.{svg,png}` and `askiso/v1/og/askiso.png`
  are not on cloudcdn.pro yet (404 on 2026-12-08); staged in
  `/tmp/askiso.github.io/cloudcdn-incoming/`.

## 5. Search consoles

- [ ] Google Search Console verified; sitemap submitted; old ones
  removed. Pending: owner, after the apex cutover (a
  google-site-verification TXT record exists).
- [ ] Bing Webmaster Tools verified; sitemap submitted. Pending: owner.
- [ ] Ahrefs Webmaster Tools verified; site audit run. Pending: owner.
- [ ] Fixed issues sent for validation after the release. Pending: owner.

## 6. Release

- [ ] feat/v0.0.2 pull request, preview checked, merged by the owner.
  Pending: the repository, its secrets and the cloudcdn.pro assets.

## 7. Verification (live domain, after deploy)

- [ ] Every check in WEBSITE-STANDARD.md section 7 passes. Pending: the
  apex cutover.

## Log

- 2026-12-08: the layouts became the anonymous workspace theme
  (THEME_SHA pending until ssg-themes publishes `themes/workspace`);
  `make build` passes and the built pages match the previous build but
  for the terminal title attribute and whitespace; `interact.mjs` passes
  every check.
- 2026-12-08: repository created; site built with ssg 0.0.77 on the
  askiso theme, engine and message pages from askiso
  a613ee6c1fe122682eaf9a8989aa25096f6364f6 (v0.0.8). `make build` passes
  locally (contrast CLEAN, quality gate 10/10, `ssg audit` no error,
  check-seo 0 problems). Under `wrangler dev`: all 2,865 sitemap URLs
  200; askiso's `interact.mjs` passes every check (the workspace and the
  playground load the engine on first use and answer); `console.mjs`
  reports only the missing cloudcdn.pro logo. askiso.io still serves
  from GitHub Pages (`x-github-request-id` present).
