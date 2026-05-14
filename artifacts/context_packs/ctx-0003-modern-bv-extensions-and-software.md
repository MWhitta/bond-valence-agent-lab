---
schema_version: '0.1'
id: ctx-0003-modern-bv-extensions-and-software
type: context_pack
title: Modern Bond-Valence Extensions and Software
status: draft
created: '2026-05-10'
updated: "2026-05-10"
owners:
- historian_creator
- historian_verifier
scope:
  allowed_reads:
  - evi-0005-adams-2001-bond-softness
  - evi-0009-chen-adams-2017-softbv-params
  - evi-0028-chen-wong-adams-2019-softbv-tool
  - evi-0029-iucr-bv-parameter-database
  - evi-0030-brown-poeppelmeier-2014-springer
  - evi-0031-high-throughput-bv-li-conductors-2015
  - evi-0032-ml-screening-factor-softbv-2024
  - evi-0033-bv-pathway-analyzer-2021
  allowed_writes:
  - artifacts/context_packs/ctx-0003-modern-bv-extensions-and-software.md
source_provenance:
  external_sources: []
  read_records:
    - source_id: evi-0005-adams-2001-bond-softness
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0009-chen-adams-2017-softbv-params
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0028-chen-wong-adams-2019-softbv-tool
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0029-iucr-bv-parameter-database
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0030-brown-poeppelmeier-2014-springer
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0031-high-throughput-bv-li-conductors-2015
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0032-ml-screening-factor-softbv-2024
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0033-bv-pathway-analyzer-2021
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
inputs: []
citations:
- evi-0005-adams-2001-bond-softness
- evi-0009-chen-adams-2017-softbv-params
- evi-0028-chen-wong-adams-2019-softbv-tool
- evi-0029-iucr-bv-parameter-database
- evi-0030-brown-poeppelmeier-2014-springer
- evi-0031-high-throughput-bv-li-conductors-2015
- evi-0032-ml-screening-factor-softbv-2024
- evi-0033-bv-pathway-analyzer-2021
links:
  evidence_notes:
  - evi-0005-adams-2001-bond-softness
  - evi-0009-chen-adams-2017-softbv-params
  - evi-0028-chen-wong-adams-2019-softbv-tool
  - evi-0029-iucr-bv-parameter-database
  - evi-0030-brown-poeppelmeier-2014-springer
  - evi-0031-high-throughput-bv-li-conductors-2015
  - evi-0032-ml-screening-factor-softbv-2024
  - evi-0033-bv-pathway-analyzer-2021
  supersedes: []
  superseded_by: []
gates:
  historian_review: pending
  citation_audit: pending
meta:
  scope_tags:
  - softBV
  - bond_valence_software
  - fast_ion_conductors
  - machine_learning
  - high_throughput
  - battery
  - applications
---

## Scope
This pack covers the post-2000 extension of the bond-valence model into software tools, parameter databases, and applied materials-discovery contexts (especially solid electrolytes and battery materials). It focuses on Adams and collaborators' softBV line of work and high-throughput applications. It excludes canonical BV theory (ctx-0001), screening physics (ctx-0002), and the PRL's derivation (ctx-0004).

## Included evidence notes
- evi-0005 — Adams 2001 (Acta Cryst. B): introduced bond softness as a pair-specific parameter b; foundation for the softBV parameterization.
- evi-0009 — Chen & Adams 2017 (IUCrJ): softness-sensitive parameters for 706 cation–anion pairs; 15,523 cation environments; pair-specific b values from ICSD regression.
- evi-0028 — Chen, Wong & Adams 2019 (Acta Cryst. B): softBV software tool for fast-ion-conductor screening; bond-valence force field; high-throughput capable.
- evi-0029 — IUCr bond-valence parameter database (online): aggregated R0/b table; live resource; unversioned.
- evi-0030 — Brown & Poeppelmeier 2014 (Springer, Structure and Bonding vol. 158): edited review volume; Adams chapter on ionic conduction and energy storage.
- evi-0031 — Unknown 2015 (Scientific Reports): high-throughput BV + DFT screening for Li-ion conductors. [Authors draft — needs verification.]
- evi-0032 — Unknown 2024 (Digital Discovery): ML of softBV screening factor (GPR-NN approach). [Authors draft — needs verification.]
- evi-0033 — Unknown 2021 (Chem. Mater.): Bond Valence Pathway Analyzer integrated in softBV. [Authors draft — needs verification.]

## Established background
1. The bond-softness parameter b is pair-specific, varying from ~0.25 Å to ~0.55 Å across ion pairs; this was established by Adams 2001 and systematized in Chen & Adams 2017.
2. The softBV force field (Chen, Wong & Adams 2019) enables rapid (~10⁵× faster than DFT) prediction of ion migration barriers and site energies in solid electrolyte candidates.
3. High-throughput screening combining bond-valence methods with DFT is an established paradigm for solid-state lithium conductor discovery (2015+).
4. Machine learning (GPR-NN) can be applied to predict softBV screening factors, with ~1% accuracy in structural parameter prediction (2024).

## Known unknowns
- Whether the softBV parameters are transferable across structure types without recalibration.
- The accuracy ceiling of bond-valence force-field methods relative to DFT for predicting migration barriers in highly disordered or amorphous systems.
- Whether ML-enhanced softBV (evi-0032) can supplant explicit DFT for arbitrary new chemistries.

## Exclusions
- Foundational BV theory and parameter tables → ctx-0001
- Screening physics → ctx-0002
- PRL derivation → ctx-0004
- Bond-length distribution statistics without direct software application → ctx-0001

## Refresh trigger
New major softBV release; new Adams-group parameter set; a machine-learning BV model that displaces the softBV force-field approach.

## Curator audit notes
**historian_creator note (pre-audit):** Three evidence notes in this pack (evi-0031, evi-0032, evi-0033) have unverified authors and are draft. These should be frozen by historian_verifier before this pack is promoted from draft to current. The IUCr parameter database (evi-0029) also lacks versioning.

**historian_verifier audit (2026-05-10):** This pack remains at `draft`. Citation-gate check failed: five cited evidence_notes are not at `provisional`:
- evi-0005 (Adams 2001) — `draft`; missing DOI.
- evi-0029 (IUCr BV database) — `draft`; no version pin.
- evi-0031 (high-throughput BV 2015) — `draft`; authors unknown.
- evi-0032 (ML softBV 2024) — `draft`; authors unknown.
- evi-0033 (BV pathway analyzer 2021) — `draft`; authors unknown.

No smuggled conjecture detected. Background claims #1-#4 are well-supported. Claim #3 ("High-throughput screening combining bond-valence methods with DFT is an established paradigm … 2015+") cites evi-0031 (draft). The claim is plausible given the broader literature but cannot be cited from this pack until evi-0031 advances to `provisional`. This is a citation-gate blocker, not a smuggled-conjecture flag.

**Blocker path to `current`**: Creator must (1) find Adams 2001 DOI and update evi-0005; (2) download and version-pin IUCr BV parameter table (evi-0029); (3) identify authors for evi-0031, evi-0032, evi-0033 and update their notes.
