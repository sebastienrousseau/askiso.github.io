---
name: "AskISO"
short_name: "AskISO"
title: "The CBPR+ structured address requirement"
description: "CBPR+ will reject unstructured postal addresses. Swift deferred the November cutover and confirms new timing by December. Check your own messages free."
keywords: "CBPR+ structured address, structured address deferred, ISO 20022 structured address requirement, unstructured address rejected, hybrid address pacs.008, Swift structured address timing, structured address migration"
author: "Sebastien Rousseau"
date: "2026-08-27"
news_publication_date: "2026-08-27"
layout: "deadline"
language: "en-GB"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
form_origin: "https://askiso.io"
nav_deadline: "true"
eyebrow: "CBPR+ · cross-border payments"
headline: "Unstructured addresses stop being accepted"
lead: "An unstructured postal address will be rejected on the network. Not flagged, not downgraded — rejected. Swift deferred the November cutover on 27 August and confirms new timing by December."
countdown_value: "Deferred"
countdown_label: "new timing confirmed by December"
body_heading: "The November 2026 mandate"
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

## Where the timing stands

Swift [deferred every payments change](/news/swift-defers-structured-address-migration/)
in Standards Release 2026 on 27 August 2026, the structured address requirement
among them. There is no replacement date yet. Swift is consulting banks, central
banks, payment market infrastructures, market practice groups and corporates,
and has promised to confirm the timing by December at the latest.

The requirement itself was not withdrawn. The community agreed it in 2023 and it
still stands, so what follows is what it asks for.

## What changes

CBPR+ stands for Cross-Border Payments and Reporting Plus. It is the set of
usage guidelines for ISO 20022 payment messages exchanged over Swift, and it
sits above the standard itself.

The rule applies to everyone sending cross-border payments. That covers banks
and corporates using SWIFT CBPR+, and the main payment market infrastructures.
Wherever an address appears, it must be **hybrid or fully structured**.
Non-compliant messages are rejected outright.

A structured address places each component in its own element: town, post code,
country, street and building number. It replaces the free-text `AdrLine` lines
that MT carried, and that early ISO 20022 messages permitted. A hybrid address keeps
some address lines but requires town name and country to be structured.

This is not the whole of ISO 20022's 2026 change, and the address rule is the
one with a hard rejection behind it.

## Where the industry actually is

| Measure | Figure |
| :--- | :--- |
| Banks not on track when the cutover was still November | **44%** |
| Messages still non-compliant, mid-2026 | **~65%** |
| Customer address records still unstructured, on average | **32%** |
| Institutions reporting core banking gaps for structured addresses | **60%** |

Nearly one institution in ten reports that more than half of its address data is
still non-compliant. The gap is rarely in the payment engine itself. It lies in the customer data
feeding that engine, which is why it takes longer to close than expected.

The 65% is Swift's own count, published in its
[March 2026 milestone notice](https://www.swift.com/news-events/news/iso-20022-milestone-november-2026-unstructured-addresses-be-removed).
The other three figures come from
[RedCompass Labs research](https://www.redcompasslabs.com/iso-20022/), which
surveyed 308 senior payments professionals across Europe and North America and
was [reported in March 2026](https://treasurytoday.com/press-releases/press-release-44-of-banks-behind-on-iso-20022-readiness-for-november-2026/).
All four were measured while the cutover was still November 2026, so read them
as the readiness that prompted the deferral rather than as the position today.

## Which messages the rule does not reach

Swift names six message identifiers as outside the requirement: `admi.024`,
`camt.025`, `camt.052`, `camt.053`, `camt.054` and `camt.060`. Everything else
carrying an agent or a party is in scope, across payments, securities, trade, FX
and funds.

For an agent specifically, giving the BIC alone remains valid. The requirement
bites where a name and address are used in place of one.

## What comes after

| Date | What it brings |
| :--- | :--- |
| November 2025 | Done. Coexistence ended, and cross-border payment instructions moved from MT to ISO 20022. |
| Deferred, timing by December | Structured address mandate. Unstructured addresses rejected. MT101 retirement was in the same release. |
| November 2027 | Exceptions and investigations. MT n95 and n99 give way to camt.110, camt.111, camt.056 and camt.029. |
| November 2028 | Statements, direct debits and charges. MT940, MT942, MT950, MT104, MT107 and MT204 retire. |

Swift's deferral covers the payments changes in Standards Release 2026 only.
The later phases stand as published, and the timeline above follows the CBPR+
roadmap as [RedCompass Labs summarises it](https://www.redcompasslabs.com/insights/what-now-iso-20022-deadlines-in-2026-onwards/).

Treating 2026 as a one-off project is the expensive path. The same data quality
work — structured parties, verifiable identifiers, coded reasons instead of
prose — is what 2027 and 2028 also require.

## Check your own messages

AskISO checks the address rules without needing a schema installed, so this
takes about a minute:

```bash
go install github.com/sebastienrousseau/askiso/cmd/askiso@latest
```

Then point it at a message. This is a real session, replayed — the output below
is what the binary writes, checked against it on every commit:

```console
$ askiso lint payment.xml --profile cbpr-2026
  LINTER   Semantic Business Rule Linter: payment.xml

  ✅ All 2 semantic checks passed with zero issues!
     • IBAN Modulo-97 Checksums : Verified
     • BIC / SWIFT Structure   : Verified
     • ISO 4217 Decimals       : Verified
     • RFC 4122 UUIDv4 UETR    : Verified

    PROFILE   cbpr-2026 — CBPR+ structured address requirements: postal addresses must be hybrid or fully structured. Swift deferred the 14 November 2026 cutover on 27 August 2026 and confirms new timing by December.

  ❌ [CBPR-ADDR-002] the address is fully unstructured (2 address line(s), no structured element)
     at       /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr
     expected hybrid or structured
     fix      Move the town into <TwnNm> and the country into <Ctry>; keep the remainder in at most two <AdrLine> elements.

  ❌ [CBPR-ADDR-001] the address has no country
     at       /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr/Ctry
     expected a <Ctry> element
     fix      Populate <TwnNm> and <Ctry> inside <PstlAdr>.

  ❌ [CBPR-ADDR-001] the address has no town name
     at       /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr/TwnNm
     expected a <TwnNm> element
     fix      Populate <TwnNm> and <Ctry> inside <PstlAdr>.

Error: profile cbpr-2026 found 3 error(s)
```

Run it across a directory to get a count rather than a verdict on one file:

```console
$ askiso batch ./messages --profile cbpr-2026
  BATCH   4 file(s)

  ✅ clean.xml
  ❌ pay-1.xml  pacs.008.001.10
      [CBPR-ADDR-002] the address is fully unstructured (2 address line(s), no structured element)
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr
      [CBPR-ADDR-001] the address has no country
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr/Ctry
      [CBPR-ADDR-001] the address has no town name
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr/TwnNm
      [CBPR-ADDR-002] the address is fully unstructured (3 address line(s), no structured element)
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr
      [CBPR-ADDR-004] 3 address lines; CBPR+ permits at most 2
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/AdrLine
      [CBPR-ADDR-001] the address has no country
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/Ctry
      [CBPR-ADDR-001] the address has no town name
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/TwnNm

  ❌ pay-2.xml  pacs.008.001.10
      [CBPR-ADDR-002] the address is fully unstructured (2 address line(s), no structured element)
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr
      [CBPR-ADDR-001] the address has no country
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr/Ctry
      [CBPR-ADDR-001] the address has no town name
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr/TwnNm
      [CBPR-ADDR-002] the address is fully unstructured (3 address line(s), no structured element)
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr
      [CBPR-ADDR-004] 3 address lines; CBPR+ permits at most 2
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/AdrLine
      [CBPR-ADDR-001] the address has no country
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/Ctry
      [CBPR-ADDR-001] the address has no town name
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/TwnNm

  ❌ pay-3.xml  pacs.008.001.10
      [CBPR-ADDR-002] the address is fully unstructured (2 address line(s), no structured element)
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr
      [CBPR-ADDR-001] the address has no country
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr/Ctry
      [CBPR-ADDR-001] the address has no town name
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr/TwnNm
      [CBPR-ADDR-002] the address is fully unstructured (3 address line(s), no structured element)
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr
      [CBPR-ADDR-004] 3 address lines; CBPR+ permits at most 2
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/AdrLine
      [CBPR-ADDR-001] the address has no country
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/Ctry
      [CBPR-ADDR-001] the address has no town name
         at /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/TwnNm

  1 passed, 3 failed, 21 error(s) total
$ askiso batch ./messages --profile cbpr-2026 --format sarif > findings.sarif
```

The SARIF output feeds GitHub code scanning, or any other tool that reads the
format. Your check can therefore sit in a pipeline rather than in somebody's
terminal.

Nothing is uploaded. AskISO runs locally, which matters when the input is a real
payment instruction.

## The rules behind it

The `cbpr-2026` profile carries five address rules, `CBPR-ADDR-001` through
`CBPR-ADDR-005`. Every diagnostic names the rule, the path and what was expected. It also states
what to do about it, so you can hand it straight to whoever owns the data
instead of interpreting it first.

`--profile cbpr-2027` checks the enhanced-data expectations CBPR+ is moving
towards: purpose codes, legal entity identifiers and structured remittance.
`--profile all` runs everything.

## If you are converting from MT

MT addresses are unstructured by nature — that is what fields 50K and 59 carry.
A message converted from MT will therefore **not** satisfy the mandate until the
addresses are enriched from another source. AskISO says so rather than handing
you a message that looks compliant:

```console
$ askiso translate payment.mt103 --report
  TRANSLATE    MT103 → pacs.008.001.10

  source   payment.mt103
  fields   5 mapped, 3 derived, 2 truncated, 1 unmapped

  ⚠️  :121:  derived
       → /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/PmtId/UETR
       the source carried no UETR; a new one was generated
  ✅ :20:  mapped
       → /Document/FIToFICstmrCdtTrf/GrpHdr/MsgId
  ❌ :23B:  unmapped
       bank operation code has no direct equivalent; carry it as a local
       instrument if the rail defines one
  ✅ :32A:  mapped
       → /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/IntrBkSttlmAmt
  ✅ :50K:  mapped
       → /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr
  ⚠️  :50K (address):  truncated
       → /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Dbtr/PstlAdr/AdrLine
       MT addresses are unstructured; CBPR+ rejects those once the
       deferred structured address requirement takes effect. Populate
       TwnNm and Ctry.
  ⚠️  :52:  derived
       → /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/DbtrAgt
       taken from the message header
  ⚠️  :57:  derived
       → /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/CdtrAgt
       taken from the message header
  ✅ :59:  mapped
       → /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr
  ⚠️  :59 (address):  truncated
       → /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/Cdtr/PstlAdr/AdrLine
       MT addresses are unstructured; CBPR+ rejects those once the
       deferred structured address requirement takes effect. Populate
       TwnNm and Ctry.
  ✅ :71A:  mapped
       → /Document/FIToFICstmrCdtTrf/CdtTrfTxInf/ChrgBr

  ⚠️  this conversion is lossy — review the entries above before relying on it
  → check the CBPR+ address rules:      askiso lint <file> --profile cbpr-2026
```

The fidelity report names every field in the source and what became of it —
mapped, derived, truncated or unmapped. Nothing is dropped silently, which matters most in precisely this case. The
conversion succeeds and the XML is schema-valid. It would still be rejected in
November.

## Remediating at scale

For bulk address remediation there is a separate tool,
[structured-address-fix](https://github.com/sebastienrousseau/structured-address-fix),
which analyses and proposes structured forms for existing records. Remediation is
a data problem rather than a message problem, and it is worth separating the two:
validating tells you the size of the gap, remediation closes it.

---

*AskISO is a developer tool, not regulatory advice. A clean result is not an
assurance that a scheme or correspondent will accept a message. The authoritative
sources are [iso20022.org](https://www.iso20022.org/), your scheme operator, and
Swift's own CBPR+ documentation.*

*Figures above are drawn from published industry readiness reporting in mid-2026;
they describe the industry, not any individual institution.*
