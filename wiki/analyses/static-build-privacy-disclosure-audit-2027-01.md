---
title: Static build — privacy and disclosure audit (2027-01)
page_type: analysis
page_subtype: meta_audit
status: active
created: 2027-01-01
updated: 2027-01-01
tags:
  - meta
  - publishing
  - security
review_status: unreviewed
confidence: high
---

# Static build — privacy and disclosure audit (2027-01)

**Scope**: What the **public MkDocs build** (`docs_dir: wiki`, see [`mkdocs.yml`](../../mkdocs.yml)) exposes vs what stays **local** or **handbook-only** (`docs/`). **This pass did not add** site-specific credentials, account numbers, or street-level addresses.

**Method** (2027-01-01):

1. Repository scan of `wiki/**/*.md` for common secret shapes (cloud API keys, PEM blocks, `ghp_` tokens)—**no matches**.
2. Scan for **RFC1918** IPv4 literals in `wiki/`—**no matches** in this pass.
3. Confirm **build boundary**: `docs/` operator handbook is **excluded** from MkDocs; `raw/` is **not** in `docs_dir` and link targets are **neutralized** by [`scripts/mkdocs_neutralize_raw_links.py`](../../scripts/mkdocs_neutralize_raw_links.py) (see [`docs/operations/raw-corpus-and-publishing.md`](../../docs/operations/raw-corpus-and-publishing.md)).
4. **Planning labels**: Named places (**Claxton**, **Demory**) and `SITE_HOME` / `SITE_FARM` appear as **documented planning anchors** with **placeholder** parcel tables—not asserted private contact or utility account data. **Do not** expand with mailing addresses, gate codes, or live hostnames in `wiki/`.

**Residual risk (accepted, documented)**:

| Risk | Mitigation already in repo |
|------|----------------------------|
| Readers infer approximate geography from county/site intelligence pages | Uses **public** portal URLs; worksheets stress **measured vs unknown** |
| Future edits paste secrets into markdown | [`AGENTS.md`](../../AGENTS.md) — placeholders; prefer private encrypted stores |
| Broken temptation to click `raw/` on the public site | HTML neutralization + Evidence summary prose on cluster source-notes |

**Strict build**: Run `uv run python scripts/validate_wiki.py --strict` and `uv run mkdocs build --strict` before publish (see [`docs/operations/publishing.md`](../../docs/operations/publishing.md)).

**Reader routing**: [`Reader entry points — Smart Farm Wiki`](../topics/reader-entry-points-smart-farm-wiki.md) separates **wiki** (published) from **handbook** (`docs/`).

---

## Verdict

**Pass for publish** under current policy: no new private fields added in this wave; canonical DR/ops sources **preserved** via links only. Re-run this checklist when ingesting **operator** or **tenant** material.