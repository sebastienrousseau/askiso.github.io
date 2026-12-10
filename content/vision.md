---
name: "AskISO"
short_name: "AskISO"
title: "Vision and mission — why AskISO exists"
description: "Correctness in ISO 20022 should be checkable by anyone, without a licence or a portal. What we are working towards, and how we will know whether it worked."
keywords: "AskISO vision, AskISO mission, ISO 20022 open standards, payment message correctness, ISO 20022 accessibility"
author: "Sebastien Rousseau"
date: "2026-08-26"
news_publication_date: "2026-08-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "yearly"
copyright_year: "2026"
form_origin: "https://askiso.io"
nav_vision: "true"
eyebrow: "Vision and mission"
headline: "Correctness should not be a privilege"
lead: "The standard is free. The ability to tell whether you have followed it should be too."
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

## The problem we are working on

The Registration Authority publishes ISO 20022 free of charge, and anybody can download the schemas. That is genuinely open, and it is not remotely the same thing as being usable.

What the standard does not tell you is whether a particular message will be
accepted. That answer lives above the schema, in market practice guidelines and
scheme rulebooks, and in the accumulated experience of people who have watched
payments fail and worked out why. Institutions large enough to employ those specialists are adequately covered. Everybody else purchases the answer, or guesses.

That particular gap is what this project exists to close.

## Our mission

To make correctness in ISO 20022 checkable by anyone, without a licence, a
portal, or a support contract.

Concretely, that means three commitments. Every verdict cites the rule that produced it, so it can be verified rather than believed. Every check executes on the user's own machine, so using it costs nothing and reveals nothing. And where
correctness cannot be established, the tool says so instead of guessing.

## What we are working towards

**Nobody rejected for a reason they could have known.** The November 2026
address mandate will reject payments that a five-second check would have caught.
The tooling required to prevent that should not be something an institution must procure.

**Diagnostics a non-specialist can act on.** A finding naming a rule, a field and a correction can be handed directly to whoever owns the data. A finding saying merely "invalid" requires a specialist, and specialists are the scarce resource.

**Verification anyone can repeat.** Every claim on this site names the command
that reproduces it. A validator asking to be trusted has misunderstood what it
is for.

**A tool that ages well.** ISO 20022 publishes new versions continually and the
scheme rules change around it. Being derived from the standard rather than from
a snapshot of it is what keeps this useful in five years.

## How we will know

By whether payments stop failing for avoidable reasons, which is not something this project can measure directly. The proxies therefore matter.

Whether an institution can answer "will this be accepted" without buying
anything. Whether a finding gets acted on without being escalated. Whether the
published conformance figures still reproduce. And whether anyone has been
misled by a confident wrong answer — the failure that would matter more than
any of the others.

## What would make us wrong

If the market solves this properly, this project should become unnecessary.
Better tooling from the Registration Authority, or scheme rules published in machine-readable form, would eliminate most of the justification for AskISO existing.

That would be a good outcome. A project that would rather remain necessary than
see the problem solved has started optimising for itself.

## Where to go next

[About us](/about/) covers who maintains this and how it is funded.
[Innovation](/innovation/) covers what is built, what is next, and what will
deliberately never be built.
