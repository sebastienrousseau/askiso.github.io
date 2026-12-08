---
name: "AskISO"
short_name: "AskISO"
title: "Connecting the ISO 20022 MCP servers"
description: "Add the ISO 20022 MCP servers to Claude Code, Claude Desktop or any MCP client in one step, then make your first validated message from a prompt."
keywords: "claude mcp add, Claude Desktop MCP config, ISO 20022 MCP setup, uvx iso20022-mcp, MCP stdio server"
author: "Sebastien Rousseau"
date: "2026-08-28"
news_publication_date: "2026-08-28"
layout: "page"
language: "en-GB"
schema: "page"
changefreq: "monthly"
copyright_year: "2026"
form_origin: "https://askiso.io"
eyebrow: "Agents · setup"
headline: "One configuration block"
lead: "Every MCP client wants the same three things: a command, its arguments, and stdio. Here they are for the clients people actually use, and the first prompt worth trying."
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

## Before you start

Python 3.10 or later, and [uv](https://docs.astral.sh/uv/), which on macOS is
installed with `brew install uv`. Once uv is present, `uvx` executes the gateway
without installing anything permanently, which is the quickest way to establish
whether the suite is worth adopting.

## Claude Code

One command:

```bash
claude mcp add iso20022 -- uvx --from "iso20022-mcp[all]" iso20022-mcp
```

## Claude Desktop

Add this to `claude_desktop_config.json` and restart:

```json
{
  "mcpServers": {
    "iso20022": {
      "command": "uvx",
      "args": ["--from", "iso20022-mcp[all]", "iso20022-mcp"]
    }
  }
}
```

The tools appear beneath the tools icon after restarting, and Claude requests
confirmation before each call, so every individual step remains approved by you.

## Any other client

Command `uvx`, arguments `--from "iso20022-mcp[all]" iso20022-mcp`, transport
stdio. That constitutes the entire contract, and it is everything any MCP client
requires.

If you installed with `pip install "iso20022-mcp[all]"` rather than running it
through uvx, the command is simply `iso20022-mcp` with no arguments.

## Installing less than everything

The `[all]` extra installs every family. A more economical installation names
only the families you actually require:

```bash
pip install "iso20022-mcp[pain,pacs]"
```

The gateway maintains a light core and loads families as extras, so an agent
concerned only with initiating payments never carries the statement or securities
machinery alongside it.

## The first prompt

Begin with something you can verify by inspection:

> Generate a pain.001 paying ACME Ltd 4,200 EUR from my account
> GB29NWBK60161331926819, then validate it.

The assistant identifies the appropriate message, generates it, and validates it
against the schema before displaying anything. Where the IBAN is incorrect it
says so, naming the rule responsible rather than merely the field.

A second prompt worth attempting, because it addresses the requirement most
institutions actually have:

> Check whether the addresses in this pacs.008 meet the CBPR+ structured
> address rule, and show me the compliant version.

## What runs where

Everything executes on your own machine. The servers read the files you direct
them towards and return their answers over stdio; there is no intermediary
AskISO service and no account to create.

Schema validation requires the schemas themselves, which are not redistributed
here. Download the message sets you need from
[iso20022.org](https://www.iso20022.org/), free of charge, and direct the tools
at the folder containing them.

## Next

- [The thirteen servers](/mcp/) — what each one does, grouped by job
- [Recipes](/mcp/recipes/) — four flows an agent runs end to end
- [Frequently asked questions](/faq/) — the short answers
