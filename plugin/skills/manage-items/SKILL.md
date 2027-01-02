---
name: manage-items
description: Find, read, save and fix the company's catalog of products and services, and manage the images of each item — the lines reused between issuances — without issuing anything.
---

# The company's catalog

A line typed into `issue_invoice` is retyped, and its NCM guessed again, every month. The
catalog keeps it once: `issue_invoice` takes its id as `item_id` on a line, and the
description, the price and the fiscal codes come from there. Nothing here issues a document or
spends a credit.

An item is a **product** (goods, NF-e) or a **service** (NFS-e). `kind` decides which fiscal
fields it may carry; a field of the other kind is refused.

## Finding one

`list_items` — `search` takes part of the description, the code or the external reference;
digits also match the NCM and the GTIN. `kind` narrows to products or services, and `source`
to where the item came from (`manual`, `import`, `nuvemshop`, `invoice` or `received`). Most
recently used first unless `sort_by` (`description`, `code`, `unit_price`, `last_used_at`,
`created_at` or `uses_count`) and `order_by` (`asc` or `desc`) say otherwise; `limit` defaults to 20 and stops at 100, and `offset` pages. `total` is how many
match, not how many came back, so **absence from one page is not absence from the catalog**.

`list_items` shows active items; with `inactive` set it shows the deactivated ones instead.
When an item the person knows exists does not show up, look there before saving it again,
and bring it back with `reactivate_item`. `deactivate_item` hides one that is no longer sold —
it is kept, it still holds its code, and issuing with its id is refused until it is
reactivated; confirm with the person first.

`get_item` with the id reads one item with its fiscal fields. Each record carries `source` —
`manual`, `import`, `nuvemshop`, `invoice` or `received` — and `last_used_at` and `uses_count`.

## Saving one

`save_item` with `kind` and `description` (at most 120 characters for a product, 2000 for a
service). The rest is optional: `code` (the SKU), `unit_price`, `unit`, `external_reference`,
`notes`, and the fiscal fields:

- **Product** — `ncm` (8 digits), `cfop`, `tax_situation` (an ICMS CST or a CSOSN), `origin`
  (needs `tax_situation`), `cest`, `gtin`.
- **Service** — `service_code` (LC 116, like `1.07`), `nbs` (nine digits; only from the
  person or a `suggest_nbs` row they confirmed), `municipal_service_code` (the municipality's
  tax code, three digits), `internal_code` (the issuer's own code, up to 20 letters or digits)
  and `iss_retained`. On an issuance line that sends none of them, the saved ones fill in.

`source` may be sent when creating (default `manual`).

**Nothing fiscal is required to save**, and an NF-e still refuses a line with no `ncm` and
`cfop` when it is issued. So a product may be saved before it is classified; classify it
first with `fiscal-lookup` when the person wants it ready to issue.

**Saving without an `item_id` is an upsert.** An item with the same `external_reference`, or
the same `code` when none is sent, is updated with the fields sent instead of duplicated, and
the same call twice never makes two items. A `code` that belongs to a *different* item is
refused with that item's id — read it with `get_item`, show it to the person, and update that
one instead.

## Saving many at once

`save_items` creates or updates up to 1000 items in one call, matching each entry the way
`save_item` does; a field left empty never erases a saved value. Run it with `dry_run` true
first (the default): it writes nothing and answers a preview and a `preview_token`. Show the
preview, and only after the person agrees send the same items with `dry_run` false and that
token; it is refused if the catalog changed since. Entries with a problem are left out and
listed with the reason, and the rest are one batch the company can undo on the dashboard for
90 days. Confirm any code you inferred with the person first; nothing here issues a document.

## Fixing one

`save_item` with `item_id` updates that item, and **only the fields sent change**. The result
is checked as a whole: turning a product into a service while it still has an `ncm` is
refused. `source` never changes.

## Deleting one for good

`delete_item_permanently` with `item_id` and `confirm` removes an item and cannot be undone.
Prefer `deactivate_item`, and delete only when the person asks for it to be gone for good,
after confirming which item. An item ever used on an issued document is refused
(`ITEM_IN_USE`): deactivate it instead. It needs `product:delete` or `service:delete`, by
kind; a 403 names the missing scope, so ask the person to grant it.

## Stock

`stock` reads and keeps the balance of catalog products. Homologation and production keep
separate stock. A product has a balance only after `action` `settings` sets
`controls_stock` to true. `balances` and `movements` read; `record` writes a movement and
needs `confirm` true once the person agreed to that movement; `policy` reads or sets what
happens with insufficient stock. The ledger is never edited, so a mistake is fixed by another
movement. Authorized NF-e lines move stock by themselves.

## Point-of-sale sales

`list_pos_sales` lists the sales the company's points of sale recorded, with their items,
payments and NFC-e state, filtered by `status`, `nfce_state` and the `sold_from` and
`sold_to` dates. It only reads: it changes no sale and no stock. Amounts are in cents.

## Copying between environments

`start_environment_copy` builds a preview of copying the company's items, clients or both
from `source` to `target` (`homologation` or `production`, never the same) and writes nothing
at the target. `item_ids` and `client_ids` narrow it to chosen records; without them, all of
the type. It needs the company owner's production credential, and one copy is open per
company. Notes, numbering, certificates and stock are not copied, nothing is deleted at the
target, and an empty value at the source never erases the target's.

`get_environment_copy` reads it: `view` `status` while it is `previewing` or `applying`,
`rows` for each record with what it would do (`create`, `update`, `unchanged`, `skip`) and
why, and `list` for the last 20 copies. Show the person the counts and the skipped rows.
`confirm_environment_copy` applies a copy that is `ready`, only with `confirm` true after the
person agreed; copied clients cannot be undone. `cancel_environment_copy` gives up an open
copy and undoes nothing already written. `not_found` counts records absent at the source:
tell the person, they are not the same as `left_out`.

## Issuing from the catalog

On an `issue_invoice` line, `item_id` fills what the line leaves out — what the line sends
wins. See `issue-invoice`. Two refusals worth reading, not working around: a service on an NF-e
or a product on an NFS-e (`ITEM_KIND_MISMATCH`), and a tax situation that needs a base and a
rate the catalog does not keep (`ITEM_TAX_REQUIRED`), where the line has to send its own `tax`.

## Images

An item holds up to 10 images, one of them the primary. `item_images` manages them; the
`action` says what it does, and `item_id` is always required:

- `list` reads the gallery. Reading needs `item:read`, or `product:read` or `service:read` by the item's kind.
- `add_url` with `url` asks the API to download a public image. `source` is `manual`
  (default), `nuvemshop`, `yampi`, `wix`, `shopify` or `woocommerce`; `external_reference`
  is the image's id in that store; `is_primary` makes it the primary one. The same image
  (same bytes, or same `source` and `external_reference`) is kept once: the answer says it
  already existed.
- `order` with `image_ids` sets the gallery order; every image of the item goes in, once each.
- `primary` with `image_id` makes that image the primary one.
- `delete` with `image_id` removes it; removing the primary promotes the next one. It
  needs `confirm=true`, sent only after the person said yes to that removal.

Everything but `list` changes the catalog, needs `item:write`, or `product:write` or
`service:write` by the item's kind, and should be confirmed with the person first. The connection sends no files: only an https
URL on the public internet.

JPEG, PNG or WebP only. JPEG and PNG up to 4096 x 4096 pixels, WebP up to 2048 x 2048,
5 MB from a URL; animated images are refused. The `url` of each
image is signed and valid for one hour: never save it, read the item again. `get_item` and
`list_items` carry `images` and `primary_image_url`.

Read `enabled` on the `list` answer before sending. While it is false the API answers 503
`ITEM_IMAGES_UNAVAILABLE` to sending and removing: tell the person the feature is not
available yet and do not insist. A 503 while `enabled` is true means the API is busy or the
storage failed for a moment: try again later. A full gallery is refused with
`ITEM_IMAGE_LIMIT_REACHED`: remove one first, with the person's yes. Sending is limited to
120 requests per minute per company.

## What not to do

- Do not save an NCM, a CFOP or a tax situation you inferred. A `classify_item` suggestion is
  a suggestion: show it, and save it only after the person confirms it. The next invoice
  will trust it.
- Do not create a second item for one that is only deactivated, or only on another page.
- Do not offer to upload a file or to fetch a URL that is not a public https image.
- Do not save an item to work around a lookup: classification belongs to `fiscal-lookup`.
