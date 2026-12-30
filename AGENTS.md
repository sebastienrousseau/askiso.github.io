<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# AGENTS.md: askiso.github.io

Rules for anyone, human or agent, changing this repository. The
portfolio-wide standards (`~/Code/AGENTS.md`, `~/Code/WEBSITE-STANDARD.md`)
apply too; where this file is more specific, it wins.

## What this repository is

The source of <https://askiso.io>: the pages, and the scripts that build them
with the AskISO engine compiled to WebAssembly. Its core promise is that
nothing a visitor pastes leaves the tab. A change that sends message content
anywhere is a defect, whatever else it improves.

## Rules

1. **Never edit generated output**: `public/`, `.engine/` and
   `content/messages/` come from `make build`.
2. **`_layouts/` is a copy** of `themes/workspace` in ssg-themes.github.io at
   the commit CI pins (`THEME_SHA`). Change the theme there first, then run
   `make theme-sync` and move the pin.
3. **No ISO 20022 specification content** (`.xsd`, `.pdf`, `.docx`) is
   published; `scripts/check-spec-content.py` fails the build on any.
4. **`ASKISO_SHA` and `ASKISO_VERSION` move together**, to a commit on
   askiso's `main`.
5. **ssg stays at its latest release**, in `mise.toml` and both workflows.
6. **No new dependency** of any kind without the maintainer's approval of it by
   name; `scripts/dependency-gate.py` holds the baseline.
7. **Images** load only from cloudcdn.pro.
8. **Commits** are signed and signed off, `<type>: <subject>` in at most 50
   characters, with an `Assisted-by:` trailer when an agent helped.

## The commands

```bash
make verify   # README, dependencies, front matter and contrast, in seconds
make build    # the engine, the site and every check on the output
```

CI also lints Markdown, serves the build with the Worker and drives the
workspace and the playground in Chrome.

## Leave alone

- `LICENSE-*` and `LICENSES/`, unless the task is about them.
- The `ASKISO_APEX_CUTOVER` variable and Cloudflare settings: the owner's.
