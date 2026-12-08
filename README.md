<p align="center">
  <img src="assets/logo.png" alt="Stackin" width="120">
</p>

<h1 align="center">Sua nota fiscal. Até pelo chat.</h1>

<p align="center">
  Emita, consulte, corrija e cancele NF-e e NFS-e dentro do Claude, ChatGPT ou Gemini.
  A Stackin confere os dados e só emite depois do seu sim.
</p>

<p align="center">
  <em>Stackin MCP plugin: Brazilian NF-e and NFS-e for Claude, ChatGPT, Gemini CLI, Codex, Cursor and any MCP client.</em>
</p>

<p align="center">
  <a href="https://github.com/stackin-io/stackin-mcp-plugin/blob/master/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-2cb556.svg?style=flat"></a>
  <a href="https://mcp.stackin.io/mcp"><img alt="MCP server" src="https://img.shields.io/badge/MCP-streamable--http-1f7a4d"></a>
  <a href="https://docs.stackin.io/mcp"><img alt="Documentation" src="https://img.shields.io/badge/docs-docs.stackin.io-informational"></a>
  <a href="https://app.stackin.io"><img alt="Get an API key" src="https://img.shields.io/badge/API%20key-app.stackin.io-black"></a>
</p>

---

## Para empresas e contadores

Peça em português, do jeito que você falaria com uma pessoa
do financeiro: *"emita uma NFS-e de R$ 1.500,00 de consultoria para a Empresa Exemplo Ltda"*.
A Stackin confere os dados, mostra o resumo e só emite depois do seu sim.

- **Quem emite nota** (NF-e de produtos, NFS-e de serviços): emita, consulte, baixe o PDF e o XML e cancele sem sair da conversa.
- **Escritórios de contabilidade**: uma conexão pode cobrir várias empresas, cada uma com as suas permissões. Você escolhe a empresa em cada pedido.
- **Rejeição da SEFAZ**: a Stackin lê o código de rejeição, explica em palavras simples qual campo está errado e indica se o caminho é reemitir ou corrigir com carta de correção.
- **Notas recebidas**: veja o que outras empresas emitiram contra o seu CNPJ e faça a manifestação do destinatário.
- **Clientes e itens**: cadastre uma vez, emita pelo cadastro nos meses seguintes.

Comece em homologação, sem valor fiscal, e passe para produção quando estiver tranquilo. O
certificado digital é enviado uma vez em [app.stackin.io](https://app.stackin.io) e fica no
servidor da Stackin. Você pode conectar por login (OAuth) ou por chave de API.

Para conectar, vá direto para [Install](#install). Dúvidas: [docs.stackin.io](https://docs.stackin.io).

## What it is

Stackin is a hosted MCP server with fifty-two tools and seventeen skills for Brazilian fiscal
documents. The model talks to Stackin, and Stackin talks to SEFAZ and to the municipal NFS-e
webservices. No SDK to install, no XML to sign, no certificate in the client.

## Who it is for

- **Companies that issue NF-e or NFS-e** and want to do it by asking, with a confirmation before anything is issued.
- **Accounting firms (escritórios de contabilidade)** that handle several companies and need one connection to reach them all.
- **Developers and integrators** who want an agent to read, issue and reconcile invoices through a standard protocol.

## What you can do

**Issue**
- NF-e (goods) and NFS-e (services), checking first that the company is ready and validating the payload before it goes out.
- Issue to a saved client and from the item catalog, so the description, price and fiscal codes come filled in.
- First invoice from the conversation: see what blocks the company, complete its address from the registry, test in homologation, then go to production.

**Consult**
- Find a document, read its status, download the DANFE / DANFSe PDF and the authorized XML.
- Settle an NFS-e whose outcome is unknown by its DPS id.
- Stats: how many documents, how much billed, whether rejections are rising.

**Diagnose a rejection**
- Read the tax authority's own rejection code, get it explained in plain words with the field at fault, and choose between reissue and correction.

**Cancel and correct**
- Cancel with confirmation before the irreversible step.
- File a correction letter (CC-e) against an authorized NF-e, and declare an unused NF-e numbering range as invalid. Both are NF-e only.

**Received invoices**
- List the NF-e other companies issued against yours, read the detail and full XML, and manifest them.

**Clients and items**
- Find, save, fix, deactivate and reactivate clients and catalog items.

**Webhooks**
- Register, change and remove endpoints, and see whether deliveries arrive.

**Fiscal lookup**
- Resolve an NCM, CFOP or CEST instead of guessing one, get NBS candidates for a service code, simulate IBS/CBS, and confirm who a CNPJ belongs to. A code suggestion is shown to you and only used after you confirm it.

**Account**
- Read the plan, the usage, the credit ledger, notifications and the connected Nuvemshop store (read only). Buying credit stays in the dashboard.

## See it work

The same request in three clients: the model reads the last invoice, shows the data, waits for a
yes and only then issues.

<p align="center">
  <img src="assets/screens/claude.svg" width="900" alt="Claude conversation: the user asks for a new invoice like the last one, Stackin lists the invoices, shows an invoice data card (NFS-e, Empresa Exemplo Ltda, R$ 5,000.00) and, after the user says yes, issues it and offers the DANFSe PDF">
  <br><sub>Claude. Data is invented.</sub>
</p>

<p align="center">
  <img src="assets/screens/chatgpt.svg" width="900" alt="ChatGPT conversation: the same NFS-e flow with Stackin, confirmation card, issued status and the DANFSe PDF">
  <br><sub>ChatGPT. Data is invented.</sub>
</p>

<p align="center">
  <img src="assets/screens/gemini.svg" width="900" alt="Gemini conversation: the same NFS-e flow with Stackin, confirmation card, issued status and the DANFSe PDF">
  <br><sub>Gemini. Data is invented.</sub>
</p>

<details>
<summary>Text version of the conversation</summary>

```text
You:      Issue a new invoice with the same data as the last one that succeeded

Stackin:  [list_invoices] I'll prepare the NFS-e with the same data as the last
          invoice. Confirm the details below?

            Type         NFS-e
            Client       Empresa Exemplo Ltda
            Tax id       00.000.000/0001-00
            Service      Software development
            Amount       R$ 5,000.00
            Environment  Production

You:      Yes, go ahead

Stackin:  [issue_invoice] The invoice was issued.
          NFS-e issued: the tax authority authorized the document.
          DANFSe-000081.pdf
```

</details>

Jump to: [Install](#install) · [Authentication](#authentication-oauth-or-api-key) · [Skills](#skills) · [Repository layout](#what-is-in-this-repository) · [FAQ](#faq)

## Install

| Property | Value |
|---|---|
| Endpoint | `https://mcp.stackin.io/mcp` |
| Transport | `streamable-http` |
| Auth | OAuth 2.1 with PKCE and dynamic client registration, or a static Bearer key |
| Environments | Homologation and production, fixed on the key or on the authorized connection |

Every snippet below takes the same URL. Where a snippet sends a header, the key comes from an
environment variable called `STACKIN_API_KEY`; leave the header out and a client that speaks
MCP OAuth logs you in instead (see [Authentication](#authentication-oauth-or-api-key)). Each
client spells environment interpolation its own way, so copy the snippet for yours.

- [Claude Code](#claude-code)
- [Claude.ai and Claude Desktop](#claudeai-and-claude-desktop)
- [ChatGPT](#chatgpt)
- [Codex](#codex)
- [Cursor](#cursor)
- [VS Code](#vs-code)
- [Windsurf](#windsurf)
- [Zed](#zed)
- [Gemini CLI](#gemini-cli)
- [Goose](#goose)
- [From an API: xAI, OpenAI, Anthropic](#from-an-api-xai-openai-anthropic)
- [Local clients: Open WebUI, LM Studio, LibreChat, AnythingLLM, Jan](#local-clients)
- [Any stdio-only client: mcp-remote](#any-stdio-only-client-mcp-remote)

### Claude Code

The repository is its own marketplace, so the plugin installs straight from GitHub:

```bash
claude plugin marketplace add stackin-io/stackin-mcp-plugin
claude plugin install stackin@stackin
```

The plugin brings the seventeen skills and points Claude Code at `https://mcp.stackin.io/mcp`.
**There is nothing to configure**: the first tool call answers 401 with `WWW-Authenticate`,
and Claude Code follows it — run `/mcp` in the session, authorize in the browser that opens,
and the token is stored for you.

Prefer a static key? Add the server by hand instead of installing the plugin (no skills then):

```bash
claude mcp add --transport http stackin https://mcp.stackin.io/mcp \
  --header "Authorization: Bearer ${STACKIN_API_KEY}"
```

### Claude.ai and Claude Desktop

**Customize → Connectors → + Add → Add custom connector**. Name `Stackin`, URL
`https://mcp.stackin.io/mcp`, then sign in when asked: the connector registers itself, so the
OAuth client fields stay empty. On Team and Enterprise, an Owner adds it under **Organization
settings → Connectors**. A connector added on claude.ai is available in Claude Desktop too.

### ChatGPT

Stackin is published as a ChatGPT app. To add it yourself in developer mode: **chatgpt.com →
Plugins → + → Add custom MCP server**, Server URL `https://mcp.stackin.io/mcp`, authentication
**OAuth**, then create it as a plugin and install it. ChatGPT has no custom-header option, so
OAuth is the only way in. The walkthrough, with video, is at
[docs.stackin.io/mcp](https://docs.stackin.io/mcp).

To submit the plugin to OpenAI, build the package and upload it at
[platform.openai.com/plugins](https://platform.openai.com/plugins):

```bash
python3 scripts/build_chatgpt_zip.py
```

The ZIP lands in `dist/stackin-chatgpt-plugin.zip` (or in the path you pass). It carries the
manifest, `.mcp.json` (the hosted server with OAuth), the assets and the skills, and no
`.app.json`, which OpenAI refuses. `scripts/check_manifests.py` builds and validates it on every
pull request.

### Codex

```bash
codex mcp add stackin --url https://mcp.stackin.io/mcp
```

Codex runs the OAuth login when the server asks for it. With an API key instead, in
`~/.codex/config.toml`:

```toml
[mcp_servers.stackin]
url = "https://mcp.stackin.io/mcp"
bearer_token_env_var = "STACKIN_API_KEY"
```

The plugin (`.codex-plugin/` + `.app.json`) also installs in Codex from
`.agents/plugins/marketplace.json`, with the skills.

### Cursor

Install link (GitHub does not render custom-scheme links as clickable, so paste it in a
browser or put it behind a button on your own page):

```
cursor://anysphere.cursor-deeplink/mcp/install?name=stackin&config=eyJ1cmwiOiJodHRwczovL21jcC5zdGFja2luLmlvL21jcCJ9
```

`config` is the base64 of `{"url":"https://mcp.stackin.io/mcp"}`. By hand, in
`.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (global) — Cursor wants `${env:VAR}`:

```json
{
  "mcpServers": {
    "stackin": {
      "url": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer ${env:STACKIN_API_KEY}" }
    }
  }
}
```

The repository is also a Cursor plugin (`.cursor-plugin/plugin.json`), with the skills.

### VS Code

Install link (Insiders: replace `vscode:` with `vscode-insiders:`):

```
vscode:mcp/install?%7B%22name%22%3A%22stackin%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmcp.stackin.io%2Fmcp%22%7D
```

From a terminal:

```bash
code --add-mcp '{"name":"stackin","type":"http","url":"https://mcp.stackin.io/mcp"}'
```

With an API key, in `.vscode/mcp.json` — VS Code prompts for it and keeps it out of the file:

```json
{
  "inputs": [
    { "type": "promptString", "id": "stackin-key", "description": "Stackin API key", "password": true }
  ],
  "servers": {
    "stackin": {
      "type": "http",
      "url": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer ${input:stackin-key}" }
    }
  }
}
```

### Windsurf

In Windsurf's `mcp_config.json` (open it from **Cascade → MCP servers → View raw config**).
The key is `serverUrl`, not `url`:

```json
{
  "mcpServers": {
    "stackin": {
      "serverUrl": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer ${env:STACKIN_API_KEY}" }
    }
  }
}
```

### Zed

In `settings.json`. Leave `headers` out and Zed runs the OAuth flow:

```json
{
  "context_servers": {
    "stackin": {
      "url": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer <your API key>" }
    }
  }
}
```

### Gemini CLI

The repository is a Gemini CLI extension (`gemini-extension.json`), with the skills:

```bash
gemini extensions install https://github.com/stackin-io/stackin-mcp-plugin
```

Or only the server:

```bash
gemini mcp add --transport http stackin https://mcp.stackin.io/mcp
```

In `settings.json`, `httpUrl` is streamable HTTP (`url` would mean SSE):

```json
{
  "mcpServers": {
    "stackin": {
      "httpUrl": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer $STACKIN_API_KEY" }
    }
  }
}
```

### Goose

Install link:

```
goose://extension?url=https%3A%2F%2Fmcp.stackin.io%2Fmcp&type=streamable_http&id=stackin&name=Stackin&description=Brazilian%20fiscal%20documents%20%28NF-e%20and%20NFS-e%29
```

Or `goose configure` → **Add Extension** → **Remote Extension (Streamable HTTP)** → URL
`https://mcp.stackin.io/mcp`.

### From an API: xAI, OpenAI, Anthropic

These APIs call a remote MCP server on your behalf; send the key as a bearer token.

**xAI** (`POST https://api.x.ai/v1/responses`), in `tools`:

```json
{
  "type": "mcp",
  "server_label": "stackin",
  "server_url": "https://mcp.stackin.io/mcp",
  "authorization": "<your API key>"
}
```

**OpenAI Responses API**, in `tools` (`authorization` is not stored; send it every request):

```json
{
  "type": "mcp",
  "server_label": "stackin",
  "server_url": "https://mcp.stackin.io/mcp",
  "authorization": "<your API key>",
  "require_approval": "always"
}
```

**Anthropic Messages API** (MCP connector), with the header
`anthropic-beta: mcp-client-2025-11-20`:

```json
{
  "mcp_servers": [
    {
      "type": "url",
      "url": "https://mcp.stackin.io/mcp",
      "name": "stackin",
      "authorization_token": "<your API key>"
    }
  ],
  "tools": [{ "type": "mcp_toolset", "mcp_server_name": "stackin" }]
}
```

Issuing is irreversible and legally binding: keep a human approval step in front of
`issue_invoice` and `cancel_invoice` when an API drives the calls.

### Local clients

**Open WebUI** (0.6.31 or later): **Admin Settings → Integrations → External Tool Servers →
+ Add Connection**, type **MCP (Streamable HTTP)**, URL `https://mcp.stackin.io/mcp`, auth
**Bearer** with your key.

**LM Studio**, in `mcp.json`:

```json
{
  "mcpServers": {
    "stackin": {
      "url": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer <your API key>" }
    }
  }
}
```

**LibreChat**, in `librechat.yaml` — `{{STACKIN_API_KEY}}` is asked of each user:

```yaml
mcpServers:
  stackin:
    type: streamable-http
    url: https://mcp.stackin.io/mcp
    headers:
      Authorization: "Bearer {{STACKIN_API_KEY}}"
    customUserVars:
      STACKIN_API_KEY:
        title: Stackin API key
        description: Generate one at app.stackin.io
        sensitive: true
```

**AnythingLLM**, in `<storage>/plugins/anythingllm_mcp_servers.json`. `type` is required:
without it AnythingLLM assumes SSE.

```json
{
  "mcpServers": {
    "stackin": {
      "type": "streamable",
      "url": "https://mcp.stackin.io/mcp",
      "headers": { "Authorization": "Bearer <your API key>" }
    }
  }
}
```

**Jan** documents only local (command) servers: use the `mcp-remote` bridge below as the
command.

### Any stdio-only client: mcp-remote

A client that only launches local servers reaches the hosted one through
[`mcp-remote`](https://github.com/geelen/mcp-remote). Keep the header argument free of spaces
— some clients split arguments on them — and put the space inside the variable:

```json
{
  "mcpServers": {
    "stackin": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://mcp.stackin.io/mcp", "--header", "Authorization:${AUTH}"],
      "env": { "AUTH": "Bearer <your API key>" }
    }
  }
}
```

Without `--header`, `mcp-remote` runs the OAuth flow in a browser itself.

## Authentication: OAuth or API key

Two ways in, and they behave differently.

**An API key.** Generate one at [app.stackin.io](https://app.stackin.io); it already carries
the environment, so there is nothing to choose in the client. Send it as
`Authorization: Bearer <key>`.

**OAuth, with no key at all.** Leave the header out: a tool call answers 401 with
`WWW-Authenticate` pointing at `/.well-known/oauth-protected-resource`, which is what makes
Claude Code offer to log in when you run `/mcp`. The server supports dynamic client
registration (`/oauth/register`), so a client that registers itself gets a `client_id` without
anyone being asked. Cursor can also hold static client credentials under an `auth` key instead
of registering dynamically.

**What a connection is asked to allow.** The consent screen lists the scopes. Four of them
cover the account and the store: `account:read`, `billing:read`, `notifications` and
`integration:read`. `get_account`, `get_billing` and `notifications` read a person, not a
company, so they need the OAuth connection: an API key is refused with `user_required`.
`get_integrations` needs `integration:read`. A connection made before these scopes existed is
asked to reconnect the first time one of the tools is used.

The browser leg has been completed from ChatGPT and from Claude Code (the plugin's
`.mcp.json` carries no header, so every call it makes runs on an OAuth token). If a client
stops midway, look at the `redirect_uri` it uses: `/oauth/authorize` only accepts a URI the
client registered.

## Skills

A skill exists only where the order of operations, or a fiscal rule, adds something a tool
description cannot carry on its own.

| Skill | What it carries |
|---|---|
| `issue-invoice` | Which document the situation needs, checking the company is ready, looking the recipient up in the client registry and each line in the catalog, and validating before issuing |
| `first-invoice` | From "not ready" to the first real document: readiness once, completing the company with `update_company`, reading the NFS-e profile, the document counters, the reference tables and a CEP first, a test in homologation, then production |
| `consult-invoice` | Finding a document, which identifier each operation takes, settling an `OUTCOME_UNKNOWN` NFS-e by its DPS id, reading the authorized XML with `get_invoice_xml`, and counting with `invoice_stats` |
| `cancel-invoice` | Confirming before an irreversible act, and when a correction letter is the right tool instead |
| `diagnose-invoice` | Reading the tax authority's own rejection code, `explain_rejection`, and choosing between reissue and correction |
| `correct-invoice` | Filing a correction letter against an authorized NF-e, and what a CC-e may not change |
| `invalidate-numbering` | Checking what was already declared, then declaring an NF-e range reserved and never used |
| `received-invoices` | Reading documents other companies issued against this one, downloading their full XML, reading their stats, detail and PDF with `get_received_invoice`, and answering them |
| `fiscal-lookup` | Resolving an NCM, CFOP or CEST before issuing, and treating a `classify_item` suggestion as one, and simulating IBS/CBS with `calculate_ibs_cbs` |
| `taxpayer-lookup` | Confirming who a tax id belongs to, and why a 404 is not an invalid CNPJ |
| `manage-clients` | Finding, saving and fixing the company's saved clients, and why a duplicate is refused |
| `manage-items` | Finding, saving and fixing the company's catalog of products and services, and issuing from it with `item_id` |
| `select-company` | Choosing which company a call acts for when one connection covers several, and seeing the apps connected to it |
| `account-billing` | Reading the person's profile, the account's plan and usage, the credit ledger and the packs for sale; never buying credit or changing a plan |
| `notifications` | Reading the inbox, unread first, and marking read only when asked |
| `integrations` | Reading the connected Nuvemshop store's orders by status and its data requests, read only |
| `manage-webhooks` | Registering an endpoint once, never echoing its secret, changing its events in place with `update_webhook`, removing one, and reading its deliveries |

## What is in this repository

This repository is the **distribution layer**: the manifests, the skills and the assets. The
server itself lives at `https://mcp.stackin.io/mcp` and speaks the Model Context Protocol.

| Path | What it is |
|---|---|
| `.codex-plugin/plugin.json` | Plugin identity, version, category, legal links |
| `.mcp.chatgpt.json` | The hosted MCP server with OAuth, shipped inside the ChatGPT ZIP as `.mcp.json` |
| `.app.json` | Maps the plugin to the registered MCP connection |
| `.agents/plugins/marketplace.json` | Local marketplace, for installing before publishing |
| `plugin/.claude-plugin/plugin.json` | Plugin identity for Claude Code, with the icon next to it |
| `.claude-plugin/marketplace.json` | This repository as a marketplace Claude Code can add; its plugin source is `./plugin` |
| `plugin/.mcp.json` | The hosted MCP server, for Claude Code |
| `plugin/` | Everything Claude Code installs, and the folder to submit to the Claude plugin directory |
| `.cursor-plugin/plugin.json` | Plugin identity for Cursor |
| `mcp.json` | The hosted MCP server, in Cursor's format |
| `gemini-extension.json` | Gemini CLI extension: the hosted server and `GEMINI.md` as context |
| `GEMINI.md` | The skills and the rules every call follows, for Gemini CLI |
| `server.json` | The MCP Registry entry |
| `plugin/skills/` | The seventeen workflows that need more than a tool description (`skills/` at the root is a symlink for Gemini CLI) |
| `assets/` | Icon and logo |
| `scripts/` | `check_skills.py` (skills against the live server), `check_manifests.py` (every manifest, the app id, one version, the ChatGPT ZIP), `build_chatgpt_zip.py` (the ChatGPT submission ZIP) |

## One plugin, five clients

Each ecosystem looks in its own place, and each one fails silently when its file is missing
or wrong:

| Client | Looks for | What it reads |
|---|---|---|
| ChatGPT / Codex | `.codex-plugin/plugin.json` + `.app.json` | the app id and the hosted MCP |
| Codex marketplace | `.agents/plugins/marketplace.json` | this repo as a source |
| Claude Code | `.claude-plugin/marketplace.json`, `plugin/.claude-plugin/plugin.json`, `plugin/.mcp.json` | the skills and `https://mcp.stackin.io/mcp` |
| Cursor | `.cursor-plugin/plugin.json`, `mcp.json` | the skills and the server, in Cursor's format |
| Gemini CLI | `gemini-extension.json`, `GEMINI.md` | the server (`httpUrl`), the context file and `skills/` (a symlink to `plugin/skills/`) |

Adding the folder to Claude Code failed with *"No marketplace manifest found …
(expected .cursor-plugin/marketplace.json or .claude-plugin/marketplace.json)"* until the
Claude row existed. The skills are shared: every manifest points at `plugin/skills/`, so a skill
written once is read by every client. `scripts/check_manifests.py` runs in CI and fails on an
empty app id, a logo that does not exist, or manifests that disagree on the version.

## MCP Registry

`server.json` describes the hosted server for the
[official MCP Registry](https://registry.modelcontextprotocol.io) as a remote entry —
`io.github.stackin-io/stackin`, `streamable-http`, no package to install.

Publishing is automated: pushing a `v*` tag runs `.github/workflows/publish-mcp.yml`, which
stamps the version from the tag, authenticates with **GitHub OIDC** (no stored token — the
workflow's own identity is what grants the `io.github.stackin-io/*` namespace) and publishes.

```bash
git tag v1.0.0 && git push origin v1.0.0
```

The registry lists the *public* repository, which is why the entry lives here and not beside
the server's own source.

## FAQ

**Do I need a digital certificate (A1/A3) in the client?** No. The certificate is uploaded
once at [app.stackin.io](https://app.stackin.io) and stays server-side.

**Does it work in production, or only homologation?** Both. The environment is fixed on the
API key, or on the connection you authorized over OAuth — there is nothing to pick per call.

**Which municipalities are supported for NFS-e?** The ones Stackin covers; consult
[docs.stackin.io](https://docs.stackin.io). NF-e is nationwide through SEFAZ.

**Can I use the server without this plugin?** Yes — it is a plain MCP server. The plugin only
adds the skills and saves you the manual configuration.

**Is it free?** Issuing consumes credits from your Stackin account. Consulting and cancelling
do not. Received NF-e are included up to 50 a month; past that, each new one costs R$ 0,05
of credit (`get_usage` shows where the account stands).

**The code lookups answered 403 and now they do not. What changed?** Until 2026-09-10
those four routes carried no OAuth scope, so an authorized app was refused whatever it had
been granted. They now need `invoice:read`, which every connection already holds — a
connection made before that date works without being remade.

**A CNPJ I know is valid comes back 404 from `lookup_taxpayer`. Is it wrong?** Probably not.
That registry reloads monthly from the Receita Federal's dump, so a company registered in
the last few weeks is not in it yet. It is not a validity check, and nothing should block an
invoice over it.

## Maintainer notes

**README screens.** `assets/screens/*.svg` and `mocks/*.html` are generated: edit
`mocks/build_mock_svgs.py` and run `python3 mocks/build_mock_svgs.py`. It checks that each SVG
parses, carries no script or external reference, stays under 60 KB and fits its thread above
the composer.

The `claude-plugin` branch is generated from `plugin/` on every push to master and is what the
Claude directory tracks. Never edit it by hand.

The app id in `.app.json` was filled on 2026-09-06, once `mcp.stackin.io` was registered in
OpenAI Developer Mode and a real connector completed the OAuth authorisation.

**The id was empty from 2026-09-08 to 2026-11-20.** Reshaping `apps` from a list into the
object Codex reads (`{"apps": {"stackin": {"id": "asdk_app_…", "category": "…"}}}`, parsed by
`codex-rs/connectors/src/plugin_config.rs`) left `id` as `""`, and Codex drops an app with an
empty id with only a log warning. `check_manifests.py` now fails the build on it.

**A stale tool list was fixed by creating a new app, not by rescanning.** The first app
(`asdk_app_6a9d458d…`) had been scanned before the NFS-e restriction and kept advertising the
old surface. `.app.json` names the second one; if a third is ever created, this file is
the thing to update, and nothing warns you when it is wrong.

**NF-e came back on 2026-09-07, in two steps.** First `document_type` widened to accept `nfe`
on the existing eight tools — a change the count could not reveal. Then the four NF-e-only
operations came back: `correct_invoice`, `invalidate_numbering`, `list_received_invoices` and
`manifest_received_invoice`. **Twelve tools then**, seven skills.

**The four lookup tools landed on 2026-09-10**: `lookup_fiscal_code`,
`search_fiscal_codes`, `list_fiscal_kinds` and `lookup_taxpayer`, with the
`fiscal-lookup` and `taxpayer-lookup` skills. **Sixteen tools then**, nine skills. They shipped refusing every OAuth
token, because their routes carried no scope at all; `invoice:read` was granted to them on
the same day, so nothing has to be reconnected.

**Several companies on one connection, 2026-11-16** (server v0.3.0). A connection authorized through the
consent screen may cover more than one company. `list_authorized_companies` lists them with
their permissions, and every tool that touches a company's documents takes `company_id` or
`company_tax_id`; a connection with a single company needs neither. The plugin only caught up
with it a day later, with the `select-company` skill.

**The client registry landed on 2026-11-17** (server v0.6.0): `list_clients`, `get_client`
and `save_client`, and `issue_invoice` taking `client_id` and `update_client`. A new
recipient is saved as a client after a successful issuance. **Twenty tools now**, eleven
skills — `manage-clients` and `select-company` are the two new ones, and `issue-invoice` now
looks the recipient up before typing it.

**Usage, received sync and client lifecycle landed on 2026-11-18** (server v0.8.0):
`get_usage` (plan, invoices and received NF-e used, credit left), `sync_received_invoices`
(asks the SEFAZ now; one-hour wait after catching up), `deactivate_client` and
`reactivate_client`, and `list_invoices` filtering by `external_reference`.
`list_clients` takes `inactive` instead of `include_inactive`. **Twenty-four tools now.**

**Ten more on 2026-11-20** (server v0.9.0): `explain_rejection`, `classify_item`,
`get_company_readiness`, `invoice_stats`, `search_cities`, `list_invalidations`,
`list_webhooks`, `create_webhook`, `delete_webhook` and `list_webhook_deliveries`, and
`issue_invoice` taking `discount`, `issued_at` and `contingency`. The webhook tools need
`webhook:manage`, a step-up scope the client asks for on first use rather than at connect.
**Thirty-four tools now**, twelve skills — `manage-webhooks` is the new one.

**`update_company`, stackin-mcp#45.** A user who works only in the conversation could not
finish the company setup: readiness said `address` was missing, nothing could write it, and
the model asked again nine times in twelve minutes. `update_company` writes the company's own
address (read from `lookup_taxpayer` and confirmed by the person first) and, when the person
states them, its fiscal fields, under the new `company:write` scope — a connection made before
it is told to reconnect Stackin to allow company settings. `get_company_readiness` now names
the fields per document type and the dashboard `fix_url`. **Thirty-five tools now**, thirteen
skills — `first-invoice` is the new one.

**The items catalog, stackin-api#642** (live). `list_items`, `get_item`,
`save_item`, `deactivate_item` and `reactivate_item`, and `issue_invoice` taking `item_id` on
each line: the catalog fills the description, the price and the fiscal codes the line leaves
out. Saving without an id is an upsert by `external_reference`, else `code`. **Forty tools
now**, fourteen skills — `manage-items` is the new one.

**The IBS/CBS simulation, stackin-mcp v0.12.0.** `calculate_ibs_cbs` simulates IBS/CBS per
item and in total, read-only, under `invoice:read`, and is covered by `fiscal-lookup`.
**Forty-one tools now**, fourteen skills.

**Received XML, DPS consult and the real validation, stackin-api v0.46.0.**
`get_received_invoice_xml` downloads a received NF-e's `procNFe` once the full document has
arrived; `consult_invoice` takes a `dps_id` to settle an NFS-e `OUTCOME_UNKNOWN`;
`validate_invoice_payload` runs the API's own pre-authority rules; `create_webhook` takes
`received_invoice.stored` and `received_invoice.full_document`. **Forty-two tools now**,
fourteen skills.

**The NFS-e DPS fields, stackin-api v0.55.0 and stackin-mcp v0.18.0.** `issue_invoice` and
`validate_invoice_payload` take the `nfse` group, the line's `nbs`, `conditional_discount`,
`municipal_service_code` and `internal_code`, the recipient's municipal registration,
complement and abroad fields; an NFS-e carries one line and an MEI cannot send the fields the
API refuses with `*_NOT_FOR_MEI`. `suggest_nbs` lists the NBS candidates for a service code,
covered by `fiscal-lookup`. **Forty-three tools now**, fourteen skills.

**The dashboard reads, stackin-mcp v0.23.0.** `get_invoice_xml`, `get_received_invoice`,
`get_company_info`, `get_reference_data`, `get_integrations`, `get_account`, `get_billing` and
`notifications`, with the `account:read`, `billing:read`, `notifications` and `integration:read`
scopes. The skills `account-billing`, `notifications` and `integrations` are new; `consult-invoice`,
`received-invoices`, `first-invoice` and `select-company` grew. **Fifty-two tools now**,
seventeen skills.

**The connector caches the tool list from the moment it was scanned.** The app was authorized
at 10:48 on 2026-09-06 and the NFS-e restriction went live at 12:00, so ChatGPT kept
advertising eleven tools — including three the server no longer has. Publishing a new plugin
version and running **Scan Tools** is what refreshes it; the fix is not on the server, which
was already correct. Check the count before testing anything: the server is the truth, and
`scripts/check_skills.py` reads it live.

**Read the identifier off the connector page, not out of the URL.** The address is
`chatgpt.com/plugins/plugin_asdk_app_…`, and `plugin_` there is part of the route, not of the
id. The page's own "App ID" field is the value that belongs here — `asdk_app_…`. Getting that
wrong is silent: nothing validates it until a submission fails.

## License

MIT — see [LICENSE](LICENSE).
