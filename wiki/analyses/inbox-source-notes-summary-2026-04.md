---
title: "Inbox source-notes — summaries (2026-04)"
page_type: analysis
page_subtype: meta_audit
status: active
created: 2026-04-26
updated: 2026-04-26
tags:
  - ingest
  - provenance
  - source-notes
review_status: unreviewed
confidence: medium
---

# Inbox source-notes — summaries (2026-04)

This page is a **routing surface** for the April 2026 “inbox” ingestion wave: short summaries of each inbox-oriented `source_note` so a reader can decide what to open next without scanning every batch page.

Notes:

- Many of these source-notes point at `raw/processed/...` paths that may be **local-only** or gitignored in some clones; the summaries here live in `wiki/` so they remain visible in the published MkDocs site.
- Where a source-note contains an **Evidence summary** table, the summary below is a faithful compression of its **Abstract + decision relevance**.

## East Tennessee execution evidence (official + process references)

- [`USDA NASS — Cash rents surveys (page capture, inbox 2026-04)`](../source-notes/usda-nass-cash-rents-survey-page-inbox-2026-04-18.md): USDA NASS landing-page capture for the Cash Rents survey series; primarily useful as a **process pointer** into the NASS publication / query layer. Paired with a dedicated PDF note for TN 2024.

- [`USDA FSA — program pages (web captures, inbox 2026-04)`](../source-notes/fsa-program-pages-capture-inbox-2026-04-18.md): Four FSA page captures (loan programs, farm ownership loans, beginning farmer loans, Tennessee programs). Supports business-plan **capital / financing** and “beginning farmer” resource routing (not a substitute for current eligibility rules).

- [`Agricultural exemption — page capture (inbox 2026-04)`](../source-notes/agricultural-exemption-page-inbox-2026-04-18.md): A single Tennessee Revenue “agricultural exemption” page capture plus a linked PDF note. Use as a provenance pointer; treat as **compliance-adjacent** and re-verify current text before action.

- [`Tennessee General Assembly — bill information (page capture, inbox 2026-04)`](../source-notes/tennessee-general-assembly-bill-info-capture-inbox-2026-04-18.md): A capture of the TN General Assembly bill-information interface (plus a related agritourism PDF note). Useful as an official lookup surface rather than a standalone policy explanation.

- [`Web Soil Survey — product home page (capture)`](../source-notes/web-soil-survey-home-page-inbox-2026-04-18.md): NRCS Web Soil Survey landing/help context (AOI workflow, tabs, shopping cart). **Not parcel outcomes**—it’s a workflow reference for later parcel AOI runs.

- [`Web Soil Survey & 3D Elevation — page captures (inbox 2026-04)`](../source-notes/web-soil-survey-and-elevation-captures-inbox-2026-04-18.md): Two captures (WSS home + USGS 3DEP program page) filed as **process / capability** references for parcel intelligence and validation backlogs.

- [`Tennessee — onsite sewage / septic (web captures, inbox 2026-04)`](../source-notes/tn-onsite-sewage-septic-captures-inbox-2026-04-18.md): Two Tennessee pages (permit + SSDS overview) for septic planning literacy. Useful for homestead/build planning context; not engineering or permitting approval.

## Tennessee land access and optional hunting-lease context

- [`TWRA — Tennessee hunting regulations and license captures (inbox batch 2026-04-18)`](../source-notes/twra-tennessee-hunting-regulations-inbox-batch-2026-04-18.md): Batch index centered on TWRA regulations/license/access pages plus one third-party season guide and two firearm reference pages. Good for landowner “what to look up” literacy; upgrade season/fee truth by capturing primary TWRA proclamations when needed.

## Field networking, gateways, and two-site WAN / power batches

- [`Inbox batch — Tennessee farm policy, LoRaWAN field stack, ChirpStack, Meshtastic, Decentlab, HaLow (2026-04-18)`](../source-notes/inbox-batch-2026-04-18-tennessee-farm-lorawan-chirpstack-meshtastic-decentlab-halow.md): Wide mixed-authority batch spanning TN farm policy pages, LoRaWAN spec, ChirpStack/Meshtastic docs, vendor sensor pages, HaLow guides, and insurance/tax PDFs. Useful as a provenance index; consider splitting policy vs RF sub-indexes if routing friction grows.

- [`SX1302 gateway — Waveshare HAT captures and Lora-net sx1302_hal (inbox batch 2026-04-20)`](../source-notes/sx1302-waveshare-hat-and-lora-net-sx1302-hal-inbox-2026-04-20.md): Three-source batch for SX1302/SX1303 gateway bring-up literacy (upstream `sx1302_hal` readme + Waveshare wiki/product page). Supports choosing and provisioning Pi-class LoRaWAN gateways; does not answer regulatory/band planning.

- [`Electrical, networking, and Starlink — inbox batch (2026-04-23)`](../source-notes/electrical-networking-starlink-inbox-batch-2026-04-23.md): Large batch combining Victron and NREL PDFs (with extracts), Morse Micro HaLow datasheets, Starlink spec sheets, UT Extension PDFs, and related web captures. Used to ground the two-site WAN/topology synthesis while keeping vendor/community sources explicitly labeled.

## Platform / homelab / observability / secrets (edge operations)

- [`Homelab, edge, and networking — inbox batch (2026-04-18)`](../source-notes/homelab-edge-networking-inbox-batch-2026-04-18.md): Mixed “inbox wave” covering k3s/Longhorn/restic duplicates, WireGuard/OpenWrt, MQTT (Mosquitto), ESPHome/ESP32 docs, and homelab essays. Useful as an operator reading index, with an explicit note that duplicates are expected and not competing canon.

- [`K3s, Longhorn, Rancher, Raspberry Pi — platform captures (inbox 2026-04)`](../source-notes/k3s-longhorn-rancher-pi-platform-official-captures-inbox-2026-04-18.md): Captures of upstream docs for k3s install/arch/config and Longhorn-on-k3s prerequisites plus Rancher positioning and a community Pi narrative. Supports platform provisioning doctrine; should be re-captured on major version jumps.

- [`Homelab backup stack — official captures (restic, Longhorn, farmOS Docker)`](../source-notes/homelab-backup-stack-official-captures-inbox-2026-04-18.md): Official docs snapshots for restic 0.18.1 and Longhorn backup/restore, plus a farmOS Docker/hosting capture (explicitly framed as historical and requiring confirmation vs current farmOS hosting docs). Supports backup/restore tiering and drill design.

- [`Inbox batch — Frigate, SOPS, Prometheus, TN811, NRCS/UT (2026-04-18)`](../source-notes/inbox-batch-2026-04-18-frigate-sops-prometheus-alertmanager-tenn811-nrcs-ut-extension.md): Cross-domain batch combining edge ops (Frigate, Flux+SOPS, SOPS readme, Alertmanager) with TN811 “call before you dig” captures and NRCS/UT PDFs for irrigation/fencing/watering. Useful because it binds platform standards to field execution safety references—while keeping each authority band labeled.

## farmOS records / system-of-record vocabulary

- [`farmOS — documentation captures (inbox 2026-04)`](../source-notes/farmos-documentation-captures-inbox-2026-04-18.md): Batch of farmOS docs captures (assets, logs, locations, services, user guide) that provide operator vocabulary for records and field workflows. Treat as a snapshot at ingest time, paired with Postgres/PostGIS primary docs for database truth.

## Cropping and water management (single-source note)

- [`Sustainable irrigation — definition, importance, methods, systems (source)`](../source-notes/sustainable-irrigation-definition-importance-methods-systems.md): A long-form irrigation overview capture spanning flood vs drip vs sprinkler systems, scheduling/AI claims, chemigation mentions, and some permaculture/Keyline references. Useful as a low-to-medium authority “survey article”; upgrade to extension/NRCS sources for execution.

## Composting (new raw inbox ingest, 2026-04-26)

- [`Composting — inbox batch (PDFs, infographic, articles) (2026-04-26)`](../source-notes/composting-inbox-batch-2026-04-26.md): Small composting drop (DIY bin PDF, UT Extension PB1787 PDF, two general composting articles, infographic + JPG flowchart). Use the extension PDF for “doctrine,” and the infographic/build PDF for method selection and construction ideas.

## American ginseng (Appalachian hardwood / wild-simulated)

- [`American ginseng — seed and forest culture sources (inbox batch 2026-04-19)`](../source-notes/american-ginseng-seed-forest-culture-sources-inbox-batch-2026-04-19.md): Regional spine centered on TN TDEC compliance and Tennessee wild-simulated production guidance (PDFs + extracts), backed by an extension bulletin (Virginia) and lower-authority popular/vendor articles. Supports Tennessee harvest/dealer literacy and seed handling/soil practice.

- [`American ginseng — PDF-heavy inbox batch (site tools, cultivation, pathology) 2026-04-20`](../source-notes/american-ginseng-pdf-heavy-inbox-batch-2026-04-20.md): Tool-heavy batch: site scoring matrices, quantitative shade targets, test-plot protocol, cultivation/economics PDFs, and pathology training materials (with a TN lab fungicide table capture). Supports site accept/reject, materials BOM, and disease monitoring posture.

## Homestead livestock (exploratory authority)

- [`Pig raising — homestead inbox batch (2026-04-21)`](../source-notes/pig-raising-homestead-inbox-batch-2026-04-21.md): Three captures (blog + Reddit thread + permaculture site) for brainstorming small-scale pig husbandry (fencing, stocking, farrowing safety, feeder-pig logistics). Explicitly low confidence; best used to surface questions before upgrading to extension/official husbandry sources.

## Tennessee farm business compliance (new raw inbox ingest, 2026-04-21)

- [`Tennessee farm business compliance — inbox batch (IRS EIN, SOS forms, BOI, labor) (2026-04-21)`](../source-notes/tennessee-farm-business-compliance-inbox-batch-2026-04-21.md): “Business shell” captures (IRS EIN pages, TN SOS forms, BOI/FinCEN, labor/workers’ comp, TN Revenue exemption/greenbelt). Routed as a supporting batch; the canonical router remains the official-layer cluster note.

