# Changelog

## v1.14.1 — 2027-01-02

### Docs
- **skills:** imagens de item na skill manage-items (#144)

## v1.14.0 — 2026-12-31

### Bug Fixes
- **manifests:** sync manifest versions to 1.13.0 (#137) (#138)

### Docs
- **skills:** describe supply_place_indicator as reserved (#140)

## v1.13.0 — 2026-12-25

### Features
- **skills:** document the received sync switch, the NFS-e CPF address and the document counter (#133)

## v1.12.23 — 2026-12-20

### Bug Fixes
- **plugin:** ship only the five live images and point the icon at one of them (#130)

## v1.12.22 — 2026-12-20

### Bug Fixes
- **plugin:** match the live listing: author url, homepage and the live images (#127)

## v1.12.21 — 2026-12-20

### Bug Fixes
- **plugin:** remove the icon image the directory cannot check (#124)

## v1.12.20 — 2026-12-20

### Bug Fixes
- **plugin:** drop the icon field, the directory picks the PNG up without it (#121)

## v1.12.19 — 2026-12-20

### Bug Fixes
- **plugin:** add the icon the directory requires (#118)

## v1.12.18 — 2026-12-19

### Bug Fixes
- **plugin:** drop the bare .ai domain from the plugin README (#115)

### Chores
- **manifests:** sync versions to 1.12.17 (#113)

## v1.12.17 — 2026-12-17

### Bug Fixes
- **plugin:** restore privacyPolicyUrl, the directory requires it (#110)

## v1.12.16 — 2026-12-17

### Bug Fixes
- **plugin:** drop privacyPolicyUrl, the directory does not read it and flags it as a new address (#107)

## v1.12.15 — 2026-12-16

### Bug Fixes
- **plugin:** restore privacy policy field, cut other addresses (#104)

## v1.12.14 — 2026-12-16

### Bug Fixes
- **plugin:** keep only addresses the live listing already names (#101)

## v1.12.13 — 2026-12-16

### Bug Fixes
- **plugin:** drop support e-mail line the directory flags as new (#98)

## v1.12.12 — 2026-12-16

### Bug Fixes
- **plugin:** drop support page address the directory flags as new (#95)

## v1.12.11 — 2026-12-16

### Bug Fixes
- **plugin:** name the issue-invoice field paths and resources in words (#92)

## v1.12.10 — 2026-12-16

### Bug Fixes
- **plugin:** drop the text the directory's automatic review flags (#89)

## v1.12.9 — 2026-12-16

### Bug Fixes
- **plugin:** remove every image and font so the directory policy passes (#86)

### Build
- **manifests:** version 1.12.8 (#82)

### CI
- **platform:** declare the prod scope in platform.toml (#84)

## v1.12.8 — 2026-12-16

### Build
- **manifests:** version 1.12.7 (#79)

### CI
- update the plugin branch only through a platform deploy (#77)

## v1.12.6 — 2026-12-16

### CI
- publish to the MCP Registry only through a platform deploy (#74)

## v1.12.5 — 2026-12-09

### Features
- **chatgpt:** build the ZIP the OpenAI console accepts (#62) (#63)

### Bug Fixes
- **skills:** never ask for a person's CPF in chat (#70) (#71)

### Docs
- remove internal references from repo files (#68) (#69)
- **readme:** keep only user-facing content, drop submission and maintainer text (#67)
- **readme:** say the ChatGPT plugin is in review, not published (#65)
- **readme:** pt-BR READMEs with commercial header, screens and SEO, drop audience heading (#60) (#61)
- **readme:** show Stackin in Claude, ChatGPT and Gemini (#58)

### Build
- **manifests:** sync every manifest to LAST_VERSION 1.12.4 (#54) (#59)

## v1.12.4 — 2026-12-08

### Bug Fixes
- **manifests:** keep every manifest version equal to LAST_VERSION (#54) (#56)

### Docs
- **plugin:** align plugin README with the commercial root README (#52) (#53)
- **readme:** fix license badge and pitch the product to businesses and accountants (#49)

### CI
- **publish:** generate the claude-plugin branch from plugin/ (#51)

## v1.12.3 — 2026-12-08

### Features
- **chatgpt:** add the MCP config with OAuth and DCR for the ChatGPT package (#45) (#46)

## v1.12.2 — 2026-12-08

### Bug Fixes
- **ci:** drop the LAST_VERSION floor from the manifest check (#42) (#43)
- **skills:** name the real NFS-e line field discount (#39) (#40)

## v1.12.0 — 2026-12-08

### Features
- **plugin:** fill the Claude directory listing fields (#37)

### Refactoring
- **plugin:** move the Claude plugin into plugin/ for the directory (#35)

## v1.11.0 — 2026-12-07

### Docs
- **skills:** name the new optional NF-e and NFS-e fields in issue-invoice (#32)

## v1.10.0 — 2026-12-03

### Docs
- **skills:** account, billing, notifications and integrations skills (#28) (#29)

## v1.9.1 — 2026-12-03

### Docs
- **skills:** change webhook events with update_webhook (#25) (#26)

### CI
- **conventional-commit:** name the job conventional-commit, the check the platform requires

## v1.9.0 — 2026-11-25

### Features
- **skills:** bring the skills level with MCP 0.21.0 and API v0.64.0 (#22)

## v1.8.0 — 2026-11-24

### Features
- **skills:** nfse provider and recipient_caepf in issue-invoice

### Build
- **manifests:** version 1.8.0

## v1.7.0 — 2026-11-24

### Features
- **skills:** NFS-e DPS fields, MEI limits and suggest_nbs (stackin-mcp#65)

### Docs
- **readme:** forty-three tools, NFS-e DPS fields and suggest_nbs

### Build
- **manifests:** version 1.7.0

## v1.6.0 — 2026-11-22

### Features
- **skills:** received XML download, DPS consult, real validation and received_invoice webhooks (#17)

### Bug Fixes
- **scripts:** check_skills ignores dotted webhook event names (#17)

### Docs
- **skills:** a company blocker carries no field (#17)
- **readme:** forty-two tools, received XML and DPS consult live (#17)

### Build
- **manifests:** version 1.6.0 (#17)

## v1.5.0 — 2026-11-22

### Features
- **skills:** fiscal-lookup simulates IBS/CBS with calculate_ibs_cbs (stackin-mcp#57)
- **skills:** manage-items, and issue-invoice and fiscal-lookup use the catalog (stackin-io/stackin-api#642)

### Docs
- **readme:** forty-one tools, items catalog and IBS/CBS simulation live (stackin-mcp#57)
- **readme:** fiscal-lookup row names calculate_ibs_cbs (stackin-mcp#57)
- **readme:** forty tools, fourteen skills, the items catalog (stackin-io/stackin-api#642)

### Build
- **manifests:** version 1.5.0 (stackin-mcp#57)

### Chores
- merge items catalog skills (#15) into feature/57

## v1.4.0 — 2026-11-21

### Features
- **skills:** first-invoice from readiness to production (stackin-mcp#45)

### Bug Fixes
- **skills:** first-invoice resolves the registry city to a name, not an IBGE code (stackin-mcp#45)

### Docs
- **readme:** thirteen skills in the install and layout sections (stackin-mcp#45)
- **manifests:** GEMINI.md lists first-invoice and the readiness rule (stackin-mcp#45)
- **readme:** thirty-five tools, thirteen skills, update_company (stackin-mcp#45)
- **skills:** company:write in the permissions select-company reads (stackin-mcp#45)
- **skills:** issue-invoice completes the company with update_company, readiness once (stackin-mcp#45)
- drop the response-time promise from the security policy
- add a security policy with a reporting contact (#11)

### Build
- **manifests:** version 1.4.0 (stackin-mcp#45)

### Chores
- **gitignore:** block certificate, key and .env files
- **assets:** add a 400x400 logo for marketplace listings

## v1.3.0 — 2026-11-20

### Features
- **skills:** manage-webhooks for list, create, delete and deliveries (#8)
- **manifests:** Cursor plugin over the shared skills (#8)
- **manifests:** Gemini CLI extension over the shared skills (#8)

### Bug Fixes
- **manifests:** point logoDark at logo-dark.png (#8)
- **manifests:** restore the ChatGPT app id Codex reads (#8)
- **skills:** drop pending from the list_invoices status filter (#6)

### Docs
- **manifests:** GEMINI.md lists manage-webhooks and the suggestion rules (#8)
- **readme:** thirty-four tools, twelve skills, the v0.9.0 surface (#8)
- **skills:** webhook:manage granted on demand, search_cities takes no company (#8)
- **skills:** invoice_stats for counts, billing and rejection trend (#8)
- **skills:** list_invalidations before declaring a range (#8)
- **skills:** classify_item as a suggestion confirmed by the person (#8)
- **skills:** readiness before the first document, search_cities, discount, issued_at, contingency (#8)
- **skills:** explain_rejection after the submissions, suggested and transient (#8)
- **readme:** install per client, five manifests, OAuth walked from Claude Code (#8)

### Build
- **manifests:** version 1.3.0 (#8)

### CI
- **manifests:** fail on an empty app id, a missing asset or a version split (#8)

## v1.2.0 — 2026-11-18

### Docs
- **readme:** twenty-four tools, received billing in the FAQ (#4)
- **skills:** deactivate and reactivate clients, inactive listing (#4)
- **skills:** received invoices billing, on-demand sync and the one-hour wait (#4)

### Build
- **manifests:** version 1.2.0 (#4)

## v1.1.0 — 2026-11-17

### Features
- **skills:** select-company for list_authorized_companies (#2)
- **skills:** manage-clients for list_clients, get_client and save_client (#2)

### Docs
- **manifests:** name the client registry and company selection (#2)
- **readme:** twenty tools, eleven skills, client registry and company selection (#2)
- **skills:** list_invoices leaves item lines out unless include_items (#2)
- **skills:** send a confirmed taxpayer to the client registry (#2)
- **skills:** look the recipient up with list_clients before issuing (#2)

### Build
- **manifests:** version 1.1.0 (#2)

### Chores
- **platform:** install action-platform
