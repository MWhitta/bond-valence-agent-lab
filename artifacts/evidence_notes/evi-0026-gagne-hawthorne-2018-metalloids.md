---
schema_version: "0.1"
id: evi-0026-gagne-hawthorne-2018-metalloids
type: evidence_note
title: "Bond-length distributions for ions bonded to oxygen: metalloids and post-transition metals"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0026-gagne-hawthorne-2018-metalloids.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://onlinelibrary.wiley.com/doi/abs/10.1107/S2052520617017437"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0026.pdf
  read_records:
    - source_id: primary
      method: search_result
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0001-brown-bond-valence-canon]
meta:
  source_type: journal_article
  authors: [Gagné, O.C., Hawthorne, F.C.]
  year: 2018
  venue: Acta Crystallographica Section B
  extraction_method: abstract_only
  external_refs:
    doi: 10.1107/S2052520617017437
    url: https://onlinelibrary.wiley.com/doi/abs/10.1107/S2052520617017437
  scope_tags: [bond_length_distributions, metalloids, post_transition_metals, oxygen, crystal_chemistry, statistics]
---

## Source identity
Gagné, O. C., and Hawthorne, F. C. (2018). Bond-length distributions for ions bonded to oxygen: metalloids and post-transition metals. *Acta Crystallographica Section B*, 74(1). DOI: 10.1107/S2052520617017437

## Frozen artifact path or export
External only (IUCr; DOI stable). PMC open access: https://pmc.ncbi.nlm.nih.gov/articles/PMC5798398/

## Extraction method
Web-search discovery (third paper in the Gagné-Hawthorne series). Bib metadata confirmed via PMC and Wiley. Abstract read via PMC.

## Supported factual claims
- Reports bond-length distributions for 9 metalloid ions and 11 post-transition metal ions bonded to O²⁻.
- Dataset: 33 configurations of metalloid ions (21,761 bond lengths; 5279 coordination polyhedra; 2575 crystal structure refinements); 56 configurations for post-transition metals (10,723 bond lengths; 1821 polyhedra; 1143 refinements).
- Part of the five-paper Gagné-Hawthorne series on bond-length distributions for ions bonded to oxygen.

## Known limitations
- Abstract read, not full text; specific distribution shapes and anomalies not extracted.
- Coverage restricted to bond lengths for metalloids/post-transition metals bonded to O²⁻; other anions not covered.

## Refresh trigger
Same as evi-0025: five-part series is complete; refresh if superseded by a new comprehensive analysis.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0026.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

