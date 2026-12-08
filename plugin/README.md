# Stackin for Claude: issue NF-e and NFS-e from the conversation

Issue, consult, correct and cancel Brazilian electronic invoices (**nota fiscal eletrônica**:
NF-e for goods, NFS-e for services) from Claude, through the hosted Stackin MCP server at
`https://mcp.stackin.io/mcp`. The plugin brings seventeen skills on top of fifty-two tools.

## Para empresas e contadores

Sua nota fiscal, até pelo chat. Peça em português, do jeito que você falaria com uma pessoa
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

## Who it is for

- **Companies that issue NF-e or NFS-e** and want to do it by asking, with a confirmation before anything is issued.
- **Accounting firms (escritórios de contabilidade)** that handle several companies and need one connection to reach them all.
- **Developers and integrators** who want Claude to read, issue and reconcile invoices.

## What you can do

**Issue**
- NF-e (goods) and NFS-e (services), checking first that the company is ready and validating the payload before it goes out.
- Issue to a saved client and from the item catalog, so the description, price and fiscal codes come filled in.
- First invoice from the conversation: see what blocks the company, complete its address from the registry, test in homologation, then go to production.

**Consult**
- Find a document, read its status, download the PDF and the authorized XML.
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

A conversation in Claude looks like this (invented data):

```text
You:      Issue an NFS-e of R$ 1.500,00 for consulting to Empresa Exemplo Ltda.

Stackin:  Found the client Empresa Exemplo Ltda (CNPJ 00.000.000/0001-00) and the
          item "Consultoria". Environment: homologation. Please confirm:

            Document   NFS-e
            Client     Empresa Exemplo Ltda
            Service    Consultoria
            Amount     R$ 1.500,00

You:      Confirm.

Stackin:  NFS-e issued in homologation. Number 1042, status authorized.
          Want the PDF?
```

## Install

**Claude Code.** The repository is its own marketplace:

```text
/plugin marketplace add stackin-io/stackin-mcp-plugin
/plugin install stackin@stackin
```

From a terminal, the same two steps are `claude plugin marketplace add stackin-io/stackin-mcp-plugin`
and `claude plugin install stackin@stackin`.

**Claude app.** Open the plugin in the
[Claude plugin directory](https://claude.ai/customize/plugins/id/27280d27-28d7-429d-b714-bbb3745ebc67%40anthropic-plugin-directory?via=directory)
and install it from there.

There is nothing to configure. The first call asks you to sign in: run `/mcp` in a Claude Code
session, authorize in the browser that opens, and the token is stored for you.

## Authentication

**OAuth, with no key at all.** The default. The plugin sends no credential: Claude opens the
Stackin login and keeps the token. The environment (homologation or production) is the one
of the connection you authorized.

**An API key.** Create a key at [app.stackin.io](https://app.stackin.io); it already carries
the environment. Add the server by hand, without the skills:

```bash
claude mcp add --transport http stackin https://mcp.stackin.io/mcp \
  --header "Authorization: Bearer YOUR_API_KEY"
```

Replace `YOUR_API_KEY` with your own key and never commit a real one. `get_account`,
`get_billing` and `notifications` read a person, not a company, so they need the OAuth
connection: an API key is refused for them.

## Skills

| Skill | What it does |
|---|---|
| `issue-invoice` | Picks the right document, checks the company is ready, looks up the client and each item, validates and issues after your confirmation |
| `first-invoice` | Takes a company from "not ready" to its first document: readiness, company data, a test in homologation, then production |
| `consult-invoice` | Finds a document, reads its status, PDF and XML, settles an NFS-e with unknown outcome, counts documents |
| `cancel-invoice` | Cancels an authorized document after confirming, and says when a correction letter is the right tool |
| `diagnose-invoice` | Reads the rejection code, explains it and chooses between reissue and correction |
| `correct-invoice` | Files a correction letter (CC-e) against an authorized NF-e |
| `invalidate-numbering` | Declares an NF-e numbering range that was reserved and never used |
| `received-invoices` | Reads NF-e other companies issued against yours, downloads the XML and answers them |
| `fiscal-lookup` | Resolves an NCM, CFOP or CEST before issuing and simulates IBS/CBS |
| `taxpayer-lookup` | Confirms who a CNPJ belongs to |
| `manage-clients` | Finds, saves and fixes the saved clients |
| `manage-items` | Finds, saves and fixes the catalog of products and services |
| `select-company` | Chooses which company a call acts for when one connection covers several |
| `account-billing` | Reads the plan, usage, credit ledger and packs for sale; never buys credit or changes a plan |
| `notifications` | Reads the inbox, unread first, and marks read only when asked |
| `integrations` | Reads the connected Nuvemshop store's orders and data requests, read only |
| `manage-webhooks` | Registers, changes, removes and checks endpoints that receive document events |

## FAQ

**Do I need a digital certificate in Claude?** No. The certificate is uploaded once at
[app.stackin.io](https://app.stackin.io) and stays on the Stackin server.

**Does it work in production, or only homologation?** Both. The environment is fixed on the
connection you authorized or on the API key; there is nothing to pick per call.

**Can I use the server without this plugin?** Yes, it is a plain MCP server. The plugin adds
the skills and saves you the manual configuration.

## Support and links

- Support: support@stackin.io or https://app.stackin.io/support
- Documentation: https://docs.stackin.io/mcp
- Privacy policy: https://app.stackin.io/privacy
- Terms of service: https://app.stackin.io/terms
- Source and issues: https://github.com/stackin-io/stackin-mcp-plugin

## License

MIT.
