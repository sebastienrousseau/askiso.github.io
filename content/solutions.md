---
name: "AskISO"
short_name: "AskISO"
title: "ISO 20022 solutions for banks, corporates and fintechs"
description: "Check a message before it is sent, migrate from SWIFT MT, meet the November 2026 address mandate, and embed validation in your pipeline, editor or AI assistant."
keywords: "ISO 20022 solutions, payment message validation, SWIFT MT migration, CBPR+ compliance, ISO 20022 CI pipeline, ISO 20022 API"
author: "Sebastien Rousseau"
date: "2026-08-26"
news_publication_date: "2026-08-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
copyright_year: "2026"
form_origin: "https://askiso.io"
nav_solutions: "true"
eyebrow: "Solutions"
headline: "Five problems, one engine"
lead: "Whatever route you take to it, the answer cites the same rule and the same field."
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

## Know whether a message will be accepted

This is the question behind almost every other one. A message can be perfectly valid ISO 20022 and still be refused by a clearing system, because the scheme rules sit above the standard itself.

AskISO checks all three layers: the schema, the lint rules, and whichever scheme profile applies to you. Each finding names the rule that produced it and
the exact path in the document, so it can be handed to whoever owns that field
rather than interpreted first.

**Start here:** [check a message](/workspace/). It runs in your browser and
nothing is uploaded.

## Meet the structured address mandate

A cross-border payment carrying an unstructured postal address is rejected. Not
flagged, not downgraded — rejected. Swift deferred the November 2026 cutover on
27 August and will confirm replacement timing by December.

The gap is rarely located in the payment engine. It sits in the customer data feeding that engine, which is precisely why remediation takes considerably longer than institutions anticipate.
AskISO reports which addresses are unstructured, where they are, and what each
one needs.

**Start here:** [what the deferred structured-address requirement changes](/deadline/).

## Migrate from SWIFT MT

MT101, MT103, MT104, MT107, MT202, MT204 and MT940 convert to their ISO 20022
equivalents, and each converts back. Every conversion carries a fidelity report
naming what was mapped, derived, shortened or lost.

That report matters more than the conversion itself. Translation between MT and MX loses detail inherently, and a tool returning only the output is asking you to assume nothing disappeared.

**Start here:** paste an MT message into the [workspace](/workspace/).

## Catch it in the pipeline, not at the counterparty

A malformed message caught during a build costs you a build. The same message caught by a correspondent costs an investigation, a repair, and a customer asking where their money went.

AskISO runs as a command line tool, as a GitHub Action, and as a language
server that marks problems in your editor while you type. Findings come out as
SARIF, so they appear in code scanning beside everything else your pipeline
reports.

**Start here:** the [developer documentation](/docs/).

## Give an AI assistant something it can cite

An assistant questioned about ISO 20022 answers from memory, confidently, and occasionally incorrectly. AskISO ships a Model Context Protocol server exposing the
same engine as ten tools, so the assistant looks the answer up and cites the
rule identifier it used.

Beyond looking things up, thirteen further [MCP servers](/mcp/) let an assistant
do the work: compose a payment, read the statement that returns, reconcile it,
remediate an address, and seal the outcome into an evidence pack. Each validates
its own output before returning it, and none of them moves money.

**Start here:** the [MCP servers](/mcp/), or the [integration guide](/docs/).

## What it costs

Nothing. It is open source under Apache-2.0 or MIT, with no account, no API key
and no licence server. The only thing you supply is the schemas, downloaded
free from the Registration Authority, and only when you want full schema
validation.

## Where to start reading

The [knowledge centre](/knowledge/) arranges everything published here by the
question you arrived with, rather than by what each page is called.
