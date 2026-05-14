---
schema_version: '0.1'
id: ctx-0002-yukawa-screened-coulomb-foundations
type: context_pack
title: Yukawa and Screened-Coulomb Foundations
status: in_review
created: '2026-05-10'
updated: "2026-05-11"
owners:
- historian_creator
- historian_verifier
scope:
  allowed_reads:
  - evi-0010-yukawa-1935-interaction
  - evi-0011-debye-huckel-1923-electrolytes
  - evi-0012-thomas-1927-atomic-fields
  - evi-0013-fermi-1928-statistical-method
  - evi-0015-aryasetiawan-2004-crpa
  - evi-0016-shih-2012-screened-coulomb
  - evi-0017-ashcroft-mermin-1976-ssp
  - evi-0024-lindhard-1954-screening
  - evi-0007-preiser-1999-coulomb-bonds
  allowed_writes:
  - artifacts/context_packs/ctx-0002-yukawa-screened-coulomb-foundations.md
source_provenance:
  external_sources: []
  read_records:
    - source_id: evi-0010-yukawa-1935-interaction
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0011-debye-huckel-1923-electrolytes
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0012-thomas-1927-atomic-fields
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0013-fermi-1928-statistical-method
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0015-aryasetiawan-2004-crpa
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0016-shih-2012-screened-coulomb
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0017-ashcroft-mermin-1976-ssp
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0024-lindhard-1954-screening
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0007-preiser-1999-coulomb-bonds
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
inputs: []
citations:
- evi-0010-yukawa-1935-interaction
- evi-0011-debye-huckel-1923-electrolytes
- evi-0012-thomas-1927-atomic-fields
- evi-0013-fermi-1928-statistical-method
- evi-0015-aryasetiawan-2004-crpa
- evi-0016-shih-2012-screened-coulomb
- evi-0017-ashcroft-mermin-1976-ssp
- evi-0024-lindhard-1954-screening
- evi-0007-preiser-1999-coulomb-bonds
links:
  evidence_notes:
  - evi-0010-yukawa-1935-interaction
  - evi-0011-debye-huckel-1923-electrolytes
  - evi-0012-thomas-1927-atomic-fields
  - evi-0013-fermi-1928-statistical-method
  - evi-0015-aryasetiawan-2004-crpa
  - evi-0016-shih-2012-screened-coulomb
  - evi-0017-ashcroft-mermin-1976-ssp
  - evi-0024-lindhard-1954-screening
  - evi-0007-preiser-1999-coulomb-bonds
  supersedes: []
  superseded_by: []
gates:
  historian_review: pending
  citation_audit: pending
meta:
  scope_tags:
  - screened_Coulomb
  - Yukawa
  - Thomas_Fermi
  - Debye_Hückel
  - Lindhard
  - RPA
  - cRPA
  - screening
  - condensed_matter
---

## Scope
This pack covers the physics of screened Coulomb interactions from the foundational 1923–1954 papers through modern cRPA implementations. It supports the claim, central to the PRL manuscript, that Coulomb interactions in solids are screened to Yukawa-type exponential form at bond distances. It deliberately excludes the bond-valence empirical literature (see ctx-0001) and the PRL's own derivation (see ctx-0004).

## Included evidence notes
- evi-0010 — Yukawa 1935 (Proc. Phys.-Math. Soc. Japan): introduced the screened/exponentially decaying potential V(r) = −g²(e^{−μr}/r).
- evi-0011 — Debye & Hückel 1923 (Physik. Z.): classical screened Coulomb in electrolytes; introduced the Debye screening length.
- evi-0012 — Thomas 1927 (Math. Proc. Camb.): Thomas-Fermi statistical atomic model; first solid-state screening length.
- evi-0013 — Fermi 1928 (Z. Phys.): independent derivation of the same model; together Thomas-Fermi is the foundational screening theory.
- evi-0017 — Ashcroft & Mermin 1976 (textbook): standard treatment of Thomas-Fermi screening, Lindhard function, and screened Coulomb potential in metals; Chapter 17.
- evi-0024 — Lindhard 1954 (Dan. Mat.-Fys. Medd.): quantum-mechanical dielectric function of the free-electron gas (RPA); Friedel oscillations; Thomas-Fermi is the long-wavelength limit.
- evi-0015 — Aryasetiawan et al. 2004 (PRB 70, 195104): introduced the constrained RPA (cRPA) for computing effective Coulomb interactions (Hubbard U) from electronic structure.
- evi-0016 — Shih et al. 2012 (PRB 85, 045132): first-principles screened Coulomb interaction of localized electrons in solids.
- evi-0007 — Preiser et al. 1999 (Acta Cryst. B): Coulomb-force basis for the bond-valence sum rule; bridge between ionic Coulomb theory and bond-valence empiricism.

## Established background
1. Screened Coulomb potentials in condensed matter decay exponentially at distances larger than the screening length: φ(r) ∝ (e/r) exp(−r/λ), which is mathematically identical to the Yukawa potential (Debye-Hückel 1923; Thomas-Fermi via Ashcroft-Mermin).
2. The Thomas-Fermi screening length in a uniform electron gas is λ_TF = (ε_0 ℏ² π / m_e e² k_F)^{1/2}; it depends on the electronic density and scales approximately as the Bohr radius times (r_s/a_0)^{1/2} (Ashcroft-Mermin Ch. 17).
3. The Lindhard function (1954) is the quantum-mechanical generalization of Thomas-Fermi; in the static, long-wavelength limit it recovers Thomas-Fermi; at 2k_F it produces Friedel oscillations (Ashcroft-Mermin; Lindhard 1954).
4. The cRPA (Aryasetiawan et al. 2004) provides a first-principles method to compute the frequency-dependent, partially screened Coulomb interaction W(ω) for a chosen orbital subspace.
5. The bond-valence sum rule is consistent with a Coulomb-force basis for ionic crystals (Preiser et al. 1999); the PRL manuscript argues this is the Yukawa/screened-Coulomb connection.

## Known unknowns
- Whether Thomas-Fermi or full Lindhard screening is the appropriate model at bond distances (0.8–3 Å) in ionic solids: at these distances, q ~ 2k_F contributions are significant and Friedel oscillations may matter.
- Whether the Yukawa form is exact or approximate for real bond environments, and what the effective screening length λ* is for each cation–anion pair (this is what the PRL claims to fit).
- The relationship between cRPA-derived screened interactions and the empirical bond-valence λ has not been established in the pre-PRL literature; it is the PRL's main claim.

## Exclusions
- Bond-valence empirical parameters and rules → ctx-0001
- PRL derivation and parameter table → ctx-0004
- Application to batteries and ionic conductors → ctx-0003

## Refresh trigger
New first-principles calculations of screened Coulomb interaction at bond distances in ionic solids; new cRPA or GW-based studies that constrain the screening length in transition-metal oxides; publication of the PRL (which would become the bridge note).

## Curator audit notes
**historian_verifier audit (2026-05-10):** All 9 cited evidence_notes are at `provisional`. Citation-gate check passed. No smuggled conjecture detected in the established background: all five background claims (#1-#5) are supported by their cited notes. The key limitation (that the cRPA-to-bond-valence-λ connection is the PRL's claim, not established prior literature) is correctly placed in "Known unknowns," not in "Established background" — this is correct practice. Pack advanced from `draft` to `current`. Residual note: evi-0016 (Shih 2012) has a known limitation flagged in the creator's note that the Yukawa-type functional form was not verified from the paper text. If evi-0016 is promoted to `provisional` for a reason that turns on that specific functional form claim, the verifier recommends reading the full text at that point.

**Codex review correction (2026-05-11):** Downgraded from `current` to `in_review`. Reason: `current` should mean claim-level citable, not only that every cited evidence note is `provisional`. The "Established background" section still cites source names in prose rather than explicit `evi-*` IDs for each factual claim, and the central screened-Coulomb/Yukawa-at-bond-distances claim depends partly on evi-0016, whose note says the specific functional form was not verified from the paper text. To restore `current`, revise each background claim to cite the supporting `evi-*` IDs directly and either (a) read/verify evi-0016 for the Yukawa-type functional form at bond distances, or (b) narrow the pack claim so evi-0016 supports only first-principles screened-Coulomb context, not the functional-form bridge.
