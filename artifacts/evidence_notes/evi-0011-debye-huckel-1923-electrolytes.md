---
schema_version: "0.1"
id: evi-0011-debye-huckel-1923-electrolytes
type: evidence_note
title: "Zur Theorie der Elektrolyte (On the theory of electrolytes)"
status: provisional
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0011-debye-huckel-1923-electrolytes.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "bib_key:Debye1923"
      source_type: journal_article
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
  source_type: journal_article
  authors: [Debye, P., Hückel, E.]
  year: 1923
  venue: Physikalische Zeitschrift
  extraction_method: secondary_summary
  external_refs:
    bib_refs:
      prl: Debye1923
  scope_tags: [Debye_Hückel, screened_Coulomb, electrolytes, screening_length, classical_electrostatics, foundational]
---

## Source identity
Debye, P., and Hückel, E. (1923). Zur Theorie der Elektrolyte. *Physikalische Zeitschrift*, 24, 185–206. (No DOI; pre-DOI era journal.)

## Frozen artifact path or export
External only (historical journal; no stable DOI). German text; widely translated and discussed.

## Extraction method
Bib metadata + universal secondary literature. The Debye-Hückel theory is canonical in physical chemistry and electrochemistry; its results are reproduced in every relevant textbook (Atkins, Bockris, etc.). Original German text not read.

## Supported factual claims
- Introduced the Debye screening length λ_D = (ε k_B T / 2 e² n_0)^{1/2} for an electrolyte, where ε is the dielectric constant, k_B is Boltzmann's constant, T is temperature, e is electron charge, and n_0 is the ionic number density.
- Showed that the Coulomb potential in an electrolyte is screened exponentially: φ(r) ∝ (z e / r) exp(−r/λ_D).
- Demonstrated that the long-range Coulomb 1/r potential is converted into a Yukawa-type potential by the presence of a mobile ionic atmosphere (counterion cloud).
- The Debye-Hückel screening length is the classical analog of the Thomas-Fermi screening length in metals.

## Known limitations
- Original German text not read; all claims from secondary sources.
- The Debye-Hückel theory applies to dilute electrolytes; its range of validity (low ionic strength) is not fully documented here.
- No DOI available; provenance is unambiguous by author/year/journal but cannot be verified by DOI lookup.

## Refresh trigger
Historical document; no new edition. Refresh only if a new historical reanalysis re-attributes the derivation.
