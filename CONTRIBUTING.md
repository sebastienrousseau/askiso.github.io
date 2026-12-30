<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Contributing

Thank you for helping with askiso.io. Problems in the AskISO engine, the CLI
or the MCP server belong in the
[library's repository](https://github.com/sebastienrousseau/askiso/issues);
this repository holds the website.

1. Open an issue before a substantial change.
2. Branch from `main` as `feat/v<next-version>`, one `0.0.1` above the current
   version.
3. Change `content/`, `site-keys.toml` or `scripts/`. `_layouts/` is a copy of
   the theme and changes only through `make theme-sync`.
4. Run `make verify`, then `make build`, and add a line to `CHANGELOG.md`.
5. Commit with a signature and a sign-off: `git commit -S -s`.
6. Open a pull request with the template filled in.
