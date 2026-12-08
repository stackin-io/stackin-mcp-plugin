---
name: account-billing
description: Read the person's profile, the account's plan and usage, the credit ledger and the credit packs for sale, and explain them — never buy or change anything.
---

# The account, its plan and its credit

Read-only, and it stays that way: nothing here buys credit, switches a plan or pays an
invoice. Both happen in the dashboard, in the browser, by the person. When they ask for one,
say so and point them there; no tool does it, so never offer to.

## What these tools need

`get_account` and `get_billing` read a **person**, not a company. They need a **connected app
login** — the OAuth connection — and an API key is refused with `user_required`. When that
happens, say the tool needs the connection and not a key; retrying with the same key does not
help.

Each has a scope of its own, shown on the consent screen: **`account:read`** for
`get_account`, **`billing:read`** for `get_billing`. A connection made before they existed is
asked to authorize again the first time one is used. That prompt is expected, not an error:
tell the person to approve it, or to disconnect the `stackin` connector and connect again.

They answer for the account, so they take no `company_id` — see `select-company` for the
tools that do.

## Who is connected

`get_account` with `view`:

- `profile` — the person's name, e-mail and language.
- `account` — the account that is billed and its balance.

## Plan, usage and credit

`get_billing` with `view`:

- `usage` — the plan and how much of it is used, across the whole account.
- `usage_details` — the same by day, the money charged and the next renewal.
- `plans` — the plans the account can switch to. It lists them; it does not switch.
- `credit_transactions` — the credit ledger, one page. `limit` defaults to 20 and `offset`
  walks back; `since` (with a timezone offset), `type` and `filter_company_id` narrow it.
  Absence from one page is not absence from the history — say what you looked at.
- `credit_packs` — the packs for sale. Price and size, to read out; the purchase is the
  person's, in the browser.

`get_usage` is the other reading of the same subject: it answers for the **company** the call
names, and works with an API key too. Use it for "how many received NF-e did this company
use"; use `get_billing` for the account as a whole.

## Reporting

Read the numbers back as they came. Do not project a bill, a balance on a date or a saving
from a different plan: the answer holds the current state and the ledger, nothing more. When
credit is low, say what the account holds and that adding credit is done in the dashboard.

## What not to do

- Do not offer to buy a pack, change a plan or charge anything.
- Do not retry a `user_required` refusal with an API key.
- Do not read a missing scope as a fault: authorizing again fixes it.
