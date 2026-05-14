---
schema_version: "0.1"
id: evi-0012-thomas-1927-atomic-fields
type: evidence_note
title: "The calculation of atomic fields"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0012-thomas-1927-atomic-fields.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "doi:10.1017/S0305004100011683"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0012.pdf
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
  source_type: journal_article
  authors: [Thomas, L.H.]
  year: 1927
  venue: Mathematical Proceedings of the Cambridge Philosophical Society
  extraction_method: secondary_summary
  external_refs:
    doi: 10.1017/S0305004100011683
    bib_refs:
      prl: Thomas1927
  scope_tags: [Thomas_Fermi, atomic_structure, screening, electron_density, statistical_model, foundational]
---

## Source identity
Thomas, L. H. (1927). The calculation of atomic fields. *Mathematical Proceedings of the Cambridge Philosophical Society*, 23(5), 542–548. DOI: 10.1017/S0305004100011683

## Frozen artifact path or export
External only (Cambridge University Press; DOI stable).

## Extraction method
Bib metadata + universal secondary literature. The Thomas-Fermi model is canonical in atomic physics and condensed matter; its derivation is reproduced in every quantum mechanics textbook (e.g., Ashcroft & Mermin Ch. 17). Original text not read.

## Supported factual claims
- Introduced the Thomas-Fermi statistical model of the atom: treats electrons as a uniform electron gas in a slowly varying external potential, leading to a nonlinear ODE for the electron density.
- The Thomas-Fermi screening length in a uniform electron gas is k_TF = (4 m_e e² k_F / ℏ² π)^{1/2} (in Gaussian units), which sets the characteristic distance over which a point charge is screened.
- Provides the foundation for all subsequent linear-response (Lindhard, RPA) and nonlinear (DFT) screening theories.

## Known limitations
- Original text not read; claims from standard textbook accounts.
- Thomas-Fermi is a semiclassical approximation valid only for slowly varying potentials; it does not capture Friedel oscillations or quantum exchange-correlation effects (corrected by Lindhard 1954 and later DFT).

## Refresh trigger
Historical document; no new edition. Complementary to Fermi 1928 (which arrived independently at the same model); both should be cited together.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0012.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

