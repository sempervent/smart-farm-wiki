---
title: Reader entry points — Smart Farm Wiki
page_type: topic
status: active
created: 2027-01-01
updated: 2027-01-01
tags:
  - meta
  - navigation
  - onboarding
review_status: unreviewed
confidence: high
---

# Reader entry points — Smart Farm Wiki

**Purpose**: One page for **job-based** routing—**operations**, **infrastructure**, **incident recovery**, **research**, and **decisions**—without reading [`index.md`](../index.md) linearly. Every **canonical** link below is **≤2 hops** from the wiki home (`index.md` → this page → target).

**Layers (do not mix)**:

| Layer | Path | Published on MkDocs site? |
|-------|------|---------------------------|
| **Domain wiki** (this navigation) | `wiki/` | **Yes** — [`mkdocs.yml`](../../mkdocs.yml) `docs_dir: wiki` |
| **Operator handbook** (ingest, validation, publishing) | `docs/` at repo root | **No** — read in the clone or on GitHub; start at [`docs/index.md`](../../docs/index.md) |
| **Immutable evidence** | `raw/` | **Not shipped** — links **neutralized** in HTML ([`docs/operations/raw-corpus-and-publishing.md`](../../docs/operations/raw-corpus-and-publishing.md)) |

**Alternate onboarding**: [`Start here — Smart Farm Wiki`](start-here-smart-farm-wiki.md) (scenario table) · [`Wiki navigation and structural hubs`](wiki-navigation-and-structural-hubs.md) (package hubs).

---

## Operations

**Run the two-site farm + telemetry stack** (SOPs, runbooks, degraded modes—not business strategy essays).

| Step | Page |
|------|------|
| 1 — hub | [`Two-site smart farm operations`](two-site-smart-farm-operations.md) |
| 2 — canonical | [`Procedural guides package strategy — Smart Farm Wiki`](procedural-guides-package-strategy-smart-farm-wiki.md) (where runbooks live) |

**Fast incident runbooks** (degraded mode): [`Runbook — broker or backhaul down`](../analyses/runbook-broker-or-backhaul-down.md) · [`Runbook — power loss at remote site`](../analyses/runbook-power-loss-remote-site.md) · [`Runbook — manual fallback irrigation, gates, pumps`](../analyses/runbook-manual-fallback-irrigation-gates-pumps.md).

**Phase 0–1 execution router**: [`Business plan execution and pilot operations hub`](business-plan-execution-and-pilot-operations-hub.md).

---

## Infrastructure

**Homelab / farm edge platform** (Pi, k3s, Longhorn, storage, secrets, observability bars).

| Step | Page |
|------|------|
| 1 — hub | [`Platform doctrine package — homelab / farm edge`](platform-doctrine-package-homelab-farm-edge.md) |
| 2 — canonical | [`Operational standards — farm and homelab platform`](operational-standards-farm-homelab-platform.md) |

**Provisioning spine**: [`How to provision k3s, Longhorn, and Rancher on a Raspberry Pi fleet`](../analyses/how-to-provision-k3s-longhorn-and-rancher-on-a-raspberry-pi-fleet.md).

**Off-grid + field WAN** (production-site planning): [`Off-grid power and field networking hub`](off-grid-power-and-field-networking-hub.md).

---

## Incident recovery

**Backup, restore, DR ordering**—start at the doctrine hub; use the three guides below for **recover / backup** work (ranked for operator search intent *“recover backup”*; unchanged canonical sources).

| Step | Page |
|------|------|
| 1 — hub | [`Backup and disaster recovery — doctrine hub`](backup-disaster-recovery-doctrine-hub.md) |
| 2 — canonical spine | [`Backup and disaster recovery package — smart farm stack`](../analyses/backup-and-disaster-recovery-package-smart-farm-stack.md) |

### Top three recovery guides

| Rank | Guide | Why first |
|------|-------|-----------|
| 1 | [`Runbook — backup validation and recovery drill`](../analyses/runbook-backup-validation-and-recovery-drill.md) | **Prove** restores (restic, DB, Longhorn/k3s/Rancher)—backup without restore is a hypothesis |
| 2 | [`Disaster recovery decision rules — farm edge stack`](../analyses/disaster-recovery-decision-rules-farm-edge-stack.md) | **Incident**: failure class → **restore order** and rebuild vs restore |
| 3 | [`Raspberry Pi k3s fleet — backup and restore sequence`](../analyses/raspberry-pi-k3s-fleet-backup-and-restore-sequence.md) | **Ordered steps** across app dumps, Longhorn, and etcd tracks |

**Tiers vocabulary**: [`Restore and recovery tiers — homelab farm systems`](../analyses/restore-recovery-tiers-homelab-farm-systems.md) · entity [`Backup and restore tier labels — farm stack`](../entities/backup-restore-tier-labels-farm-stack.md).

---

## Research

**Evidence, provenance, and desk tools**—canonical pages first; `raw/` paths are for **local** clones.

| Step | Page |
|------|------|
| 1 — vocabulary | [`Evidence grade and canonical authority`](../concepts/evidence-grade-and-canonical-authority.md) |
| 2 — cluster router | [`Authoritative execution evidence cluster — East Tennessee`](../source-notes/authoritative-execution-evidence-cluster-east-tennessee.md) |

**Parcel / county desk index** (URLs only—no embedded outcomes): [`Tennessee two-site — official parcel, GIS, flood, and climate portals`](../source-notes/tennessee-two-site-official-parcel-gis-flood-climate-portals.md).

**Source-note pattern**: [`Source-note abstract and evidence pattern`](../concepts/source-note-abstract-and-evidence-pattern.md).

**Strand map**: [`Domain content overview`](../analyses/domain-content-overview.md).

---

## Decisions

**Gates, memos, and validation**—what is allowed before spend or production scope.

| Step | Page |
|------|------|
| 1 — package spine | [`East Tennessee two-site farm business plan (package)`](../business-plan/east-tennessee-two-site-farm-business-plan.md) |
| 2 — gates / memo | [`Validation backlog and decision gates`](../analyses/east-tennessee-two-site-farm-business-plan-validation-backlog.md) · [`Decision memo — Phase 0–1 execution`](../analyses/execution-dossier-decision-memo-phase-0-1-east-tennessee.md) |

**Platform phase approval**: [`Platform decision memo — phase, HA scope, deferrals`](../analyses/platform-decision-memo-phase-homelab-k3s-pi-fleet-2026-04-18.md).

**Automation / WAN stops**: [`Automation stop rules — two-site smart farm`](../analyses/automation-stop-rules-two-site-smart-farm.md).

**IA design intent** (meta): [`Information architecture — decision-safe operational brain`](../analyses/information-architecture-decision-safe-operations.md).

---

## Maintainer handbook (not domain knowledge)

| Topic | Handbook page |
|-------|----------------|
| Publishing vs `raw/` | [`docs/operations/publishing.md`](../../docs/operations/publishing.md) |
| Validation / CI | [`docs/operations/validation.md`](../../docs/operations/validation.md) |
| Agent contract | [`AGENTS.md`](../../AGENTS.md) |
| Public-build privacy audit (2027-01) | [`Static build — privacy and disclosure audit (2027-01)`](../analyses/static-build-privacy-disclosure-audit-2027-01.md) |

---

## See also

- [`Wiki overview`](../overview.md) — lane table at north star
- [`How to read this wiki`](how-to-read-this-wiki.md) — page types and catalog vs log