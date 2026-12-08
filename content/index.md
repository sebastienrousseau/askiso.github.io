---
name: "AskISO"
short_name: "AskISO"
theme_color: "#ffffff"
title: "AskISO — ISO 20022 validator and CBPR+ SR2025 workspace"
description: "Validate, lint and convert ISO 20022 and SWIFT MT messages, and check CBPR+ structured address readiness. Free, open source, and nothing is uploaded."
keywords: "ISO 20022, pacs.008, pain.001, camt.053, CBPR+, structured address, SWIFT MT to MX, ISO 20022 validator, ISO 20022 CLI, MT103 converter, November 2026 deadline"
author: "Sebastien Rousseau"
date: "2026-08-25"
layout: "index"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://askiso.io"
news_publication_date: "2026-08-25"
nav_home: "true"
eyebrow: "ISO 20022 · CBPR+ structured addresses"
headline: "Know your ISO 20022 messages will be accepted"
lead: "Paste one. See which rule failed, in which field, and what to change. Nothing is uploaded."
hero_cta1_url: "/workspace/"
hero_cta1_label: "Check a message"
hero_cta2_url: "/deadline/"
hero_cta2_label: "What the address rule requires"
hero_link_url: "/docs/"
hero_link_label: "Developer docs"
spec_line: "CLI · Browser workspace · CI · Language server · MCP server · Apache-2.0 or MIT"
notice_eyebrow: "Deferred · new timing by December"
notice_title: "Unstructured addresses stop being accepted"
notice_lead: "CBPR+ — the cross-border payments and reporting rules that correspondent banks settle under — will require structured or hybrid postal addresses. Swift deferred the November cutover on 27 August and will confirm new timing by December. A message carrying a fully free-text address is still rejected by the receiving institution rather than repaired, which makes this an operations problem before it is a technical one, whatever date it lands on."
notice_cta_url: "/workspace/"
notice_cta_label: "Check a message against the CBPR+ rules"
aud_eyebrow: "Who it is for"
aud_title: "Whichever side of the problem you are on"
aud_lead: "The same engine answers all four, and cites the same rules whichever way you reach it."
aud1_eyebrow: "Operations"
aud1_title: "Payments operations"
aud1_body: "Find out why a message was returned, and what to change. Every finding names the rule and the exact field, in language you can forward to the team that owns it — not a stack trace."
aud1_url: "/workspace/"
aud1_link: "Check a message"
aud2_eyebrow: "Engineering"
aud2_title: "Engineering"
aud2_body: "Validate in CI before a message reaches a counterparty. SARIF output lands in code scanning, a language server puts findings in your editor, and an MCP server lets an AI assistant use the same engine."
aud2_url: "/docs/"
aud2_link: "Read the developer docs"
aud3_eyebrow: "Evidence"
aud3_title: "Compliance and risk"
aud3_body: "Evidence you can attach to a ticket or an audit: findings as SARIF, an evidence pack naming what was checked and what was not, and a published conformance result you can reproduce."
aud3_url: "/conformance/"
aud3_link: "See the evidence"
aud4_eyebrow: "Platforms"
aud4_title: "Fintech and platforms"
aud4_body: "Generate a valid message before the real data exists, convert between SWIFT MT and ISO 20022 with a report of what changed, and look up any of 2,845 definitions without a licence."
aud4_url: "/playground/"
aud4_link: "Build a message"
met_eyebrow: "Measured, not asserted"
met_title: "Every figure comes from a command you can run"
met_lead: "Nothing here is a static badge."
met1_value: "4,746"
met1_title: "of 4,746 agree with libxml2"
met1_body: "The same 1,035 documents accepted and the same 3,711 rejected as the reference implementation, across the whole catalogue. Reproduce it with <code>make differential</code>."
met2_value: "2,845"
met2_title: "message definitions, offline"
met2_body: "Every published ISO 20022 message across 285 message sets, indexed inside the binary. Search and lookup need no download and no network."
met3_value: "0"
met3_title: "bytes of specification content"
met3_body: "No schemas, reports or samples are redistributed. A CI gate fails the build if an <code>.xsd</code>, <code>.pdf</code> or <code>.docx</code> ever reaches this site."
met4_value: "0"
met4_title: "known vulnerabilities"
met4_body: "<code>govulncheck</code> runs on every commit against the dependency graph and the standard library, and fails the build on a finding."
briefing_cta_url: "/workspace/"
briefing_cta_label: "Check a message"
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

AskISO is a free, open-source toolchain for ISO 20022 financial messaging. It
validates, lints and converts payment messages on your own machine, and every
finding names the rule, the field and the fix.

## Start with a single message

Paste a payment message into the [workspace](/workspace/) and see what comes
back. It recognises the format on its own, then validates the message and
explains every result in plain language.

Each finding names three things: the rule that fired, the exact field it points
at, and what you should change. That final part matters most, because a finding
you cannot act on is really just a finding you have to ask somebody about.

Suppose a creditor IBAN fails its checksum. AskISO never stops at "invalid". It
reports that the check digits are incorrect and calculates the appropriate pair
for that account number. It also warns you the account number itself may be the
underlying mistake.

## Look up any message definition

The [message reference](/messages/) covers all 2,845 ISO 20022 definitions,
including every version of pacs.008, pain.001, camt.053 and the rest, arranged
by business area. Each page records which version superseded it and where the
Registration Authority publishes the schema.

There is no account to create and nothing to subscribe to.

## Take the evidence away with you

Findings rarely stay with whoever discovered them. Export yours as JSON, as
SARIF for code scanning, or as a written summary for a ticket or a review.

That pack also records what was **not** checked. Without a schema installed,
"clean" only means that nothing contradicted the message. Those are genuinely
different claims, and the difference deserves to be written down.

## Why the answers can be trusted

**Our validation is checked against somebody else's.** AskISO validates ISO
20022 messages with its own implementation of the schema rules. To demonstrate
that it agrees with the reference, we ran the entire catalogue through libxml2
as well. Both accept the same 1,035 documents and reject the same 3,711, which
is agreement on 4,746 of 4,746. A single command reproduces that result.

**Schema validity is only half the question.** A perfectly valid message can still be refused by a clearing system. AskISO
therefore applies the scheme rules that sit above the schema: CBPR+
requirements, the November 2026 address mandate, enhanced data, and LEI and UETR
correctness.

**Conversion reports its own losses.** MT101, MT103, MT104, MT107, MT202, MT204
and MT940 all convert into their ISO 20022 equivalents and back again. Every conversion includes a fidelity report describing what was mapped,
derived, shortened or lost. Conversion between MT and MX genuinely loses detail,
and concealing that would help nobody.

## Fits wherever you already work

Run it on your own machine as a command line tool. Install it in your editor and
it identifies problems while you type. Add it to your build pipeline and a
malformed message fails there, rather than reaching a correspondent. Connect it
to an AI assistant and that assistant can cite a rule identifier instead of
improvising. Or simply use this website, which runs the identical engine inside
your browser tab.

```bash
go install github.com/sebastienrousseau/askiso/cmd/askiso@latest
askiso lint payment.xml --profile cbpr-2026
```

No account, no API key, and nothing ever leaves your machine. That is the honest
answer to the first question your security team will ask.

## Why we publish no schemas ourselves

The Registration Authority publishes ISO 20022 at
[iso20022.org](https://www.iso20022.org/), free of charge, and we deliberately
do not mirror it. You download whichever message sets you need and point AskISO
at the folder.

That arrangement benefits you directly. Your schemas remain current, and you
validate against the authoritative source instead of a copy of uncertain age.
Search, linting, MT conversion, code lookup and message generation all operate
with no download whatsoever.

## Where AskISO deliberately stops

Some questions have no answer that can be verified, and when we meet one we say
so rather than improvise.

MT940 expects a transaction type code, but sometimes no verified mapping exists
from the ISO 20022 bank transaction code. AskISO writes `NMSC` and tells you
exactly what was lost. Similarly, camt.110 expects a coded investigation type
where MT carries only prose. AskISO uses the proprietary branch and identifies
its source, rather than inventing a code.

Guessing would be straightforward. It would also be wrong occasionally, and you
would have no reliable way to tell which occasions those were. For a payment
instruction, a confident wrong answer costs considerably more than an honest
gap.

The same caution applies to what AskISO itself is. It is a tool rather than
regulatory advice, so a clean result is never a guarantee that a scheme or a
correspondent will accept your message. And it is an independent open-source
project, with no affiliation to ISO or to SWIFT.

## What it costs, and what it will cost

Nothing, and that is a commitment rather than an introductory stage.

There is no paid tier, no account, no API key and no licence server, and no
registration form stands between a visitor and an answer. Because no email
address is ever requested, you can paste a message immediately, and you can
forward this page to a colleague who can do exactly the same without
qualification.

That undertaking extends to the tooling as well as the website. The command
line, the libraries and the servers are distributed under Apache-2.0 or MIT, at
your option, and that arrangement is permanent rather than provisional.

The reasoning deserves stating plainly. AskISO carries no funding and seeks
none; its expenses amount to a domain registration and a maintainer's time. The
present objective is that practitioners who handle these messages professionally
find the tool genuinely useful and recommend it to one another, and introducing
an invoice would obstruct precisely that.

Should an institution eventually require something built exclusively for itself,
that would constitute a separate commercial arrangement, and it would alter
nothing described above.

## Try it with a message of your own

The quickest way to judge any of this is to [check a message](/workspace/) and
read what comes back. Everything runs inside your browser, so nothing is
uploaded, and the whole exercise takes about a minute.
