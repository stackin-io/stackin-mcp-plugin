---
name: integrations
description: Read the company's connected Nuvemshop store — its orders and their status, and its personal-data requests. Read only.
---

# The connected store

`get_integrations` reads what the company's connected integrations report. Read only: it does
not connect, change, retry or disconnect a store, and it does not issue anything for an
order. Those happen in the dashboard.

## What it needs

**`integration:read`**, a scope of its own, shown on the consent screen. A connection made
before it existed is asked to authorize again the first time the tool is used: expected, not
an error. Tell the person to approve it, or to disconnect the `stackin` connector and connect
again. It answers for a company, not a person.

When the connection covers several companies, name one with `company_id` or
`company_tax_id` — see `select-company`.

## Order

1. `get_integrations` with `view` `list` — every integration with its order counts. The `id`
   it returns is what the other views take.
2. `get` with that `integration_id` — one integration.
3. `orders` with `integration_id` — its orders, one page. `page` (from 1) and `per_page` (20
   by default, up to 100) walk through them; `status` narrows to one of `received`,
   `pending_payment`, `awaiting_manual`, `pending_fiscal_map`, `pending_tax_id`,
   `pending_address`, `issuing`, `authorized`, `rejected`, `failed` or `cancelled`.
4. `data_requests` with `integration_id` — the store's personal-data requests.

Every view but `list` needs the `integration_id`; take it from `list`, never from the person.

## Reporting

Say the status exactly as the order carries it. The `pending_*` ones name what the order is
still missing (`pending_tax_id`, `pending_address`, `pending_fiscal_map`); do not guess who
has to supply it. For a `rejected` order, `diagnose-invoice` reads the authority's answer.
Absence from one page of orders is not absence from the store: say which page and status you
looked at.

## What not to do

- Do not offer to fix, retry or reissue an order from here; this tool only reads.
- Do not answer a data request on the store's behalf; report what is asked.
