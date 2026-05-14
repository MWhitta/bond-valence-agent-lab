---
schema_version: "0.1"
id: evi-0029-iucr-bv-parameter-database
type: evidence_note
title: "IUCr Bond Valence Parameters dataset (online resource)"
status: draft
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0029-iucr-bv-parameter-database.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://www.iucr.org/resources/data/datasets/bond-valence-parameters"
      source_type: database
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
  source_type: database
  authors: [Brown, I.D.]
  year: null
  venue: International Union of Crystallography
  extraction_method: search_result
  external_refs:
    url: https://www.iucr.org/resources/data/datasets/bond-valence-parameters
  scope_tags: [bond_valence, parameters, database, IUCr, R0, b_values, online_resource]
---

## Source identity
Brown, I. D. (maintainer). Bond Valence Parameters. IUCr online dataset. URL: https://www.iucr.org/resources/data/datasets/bond-valence-parameters

## Frozen artifact path or export
External only (IUCr web resource; URL may change with IUCr website updates).

## Extraction method
Web-search discovery (found during Brown 2016 book search). URL confirmed. Dataset not downloaded or inspected in this run.

## Supported factual claims
- IUCr maintains an online, periodically updated compilation of bond-valence parameters (R0, b) for cation–anion pairs.
- The dataset aggregates and reconciles parameters from multiple sources (Brown & Altermatt 1985, Brese & O'Keeffe 1991, Gagné & Hawthorne 2015, etc.).

## Known limitations
- Year not specified; dataset is live and updated on an irregular schedule.
- Specific version consulted not recorded; this note needs a download date to be citable.
- Status is draft because no versioned snapshot or DOI is available.

## Refresh trigger
Any IUCr website reorganization, or a new versioned release of the parameter table. Should be replaced by a DOI-stamped snapshot when used in promoted artifacts.

## Verifier audit notes
Confirmed `draft` by `historian_verifier` (2026-05-10). The source is a live web resource with no version pin, no DOI, and no download date or snapshot. The URL is independently resolvable but the content is not frozen. This note cannot advance until the creator downloads a versioned snapshot of the parameter table (CSV or text file) and records the access date and file hash, or until IUCr releases a DOI-stamped dataset version.
