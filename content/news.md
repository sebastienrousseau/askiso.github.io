---
name: "AskISO"
short_name: "AskISO"
title: "AskISO news and releases"
description: "Release notes, changes that affect the messages you send, and where to follow along. Every release is published with what changed and why."
keywords: "AskISO releases, ISO 20022 tooling news, AskISO changelog, November 2026 updates"
author: "Sebastien Rousseau"
date: "2026-08-27"
news_publication_date: "2026-08-27"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://askiso.io"
nav_news: "true"
eyebrow: "News"
headline: "What changed, and when"
lead: "Every release says what moved and why. Nothing here is announcement for its own sake."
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

## 27 August 2026 — Swift defers the structured address migration

Swift has accepted a community request to extend the structured address
migration, and has deferred every payments change in Standards Release 2026.
There is no new date yet, and Swift will set the timing by December at the
latest. Securities and trade changes are split off and now go live in Q1 2027.

[Read what changed, and what it means for you](/news/swift-defers-structured-address-migration/)

## Where releases are published

The canonical list is [releases on GitHub](https://github.com/sebastienrousseau/askiso/releases), where each carries notes describing what changed, binaries for every platform, a software bill of materials, and a verifiable Sigstore signature.

To follow along without visiting: subscribe to the [feed](/rss.xml) in any
reader, watch releases on GitHub, or ask on the [contact page](/contact/) to be
told by email when something changes that affects the messages you send.

## v0.0.8 - 23 November 2026

A signing correction. Apple notarised the macOS binaries in v0.0.7, but each
signature identified the wrong certificate as its root, so a strict
verification rejected them. v0.0.8 signs them with the Developer ID
certificate alone, and the release now confirms on a Mac, before it
finishes, that every binary satisfies its own signature requirement.
[Read the v0.0.8 release notes and download it](https://github.com/sebastienrousseau/askiso/releases/tag/v0.0.8).

## v0.0.7 - 23 November 2026

The install update. The macOS binaries are now signed and notarised by
Apple, so they open without a security prompt. You can install AskISO with
Homebrew on macOS and Linux, or with Scoop on Windows. Every download now has
its own build attestation, so you can check where it came from on its own.
The C shared library is gone. Code in other languages calls the HTTP server
instead.
[Read the v0.0.7 release notes and download it](https://github.com/sebastienrousseau/askiso/releases/tag/v0.0.7).

## v0.0.6 - 22 November 2026

The any-language update. `askiso-server` serves linting, validation,
translation and lookup over HTTP, and a C shared library offers the same
operations to any language with a C foreign function interface, both through
one JSON contract. The server reads only the catalogue its operator configures
and keeps host filesystem paths out of its responses. `askiso audit` measures
how ready a collection of messages is for structured postal addresses. AskISO
now requires Go 1.26.11, which fixes a crash in the HTTP request size limit
the server depends on. Every release page now lists its highlights, pull
requests and a checksum for every download, and the README's verification
command works again. The site is generated with ssg 0.0.76.
[Read the v0.0.6 release notes and download it](https://github.com/sebastienrousseau/askiso/releases/tag/v0.0.6).

## v0.0.5 - 1 November 2026

The file permissions update. AskISO now requires Go 1.26.10 and
golang.org/x/net v0.62.0, which resolve three security advisories that
govulncheck reported against Go 1.26.9 and x/net v0.60.0. Every file it writes
is now private to your account: an imported catalogue, a message translated
with --out, and the directories containing them are no longer readable by
other users on the same machine. The static security scan of the source code
now comes back clean. On the site, a screen reader now announces the search
button together with its keyboard shortcut.
[Read the v0.0.5 release notes and download it](https://github.com/sebastienrousseau/askiso/releases/tag/v0.0.5).

## v0.0.4 - 12 October 2026

The security and supply chain update. The Go toolchain and the workflow matrix
now pin Go 1.26.9, which fixes nine known security bugs that govulncheck found
in net/http and html/template, two parts of the standard library. The build and
verification pipelines are also stronger on Linux, macOS and Windows.

## v0.0.3 — 5 September 2026

The private CBPR+ workspace. An institution that holds the Swift Usage
Guidelines for SR2025 can now build a versioned workspace from its own
export, check messages against it, and keep the evidence, without any Swift
content leaving the machine. The site was checked fact by fact against the
code and against Swift's own notices, and every page gained social
descriptions, breadcrumbs and software markup. The build is green again on
Linux, macOS and Windows, and the [GitHub Action](https://github.com/marketplace/actions/askiso-iso-20022-check)
is listed on the Marketplace.

## v0.0.2 — 28 August 2026

The website release, which introduced the commercial navigation, four hub
pages, a contact page, the vision and knowledge centre pages, a dedicated 404
page and the analysis of Swift's deferral. Every page acquired a photographic
masthead, and an accessibility gate now fails the deployment rather than
letting the WCAG 2.2 claim go stale. The tool itself stopped asserting a
cutover date the requirement no longer has.

## v0.0.1 — 26 August 2026

The first tagged release. It establishes what the project does, and the standard it holds itself accountable to.

Validation agreeing with libxml2 on the whole catalogue. Linting that names the
rule, the path and the remediation. The CBPR+ scheme profiles including the
November 2026 address mandate. Conversion between seven SWIFT MT types and
their ISO 20022 equivalents, each with a fidelity report. All 2,845 message
definitions indexed offline. Five ways to run the same engine.

Versions increment by 0.0.1 from here. Maturity is earned in public over many
small releases rather than claimed with a large first number, so v0.1.0 follows
v0.0.99 and means only that a hundred releases have shipped.

## The dates that matter more than ours

Three regulatory deadlines determine what this project prioritises, and none of them are ours.

**Structured addresses, timing to be confirmed.** CBPR+ requires structured or
hybrid postal addresses on cross-border payments, and unstructured ones are
rejected outright. Swift deferred the 14 November 2026 cutover and will confirm
new timing by December, so the [briefing](/deadline/) says what the rule
requires rather than when it starts.

**November 2027.** Exceptions and investigations move to ISO 20022. The MT
n95 and n99 enquiry messages give way to camt.110, camt.111, camt.056 and
camt.029.

**November 2028.** The remaining MT categories retire: statements (MT940,
MT942, MT950), direct debits (MT104, MT107, MT204) and charges. Swift's
deferral covers the 2026 payments changes only; the later phases stand as
published.

## Reporting something

A message AskISO handles incorrectly remains the most valuable contribution anyone can make. If
a payment was accepted here and rejected by your counterparty, or the reverse,
the [contact page](/contact/) reaches a person directly.
