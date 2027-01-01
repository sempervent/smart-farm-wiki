# AGENT_REPORT — A06 AGRICOLA (wave 2)

**Repository**: `sempervent/smart-farm-wiki`  
**Branch**: `docs-portfolio-wave2-2027`  
**Date**: 2027-01-01  

## Mission summary

Delivered **job-based reader entry points** (operations, infrastructure, incident recovery, research, decisions), clarified **handbook vs published wiki** separation, and recorded a **static-build privacy disclosure audit** without adding private operational data. All links point at **existing canonical pages**—no rewrites of DR package prose or `raw/` sources.

## Deliverables

| Artifact | Path |
|----------|------|
| Reader entry router | `wiki/topics/reader-entry-points-smart-farm-wiki.md` |
| Privacy / publish audit | `wiki/analyses/static-build-privacy-disclosure-audit-2027-01.md` |
| Handbook landing update | `docs/index.md` |

## “Recover backup” — top 3 recovery guides (wiki search)

Ranked for operator intent; canonical sources unchanged:

1. `wiki/analyses/runbook-backup-validation-and-recovery-drill.md`
2. `wiki/analyses/disaster-recovery-decision-rules-farm-edge-stack.md`
3. `wiki/analyses/raspberry-pi-k3s-fleet-backup-and-restore-sequence.md`

Hub: `wiki/topics/backup-disaster-recovery-doctrine-hub.md`.

## Verification

```bash
uv run python scripts/validate_wiki.py --strict
uv run mkdocs build --strict
```

## Preservation contract

- **`raw/`**: not edited.
- **Canonical DR/ops pages**: linked only; no prose duplication.
- **Publish surface**: `wiki/` via MkDocs; `docs/` handbook explicitly out of site build.

## PR

Created from branch `docs-portfolio-wave2-2027` (URL filled after `gh pr create`).