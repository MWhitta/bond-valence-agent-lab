---
schema_version: "0.1"
id: evi-0014-shannon-1976-ionic-radii
type: evidence_note
title: "Revised effective ionic radii and systematic studies of interatomic distances in halides and chalcogenides"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0014-shannon-1976-ionic-radii.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "doi:10.1107/S0567739476001551"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0014.pdf
  read_records:
    - source_id: primary
      method: secondary_summary
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0001-brown-bond-valence-canon]
meta:
  source_type: journal_article
  authors: [Shannon, R.D.]
  year: 1976
  venue: Acta Crystallographica Section A
  extraction_method: secondary_summary
  external_refs:
    doi: 10.1107/S0567739476001551
    bib_refs:
      prl: Shannon1976
  scope_tags: [ionic_radii, crystal_chemistry, interatomic_distances, coordination_number, halides, chalcogenides]
---

## Source identity
Shannon, R. D. (1976). Revised effective ionic radii and systematic studies of interatomic distances in halides and chalcogenides. *Acta Crystallographica Section A*, 32(5), 751–767. DOI: 10.1107/S0567739476001551

## Frozen artifact path or export
External only (IUCr journal; DOI stable).

## Extraction method
Bib metadata + widely cited secondary literature. Shannon ionic radii are among the most-cited crystallographic datasets (cited > 50,000 times). Full text not read; content is universally described in crystal chemistry textbooks.

## Supported factual claims
- Compiled revised effective ionic radii for nearly all ions in common oxidation states, as a function of coordination number.
- Demonstrated that interatomic distances R(M–X) ≈ r_M + r_X, where r_M and r_X are the ionic radii of the cation and anion, respectively.
- Provides the empirical basis for the R0 reference length in bond-valence formulae: R0 is closely related to the sum of Shannon radii for the relevant ion pair.
- Radii are reported for halide and chalcogenide environments; oxide values for reference.

## Known limitations
- Full text not read; specific tables not independently verified here.
- Shannon radii are coordination-number-dependent; the CN-dependence adds a layer of complexity when comparing to bond-valence R0 values.
- Later radius compilations (e.g., Gagné & Hawthorne 2016–2020 bond-length series) provide more precise data for specific environments.

## Refresh trigger
Shannon 1976 is the canonical reference; no new edition expected. Superseded in precision by more recent bond-length distribution studies for specific ion pairs.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0014.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

