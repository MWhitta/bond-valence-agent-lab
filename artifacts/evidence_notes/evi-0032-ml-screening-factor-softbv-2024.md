---
schema_version: "0.1"
id: evi-0032-ml-screening-factor-softbv-2024
type: evidence_note
title: "Machine learning the screening factor in the soft bond valence approach for rapid crystal structure estimation"
status: draft
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0032-ml-screening-factor-softbv-2024.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://pubs.rsc.org/en/content/articlehtml/2024/dd/d4dd00152d"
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
  year: 2024
  venue: Digital Discovery (RSC)
  extraction_method: search_result
  external_refs:
    doi: 10.1039/D4DD00152D
    url: https://pubs.rsc.org/en/content/articlehtml/2024/dd/d4dd00152d
  scope_tags: [machine_learning, softBV, screening_factor, crystal_structure, bond_valence, neural_network, GPR]
---

## Source identity
Unknown authors (2024). Machine learning the screening factor in the soft bond valence approach for rapid crystal structure estimation. *Digital Discovery* (RSC). DOI: 10.1039/D4DD00152D

## Frozen artifact path or export
External only (RSC; DOI stable). URL: https://pubs.rsc.org/en/content/articlehtml/2024/dd/d4dd00152d

## Extraction method
Web-search discovery. DOI confirmed. Authors not captured from search snippet. Abstract read partially from search snippet.

## Supported factual claims
- Applies machine learning (specifically GPR-NN, a hybrid of Gaussian process regression and neural network) to predict the softBV screening factor from chemical composition.
- GPR-NN outperforms simple neural networks and linear regression, predicting structural parameters of new ceramics with accuracy on the order of 1%.
- Demonstrates that ML can enhance the softBV approach for rapid crystal structure prescreening.

## Known limitations
- Authors not identified; provenance incomplete. Status draft.
- Abstract/snippet only; full methodology not read.

## Refresh trigger
Freeze after verifying authors. Superseded by new ML-BV integration papers.

## Verifier audit notes
Confirmed `draft` by `historian_verifier` (2026-05-10). Author list is "unknown." DOI (10.1039/D4DD00152D) and RSC URL are present and are independently resolvable identifiers. The DOI format matches RSC Digital Discovery 2024 convention. Creator must retrieve the author list from the RSC article page and update `meta.authors` before promotion.
