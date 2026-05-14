---
schema_version: "0.1"
id: evi-0023-brese-okeeffe-1991-parameters
type: evidence_note
title: "Bond-valence parameters for solids"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0023-brese-okeeffe-1991-parameters.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://onlinelibrary.wiley.com/doi/abs/10.1107/S0108768190011041"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0023.pdf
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
  authors: [Brese, N.E., O'Keeffe, M.]
  year: 1991
  venue: Acta Crystallographica Section B
  extraction_method: search_result
  external_refs:
    doi: 10.1107/S0108768190011041
    url: https://onlinelibrary.wiley.com/doi/abs/10.1107/S0108768190011041
  scope_tags: [bond_valence, parameters, solids, parameter_table, foundational]
---

## Source identity
Brese, N. E., and O'Keeffe, M. (1991). Bond-valence parameters for solids. *Acta Crystallographica Section B*, 47, 192–197. DOI: 10.1107/S0108768190011041

## Frozen artifact path or export
External only (IUCr; DOI stable). PDF at http://web.mit.edu/x-ray/Summer_School_Material/Breese_OKeefe_1991.pdf (MIT open copy).

## Extraction method
Web-search discovery. Not in PRL bib but is a canonical intermediate bond-valence parameter table between Brown & Altermatt 1985 and Gagné & Hawthorne 2015. Bib metadata confirmed; abstract read via Wiley link.

## Supported factual claims
- Tabulated bond-valence parameters (R0 values) for a much wider range of cation–anion pairs than Brown & Altermatt 1985, including many non-oxide pairs.
- Used the universal b = 0.37 Å of Brown & Altermatt 1985 rather than pair-specific b.
- Remains a widely used parameter set for inorganic crystal structure analysis; many software packages default to Brese & O'Keeffe 1991 parameters.

## Known limitations
- Abstract-only read (not full text); specific pair coverage and regression procedure not independently verified.
- Uses fixed b = 0.37 Å; this assumption is known to be inaccurate for soft ion pairs (Adams 2001).
- Not in the PRL bib file; its absence from the PRL reference list is itself a notable choice (suggests the PRL relies on the newer Gagné-Hawthorne and Adams/Chen parameterizations).

## Refresh trigger
Superseded in principle by Gagné & Hawthorne 2015 (oxygen pairs) and Chen & Adams 2017 (broader coverage); but Brese-O'Keeffe remains in common use and should be cited when discussing the standard parameter table tradition.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0023.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

