---
schema_version: "0.1"
id: evi-0017-ashcroft-mermin-1976-ssp
type: evidence_note
title: "Solid State Physics"
status: provisional
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0017-ashcroft-mermin-1976-ssp.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "bib_key:AshcroftMermin1976"
      source_type: book
      access_date: "2026-05-10"
      snapshot: null
  read_records:
    - source_id: primary
      method: secondary_summary
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0002-yukawa-screened-coulomb-foundations]
meta:
  source_type: book
  authors: [Ashcroft, N.W., Mermin, N.D.]
  year: 1976
  venue: Holt, Rinehart and Winston
  extraction_method: secondary_summary
  external_refs:
    isbn: "978-0-03-083993-1"
    bib_refs:
      prl: AshcroftMermin1976
  scope_tags: [solid_state_physics, Thomas_Fermi, Lindhard, screening, dielectric_function, textbook]
---

## Source identity
Ashcroft, N. W., and Mermin, N. D. (1976). *Solid State Physics*. Holt, Rinehart and Winston.

## Frozen artifact path or export
External only (textbook; widely reprinted by Cengage/Thomson). ISBN 978-0-03-083993-1.

## Extraction method
Bib metadata + standard textbook content (chapters on Thomas-Fermi screening, dielectric response, and the Lindhard function are among the most-read sections of condensed matter textbooks). Full text not read in this run.

## Supported factual claims
- Chapter 17 (Dielectric Properties of Metals) derives Thomas-Fermi screening and the Lindhard dielectric function, showing that the static Thomas-Fermi limit gives a screened Coulomb potential of the form φ(r) ∝ (e/r) exp(−k_TF r).
- Provides the standard derivation of the Thomas-Fermi screening wavevector k_TF and its relationship to the density of states at the Fermi level.
- Covers the Friedel oscillations that arise beyond the Thomas-Fermi approximation in the full Lindhard response.

## Known limitations
- No DOI; ISBN is the stable identifier.
- Specific chapter and page numbers for claims above not verified in this run (claims are from standard secondary descriptions of A&M).
- The textbook treats metallic screening; applicability to ionic insulators (the bond-valence context) requires extrapolation.

## Refresh trigger
No new edition since 1976 (the text is considered definitive but dated). Refresh if a revised or updated edition appears.
