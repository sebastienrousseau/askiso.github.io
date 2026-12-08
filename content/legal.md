---
name: "AskISO"
short_name: "AskISO"
title: "Legal, privacy and trade marks"
description: "What AskISO collects, what it does not, the licence it is published under, and its relationship to ISO and SWIFT. No analytics, no cookies, no accounts."
keywords: "AskISO privacy, AskISO legal, ISO 20022 tool privacy policy, AskISO licence, ISO 20022 trade mark"
author: "Sebastien Rousseau"
date: "2026-08-26"
news_publication_date: "2026-08-26"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "yearly"
copyright_year: "2026"
form_origin: "https://askiso.io"
nav_legal: "true"
eyebrow: "Legal"
headline: "What we collect, and what we do not"
lead: "Short, because there is little to say. No analytics, no cookies, no accounts, and no record of the messages you check."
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

## Privacy

### The messages you check

Nothing you validate, lint or convert is transmitted anywhere whatsoever. The engine is WebAssembly executing inside your browser tab, or a binary running on your own machine. There is no AskISO-operated service capable of receiving a payment instruction, and that is a structural property of how the tool is built rather than a policy that could subsequently be revised.

You can confirm this independently. Open your browser's network panel, paste a message, and observe that no request carries it anywhere.

### Schemas you select

Selecting a catalogue folder uses the browser's File System Access API. Your browser reads those files directly and passes their contents to the engine within the same tab. They are never uploaded, and the selection is forgotten when you close the tab unless you explicitly request otherwise.

### The contact form

The one place this site sends anything. When you submit it, the name, email
address, organisation and message you entered are transmitted to
[Formspree](https://formspree.io/legal/privacy-policy/), which forwards them by
email to the maintainer.

That information is used to answer you and for absolutely nothing else. It is never added to a mailing list, sold, or shared with anybody. Ask at any time for correspondence to be deleted
and it will be. Please avoid pasting real account numbers or customer names into it, because the structure of a message is what makes a report useful rather than the values themselves.

### What we do not do

No analytics whatsoever. No tracking pixels, no advertising, and no cookies of any description. No account, no login, and no visitor profile.

The single thing stored in your browser is your light or dark theme choice, kept
in local storage so the site does not flash the wrong colour on your next visit.
It never leaves your device, and clearing site data removes it.

### Hosting

The site is served by Cloudflare, from Workers static assets, and its
logo and images load from cloudcdn.pro. Like any web server, that
infrastructure necessarily processes the IP address of requests in order to
deliver pages. AskISO keeps no request logs of its own and derives nothing
from them.

## Licence

AskISO is published under the Apache License 2.0 or the MIT License, at your
option. Both permit commercial use, modification and redistribution without restriction. The
[full text](https://github.com/sebastienrousseau/askiso/blob/main/LICENSE-APACHE)
sits in the repository.

The software is provided without warranty of any kind, as those licences state.
It is a tool rather than regulatory advice, and a clean result is not an
assurance that a scheme or a correspondent will accept your message. Your own
compliance process remains yours.

## Trade marks

ISO 20022 is a trade mark of the International Organization for Standardization.
SWIFT is a trade mark of the Society for Worldwide Interbank Financial
Telecommunication, which acts as the Registration Authority for the standard.

AskISO is an independent open-source project. It is not endorsed by, affiliated
with, or connected to ISO or SWIFT, and it does not redistribute any ISO 20022
specification content. Those names appear here only to describe what the tool
works with, which is nominative use.

## Reporting a security issue

Not in public. The
[security policy](https://github.com/sebastienrousseau/askiso/blob/main/SECURITY.md)
explains how to report one privately and what happens next.

## Contact

Questions about anything on this page go to the [contact page](/contact/), or
directly to the [issue tracker](https://github.com/sebastienrousseau/askiso/issues)
if they are technical.
