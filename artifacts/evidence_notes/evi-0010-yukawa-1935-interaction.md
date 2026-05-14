---
schema_version: "0.1"
id: evi-0010-yukawa-1935-interaction
type: evidence_note
title: "On the interaction of elementary particles. I"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0010-yukawa-1935-interaction.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "doi:10.1143/PTPS.1.1"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0010.pdf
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
  authors: [Yukawa, H.]
  year: 1935
  venue: Proceedings of the Physico-Mathematical Society of Japan
  extraction_method: secondary_summary
  external_refs:
    doi: 10.1143/PTPS.1.1
    bib_refs:
      prl: Yukawa1935
  scope_tags: [Yukawa, screened_Coulomb, potential, nuclear_physics, foundational, meson_theory]
---

## Source identity
Yukawa, H. (1935). On the interaction of elementary particles. I. *Proceedings of the Physico-Mathematical Society of Japan*, 17, 48–57. DOI: 10.1143/PTPS.1.1

## Frozen artifact path or export
External only (journal; DOI stable via Progress of Theoretical Physics Supplement). Full text available via DOI.

## Extraction method
Bib metadata + abstract + widely summarized secondary literature. The Yukawa potential is among the most-cited results in theoretical physics; its form is reproduced in every quantum mechanics and nuclear physics textbook. Direct full-text reading not performed.

## Supported factual claims
- Introduced the Yukawa potential V(r) = −g² (e^{−μr}/r), a screened Coulomb potential that decays exponentially at distances r > 1/μ (the range of the interaction).
- Motivated by the requirement that the nuclear force be of finite range (as opposed to the infinite-range Coulomb 1/r potential).
- The parameter 1/μ sets the characteristic screening length; in modern condensed-matter applications, the analogous parameter is the Thomas-Fermi or Debye screening length.
- The potential interpolates between the Coulomb limit (μ → 0) and a pure exponential (μ → ∞).

## Known limitations
- Original paper not read; form of the potential is taken from universal secondary sources.
- The nuclear-physics motivation is different from the bond-valence application: in bond-valence, the Yukawa-type screening arises from electron density screening of nuclear charges, not from meson exchange.
- The connection between Yukawa's original derivation and the bond-valence application is made explicit in the PRL manuscript (YukawaScreeningRepo), not in the original 1935 paper.

## Refresh trigger
The original 1935 paper is a historical document; no new edition is expected. The note becomes stale only if a new historical-scholarship reassessment changes attribution.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0010.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

