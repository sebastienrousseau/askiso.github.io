---
name: "AskISO"
short_name: "AskISO"
title: "ISO 20022 agent recipes"
description: "Four flows an agent runs end to end: migrate an MT103, reconcile a statement, recall a wrong payment, and turn a signed agent mandate into a wire."
keywords: "MT103 to pacs.008, camt.053 reconciliation, camt.056 payment recall, AP2 mandate pain.001, ISO 20022 agent workflow"
author: "Sebastien Rousseau"
date: "2026-08-28"
news_publication_date: "2026-08-28"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
copyright_year: "2026"
form_origin: "https://askiso.io"
eyebrow: "Agents · recipes"
headline: "Four flows, end to end"
lead: "Each one is a single conversation. The agent chooses the tools; you approve the steps. Nothing here moves money — every flow stops at a validated message."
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

## Migrate a legacy MT103

The difficulty most institutions still contend with: a correspondent transmits
MT, and whatever leaves must be ISO 20022 carrying structured addresses.

> Here is an MT103. Convert it to a pacs.008, then tell me what the conversion
> lost and whether the addresses pass CBPR+.

The agent converts through `pacs008-mcp`, which returns a fidelity report
identifying every field as mapped, derived, truncated or dropped, so nothing
disappears silently. It then passes the result to `structured-address-fix-mcp`,
because MT addresses are free text by construction and cannot satisfy the
structured address requirement without remediation.

What returns is the converted message, an enumeration of what the format could
not carry, and the compliant form of each address.

## Reconcile a statement

> Match this camt.053 against the payments I expected this week, and explain
> anything that did not match cleanly.

`camt053-mcp` parses the statement into entries and balances. `reconcile-mcp`
matches them against your expected payments and handles the cases that make
reconciliation tedious: a short payment, an overpayment, one invoice settled by
several credits, and several invoices settled by one.

Each match carries the reasoning behind it rather than a score alone, which is
precisely what makes the result reviewable by somebody who was not party to the
conversation. A sandbox mode exists, so an initial run requires no real data.

## Recall a payment, then close the case

Exceptions and investigations constitute the least-tooled corner of the standard,
and the portion that habitually costs an operations team its afternoon.

> We sent this payment twice. Raise a cancellation for the duplicate, then
> record the response when it comes back.

`camt-exceptions` generates a valid `camt.056` cancellation request, and later
the `camt.029` that resolves the investigation. Both are checked against the
schema before they are returned.

## Turn an agent mandate into a wire

The newest of the four, and the one that will matter most as agent payments
become ordinary.

> Here is a signed AP2 mandate. Produce the pain.001 it authorises, within its
> spending cap.

`ap2-iso20022` reads the Google AP2 or Coinbase x402 mandate, checks the
spending cap, the expiry and the authorisation, and produces a wire-valid
message. It transforms and validates only. Moving the money stays a separate,
human-guarded step, which is deliberate: an agent that can compose a payment is
useful, and one that can send it unsupervised is a different risk entirely.

## Compose your own

The four above are conversations, not scripts, so they combine. Ask for a
readiness score across a folder of messages, then remediation for the ones that
fail, then an evidence pack sealed over the result — that is
`iso20022-readiness-suite-mcp` and `iso20022-evidence-pack-mcp` doing in one
exchange what usually takes a project.

## Next

- [The thirteen servers](/mcp/) — what each one does
- [Setting it up](/mcp/setup/) — one configuration block
- [The command line](/docs/) — the same engine without an assistant
