# Stackin for Claude Code

Issue, consult, correct and cancel Brazilian electronic invoices (NF-e for goods, NFS-e for
services) from Claude, through the hosted Stackin MCP server at `https://mcp.stackin.io/mcp`.

The plugin brings seventeen skills: issue an invoice, diagnose a rejection, cancel, correct,
look up a fiscal code or a CNPJ, keep a client registry, read received invoices, manage
webhooks, and see the account, the credit and the notifications.

## Install

```bash
claude plugin marketplace add stackin-io/stackin-mcp-plugin
claude plugin install stackin@stackin
```

There is nothing to configure. Run `/mcp` in the session, authorize in the browser that opens,
and the token is stored for you.

## Use an API key instead

Create a key at [app.stackin.io](https://app.stackin.io) and add the server by hand
(without the skills):

```bash
claude mcp add --transport http stackin https://mcp.stackin.io/mcp \
  --header "Authorization: Bearer YOUR_API_KEY"
```

Replace `YOUR_API_KEY` with your own key. Never commit a real key.

## Links

- Documentation: https://docs.stackin.io/mcp
- Privacy policy: https://app.stackin.io/privacy
- Terms of service: https://app.stackin.io/terms
- Source and issues: https://github.com/stackin-io/stackin-mcp-plugin
- License: MIT
