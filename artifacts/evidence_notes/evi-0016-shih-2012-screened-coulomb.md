---
schema_version: "0.1"
id: evi-0016-shih-2012-screened-coulomb
type: evidence_note
title: "Screened Coulomb interaction of localized electrons in solids from first principles"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0016-shih-2012-screened-coulomb.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://link.aps.org/doi/10.1103/PhysRevB.85.045132"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0016.pdf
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
  authors: [Shih, B.-C., Zhang, Y., Zhang, W., Zhang, P.]
  year: 2012
  venue: Physical Review B
  extraction_method: abstract_only
  external_refs:
    doi: 10.1103/PhysRevB.85.045132
    url: https://link.aps.org/doi/10.1103/PhysRevB.85.045132
    bib_refs:
      prl: Shih2012
  scope_tags: [screened_Coulomb, cRPA, localized_electrons, first_principles, Hubbard_U, screening]
---

## Source identity
Shih, B.-C., Zhang, Y., Zhang, W., and Zhang, P. (2012). Screened Coulomb interaction of localized electrons in solids from first principles. *Physical Review B*, 85(4), 045132. DOI: 10.1103/PhysRevB.85.045132

## Frozen artifact path or export
External only (APS; DOI stable). URL: https://link.aps.org/doi/10.1103/PhysRevB.85.045132

## Extraction method
Bib metadata + APS abstract. Full text not read.

## Supported factual claims
- Computes the screened Coulomb interaction for localized (d or f) electrons in transition-metal and rare-earth oxides using first-principles methods.
- Provides a real-space analysis of how the Coulomb interaction is screened as a function of distance, giving insight into the effective range of the interaction.
- Cited by the PRL alongside Aryasetiawan 2004 as evidence that screened Coulomb interactions in solids take an exponential (Yukawa-type) form at bond distances.

## Known limitations
- Abstract only; the specific functional form of the screened interaction and its comparison to a Yukawa exponential is not verified here from the paper text.
- The claim that screening yields a Yukawa-type exponential is central to the PRL argument; historian_verifier should read this paper to verify the functional form.

## Refresh trigger
Watch PRB for follow-up first-principles screening studies that either confirm or refute the Yukawa-type form at bond distances.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0016.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

