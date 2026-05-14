---
schema_version: "0.1"
id: evi-0033-bv-pathway-analyzer-2021
type: evidence_note
title: "Bond Valence Pathway Analyzer — An Automatic Rapid Screening Tool for Fast Ion Conductors within softBV"
status: draft
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0033-bv-pathway-analyzer-2021.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://pubs.acs.org/doi/10.1021/acs.chemmater.0c03893"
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
  year: 2021
  venue: Chemistry of Materials (ACS)
  extraction_method: search_result
  external_refs:
    doi: 10.1021/acs.chemmater.0c03893
    url: https://pubs.acs.org/doi/10.1021/acs.chemmater.0c03893
  scope_tags: [softBV, bond_valence_pathway, fast_ion_conductors, screening, automation, software]
---

## Source identity
Unknown authors (2021). Bond Valence Pathway Analyzer — An Automatic Rapid Screening Tool for Fast Ion Conductors within softBV. *Chemistry of Materials* (ACS). DOI: 10.1021/acs.chemmater.0c03893

## Frozen artifact path or export
External only (ACS; DOI stable). URL: https://pubs.acs.org/doi/10.1021/acs.chemmater.0c03893

## Extraction method
Web-search discovery. DOI confirmed. Authors not captured from search snippet; year estimated as 2021 from ACS DOI pattern (10.1021/acs.chemmater.0c03893 suggests 2020 submission, 2021 publication). Status draft.

## Supported factual claims
- Describes the Bond Valence Pathway Analyzer (BVPA), an automated tool integrated into softBV for rapid identification of ion migration pathways in crystal structures.
- Provides comprehensive, automated access to ion transport topology (pathway connectivity, dimensionality, percolation thresholds) from CIF files.

## Known limitations
- Authors not identified; year uncertain; status draft.
- Abstract not read directly; content inferred from title and search description.

## Refresh trigger
Freeze after verifying authors and year. Superseded by new softBV functionality releases.

## Verifier audit notes
Confirmed `draft` by `historian_verifier` (2026-05-10). Author list is "unknown"; year is marked as "estimated." DOI (10.1021/acs.chemmater.0c03893) is present and the ACS URL is independently resolvable. The DOI suffix `0c03893` suggests a 2020 submission, consistent with 2021 publication in Chem. Mater. Creator must retrieve the author list from the ACS article page and confirm the publication year before promotion.
