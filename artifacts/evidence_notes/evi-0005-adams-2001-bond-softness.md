---
schema_version: "0.1"
id: evi-0005-adams-2001-bond-softness
type: evidence_note
title: "Relationship between bond valence and bond softness of alkali halides and chalcogenides"
status: draft
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0005-adams-2001-bond-softness.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "bib_key:Adams2001"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: null
  read_records:
    - source_id: primary
      method: bib_metadata_only
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0003-modern-bv-extensions-and-software]
meta:
  source_type: journal_article
  authors: [Adams, S.]
  year: 2001
  venue: Acta Crystallographica Section B
  extraction_method: bib_metadata_only
  external_refs:
    bib_refs:
      prl: Adams2001
  scope_tags: [bond_valence, bond_softness, parameters, alkali_halides, chalcogenides, softBV]
---

## Source identity
Adams, S. (2001). Relationship between bond valence and bond softness of alkali halides and chalcogenides. *Acta Crystallographica Section B*, 57(3), 278–287.

## Frozen artifact path or export
External only (IUCr journal). No DOI recorded in PRL bib entry; IUCr DOI pattern would be 10.1107/S0108768101002828 (unverified — flag for historian_verifier).

## Extraction method
Bib metadata only. No DOI in source bib; abstract not accessed. Content described via secondary literature (Chen & Adams 2017; softBV website references page at https://www.softbv.net/references.html).

## Supported factual claims
- Introduced the concept of "bond softness" as a pair-specific parameter related to the exponential decay constant b in the bond-valence formula s = exp((R0 − R)/b).
- Showed that b is not universal (contra Brown & Altermatt 1985's b = 0.37 Å) but varies systematically with the softness of the ion pair.
- Foundation paper for the softBV parameterization that Adams later developed into software.

## Known limitations
- No DOI in PRL bib; DOI should be verified before promoting to frozen.
- Abstract and full text not read; claims above are reconstructed from later Adams/Chen papers that cite this work.
- The exact regression procedure, data set, and range of ion pairs covered is not documented here.

## Refresh trigger
Superseded in scope by Chen & Adams 2017 (IUCrJ), which extends the softness-sensitive parameterization to 706 cation–anion pairs. This 2001 paper remains the foundational reference for the concept.
