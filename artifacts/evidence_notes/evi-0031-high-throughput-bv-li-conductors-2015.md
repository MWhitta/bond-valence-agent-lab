---
schema_version: "0.1"
id: evi-0031-high-throughput-bv-li-conductors-2015
type: evidence_note
title: "High-throughput design and optimization of fast lithium ion conductors by the combination of bond-valence method and density functional theory"
status: draft
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0031-high-throughput-bv-li-conductors-2015.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://www.nature.com/articles/srep14227"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: null
  read_records:
    - source_id: primary
      method: search_result
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0003-modern-bv-extensions-and-software]
meta:
  source_type: journal_article
  authors: [unknown]
  year: 2015
  venue: Scientific Reports (Nature)
  extraction_method: search_result
  external_refs:
    url: https://www.nature.com/articles/srep14227
  scope_tags: [bond_valence, high_throughput, lithium_ion_conductors, DFT, battery, solid_electrolyte]
---

## Source identity
Unknown authors (2015). High-throughput design and optimization of fast lithium ion conductors by the combination of bond-valence method and density functional theory. *Scientific Reports*. URL: https://www.nature.com/articles/srep14227 (DOI: 10.1038/srep14227 — unverified, from URL pattern).

## Frozen artifact path or export
External only (Nature; DOI from URL pattern, unverified).

## Extraction method
Web-search discovery. URL confirmed. Authors not captured from search snippet; abstract not read. Status draft due to missing author metadata.

## Supported factual claims
- Proposes a high-throughput screening scheme combining bond-valence method and DFT to search for fast lithium ion conductors as solid-state electrolyte candidates.
- Demonstrates that bond-valence-based pre-screening can identify promising candidates before DFT relaxation.

## Known limitations
- Authors not identified in search results; provenance is incomplete. Must be frozen after author verification.
- DOI inferred from URL pattern; unverified.
- Status draft.

## Refresh trigger
Freeze after verifying authors and DOI. Superseded by more recent high-throughput BV screening studies (e.g., 2020+ papers using ML + BV).

## Verifier audit notes
Confirmed `draft` by `historian_verifier` (2026-05-10). Author list is listed as "unknown" — the note's URL (https://www.nature.com/articles/srep14227) is independently resolvable and the article exists at that URL, but the author metadata was not captured from the search snippet. The DOI is inferred from the URL pattern (10.1038/srep14227), not verified. Creator must resolve the author list from the Nature article page before promotion.
