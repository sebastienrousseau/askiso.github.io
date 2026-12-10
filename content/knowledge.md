---
name: "AskISO"
short_name: "AskISO"
title: "ISO 20022 knowledge centre"
description: "Everything AskISO publishes about ISO 20022 in one place: the CBPR+ SR2025 message guidance, 2026 readiness rules, documentation and evidence."
keywords: "ISO 20022 knowledge centre, ISO 20022 learning, pacs.008 explained, CBPR+ guidance, ISO 20022 documentation, ISO 20022 reference"
author: "Sebastien Rousseau"
date: "2026-08-26"
news_publication_date: "2026-08-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://askiso.io"
nav_knowledge: "true"
eyebrow: "Knowledge centre"
headline: "Start wherever your question is"
lead: "Everything published here, organised by whatever you are trying to establish rather than by what it happens to be called."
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

## What ISO 20022 is

ISO 20022 is the international standard for financial messaging. It is
maintained by ISO Technical Committee 68, and Swift acts as its Registration
Authority. The standard defines XML message definitions, such as `pacs.008` for
a bank-to-bank credit transfer, `pain.001` for a payment initiation and
`camt.053` for a statement. Swift's CBPR+ guidelines, SEPA and the major
payment market infrastructures all build on it.

## I have a message and I do not know what is wrong with it

Paste it into the [workspace](/workspace/). It identifies the format automatically and lints it. It applies the November 2026 rules, and validates against your schemas when you have selected a catalogue. Every finding names the rule, the exact field, and what to change.

If a finding still makes no sense, the rule identifier it cites is the reference to quote when enquiring.

## I need to know what a message type is for

The [message reference](/messages/) covers all 2,845 definitions across 30 business areas. Each page records what the message is and which business area publishes it. It also lists every version, which one superseded it, and where the Registration Authority hosts the schema.

Three definitions arrive considerably more often than the remainder. [pacs.008](/messages/pacs.008.001.13/) is the customer credit transfer that moves money between banks. [pain.001](/messages/pain.001.001.12/) is the payment initiation a corporate sends to its bank. [camt.053](/messages/camt.053.001.13/) is the statement that comes back.

## I need to prepare for November 2026

Start with [what changes](/deadline/). It explains the structured address requirement, and what qualifies as structured or hybrid. It also identifies the specific rules AskISO applies. Remediation usually turns out to be a customer data problem rather than a payments one.

Then check your own messages in the [workspace](/workspace/). To see which rule you fail most often, run the whole outbound set through the [batch audit example](https://github.com/sebastienrousseau/askiso/tree/main/examples/batch-audit).

## I am integrating this into something

The [developer documentation](/docs/) covers every command, and which ones need a catalogue. It also covers the scheme rule profiles. And it explains how to wire the language server into an editor, or the MCP server into an AI assistant.

The [examples folder](https://github.com/sebastienrousseau/askiso/tree/main/examples) contains one runnable program per workflow, each sufficiently small to read in a single sitting.

## I want to know whether to trust the answers

The [conformance evidence](/conformance/) publishes what was tested, against what, and precisely what the result was. Every figure names the command that reproduces
it, because a validator that asks to be trusted has misunderstood its job.

## I have a question that is not here

The [frequently asked questions](/faq/) cover the November 2026 change and whether anything is uploaded. They also cover why schemas are not shipped, what it costs, and what happens when AskISO cannot answer.

If yours is not among them, the [contact page](/contact/) reaches a person directly. Questions that prove common eventually reach the FAQ, which is the most useful destination available to one.

## Where the standard itself lives

AskISO redistributes no specification content. The Registration Authority publishes the schemas, the message definition reports and the code sets at [iso20022.org](https://www.iso20022.org/), free of charge. That is the source of truth, rather than anything on this site.
