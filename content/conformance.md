---
name: "AskISO"
short_name: "AskISO"
title: "Conformance evidence — what AskISO is measured against"
description: "AskISO agrees with libxml2 on all 4,746 documents tested. Every figure here names the command that reproduces it, so you can check the claim yourself."
keywords: "ISO 20022 validator conformance, libxml2 differential testing, XML schema validator correctness, askiso conformance, ISO 20022 validation evidence"
author: "Sebastien Rousseau"
date: "2026-08-25"
news_publication_date: "2026-08-25"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://askiso.io"
nav_conformance: "true"
eyebrow: "Evidence"
headline: "Measured, not asserted"
lead: "A validator is only worth what it can prove. Every figure here names the command that reproduces it, and says when it was last run."
brand_name: "AskISO"
site_origin: "https://askiso.io"
image_origin: "https://cloudcdn.pro"
form_host: "https://formspree.io"
form_action: "https://formspree.io/f/mjvqpwyo"
social_image: "https://cloudcdn.pro/askiso/v1/og/askiso.png"
social_image_alt: "AskISO: ISO 20022 validator and CBPR+ SR2025 workspace"
icon_url: "https://cloudcdn.pro/askiso/v1/logos/askiso.svg"
touch_icon_url: "https://cloudcdn.pro/askiso/v1/logos/askiso.png"
logo_url: "https://cloudcdn.pro/askiso/v1/logos/askiso.png"
org_description: "Open-source ISO 20022 tooling: validation, linting, scheme rule checks and SWIFT MT conversion."
repo_url: "https://github.com/sebastienrousseau/askiso"
bookmark_key: "askiso:bookmarks"
cta_label: "Check a message"
panel1_url: "/docs/"
panel1_title: "Documentation"
panel1_desc: "Commands, profiles, CI, editor and AI integrations."
panel2_url: "/mcp/"
panel2_title: "MCP servers"
panel2_desc: "The same engine as tools for AI agents."
panel3_url: "/playground/"
panel3_title: "Playground"
panel3_desc: "Generate a sample message and look up code sets."
panel4_url: "/messages/"
panel4_title: "Message reference"
panel4_desc: "Every published ISO 20022 message definition."
footer1_title: "Solutions"
footer1_links: "<li><a href=\"/workspace/\">Check a message</a></li><li><a href=\"/deadline/\">Structured address readiness</a></li><li><a href=\"/playground/\">Generate a sample message</a></li><li><a href=\"/solutions/\">All solutions</a></li>"
footer2_title: "Standards"
footer2_links: "<li><a href=\"/knowledge/\">Knowledge centre</a></li><li><a href=\"/messages/\">Every ISO 20022 message</a></li><li><a href=\"/messages/pacs.008.001.13/\">pacs.008, customer credit transfer</a></li><li><a href=\"/messages/pain.001.001.12/\">pain.001, payment initiation</a></li><li><a href=\"/messages/camt.053.001.13/\">camt.053, bank statement</a></li>"
footer3_title: "Developers"
footer3_links: "<li><a href=\"/docs/\">Command reference</a></li><li><a href=\"/mcp/\">MCP servers for agents</a></li><li><a href=\"/faq/\">Frequently asked questions</a></li><li><a href=\"https://github.com/sebastienrousseau/askiso\" rel=\"noopener noreferrer\">Source on GitHub</a></li><li><a href=\"https://github.com/sebastienrousseau/askiso/releases\" rel=\"noopener noreferrer\">Releases</a></li>"
footer4_title: "About us"
footer4_links: "<li><a href=\"/about/\">Who builds AskISO</a></li><li><a href=\"/vision/\">Vision and mission</a></li><li><a href=\"/innovation/\">What we are building</a></li><li><a href=\"/news/\">News and releases</a></li><li><a href=\"/contact/\">Contact us</a></li>"
footer5_title: "Why trust it"
footer5_links: "<li><a href=\"/conformance/\">Conformance evidence</a></li><li><a href=\"/legal/\">Legal and privacy</a></li><li><a href=\"https://github.com/sebastienrousseau/askiso/blob/main/SECURITY.md\" rel=\"noopener noreferrer\">Security policy</a></li><li><a href=\"https://www.iso20022.org/\" rel=\"noopener noreferrer\">ISO 20022 Registration Authority</a></li><li><a href=\"/rss.xml\">RSS</a> · <a href=\"/atom.xml\">Atom</a> · <a href=\"/sitemap.xml\">Sitemap</a></li>"
assurance1: "<strong>Your messages never leave your machine.</strong> The command line runs locally and the browser build runs inside your tab. There is no AskISO-operated service that could receive a payment instruction."
assurance2: "<strong>No specification content is redistributed.</strong> AskISO indexes the standard and links to the Registration Authority, which publishes the schemas and message definition reports free of charge."
assurance3: "<strong>Open source, permissively licensed.</strong> Apache-2.0 or MIT, at your option, with no account, API key or licence server."
footer_status: "AskISO ASKISO_RELEASE · Apache-2.0 or MIT"
copyright_url: "https://sebastienrousseau.com/"
copyright_holder: "Sebastien Rousseau"
legal_note: "ISO 20022 is a trade mark of ISO. AskISO is an independent open-source project and is not affiliated with ISO or SWIFT. <a href=\"/legal/\">Legal and privacy</a>."
---

## Why this page exists

Anyone can claim their validator is correct. The question a bank's integration
architect actually asks is *how do you know*, and most tools in this space have
no answer beyond a test suite nobody outside can run.

Each measure below names the command that produces it. Run it yourself: the
commands are in the repository. Coverage, the vulnerability scan, fuzzing and
the WCAG check run on every commit. The differential and conformance suites
need a catalogue, so they run before a release.

## Correctness

### Differential agreement with libxml2

Across every schema in the ISO 20022 catalogue, AskISO and libxml2 return the
same verdict on **4,746 of 4,746 documents** — accepting the same 1,035 and
rejecting the same 3,711.

This is the measure that matters most for a validator written from scratch.
libxml2 is the reference implementation the industry already trusts; agreement
with it across the whole catalogue is a stronger statement than any number of
hand-written test cases.

```bash
make differential
```

Needs a catalogue and `xmllint`. It is not run in CI, because a clean runner has
neither — it runs before a release.

### Streaming and buffered agreement

A file of 8 MiB or more is validated as it is read, at roughly 120 bytes per
transaction rather than holding the whole document. A 39 MB statement costs
about 2.4 MB of memory.

The streaming path and the buffered path return **identical verdicts on 400 of
400** sample messages. A fast path that disagreed with the slow one would be
worse than no fast path.

```bash
make conformance
```

### Generated messages validate and lint clean

Every message AskISO can generate from a schema — all **4,746** — is generated,
validated against the schema it came from, and linted. All pass.

```bash
make conformance
```

## Engineering

### Test coverage

**95.7%** at the last verified run, measured on a runner with **no catalogue
installed**. The build fails below its floor. Measuring without a catalogue is
the honest choice. A developer machine credits code that only runs when a
catalogue happens to be present, which flatters the number by about a point.

```bash
make cover
```

Runs on every commit. The build fails below the floor.

### Known vulnerabilities

**Zero.** `govulncheck` runs against the full dependency graph and the standard
library on every commit and fails the build on a finding.

```bash
make vuln
```

Verified on every commit, on Linux, macOS and Windows.

### Fuzzing

The parsers all take input nobody vetted: a schema the user downloaded, a
message that arrived over a wire, an MT file from another bank's system. They
are fuzzed for the one property that matters — that they always return.

It has already found three real defects: an off-by-one slice that crashed the
CLI, an attribute-escaping bug that produced invalid XML, and a class of element
names Go's lenient decoder accepts but that could not be re-emitted.

```bash
make fuzz
```

### Accessibility

This site passes **WCAG 2.2 with zero issues on every page**, 2,867 of them
at the last deploy, checked on each one. A failure stops the deploy rather
than letting the claim go stale.

## Coverage of the standard

| Measure | Figure |
| :--- | :--- |
| Message definitions indexed offline | 2,845 |
| Message sets | 285 |
| Business areas (four-letter domains) | 30 |
| Message set categories | 56 |
| Schemas generated, validated and linted | 4,746 |
| MT types converting to MX and back | 7 |
| MT exception types converting to MX, one way | 3 |
| MX families converting back to MT | 6 |
| Specification content redistributed | 0 bytes |

## What is not measured here

The figures above cover correctness against schemas and rules. They do not say
whether a given scheme, correspondent or market infrastructure will accept a
message. That depends on agreements AskISO cannot see.

Where a mapping cannot be verified against a published source, AskISO reports
the gap rather than guessing. MT940 transaction types fall back to `NMSC` and
name what was lost; camt.110 investigation types use the proprietary branch
rather than inventing a code. The
[known limitations](https://github.com/sebastienrousseau/askiso#known-limitations)
list every such case.

---

*Figures were last verified on 5 September 2026. Coverage, the vulnerability
scan and the WCAG check run on every commit. The differential and conformance
suites need a catalogue, so they run before a release.*
