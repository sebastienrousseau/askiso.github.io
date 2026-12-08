---
name: "AskISO"
short_name: "AskISO"
title: "Workspace — check an ISO 20022 message online"
description: "Check ISO 20022 and SWIFT MT messages, identifiers, IBANs, BICs and UETRs. Every finding names its rule and path. Runs in your browser; nothing is uploaded."
keywords: "ISO 20022 workspace, validate ISO 20022 online, MT to MX converter, IBAN checker, BIC checker, pacs.008 lint, ISO 20022 message lookup"
author: "Sebastien Rousseau"
date: "2026-08-26"
news_publication_date: "2026-08-26"
layout: "workspace"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://askiso.io"
nav_workspace: "true"
eyebrow: "One input · nothing uploaded"
headline: "Paste it. AskISO works out what it is."
lead: "A message, an identifier, an IBAN or a question — a single box, and the tool determines what to do with it. Every finding names the rule it originated from and its path in the document, so you can verify it rather than accept it on trust."
ws_status: "The engine loads automatically as soon as you begin using the page."
ws_catalogue: "true"
ws_sources_note: "Schema validation needs the schemas themselves, which AskISO does not ship. Download the message sets you need from <a href=\"https://www.iso20022.org/\" rel=\"noopener\">iso20022.org</a>, free of charge, and point this at the folder. Your browser reads them locally; they are never uploaded."
ws_input_label: "A message, a message identifier, or a question"
ws_placeholder: "Paste an ISO 20022 message or a SWIFT MT message. Or type pacs.008, an IBAN, a BIC, or what you are looking for."
ws_ex1_value: "pacs.008"
ws_ex1_label: "Look up pacs.008"
ws_ex2_value: "GB29NWBK60161331926819"
ws_ex2_label: "Check an IBAN"
ws_ex3_value: "&#123;1:F01BANKGB2LAXXX0000000000&#125;&#123;2:I103BANKDEFFXXXXN&#125;&#123;4:&#10;:20:REF123456&#10;:23B:CRED&#10;:32A:260826EUR5000,00&#10;:50K:/GB33BUKB20201555555555&#10;ACME INTERNATIONAL CORP&#10;:59:/FR7630006000011234567890189&#10;GLOBAL LOGISTICS GMBH&#10;:71A:SHA&#10;-&#125;"
ws_ex3_label: "Convert a SWIFT MT message"
ws_answer_note: "Answers appear here. Every finding names the rule it came from and the path in the document, so it can be checked rather than taken on trust."
about_heading: "About the workspace"
app_script_1: "/wasm_exec.js"
app_script_2: "/catalogue.js"
app_script_3: "/evidence.js"
app_script_4: "/workspace.js"
app_script_5: "/workspace-boot.js"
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

## What you can paste

The workspace accepts several categories of input and identifies which one you
provided before doing anything else. It then says what it decided, so a wrong
reading shows up at once rather than being buried in the result.

- **An ISO 20022 message.** Any XML document declaring an ISO 20022 namespace. It is
linted, evaluated against the November 2026 requirements, and validated against
your schema whenever you have one installed.
- **A SWIFT MT message.** MT101, MT103, MT104, MT107, MT202, MT204 and MT940
convert into their ISO 20022 equivalents, accompanied by a fidelity report.
- **A message identifier.** Enter `pacs.008` for every version of that
definition, or `pacs.008.001.13` for one specific version.
- **An IBAN, a BIC or a UETR.** Each is checked against the standard that
defines it, and any failure explains itself.

## How to read a finding

Every finding carries the same four parts, because all four are needed before
anybody can act on it.

The **rule identifier**, such as `CBPR-ADDR-002`, is the reference you quote in
a ticket or an email. The **path** gives the precise location within the
document, written as an XPath, so nobody hunts through the message by hand. The
**message** explains the problem in ordinary language, without jargon. The
**remediation** specifies what to change.

Where a correct value can be worked out, the finding gives it. A failed IBAN
checksum, for example, reports the check digits that particular account number
actually requires. Where no correct value can be established, the finding says
so rather than guessing.

## Your message is not uploaded

The workspace runs the same engine as the command line, compiled to WebAssembly
and run entirely inside this browser tab. Your message is processed by code
already downloaded to your own device.

You can confirm this independently. Open your browser's network panel, paste a
message, and observe that no request transmits it anywhere.

## Schema validation and your catalogue

Linting and the scheme rule profiles require nothing at all from you. Schema validation is
different, because it needs the schema text itself, and AskISO redistributes no
specification content.

Download the message sets you need from
[iso20022.org](https://www.iso20022.org/), free of charge, then choose the
folder in the Sources panel above. Your browser reads those files locally, so they are never transmitted anywhere either.

Without a catalogue the workspace still lints and still applies the November
2026 requirements. It simply reports that schema validation did not run, rather
than implying your message satisfied one.

## Taking the result with you

The Studio panel exports whatever you have just executed. Findings are available
as JSON, as a SARIF 2.1.0 log for GitHub code scanning, and as an evidence pack
written for a human reader.

The evidence pack records the engine version, the rule profile applied, and
whether schema validation actually ran. That final detail matters whenever the
result is clean, because a clean result without a schema is a much narrower
claim than it looks.
