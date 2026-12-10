---
name: "AskISO"
short_name: "AskISO"
title: "Generate ISO 20022 samples and look up code sets"
description: "Generate a valid ISO 20022 sample message, look up an external code set, and see what the standard actually contains. Runs in your browser."
keywords: "generate ISO 20022 sample, pacs.008 sample XML, ISO 20022 external code sets, ISO 20022 message statistics, ISO 20022 tools browser"
author: "Sebastien Rousseau"
date: "2026-08-25"
news_publication_date: "2026-08-25"
layout: "playground"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://askiso.io"
nav_playground: "true"
eyebrow: "Tools · nothing uploaded"
headline: "Build a message, look something up"
lead: "Generate a sample message to work from, look up a code set, or see what the standard contains. Already have a message to check? The workspace does that in one step."
pg_privacy: "Everything runs locally. Your messages never leave this tab."
pg_status: "The engine loads automatically when you start using a tool."
pg_tab1: "Generate a sample"
pg_tab2: "Code sets"
pg_tab3: "The standard"
pg_gen_title: "Generate a message"
pg_gen_hint: "Synthetic messages with valid identifiers and rail-appropriate defaults. Useful for testing pipelines without real payment data."
pg_type_label: "Message type"
pg_type_options: "<option value=\"pacs.008\">pacs.008 — FI to FI Customer Credit Transfer</option><option value=\"pacs.009\">pacs.009 — Financial Institution Credit Transfer</option><option value=\"pain.001\">pain.001 — Customer Credit Transfer Initiation</option><option value=\"camt.053\">camt.053 — Bank to Customer Statement</option>"
pg_preset_label: "Rail"
pg_preset_options: "<option value=\"sepa\">SEPA</option><option value=\"target2\">TARGET2</option><option value=\"chaps\">CHAPS</option><option value=\"standard\">Standard</option>"
pg_amount_label: "Amount"
pg_amount_value: "25000.00"
pg_codes_title: "External code sets"
pg_codes_hint: "Return reasons, payment purposes, transaction statuses and balance types. Search by code, name, or description."
pg_codes_label: "Code or keyword"
pg_codes_value: "AC04"
pg_codes_placeholder: "AC04, account closed, purpose…"
pg_stats_title: "The published standard"
pg_stats_hint: "Message definitions by business area, across every message set the Registration Authority publishes."
pg_notice: "<strong>Need the schema text?</strong> AskISO does not redistribute ISO 20022 specifications. Download the message sets you need free of charge from <a href=\"https://www.iso20022.org/iso-20022-message-definitions\" rel=\"noopener\">iso20022.org</a>, then use the CLI for full XSD validation: <code>askiso catalog add ~/Downloads/&lt;set&gt;.zip</code>. <br><br> This is not the official ISO 20022 site. The sole source of up-to-date material is <a href=\"https://www.iso20022.org/\" rel=\"noopener\">iso20022.org</a>."
pg_footer: "<p><strong>AskISO</strong> — the ISO 20022 command line. This page runs the identical Go engine compiled to WebAssembly, so results match the CLI exactly.</p><p>Install: <code>go install github.com/sebastienrousseau/askiso/cmd/askiso@latest</code></p><p>Dual-licensed Apache-2.0 or MIT. ISO 20022 is a registered standard of the International Organization for Standardization.</p>"
about_heading: "About these tools"
app_script_1: "/wasm_exec.js"
app_script_2: "/catalogue.js"
app_script_3: "/playground.js"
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

## What these tools are for

These three cover what the [workspace](/workspace/) deliberately does not. The workspace answers questions about a message you already have. These help when you have not built one yet, or when the question is about the standard itself.

Everything runs inside your browser, on the same engine as the command line. Nothing you enter is ever uploaded.

## Generate a sample message

Generating a message is how most integrations begin. You need something structurally correct to send through a pipeline before genuine data exists, and composing one manually from a schema is slow and error-prone.

Select a message type and AskISO constructs one. Where a template exists the result is realistic. Where none exists, AskISO traverses the schema instead and produces something minimal and synthetic. It identifies which of the two you received, because a synthetic message is adequate for assembling a pipeline and misleading as an example of genuine traffic.

## Look up a code set

ISO 20022 refers to external code sets by name rather than listing their values
in the schema. That is efficient for the standard and awkward in practice: the schema establishes that a field holds a code, but never which particular codes are permitted.

This searches the code sets AskISO carries, so you can verify a value without opening a specification document. The origin of each code appears alongside it.

## See what the standard contains

The standard is larger than most people expect, and its shape is hard to picture from a list. This shows the distribution: how many definitions each business area publishes, and how many versions sit behind them.

It is genuinely useful for scoping an implementation. "We support ISO 20022" means something different for
payments, where a handful of messages cover most traffic, than for securities,
where the catalogue runs to hundreds.

## Checking a message you already have

Use the [workspace](/workspace/) instead. Paste the message and it identifies what you provided, then lints it, applies the November 2026 requirements, and validates it against your own schemas whenever you have selected a catalogue.

Some of that was possible here too, which meant two interfaces to learn and no clear way to tell which one to open. There is now one.
