---
schema_version: "0.1"
id: evi-0015-aryasetiawan-2004-crpa
type: evidence_note
title: "Frequency-dependent local interactions and low-energy effective models from electronic structure calculations"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0015-aryasetiawan-2004-crpa.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://link.aps.org/doi/10.1103/PhysRevB.70.195104"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0015.pdf
  read_records:
    - source_id: primary
      method: abstract_only
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0002-yukawa-screened-coulomb-foundations]
meta:
  source_type: journal_article
  authors: [Aryasetiawan, F., Imada, M., Georges, A., Kotliar, G., Biermann, S., Lichtenstein, A.I.]
  year: 2004
  venue: Physical Review B
  extraction_method: abstract_only
  external_refs:
    doi: 10.1103/PhysRevB.70.195104
    url: https://link.aps.org/doi/10.1103/PhysRevB.70.195104
    bib_refs:
      prl: Aryasetiawan2004
  scope_tags: [cRPA, constrained_RPA, screened_Coulomb, Hubbard_U, electronic_structure, many_body, screening]
---

## Source identity
Aryasetiawan, F., Imada, M., Georges, A., Kotliar, G., Biermann, S., and Lichtenstein, A. I. (2004). Frequency-dependent local interactions and low-energy effective models from electronic structure calculations. *Physical Review B*, 70(19), 195104. DOI: 10.1103/PhysRevB.70.195104

## Frozen artifact path or export
External only (APS; DOI stable). URL: https://link.aps.org/doi/10.1103/PhysRevB.70.195104

## Extraction method
Bib metadata + APS abstract. Full text not read. The paper is the founding reference for the constrained random-phase approximation (cRPA), which is widely described in subsequent reviews (see also Shih 2012).

## Supported factual claims
- Introduced the constrained random-phase approximation (cRPA), which computes the frequency-dependent effective Coulomb interaction U(ω) for a chosen subset of correlated orbitals by excluding those orbitals from the polarization function.
- cRPA provides a first-principles route to the Hubbard U parameter for DFT+U and dynamical mean-field theory (DMFT) calculations.
- The screened Coulomb interaction W(r,r',ω) is obtained from the full polarization P via W = ε^{-1} v, where v is the bare Coulomb interaction and ε is the dielectric function.

## Known limitations
- Abstract only; full derivation not read here.
- The relationship between cRPA screening and the bond-valence Yukawa screening (as argued in the PRL) is a conjecture of the PRL manuscript, not established in this paper.
- cRPA has known issues with overscreening in strongly correlated systems (see Shih 2012 for one assessment).

## Refresh trigger
Superseded by new methodological improvements to cRPA (spectral cRPA, bridging cRPA and linear response — active area 2024–2026); watch APS PRB for new formulations.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0015.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

