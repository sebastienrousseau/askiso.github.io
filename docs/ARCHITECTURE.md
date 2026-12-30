<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Architecture

askiso.io is a static site. Every page is built ahead of time, and the
validation a visitor runs happens in their own browser.

## Build

```mermaid
flowchart TB
  L["askiso library at ASKISO_SHA"] --> E["Engine build (Go to WebAssembly)"]
  C["Pages in content/"] --> B["ssg 0.0.77"]
  T["Theme in _layouts/"] --> B
  E --> B
  B --> P["Post-build scripts"]
  P --> A["Audits"]
  A --> W["Cloudflare Workers"]
```

Figure 1. How the site is built. Arrows show the order of the steps; a failed
audit stops the build, so nothing is deployed.

Terms & units: ssg is the static site generator; WebAssembly is the format the
engine runs in inside a browser; `ASKISO_SHA` is the library commit pinned in
the `Makefile`.

1. `make engine` clones the library at `ASKISO_SHA`, compiles `pkg/iso20022` to
   `askiso.wasm`, and writes one page for each ISO 20022 message definition.
2. `ssg` turns `content/` and `_layouts/` into `public/`.
3. The post-build scripts add structured data and heading anchors, finish the
   metadata, and remove what must not be published.
4. `ssg audit`, `check-spec-content.py` and `check-seo.py` check the final
   files.

## In the browser

The workspace and the playground load `askiso.wasm` and run it in the tab.
Messages stay in memory there. The only form that sends anything is the contact
form, which posts to formspree.io.

## Hosting

Cloudflare Workers serves `public/`. A small script, `worker/notFound.js`,
answers `/404` with a 404 status. Pushes to `feat/**` deploy a preview; `main`
deploys the live site when `ASKISO_APEX_CUTOVER` is `true`. To roll back,
redeploy an earlier commit of `main`.

## Decisions

- **The engine is pinned by commit**, not by release, so the site is
  built from exactly the code that was reviewed.
- **The theme is a copy checked in CI**, so a build does not fetch it.
