---
name: "AskISO"
short_name: "AskISO"
title: "What we are building — the AskISO roadmap"
description: "The message families AskISO covers today, what is being built next, and the constraints that decide what gets built at all."
keywords: "AskISO roadmap, ISO 20022 tooling roadmap, pacs.008 support, CBPR+ rule profiles, ISO 20022 open source development"
author: "Sebastien Rousseau"
date: "2026-08-26"
news_publication_date: "2026-08-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://askiso.io"
nav_innovation: "true"
eyebrow: "Innovation"
headline: "What is built, and what is next"
lead: "Published in the open, including the parts that are not finished."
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

## The suite as it stands

**Validation.** A pure-Go implementation of the XML Schema subset ISO 20022
uses. Across the whole catalogue it agrees with libxml2 on 4,746 of 4,746
documents, accepting the same 1,035 and rejecting the same 3,711.

**Linting.** Checks that need no schema at all: IBAN checksums, BIC structure, currency precision, UETR format and date order. Every finding names the rule,
the path, what was expected and what to change.

**Scheme rules.** Focused profiles that sit above the schema. They cover
structural checks, the live CBPR+ SR2025 message set and its cross-message
rules, structured-address readiness, enhanced-data expectations,
investigations and verification of payee. Exact per-message cardinalities and
patterns still come from the operator's Usage Guideline schema. They are not
guessed from a base ISO 20022 schema.

**Conversion.** Seven SWIFT MT types convert to ISO 20022 and back, each with a
fidelity report describing what was mapped, derived, shortened or lost.

**Generation.** A valid sample message for any definition, constructed from a template where one exists and from the schema where none does.

**Reference.** All 2,845 message definitions indexed offline, with every
version and where to obtain the schema.

**Agents.** Thirteen [MCP servers](/mcp/) that expose the same work to an AI
assistant: initiate, settle, read a statement, reconcile it, remediate an
address, and seal the result into an evidence pack an auditor can verify.

## Where it runs

The same engine compiled five ways: a command line tool, a terminal interface,
a language server for editors, a Model Context Protocol server for AI
assistants, and WebAssembly for this website. One engine means one verdict —
a message linted here gets the answer it would get in a terminal.

## What is being worked on

**More scheme profiles.** CBPR+ enhanced data is partly covered. The market
infrastructure profiles differ enough from one another to be worth separating.

**Deeper remediation.** Findings currently explain what to change. Where a
correction can be derived without guessing, as with IBAN check digits, AskISO
now provides it. Extending that safely is the interesting problem.

**Broader conversion.** Seven MT types are supported in both directions. The
constraint is verification rather than effort: a mapping nobody can check
against a published source is one this project will not ship.

## How priorities are decided

By what fails in production. A message AskISO handles incorrectly goes to the
front of the queue. A validator that is wrong is worse than one that is merely
incomplete.

Everything else is discussed in the open. The
[issue tracker](https://github.com/sebastienrousseau/askiso/issues) is the
roadmap, and the reasoning behind a decision sits beside it.

## What will not be built

Anything that requires guesswork. Rewriting an unstructured address means
deciding which line is the town and which the country. A tool that decides
wrongly on a payment has caused real harm. Where correctness cannot be
established, AskISO reports the gap and stops.

## Why any of this

[Vision and mission](/vision/) sets out what this project is working towards,
and the circumstances that would make it unnecessary.
