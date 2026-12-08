---
name: "AskISO"
short_name: "AskISO"
title: "About AskISO — who builds it and why"
description: "AskISO is an independent open-source project for ISO 20022 messaging. Who maintains it, what it will and will not do, and how it is funded."
keywords: "about AskISO, ISO 20022 open source, independent ISO 20022 tooling, AskISO maintainer"
author: "Sebastien Rousseau"
date: "2026-08-26"
news_publication_date: "2026-08-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
copyright_year: "2026"
form_origin: "https://askiso.io"
nav_about: "true"
eyebrow: "About us"
headline: "An independent project, deliberately"
lead: "No vendor, no licence server, and no commercial interest in what your messages contain."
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

## What AskISO is

An open-source toolchain for ISO 20022 messaging: validation, linting, scheme rule evaluation, and conversion between SWIFT MT and ISO 20022. It operates on your machine, in your pipeline, in your editor, or inside a browser tab.

It is maintained by [Sebastien Rousseau](https://sebastienrousseau.com/), who
has spent his career in payments engineering. Contributions arrive through the
public repository, and the discussion that produced any decision is visible
there alongside the code.

## Why it is independent

Payment message validation is a position of considerable trust. A tool declaring a message acceptable must have no reason to prefer that answer, and a tool that observes your messages must be one you can independently audit.

AskISO resolves both structurally rather than by promise. It is open source, so every verdict can be inspected. It executes locally, so no service of ours ever receives a payment instruction. And it redistributes no specification content,
so it competes with nobody selling access to the standard.

## Our mission

To make correctness in ISO 20022 checkable by anyone, without a licence, a
portal, or a support contract.

The standard is published free of charge. The knowledge required to use it
correctly is not, and that gap is what this project exists to close.
[Vision and mission](/vision/) sets out what we are working towards and how we
would know whether it worked.

## What we will not do

**We will not guess.** Where no verifiable mapping exists, AskISO reports that rather than inventing one. A confident incorrect answer about a payment costs considerably more than an honest gap.

**We will not host your messages.** There is no upload, no account, and no
telemetry. This is a structural decision, not a policy that could later change.

**We will not redistribute the standard.** The Registration Authority publishes
it free of charge, and mirroring it would put a copy of unknown age between you
and the source of truth.

## How it is funded

It is not funded. There is no company, no investment, and no paid tier. The costs amount to a domain registration and a maintainer's time.

That arrangement is deliberate rather than temporary. The immediate objective is adoption by the practitioners who handle these messages daily, and an invoice would obstruct precisely that.

That is worth stating plainly, because it sets expectations correctly. Replies
come from a person rather than a support desk, usually within a few days.
Roadmap decisions are made in public. Nothing here is underwritten by a
commercial guarantee, and the licence says so in the usual terms.

## What it is not

AskISO is a tool, not regulatory advice. A clean result is not an assurance
that a scheme or a correspondent will accept your message, and nothing here
substitutes for your own compliance process.

It is also unaffiliated with ISO and with SWIFT. ISO 20022 is a trade mark of
ISO; SWIFT is the Registration Authority for the standard. Neither endorses
this project.

## Getting in touch

The [issue tracker](https://github.com/sebastienrousseau/askiso/issues) is the
public record of reported problems. For anything else, including a message
AskISO handles incorrectly, use the [contact page](/contact/).
