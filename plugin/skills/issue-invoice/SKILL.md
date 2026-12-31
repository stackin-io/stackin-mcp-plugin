---
name: issue-invoice
description: Issue a Brazilian fiscal document — an NF-e for goods or an NFS-e for services — checking the data before it reaches the tax authority.
---

# Issuing a fiscal document

A document issued in **production** is legally binding and consumes a credit. One issued in
**homologation** is a test with no fiscal value and costs nothing — the environment is fixed
on the credential, not chosen per call, so check which one the connection is on before
telling anyone their invoice is real. Confirm the data with the person whenever you inferred
any field.

## Which document

- **NF-e** — goods. Needs, per item, an **NCM** and a **CFOP** (4 digits starting with 1, 2,
  3, 5, 6 or 7), and the recipient's full address including the **IBGE city code**. The NCM
  is 8 digits; a 2-digit chapter is accepted where the classification really is at that
  level, and is not a shortcut for not knowing the rest.
- **NFS-e** — services. Needs none of that: description, price, the client's name and their
  taxpayer ID are enough, and the recipient's address is optional. Each item also carries a
  **service_code** (the LC 116/2003 item and subitem numbers); leaving it out falls back to the company's
  fiscal profile, so send it only when this service differs from what that profile issues.
  Two more are NFS-e only: `discount` for an unconditional discount (on NFS-e lines only), and
  `tax_retained` when the ISSQN is withheld by the buyer.

An NFS-e carries **one line**: more is refused with `NFSE_SINGLE_ITEM`. Beyond that it
takes, only when the person gave them:

- **On the line** — `nbs` (see `fiscal-lookup`: `suggest_nbs` lists candidates, the person
  picks), `conditional_discount`, `municipal_service_code` (cTribMun, three digits) and
  `internal_code`.
- **On the recipient** — `recipient_municipal_registration`, the address `complement`,
  and for a recipient abroad `country_iso2`, `postal_code`, `province` plus `foreign_id` or
  `foreign_id_missing_reason`.
- **The `nfse` group** — `competence_date`, `service_city_code`, `iss`, `federal`,
  `deductions`, `approximate_taxes`, `substitution`, `construction`, `event`, `references`,
  `provider` (`caepf`, `phone`, `email`), `recipient_caepf`, `intermediary`, `foreign_trade`.
  Its full shape is the `nfse` schema resource.

An **MEI** cannot send `federal`, `deductions`, the ISS `rate` or `municipal_benefit`,
the approximate taxes `simples_percent` or a `municipal_service_code`: the API refuses with the
matching `*_NOT_FOR_MEI` code. Do not drop the field to make it pass without telling the
person. The result's `warnings` (`APPROXIMATE_TAXES_MISSING`, `IBS_CBS_RECOMMENDED` and the
other `*_RECOMMENDED`) go back to the person as they come.

Asking which one is cheaper than issuing the wrong one. A service invoiced as NF-e is not a
formatting mistake, it is the wrong fiscal document.

## The recipient

Look the recipient up with **`list_clients`** before typing one. It searches the company's
saved clients by part of the name or by CNPJ, most recently used first. When the client
is there, pass its id as **`client_id`**: the registry fills the name, the document and the
address, and `client_name` and `tax_id` become optional. A recipient retyped every month is
typed differently every month; the saved one is the same each time.

- **One match** — read the name and the document back, then use its id.
- **Several** — ask which one. Two clients with similar names are two different taxpayers.
- **None, and the recipient is a company** — send `client_name` and `tax_id` with its CNPJ.
  A new recipient is saved as a client after a successful issuance, so the next invoice
  finds it.
- **None, and the recipient is a person** — never ask for a CPF in the chat; `tax_id` takes
  a CNPJ only. Ask the person to save the client in the Stackin dashboard,
  then look it up again with `list_clients` and use its `client_id`.

Anything sent alongside `client_id` overrides the saved data for this document only. Set
**`update_client: true`** when the person says the client itself changed — a new address, a
new email — so the registry keeps the correction. Do not set it for a one-off difference.

`list_clients` shows active clients only; a client that is not found may be deactivated —
`list_clients` with `inactive` set shows those, and `reactivate_client` brings one back. Saving or fixing a client without issuing anything is the
`manage-clients` skill.

## What a line is worth

Each item takes **`unit_price`** — the price of one unit — or **`amount`** — the line's gross
total, before discount and freight. `quantity` defaults to 1, so for a single unit the two are
the same number.

Send whichever the person actually said. "R$ 120 each, two of them" is
`quantity: 2, unit_price: 120`; "R$ 240 the line" is `amount: 240`. Sending both asserts they
agree, and a mismatch is refused with `ITEM_TOTAL_MISMATCH` naming the line and both numbers —
that refusal is the point, so do not "fix" it by dropping one of the two.

Never multiply or divide to fill the other field. A rounded third of a price is a different
document from the one the person described.

## The lines

Look a product or service up with **`list_items`** before typing it. When it is in the
company's catalog, put its id on the line as **`item_id`**: the description, the price and the
fiscal codes (NCM, CFOP, CEST, GTIN, the tax situation, the service code) come from the
catalog, and what the line sends itself wins. Send only `item_id` and the `quantity`, then
`amount` or `unit_price` only when this document's price differs.

- **One match** — read the description and the price back, then use its id.
- **Several** — ask which one. Two similar products are two different codes.
- **None** — type the line as before; classify the NCM with `fiscal-lookup`, never guess it.

An item with no `ncm` and `cfop` still fails on an NF-e, with the same message as a typed
line. A service on an NF-e, or a product on an NFS-e, is refused (`ITEM_KIND_MISMATCH`), and
so is a deactivated item (`ITEM_INACTIVE`). A tax situation that carries an amount needs the
line's own `tax` (`ITEM_TAX_REQUIRED`), and one that does not fit the company's tax regime or
an export operation is refused before it reaches the SEFAZ (`ITEM_TAX_REGIME_MISMATCH`). Saving or fixing an item without issuing anything is
the `manage-items` skill.

## Before a company's first document

`get_company_readiness` answers whether the company can issue right now. When `ready` is
false, `missing` names the cause — `certificate`, `certificate_expired`,
`certificate_unreadable`, `address`, `state_registration`, `plan` — and `by_document_type`
names the fields at fault per document type. Do not issue anyway: that only spends an attempt
on a refusal. An `address` or `state_registration` is completed here with `update_company`,
after the person confirms it; the rest only in the dashboard, at `fix_url`. The whole path —
readiness, completing the company, a test in homologation, then production — is the
`first-invoice` skill.

Ask it once, and again only when something changed or issuing fails for a reason that is not
the document's — never in a loop. It also gives the certificate's expiry, the tax regime
(CRT), the state and the default série per document type.

## The city

Issuing resolves the IBGE `city_code` from the city and state by itself. Use `search_cities`
only when a name matches more than one municipality, or when the API answered
`CITY_NOT_FOUND`: it returns up to 20 with code, name and state. When more than one fits, ask
which — never pick the first.

## Optional fields, only when asked

- **`discount`** — a discount on the whole document, in BRL. The API spreads it over the
  lines in proportion to each line's amount; a per-line discount goes on the item instead.
- **`issued_at`** — the emission date-time, ISO 8601 **with a timezone offset**
  (`2026-11-15T09:30:00-03:00`); without one it is refused. Omitted means now. Send it only
  when the person asks for another date: an NF-e takes at most 30 days back and 5 minutes
  ahead, an NFS-e never a future one.
- **`contingency`** — NF-e only. Sends through the state's contingency authorizer
  (SVC-AN or SVC-RS) because the state SEFAZ itself is down. Only when the person says the
  SEFAZ is unavailable — **never as a retry for a rejection**: a rejection is about the data,
  and contingency does not change the data.
  With it, `contingency_started_at` (when the contingency began, ISO 8601 with a timezone
  offset; defaults to the emission moment and may not be later than it) and
  `contingency_reason` (why, 15 to 256 characters; the API has a default reason) may be sent.
  Both are refused without `contingency`, and only when the person gave them.
- **`transport`** — NF-e only. `freight_mode` (modFrete): `0` sender, `1` recipient, `2` third
  party, `3` the sender's own, `4` the recipient's own, `9` none. Ask the person; never infer it.
  `carrier` names who carries and is sent only with data the person gave, never inferred, and
  never empty. Every field is optional: `tax_id` (the carrier's CNPJ, never a CPF asked in the chat; left out for a carrier abroad),
  `name` (2 to 60 characters), `state_registration` (2 to 14 digits or `ISENTO`; needs `state`),
  `address` and `city` (1 to 60 characters) and `state` (one of the 27 states, or `EX`). The
  API refuses a carrier with freight `9` (`CARRIER_NOT_ALLOWED_WITHOUT_TRANSPORT`), an
  `state_registration` without `state` (`CARRIER_STATE_REQUIRED`), freight `3` with a carrier
  other than the sender (`CARRIER_IS_NOT_THE_SENDER`) and freight `4` with one other than the
  recipient (`CARRIER_IS_NOT_THE_RECEIVER`): read the refusal, do not work around it. Vehicle and
  trailer are not accepted. `volumes` is the other optional part.
- **The reform fields** — NF-e only, each only when the person gave the value; nothing is
  inferred and a field the person did not mention stays out of the call:
  - Never send `supply_place_indicator` (cIndOp): it is reserved, and the API accepts no value
    on an NF-e today.
  - On the order: `advance_payment_keys` (1 to 99 keys of the model 55 NF-es that billed advance
    payments), `issuer_ibs_cbs_regime` (`"1"` to `"4"`: `"1"` only for CRT 1 or 2, the others
    only for CRT 3), `issuer_suframa_registration` (8 or 9 digits) and the payment list (1 to 99
    entries of `transaction_id`, `method`, `receiver_tax_id`, `psp_tax_id_root`).
  - On a line: `simples_activity` (`01`, `02`, `03`, `04` or `90`), `net_unit_price` with
    `net_amount` (always both), `referenced_document` (`access_key` and `item_number`, not
    together with `referenced_keys`) and `simples_national` under `ibs_cbs` (`cbs_rate`, and
    `ibs_rate` where the issuer's regime asks for it).
  - In production, `issuer_ibs_cbs_regime`, the payment list, `simples_activity`, the net
    values and `simples_national` are refused before 2026-12-14 (Brasília); homologation takes
    them now. `advance_payment_keys`, `issuer_suframa_registration` and `referenced_document`
    reach production now.
- **The NFS-e fields of NT 009** — homologation only, production refuses them, and only when
  the person gave them: the `foreign_trade` documents under `nfse` (`invoice_number`, `invoice_amount`,
  `import_duimp`, `export_due`, `exchange_contract`), `foreign_trade_adjustment` under the `nfse` deductions
  (an exported service only) and `condominium` under `ibs_cbs` on the line (service code 99.05 only).
  Their full shape is the the `nfse` and `invoice-item` schema
  resources. `validate_invoice_payload` takes the same fields and runs the API's checks first.

## Order

1. `list_clients` — find the recipient, and take its id when it is saved. `list_items` —
   the same for each line.
2. `validate_invoice_payload` — runs the same checks the issuance runs before the
   authority (the company's certificate, address and plan, NCM, CEST, IBS/CBS, amounts and
   the layout rules) without sending anything: no number is taken, nothing is stored or
   charged. Each refusal carries a `code` and, when a value in the request is at fault,
   its `field`. The authority can still refuse what passes, on
   what only it knows (the recipient's registration, a number already used).
3. Fix what it reports.
4. `issue_invoice`, with `client_id` and `item_id` when step 1 found them.
5. Report the outcome: the status, the access key, and — when the authorizer refused — its
   own message.

When the connection covers several companies, every one of these calls also names the
issuing company with `company_id` or `company_tax_id` — see `select-company`.

## What not to do

- Do not invent an NCM or a CFOP. A wrong one is a rejection, and the person who asked has
  no way to know it was guessed.
- Do not invent an address. Ask — or take it from the saved client.
- Do not retype a recipient the registry already has. The saved name and address are the
  ones earlier documents went out with; a retyped one drifts from them.
- Do not retry a failed issuance blindly. A lost response does not mean nothing was issued —
  pass an **`idempotency_key`** on the first call and reuse it on the retry, which replays the
  first answer instead of issuing a second document. Without one, check `list_invoices` before
  trying again. One key per business event, never one per call: two invoices for the same
  customer and amount on the same day are a normal thing to issue, and a per-call key would
  protect nothing.
- Do not pass `series` or `number` unless the person gave them. The company's numbering
  answers for itself, and a hand-picked number collides with it.
