---
schema_version: '0.1'
id: ctx-0001-brown-bond-valence-canon
type: context_pack
title: Brown Bond-Valence Canon
status: draft
created: '2026-05-10'
updated: "2026-05-10"
owners:
- historian_creator
- historian_verifier
scope:
  allowed_reads:
  - evi-0001-pauling-1929-principles
  - evi-0002-brown-altermatt-1985-parameters
  - evi-0003-brown-2009-review
  - evi-0004-brown-2016-book
  - evi-0006-gagne-hawthorne-2015-parameters
  - evi-0007-preiser-1999-coulomb-bonds
  - evi-0008-bosi-2014-mean-bond-length
  - evi-0014-shannon-1976-ionic-radii
  - evi-0023-brese-okeeffe-1991-parameters
  - evi-0025-gagne-hawthorne-2016-alkali
  - evi-0026-gagne-hawthorne-2018-metalloids
  - evi-0027-gagne-hawthorne-2020-transition-metals
  - evi-0030-brown-poeppelmeier-2014-springer
  allowed_writes:
  - artifacts/context_packs/ctx-0001-brown-bond-valence-canon.md
source_provenance:
  external_sources: []
  read_records:
    - source_id: evi-0001-pauling-1929-principles
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0002-brown-altermatt-1985-parameters
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0003-brown-2009-review
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0004-brown-2016-book
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0006-gagne-hawthorne-2015-parameters
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0007-preiser-1999-coulomb-bonds
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0008-bosi-2014-mean-bond-length
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0014-shannon-1976-ionic-radii
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0023-brese-okeeffe-1991-parameters
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0025-gagne-hawthorne-2016-alkali
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0026-gagne-hawthorne-2018-metalloids
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0027-gagne-hawthorne-2020-transition-metals
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0030-brown-poeppelmeier-2014-springer
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
inputs: []
citations:
- evi-0001-pauling-1929-principles
- evi-0002-brown-altermatt-1985-parameters
- evi-0003-brown-2009-review
- evi-0004-brown-2016-book
- evi-0006-gagne-hawthorne-2015-parameters
- evi-0007-preiser-1999-coulomb-bonds
- evi-0008-bosi-2014-mean-bond-length
- evi-0014-shannon-1976-ionic-radii
- evi-0023-brese-okeeffe-1991-parameters
- evi-0025-gagne-hawthorne-2016-alkali
- evi-0026-gagne-hawthorne-2018-metalloids
- evi-0027-gagne-hawthorne-2020-transition-metals
- evi-0030-brown-poeppelmeier-2014-springer
links:
  evidence_notes:
  - evi-0001-pauling-1929-principles
  - evi-0002-brown-altermatt-1985-parameters
  - evi-0003-brown-2009-review
  - evi-0004-brown-2016-book
  - evi-0006-gagne-hawthorne-2015-parameters
  - evi-0007-preiser-1999-coulomb-bonds
  - evi-0008-bosi-2014-mean-bond-length
  - evi-0014-shannon-1976-ionic-radii
  - evi-0023-brese-okeeffe-1991-parameters
  - evi-0025-gagne-hawthorne-2016-alkali
  - evi-0026-gagne-hawthorne-2018-metalloids
  - evi-0027-gagne-hawthorne-2020-transition-metals
  - evi-0030-brown-poeppelmeier-2014-springer
  supersedes: []
  superseded_by: []
gates:
  historian_review: pending
  citation_audit: pending
meta:
  scope_tags:
  - bond_valence
  - crystal_chemistry
  - ionic_crystals
  - parameters
  - review
  - foundational
---

## Scope
This pack covers the canonical bond-valence model literature from Pauling 1929 through Brown's IUCr book (2016) and the Gagné-Hawthorne parameterization series (2015–2020). It includes the primary parameter tables, the theoretical grounding (Preiser 1999), and supporting crystallographic data (Shannon radii). It deliberately excludes software implementations (see ctx-0003), the screened-Coulomb physics foundations (see ctx-0002), and the PRL's own derivation (see ctx-0004).

## Included evidence notes
- evi-0001 — Pauling 1929 (JACS): introduces electrostatic valency principle, direct precursor to bond-valence concept.
- evi-0002 — Brown & Altermatt 1985 (Acta Cryst. B): first systematic ICSD-based R0 table; exponential bond-valence formula established.
- evi-0003 — Brown 2009 (Chem. Rev.): 62-page review covering 2000–2008 developments; GII, ionic conduction, ferroelectrics.
- evi-0004 — Brown 2016 (OUP/IUCr book, 2nd ed.): definitive monograph; covers liquids, glasses, surfaces.
- evi-0006 — Gagné & Hawthorne 2015 (Acta Cryst. B): comprehensive R0/b co-optimization for oxygen pairs.
- evi-0007 — Preiser et al. 1999 (Acta Cryst. B): Coulomb-force theoretical basis for bond-valence sum rule.
- evi-0008 — Bosi 2014 (Acta Cryst. B): mean bond-length variation; mixed-occupancy sites.
- evi-0014 — Shannon 1976 (Acta Cryst. A): canonical ionic radii table; empirical basis for R0 reference lengths.
- evi-0023 — Brese & O'Keeffe 1991 (Acta Cryst. B): wider-coverage parameter table; universal b = 0.37 Å.
- evi-0025 — Gagné & Hawthorne 2016 (Acta Cryst. B): bond-length distributions for alkali/alkaline-earth ions bonded to O (part 1 of 5).
- evi-0026 — Gagné & Hawthorne 2018 (Acta Cryst. B): bond-length distributions for metalloids/post-transition metals bonded to O (part 3 of 5).
- evi-0027 — Gagné & Hawthorne 2020 (IUCrJ): bond-length distributions for transition metals bonded to O; quantifies variation factors (final of series).
- evi-0030 — Brown & Poeppelmeier 2014 (Springer, Structure and Bonding vol. 158): edited review volume.

## Established background
The following claims are supported by the notes in this pack and may be cited by downstream agents:

1. The bond-valence sum rule s_i = Σ_j exp((R0_ij − R_ij)/b_ij) ≈ formal valence V_i holds to within ~0.1 v.u. for well-determined crystal structures (Brown & Altermatt 1985; Gagné & Hawthorne 2015).
2. The rule is a quantitative form of Pauling's electrostatic valency principle (Pauling 1929 → Brown & Altermatt 1985).
3. b is not universal; it is pair-specific and correlated with bond softness, with values ranging from ~0.25 Å to ~0.55 Å across the periodic table (Adams 2001; Gagné & Hawthorne 2015).
4. The bond-valence sum rule is consistent with minimization of the electrostatic (Coulomb) energy of ionic crystals (Preiser et al. 1999).
5. Bond lengths for cation–oxygen pairs show positively skewed distributions in the ICSD, arising from the asymmetry of Born repulsion and Coulomb attraction (Gagné & Hawthorne series 2016–2020).
6. Shannon ionic radii (1976) provide the empirical basis for R0 reference lengths; R0 ≈ r_cation + r_anion with corrections.

## Known unknowns
- The physical reason for the universality of the exponential form is debated; Preiser 1999 gives a Coulomb argument, but the PRL offers a Yukawa-screening derivation. This pack is agnostic on mechanism.
- The b parameter's physical meaning is not fully settled: Adams 2001 correlates it with bond softness, but a first-principles derivation is lacking (pending PRL acceptance).
- Coverage of halide and chalcogenide pairs by high-quality parameters (Gagné-Hawthorne level) is incomplete.

## Exclusions
- softBV software and high-throughput applications → ctx-0003
- Screened-Coulomb / Yukawa physics → ctx-0002
- PRL internal derivation → ctx-0004
- Machine learning extensions → noted in ctx-0003

## Refresh trigger
New edition of Brown's IUCr book; new comprehensive IUCr bond-valence parameter release; a unified Gagné-Hawthorne parameter table incorporating the 2016–2020 bond-length series.

## Curator audit notes
**historian_verifier audit (2026-05-10):** This pack remains at `draft`. Citation-gate check failed: three cited evidence_notes are not at `provisional`:
- evi-0006 (Gagné & Hawthorne 2015) — downgraded to `in_review` because DOI was unverified in the original note.
- evi-0008 (Bosi 2014) — downgraded to `in_review` because supported claims were inferred from title only, not from any read of the source.
- evi-0027 (Gagné & Hawthorne 2020) — downgraded to `in_review` because DOI was not confirmed.

No smuggled conjecture detected in the established background (all six claims are supported by cited notes at their stated extraction depth). The claim in background point #3 ("b is pair-specific … Adams 2001; Gagné & Hawthorne 2015") draws on evi-0005 (Adams 2001) which is `draft` — however, this claim is only an assertion of non-universality of b, and the same information is available from evi-0006 (Gagné & Hawthorne 2015), which will be `provisional` once its DOI is confirmed. This is not a smuggled-conjecture blocker; it is a documentation gap.

**Blocker path to `current`**: Creator must (1) verify DOI for evi-0006 and update frontmatter; (2) read IUCr abstract for evi-0008 and verify/correct claims; (3) verify DOI for evi-0027 and update frontmatter. Once those three notes advance to `provisional`, this pack should be re-reviewed for promotion.
