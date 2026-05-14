---
schema_version: "0.1"
id: sum-0001-historian-classification-round1
type: status_summary
title: "Candidate classification axes for the bond-valence literature corpus (Round 1)"
status: draft
created: "2026-05-11"
updated: "2026-05-11"
owners:
  - historian_verifier
scope:
  allowed_reads:
    - ctx-0001-brown-bond-valence-canon
    - ctx-0002-yukawa-screened-coulomb-foundations
    - ctx-0003-modern-bv-extensions-and-software
    - ctx-0004-prl-internal-foundations
    - evi-0001-pauling-1929-principles
    - evi-0002-brown-altermatt-1985-parameters
    - evi-0003-brown-2009-review
    - evi-0004-brown-2016-book
    - evi-0005-adams-2001-bond-softness
    - evi-0006-gagne-hawthorne-2015-parameters
    - evi-0007-preiser-1999-coulomb-bonds
    - evi-0008-bosi-2014-mean-bond-length
    - evi-0009-chen-adams-2017-softbv-params
    - evi-0010-yukawa-1935-interaction
    - evi-0011-debye-huckel-1923-electrolytes
    - evi-0012-thomas-1927-atomic-fields
    - evi-0013-fermi-1928-statistical-method
    - evi-0014-shannon-1976-ionic-radii
    - evi-0015-aryasetiawan-2004-crpa
    - evi-0016-shih-2012-screened-coulomb
    - evi-0017-ashcroft-mermin-1976-ssp
    - evi-0018-materials-project-database
    - evi-0019-horton-2025-materials-project
    - evi-0020-li-2025-lithium-pyroxene
    - evi-0021-suppmat-prl
    - evi-0022-yukawa-screening-repo
    - evi-0023-brese-okeeffe-1991-parameters
    - evi-0024-lindhard-1954-screening
    - evi-0025-gagne-hawthorne-2016-alkali
    - evi-0026-gagne-hawthorne-2018-metalloids
    - evi-0027-gagne-hawthorne-2020-transition-metals
    - evi-0028-chen-wong-adams-2019-softbv-tool
    - evi-0029-iucr-bv-parameter-database
    - evi-0030-brown-poeppelmeier-2014-springer
    - evi-0031-high-throughput-bv-li-conductors-2015
    - evi-0032-ml-screening-factor-softbv-2024
    - evi-0033-bv-pathway-analyzer-2021
  allowed_writes:
    - artifacts/status_summaries/sum-0001-historian-classification-round1.md
source_provenance:
  external_sources: []
  read_records:
    - source_id: ctx-0001-brown-bond-valence-canon
      method: artifact_read
      coverage: full_artifact
      notes: Title, status, scope, and cited evidence IDs reviewed.
    - source_id: ctx-0002-yukawa-screened-coulomb-foundations
      method: artifact_read
      coverage: full_artifact
      notes: Title, status, scope, and cited evidence IDs reviewed; only current context_pack.
    - source_id: ctx-0003-modern-bv-extensions-and-software
      method: artifact_read
      coverage: full_artifact
      notes: Title, status, scope, and cited evidence IDs reviewed.
    - source_id: ctx-0004-prl-internal-foundations
      method: artifact_read
      coverage: full_artifact
      notes: Title, status, scope, and cited evidence IDs reviewed.
    - source_id: evi-0001-pauling-1929-principles
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter (status, scope_tags, year, extraction_method) and body reviewed for classification.
    - source_id: evi-0002-brown-altermatt-1985-parameters
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0003-brown-2009-review
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0004-brown-2016-book
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0005-adams-2001-bond-softness
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Draft; missing DOI.
    - source_id: evi-0006-gagne-hawthorne-2015-parameters
      method: artifact_read
      coverage: frontmatter_and_body
      notes: in_review; DOI unverified.
    - source_id: evi-0007-preiser-1999-coulomb-bonds
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0008-bosi-2014-mean-bond-length
      method: artifact_read
      coverage: frontmatter_and_body
      notes: in_review; abstract not read.
    - source_id: evi-0009-chen-adams-2017-softbv-params
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0010-yukawa-1935-interaction
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0011-debye-huckel-1923-electrolytes
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0012-thomas-1927-atomic-fields
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0013-fermi-1928-statistical-method
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0014-shannon-1976-ionic-radii
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0015-aryasetiawan-2004-crpa
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0016-shih-2012-screened-coulomb
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0017-ashcroft-mermin-1976-ssp
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0018-materials-project-database
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Draft; no version pin.
    - source_id: evi-0019-horton-2025-materials-project
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0020-li-2025-lithium-pyroxene
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Draft; no DOI.
    - source_id: evi-0021-suppmat-prl
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Draft; unpublished at time of audit.
    - source_id: evi-0022-yukawa-screening-repo
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Draft; no DOI deposit.
    - source_id: evi-0023-brese-okeeffe-1991-parameters
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0024-lindhard-1954-screening
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0025-gagne-hawthorne-2016-alkali
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0026-gagne-hawthorne-2018-metalloids
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0027-gagne-hawthorne-2020-transition-metals
      method: artifact_read
      coverage: frontmatter_and_body
      notes: in_review; DOI not confirmed.
    - source_id: evi-0028-chen-wong-adams-2019-softbv-tool
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0029-iucr-bv-parameter-database
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Draft; no version pin.
    - source_id: evi-0030-brown-poeppelmeier-2014-springer
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Frontmatter and body reviewed.
    - source_id: evi-0031-high-throughput-bv-li-conductors-2015
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Draft; authors unknown.
    - source_id: evi-0032-ml-screening-factor-softbv-2024
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Draft; authors unknown.
    - source_id: evi-0033-bv-pathway-analyzer-2021
      method: artifact_read
      coverage: frontmatter_and_body
      notes: Draft; authors unknown.
inputs:
  - ctx-0001-brown-bond-valence-canon
  - ctx-0002-yukawa-screened-coulomb-foundations
  - ctx-0003-modern-bv-extensions-and-software
  - ctx-0004-prl-internal-foundations
  - evi-0001-pauling-1929-principles
  - evi-0002-brown-altermatt-1985-parameters
  - evi-0003-brown-2009-review
  - evi-0004-brown-2016-book
  - evi-0005-adams-2001-bond-softness
  - evi-0006-gagne-hawthorne-2015-parameters
  - evi-0007-preiser-1999-coulomb-bonds
  - evi-0008-bosi-2014-mean-bond-length
  - evi-0009-chen-adams-2017-softbv-params
  - evi-0010-yukawa-1935-interaction
  - evi-0011-debye-huckel-1923-electrolytes
  - evi-0012-thomas-1927-atomic-fields
  - evi-0013-fermi-1928-statistical-method
  - evi-0014-shannon-1976-ionic-radii
  - evi-0015-aryasetiawan-2004-crpa
  - evi-0016-shih-2012-screened-coulomb
  - evi-0017-ashcroft-mermin-1976-ssp
  - evi-0018-materials-project-database
  - evi-0019-horton-2025-materials-project
  - evi-0020-li-2025-lithium-pyroxene
  - evi-0021-suppmat-prl
  - evi-0022-yukawa-screening-repo
  - evi-0023-brese-okeeffe-1991-parameters
  - evi-0024-lindhard-1954-screening
  - evi-0025-gagne-hawthorne-2016-alkali
  - evi-0026-gagne-hawthorne-2018-metalloids
  - evi-0027-gagne-hawthorne-2020-transition-metals
  - evi-0028-chen-wong-adams-2019-softbv-tool
  - evi-0029-iucr-bv-parameter-database
  - evi-0030-brown-poeppelmeier-2014-springer
  - evi-0031-high-throughput-bv-li-conductors-2015
  - evi-0032-ml-screening-factor-softbv-2024
  - evi-0033-bv-pathway-analyzer-2021
citations:
  - evi-0001-pauling-1929-principles
  - evi-0002-brown-altermatt-1985-parameters
  - evi-0003-brown-2009-review
  - evi-0004-brown-2016-book
  - evi-0007-preiser-1999-coulomb-bonds
  - evi-0009-chen-adams-2017-softbv-params
  - evi-0010-yukawa-1935-interaction
  - evi-0014-shannon-1976-ionic-radii
  - evi-0015-aryasetiawan-2004-crpa
  - evi-0023-brese-okeeffe-1991-parameters
  - evi-0025-gagne-hawthorne-2016-alkali
  - evi-0028-chen-wong-adams-2019-softbv-tool
links:
  status_summaries: []
---

## Artifact set reviewed

### Tally by lifecycle status

| Status | Count | Artifact IDs |
|--------|-------|--------------|
| `provisional` (citable) | 21 | evi-0001, evi-0002, evi-0003, evi-0004, evi-0007, evi-0009, evi-0010, evi-0011, evi-0012, evi-0013, evi-0014, evi-0015, evi-0016, evi-0017, evi-0019, evi-0023, evi-0024, evi-0025, evi-0026, evi-0028, evi-0030 |
| `in_review` (provisionally downgraded) | 3 | evi-0006, evi-0008, evi-0027 |
| `draft` (provenance gaps) | 9 | evi-0005, evi-0018, evi-0020, evi-0021, evi-0022, evi-0029, evi-0031, evi-0032, evi-0033 |
| **Evidence notes total** | **33** | |
| `in_review` (context_pack, post-run correction) | 1 | ctx-0002 |
| `draft` (context_pack) | 3 | ctx-0001, ctx-0003, ctx-0004 |
| **Context packs total** | **4** | |

### Extraction method distribution (evidence notes)

| Method | Count |
|--------|-------|
| `abstract_only` | 8 |
| `bib_metadata_only` | 8 |
| `search_result` | 9 |
| `secondary_summary` | 8 |
| `full_text` | 0 |

No full-text read has been performed on any evidence note in the corpus. This is the expected state for a first-pass creator scan; the verifier flags it as a structural gap, not a policy violation at this stage.

---

## Decision (proposed classification axes)

The following four axes are proposed for organizing the corpus. Each axis discriminates on a real structural feature visible in the 33 evidence notes; no axis is proposed from prior expectation alone. Axes 1–3 are recommended for becoming searchable `scope_tags` applied across all notes. Axis 4 is recommended as a candidate for a future context_pack split.

---

### Axis 1 — `theoretical_register`

**Discriminator**: Is the source's primary contribution a statement about empirical measurement / data collection, a phenomenological working model with parameters fit from data, or a derivation from first-principles quantum/statistical mechanics?

This discriminator cuts the corpus into three non-overlapping classes and explains why creator's four context_packs do not fully capture the intellectual structure: ctx-0001 mixes empirical-parameter notes (evi-0002, evi-0006, evi-0023) with theoretical-framework notes (evi-0007, evi-0001); ctx-0002 correctly isolates the first-principles class.

**Classes**:

- `empirical_fit` — Sources whose primary output is a fitted parameter table, a dataset of measured bond lengths, or a database of structural observables. The causal chain ends at the data; the model is assumed.
  - evi-0002 (Brown & Altermatt 1985, ICSD-fitted R0/b table)
  - evi-0006 (Gagné & Hawthorne 2015, comprehensive O-pair parameters)
  - evi-0023 (Brese & O'Keeffe 1991, extended R0 table)
  - evi-0014 (Shannon 1976, ionic radii dataset)
  - evi-0025 (Gagné & Hawthorne 2016, bond-length distributions, alkali/alkaline-earth)
  - evi-0026 (Gagné & Hawthorne 2018, bond-length distributions, metalloids)
  - evi-0027 (Gagné & Hawthorne 2020, bond-length distributions, transition metals)
  - evi-0029 (IUCr BV parameter database — aggregated parameter resource)
  - evi-0009 (Chen & Adams 2017 — softBV parameter derivation from softness model)

- `phenomenological_framework` — Sources that propose or review a model with fitted parameters but whose primary contribution is the interpretive/theoretical scaffolding, not the parameter table itself. The model claims predictive or explanatory scope beyond its fitting data.
  - evi-0001 (Pauling 1929 — the electrostatic valence principle as a structural rule)
  - evi-0003 (Brown 2009 review — framework synthesis)
  - evi-0004 (Brown 2016 book — comprehensive theoretical treatment of the BV model)
  - evi-0007 (Preiser 1999 — Coulomb-force derivation of the BV exponential form)
  - evi-0008 (Bosi 2014 — mean bond-length variation, distortion theorem)
  - evi-0005 (Adams 2001 — bond softness as a theoretical extension of BV)
  - evi-0030 (Brown & Poeppelmeier 2014 Springer volume — review and synthesis)

- `first_principles_physics` — Sources whose primary contribution is a derivation from quantum mechanics, statistical mechanics, or electrodynamics, independent of the BV formalism. The BV model borrows from these results; the sources themselves do not use BV.
  - evi-0010 (Yukawa 1935 — Yukawa potential from meson-exchange)
  - evi-0011 (Debye & Hückel 1923 — screened Coulomb in electrolytes)
  - evi-0012 (Thomas 1927 — Thomas-Fermi atomic screening)
  - evi-0013 (Fermi 1928 — Thomas-Fermi statistical method)
  - evi-0015 (Aryasetiawan 2004 — cRPA formalism)
  - evi-0016 (Shih 2012 — screened Coulomb from first principles)
  - evi-0017 (Ashcroft & Mermin 1976 — textbook treatment of screening theory)
  - evi-0024 (Lindhard 1954 — Lindhard dielectric function)

**Unclassified under this axis** (application / software / internal-project notes — they span multiple registers or are not theoretical contributions):
- evi-0019, evi-0020, evi-0021, evi-0022 (PRL internal project)
- evi-0018 (Materials Project database — data infrastructure)
- evi-0028, evi-0031, evi-0032, evi-0033 (software / application tools)

**Alternatives considered**: "Theoretical vs. empirical" as a binary was rejected because it loses the important distinction between a phenomenological working model (Brown 2009, Preiser 1999) and a first-principles derivation (Yukawa 1935, Lindhard 1954). The three-class version is more useful for downstream agents that need to decide which sources support a formal derivation vs. a model comparison.

---

### Axis 2 — `anion_coverage`

**Discriminator**: Does the source's results (parameter tables, distributions, or derivations) apply only to oxide (O²⁻) pairs, extend to halides and chalcogenides, cover general multi-anion systems, or transcend the cation–anion framing entirely?

This axis is motivated by a real corpus gap: the Gagné-Hawthorne series (evi-0006, evi-0025, evi-0026, evi-0027) is entirely oxygen-only, while Brese & O'Keeffe (evi-0023) and Adams 2001 (evi-0005) extended to halides and chalcogenides. The PRL result (evi-0021, evi-0022) applies a universal screening framework. A downstream agent asking "what BV parameters exist for sulfide bonds?" needs this split.

**Classes**:

- `oxide_only` — Results apply specifically or primarily to cation–O²⁻ pairs.
  - evi-0006 (Gagné & Hawthorne 2015)
  - evi-0025 (Gagné & Hawthorne 2016)
  - evi-0026 (Gagné & Hawthorne 2018)
  - evi-0027 (Gagné & Hawthorne 2020)
  - evi-0008 (Bosi 2014 — tourmaline-focused distortion study)

- `multi_anion` — Results cover cation–O plus cation–halide/chalcogenide, or explicitly extend the parameter set to many anion types.
  - evi-0002 (Brown & Altermatt 1985 — ICSD-wide, primarily oxides but some others)
  - evi-0023 (Brese & O'Keeffe 1991 — extended to halides, chalcogenides, and more)
  - evi-0005 (Adams 2001 — alkali halides and chalcogenides explicitly)
  - evi-0009 (Chen & Adams 2017 — softBV parameters across multiple anion types)
  - evi-0014 (Shannon 1976 — halides and chalcogenides as primary dataset)

- `anion_agnostic` — Sources that provide a theoretical framework that is not limited to any anion class; results are functions of atomic number or electron density, not ion type.
  - evi-0010, evi-0011, evi-0012, evi-0013, evi-0015, evi-0016, evi-0017, evi-0024 (physics foundations)
  - evi-0007 (Preiser 1999 — Coulomb derivation is general)
  - evi-0001 (Pauling 1929 — stated as general for ionic crystals)

- `application_specific` — Sources applied to a specific material class without committing to an anion generalization.
  - evi-0019, evi-0020, evi-0031, evi-0033 (battery/Li-conductor applications)
  - evi-0021, evi-0022 (PRL supplemental and repo — DFT-trained on oxide-weighted dataset but claims universality via Yukawa derivation)
  - evi-0028, evi-0032 (softBV tools applied to fast ion conductors)

**Alternatives considered**: "Oxide / non-oxide / general" as a binary was too coarse. "Cation–anion general / cation–oxygen only" omitted the important halide+chalcogenide intermediate class that Adams and Shannon occupy. Four classes are needed. This axis should become a `scope_tag` on each evidence note, not a separate context_pack (existing ctx-0001 already groups oxide-dominated sources).

---

### Axis 3 — `use_mode`

**Discriminator**: Is the source's primary use in this project as a parameter source (you extract R0/b/B/λ values), a theoretical anchor (you cite the derivation to justify an equation form), or a validation/application benchmark (you compare to its structural data or use its software infrastructure)?

This discriminator is more pragmatic than Axis 1 but is necessary for the downstream bond_valence_creator agent to know which evidence notes feed which artifact types: parameter sources feed empirical_check artifacts, theoretical anchors feed hypothesis derivations, and benchmarks feed figure_spec or empirical_check inputs.

**Classes**:

- `parameter_source` — Primary use: extract numerical BV parameters (R0, b, B, λ, or analogs).
  - evi-0002 (Brown & Altermatt 1985)
  - evi-0005 (Adams 2001)
  - evi-0006 (Gagné & Hawthorne 2015)
  - evi-0009 (Chen & Adams 2017)
  - evi-0023 (Brese & O'Keeffe 1991)
  - evi-0025, evi-0026, evi-0027 (Gagné & Hawthorne 2016, 2018, 2020 — bond-length distributions that underlie parameter derivation)
  - evi-0029 (IUCr BV parameter database)

- `theoretical_anchor` — Primary use: cite to justify an equation form or physical mechanism. Does not provide parameters for the BV model directly.
  - evi-0001 (Pauling 1929 — electrostatic valence rule)
  - evi-0007 (Preiser 1999 — Coulomb derivation of exponential BV)
  - evi-0010 (Yukawa 1935 — Yukawa potential)
  - evi-0011 (Debye & Hückel 1923 — screened Coulomb)
  - evi-0012 (Thomas 1927)
  - evi-0013 (Fermi 1928)
  - evi-0015 (Aryasetiawan 2004 — cRPA)
  - evi-0016 (Shih 2012 — first-principles screened Coulomb)
  - evi-0017 (Ashcroft & Mermin 1976)
  - evi-0024 (Lindhard 1954)

- `review_synthesis` — Primary use: cite for comprehensive secondary summaries or as an entry point to the field. Does not provide new primary parameters but organizes or interprets prior work.
  - evi-0003 (Brown 2009 review)
  - evi-0004 (Brown 2016 book)
  - evi-0030 (Brown & Poeppelmeier 2014 Springer)
  - evi-0014 (Shannon 1976 — also a parameter source but functions as the ionic-radii reference)
  - evi-0008 (Bosi 2014 — theoretical synthesis of distortion behavior)

- `validation_benchmark` — Primary use: structural data or computational dataset against which BV model predictions are tested.
  - evi-0018 (Materials Project database)
  - evi-0019 (Horton 2025)

- `project_internal` — Primary use: cite to establish reproducibility or acknowledge prior group work. Not citable for external claims.
  - evi-0020 (Li 2025 — prior group paper)
  - evi-0021 (PRL supplemental)
  - evi-0022 (YukawaScreening repo)

- `software_tool` — Primary use: cite for a computational method or screening tool.
  - evi-0028 (SoftBV tool, Chen et al. 2019)
  - evi-0031, evi-0032, evi-0033 (high-throughput BV screening, ML-softBV, BVPA)

**Alternatives considered**: Combining `parameter_source` with `review_synthesis` was rejected because Brown 2016 and Gagné & Hawthorne 2015 serve very different downstream functions. Combining `theoretical_anchor` with `review_synthesis` was rejected because Pauling 1929 and Brown 2009 are not substitutable: one is a founding derivation and the other is a literature synthesis.

---

### Axis 4 — `era_and_intellectual_lineage`

**Discriminator**: Does the source belong to (a) the pre-BV-formalization foundation era (before Brown's ICSD-based parameterization), (b) the Brown formalization and BV-canon consolidation era (1985–2015), or (c) the post-2015 extension era (systematic re-parameterization, software ecosystems, ML/data-driven tools)?

This axis is useful for structuring the context packs and for agents that need to understand when a technique or parameter set was established. It does not map cleanly onto the existing four context packs, which suggests a possible reorganization.

**Classes**:

- `pre_formalization` (before 1985) — Pauling rules, physics foundations from first principles, ionic radii.
  - evi-0001 (Pauling 1929)
  - evi-0010 (Yukawa 1935)
  - evi-0011 (Debye & Hückel 1923)
  - evi-0012 (Thomas 1927)
  - evi-0013 (Fermi 1928)
  - evi-0024 (Lindhard 1954)
  - evi-0014 (Shannon 1976)
  - evi-0017 (Ashcroft & Mermin 1976)

- `brown_formalization` (1985–2014) — The period from Brown & Altermatt through the Preiser Coulomb derivation, Adams softness extension, and first Gagné-Hawthorne oxygen series.
  - evi-0002 (Brown & Altermatt 1985)
  - evi-0023 (Brese & O'Keeffe 1991)
  - evi-0007 (Preiser 1999)
  - evi-0005 (Adams 2001)
  - evi-0015 (Aryasetiawan 2004 — cRPA, enters BV discussion through Shih 2012)
  - evi-0003 (Brown 2009 review)
  - evi-0008 (Bosi 2014)
  - evi-0030 (Brown & Poeppelmeier 2014)
  - evi-0016 (Shih 2012)

- `modern_extension` (2015–present) — Systematic re-parameterization (Gagné-Hawthorne series), softBV ecosystem, ML integration, high-throughput screening.
  - evi-0006 (Gagné & Hawthorne 2015)
  - evi-0025 (Gagné & Hawthorne 2016)
  - evi-0026 (Gagné & Hawthorne 2018)
  - evi-0027 (Gagné & Hawthorne 2020)
  - evi-0009 (Chen & Adams 2017)
  - evi-0028 (Chen, Wong & Adams 2019)
  - evi-0004 (Brown 2016 book — second edition)
  - evi-0029 (IUCr BV database — continuously updated)
  - evi-0031, evi-0032, evi-0033 (high-throughput and ML tools, 2015–2024)

- `prl_project_era` (2025–2026) — Sources produced by or for the current PRL team.
  - evi-0018 (Materials Project database, used as validation set)
  - evi-0019 (Horton 2025)
  - evi-0020 (Li 2025)
  - evi-0021 (PRL supplemental)
  - evi-0022 (YukawaScreening repo)

**Alternatives considered**: A strict three-era split (pre-1985 / 1985–2005 / post-2005) was considered but rejected because it splits the cRPA work (Aryasetiawan 2004) away from Shih 2012 and puts the Gagné-Hawthorne series in the same era as Brown 2009, even though they represent a different intellectual phase (systematic statistical re-parameterization vs. synthetic review). The four-class version follows the natural intellectual genealogy of the corpus.

---

## Open blockers

### 1. Evidence notes at `draft` — provenance gaps

Nine notes could not be promoted during the audit; they remain at `draft` with the following specific blockers:

| ID | Blocker |
|----|---------|
| evi-0005 | No DOI in bib entry; IUCr pattern DOI (10.1107/S0108768101002828) is unverified. |
| evi-0018 | Database with no version pin, no DOI, and continuously updated; cannot be frozen without a snapshot or specific API version. |
| evi-0020 | Paper "accepted" at American Mineralogist; no DOI assigned. Cannot promote until DOI is available. |
| evi-0021 | PRL supplemental material not yet published; no stable URL. |
| evi-0022 | GitHub repository; no archived DOI (e.g., Zenodo). Cannot freeze without a versioned DOI deposit. |
| evi-0029 | IUCr BV parameter database; no version, no access-date snapshot, no DOI. |
| evi-0031 | Authors missing from bib/search entry; DOI inferred from URL (10.1038/srep14227, unverified). |
| evi-0032 | Authors missing; DOI listed (10.1039/D4DD00152D) but abstract not read directly. |
| evi-0033 | Authors missing; year uncertain (2021 estimated); DOI listed but abstract not read directly. |

### 2. Evidence notes at `in_review` — creator action required

| ID | Blocker |
|----|---------|
| evi-0006 | Creator should verify that DOI 10.1107/S2052520615009981 resolves correctly at https://doi.org/10.1107/S2052520615009981 and update `meta.external_refs.doi` in the frontmatter from the external_refs field into the `doi` field in the top-level meta block. |
| evi-0008 | Creator should read the IUCr abstract for Bosi 2014 (DOI: 10.1107/S2052520614011470) and confirm or correct the supported factual claims. |
| evi-0027 | Creator should verify the IUCrJ DOI for Gagné & Hawthorne 2020 (expected: 10.1107/S2052252520007404) and add it to the `meta.external_refs.doi` and top-level `meta.doi` fields. |

### 3. Corpus gaps flagged by the creator

The following sources were identified in the creator's initial run summary as known gaps in the corpus — they are not yet represented by any evidence note:

- **Gagné & Hawthorne part 4 on non-metals** — The Gagné-Hawthorne series appears to have a fourth installment covering non-metals (between the metalloids paper, evi-0026 from 2018, and the transition-metals paper, evi-0027 from 2020). This installment is missing from the corpus. The creator flagged this during the initial scan.
- **cRPA follow-up papers**: Solovyev & Imada (2005) and Miyake & Aryasetiawan (2008) — cited extensions of the cRPA method (evi-0015) that the PRL may rely on.
- **GII / structural-validation tools**: Lufaso & Woodward (2001) on SPuDS and the global instability index — the creator's search flagged this as a missing piece for the structural-validation branch of the corpus.
- **Brese & O'Keeffe 1991 omission discussion** — The creator noted that the PRL bib does not include Brese & O'Keeffe 1991 (evi-0023), even though it is the standard intermediate parameter set between Brown & Altermatt 1985 and Gagné & Hawthorne 2015. An explicit note explaining why it was omitted from the PRL citation list would help downstream agents avoid confusion.

### 4. Schema inconsistency in evi-0006

The `doi` field in evi-0006's `meta` block is `null`, but the `meta.external_refs` block has `doi: "10.1107/S2052520615009981"`. These two locations are inconsistent with each other. After creator verifies the DOI resolves, the `meta.doi` field should also be updated to remove the null and carry the same value.

### 5. Context packs blocked from promotion

ctx-0001 (Brown Bond-Valence Canon) cites evi-0006, evi-0008, and evi-0027, all of which are at `in_review`. Per the citation gate for `context_pack`, promotion to `current` requires that all cited `evidence_note` artifacts be at `provisional` or above. ctx-0001 cannot advance until these three are resolved.

ctx-0003 (Modern BV Extensions and Software) cites evi-0005, evi-0029, evi-0031, evi-0032, evi-0033 — five notes at `draft`. Promotion to `current` is blocked until these are resolved.

ctx-0004 (PRL Internal Foundations) cites evi-0018, evi-0020, evi-0021, evi-0022 — four notes at `draft`. Promotion to `current` is blocked until these are resolved.

### 6. Post-run correction for ctx-0002

ctx-0002 was downgraded from `current` to `in_review` on 2026-05-11 after review of the promotion semantics. The verifier run correctly checked that all cited evidence notes were at `provisional`, but that was not sufficient for `current`: each "Established background" claim also needs explicit claim-level `evi-*` support, and the central screened-Coulomb/Yukawa functional-form bridge depends partly on evi-0016, whose note says that the specific functional form was not verified from the paper text. Restore `current` only after claim-level citations are explicit and the evi-0016 dependency is either verified or narrowed.

---

## Accepted limitations

### Axes rejected

- **Discipline target (crystal-chemistry / mineralogy / battery materials / catalysis)**: Considered and rejected as a primary axis because the discipline split in this corpus is almost entirely inherited from the application notes (evi-0028, evi-0031, evi-0032, evi-0033) and does not differentiate the theoretical core. Nearly all theory and parameterization work is crystal-chemistry by default. This axis would be useful only for the software/application cluster, which is already isolated in ctx-0003 and can be captured with a `scope_tag`.

- **Methodology (structural validation / parameterization / atomistic simulation / experimental verification)**: Considered and subsumed by Axis 3 (`use_mode`). The `use_mode` axis includes `parameter_source` (parameterization), `validation_benchmark` (structural validation), and `software_tool` (atomistic simulation). A separate methodology axis would introduce redundant cuts with lower granularity.

- **Coverage: cation–oxygen only / cation–anion general / multi-anion mixed / non-oxide**: This is essentially Axis 2 (`anion_coverage`) under a different name. The four-class version in Axis 2 is more precise; the two-class binary version (oxide / non-oxide) was rejected as too coarse.

### Extraction depth

No evidence note in the corpus has been read at `full_text` extraction depth. All factual claims in provisional notes are based on abstract, bib metadata, or secondary summary. This is acceptable at the first-pass stage but means that body-level factual claims in the context packs cannot yet be independently verified from primary text. The verifier records this as an accepted limitation: promotion of context packs to `current` should be accompanied by at least abstract-level reads of all supporting evidence notes.

### Asymmetric coverage of the Gagné-Hawthorne series

Three of five papers in the Gagné-Hawthorne bond-length distribution series are in the corpus (evi-0006, evi-0025, evi-0026, evi-0027). The series title implies five installments. Parts 2 and 4 may be missing. Part 2 may be covered by evi-0025 (alkali/alkaline-earth, 2016) — the numbering within the series needs to be confirmed. Part 4 (non-metals) is flagged as a gap above.

---

## Next artifact assignment

The following items are listed as concrete requests to the creator, ordered by urgency for unblocking promoted context packs.

### A. Provenance work for `in_review` notes (required to unblock ctx-0001)

1. **evi-0006**: Verify that DOI 10.1107/S2052520615009981 resolves correctly to Gagné & Hawthorne (2015) in Acta Cryst. B vol. 71. Update the top-level `meta.doi` field from `null` to the verified DOI. Promote to `provisional` once confirmed.

2. **evi-0008**: Read the abstract for Bosi (2014) at https://doi.org/10.1107/S2052520614011470. Confirm or correct the "Supported factual claims" section. Promote to `provisional` once abstract-level provenance is satisfied.

3. **evi-0027**: Verify the DOI for Gagné & Hawthorne (2020) in IUCrJ vol. 7 no. 4 (expected: 10.1107/S2052252520007404). Add the verified DOI to `meta.doi` and `meta.external_refs.doi`. Promote to `provisional` once confirmed.

### B. Provenance work for `draft` notes (required to unblock ctx-0003 and ctx-0004)

4. **evi-0005**: Locate the Adams (2001) DOI directly from the IUCr Acta Cryst. B journal (expected pattern: 10.1107/S0108768101002828). Verify it resolves to the correct paper. Add DOI to frontmatter and promote to `provisional`.

5. **evi-0018**: Add a version pin or access-date snapshot to the Materials Project database citation. Use the API version or database version stamp available at materialsproject.org at time of access. Consider citing the Jain et al. (2013) foundation paper (doi:10.1063/1.4812323) as a more stable anchor.

6. **evi-0020**: Monitor for DOI assignment from American Mineralogist. Promote to `provisional` once a stable DOI is available.

7. **evi-0021**: Note that a stable URL/DOI will be assigned by the publisher upon PRL acceptance. No action required until then; note should remain `draft`.

8. **evi-0022**: Deposit the YukawaScreening repository on Zenodo (or equivalent) to obtain a citable DOI with a version pin. Update `meta.external_refs.doi` once the deposit is complete. Promote to `provisional` once a stable DOI is available.

9. **evi-0029**: Add an access-date snapshot or the version identifier of the IUCr BV parameter dataset. If no versioning is available from IUCr, cite by access date and note this explicitly. Promote to `provisional` with access-date provenance if no DOI is available.

10. **evi-0031**: Retrieve author list for "High-throughput design and optimization of fast lithium ion conductors..." (Scientific Reports, 2015, doi:10.1038/srep14227). Verify the DOI. Update `meta.authors` and `meta.doi`. Promote to `provisional` once complete.

11. **evi-0032**: Retrieve author list for the Digital Discovery paper (doi:10.1039/D4DD00152D). Update `meta.authors`. Read abstract directly from RSC. Promote to `provisional` once complete.

12. **evi-0033**: Retrieve author list for "Bond Valence Pathway Analyzer..." (Chemistry of Materials, doi:10.1021/acs.chemmater.0c03893). Verify publication year. Update `meta.authors` and `meta.year`. Read abstract directly from ACS. Promote to `provisional` once complete.

### C. Corpus gap fills (new evidence notes required)

13. **Gagné-Hawthorne part 4 on non-metals**: Locate and create an evidence note for the fourth installment in the Gagné-Hawthorne bond-length distribution series (covering non-metals or a related group, published between 2018 and 2020). Confirm that the five-paper series numbering is correct; if the series has only four installments and evi-0006 (2015) is Part 1, evi-0025 (2016) is Part 2, evi-0026 (2018) is Part 3, and evi-0027 (2020) is Part 5, identify whether there is a missing Part 4 or a renumbering.

14. **cRPA follow-ups**: Create evidence notes for:
    - Solovyev, I. V., and Imada, M. (2005). Screening of Coulomb interactions in transition metals. *Physical Review B*, 71, 045103. DOI: 10.1103/PhysRevB.71.045103.
    - Miyake, T., and Aryasetiawan, F. (2008). Screened Coulomb interaction in the maximally localized Wannier basis. *Physical Review B*, 77, 085122. DOI: 10.1103/PhysRevB.77.085122.
    These are follow-up citations to evi-0015 and may be relevant to the PRL's theoretical justification of the screening parameter.

15. **GII / Lufaso-Woodward 2001 + SPuDS**: Create an evidence note for:
    - Lufaso, M. W., and Woodward, P. M. (2001). Prediction of the crystal structures of perovskites using the software program SPuDS. *Acta Crystallographica Section B*, 57(6), 725–738. DOI: 10.1107/S0108768101015282.
    This is the primary reference for the global instability index (GII), which is used in structural-validation discussions across the BV literature.

16. **Brese-O'Keeffe 1991 omission discussion**: Add a note to evi-0023 (or a new companion note) explaining that Brese & O'Keeffe 1991 is absent from the PRL bibliography, even though it is the standard intermediate parameter set. This should document the design decision (whether the PRL uses only Brown & Altermatt 1985 plus Gagné & Hawthorne 2015 and why Brese & O'Keeffe is skipped).

### D. Context pack promotion work

17. **ctx-0001** (Brown Bond-Valence Canon): After resolving items A.1–A.3 above (promoting evi-0006, evi-0008, evi-0027 to `provisional`), the verifier should review the context pack body for smuggled conjecture, confirm all factual claims in the "Established background" section are supported by cited provisional evidence notes, and advance to `current`.

18. **ctx-0003** (Modern BV Extensions and Software): After resolving items B.4–B.9 and C.10–C.12 above, review the body for factual claims not anchored to provisional evidence notes. Consider whether the ML/high-throughput cluster (evi-0031, evi-0032, evi-0033) should remain in ctx-0003 or split into a new `ctx-0005-bv-high-throughput-and-ml` pack, given the distinct intellectual lineage. Advance to `current` once all cited notes are `provisional` and the body is audited.

19. **ctx-0004** (PRL Internal Foundations): After resolving items B.5–B.9 above (primarily evi-0018 version pin, evi-0022 Zenodo deposit, and waiting on evi-0020 and evi-0021 DOIs), advance to `current`. Note that evi-0021 and evi-0022 may need to remain `draft` until the PRL paper is accepted; ctx-0004 cannot reach `current` until these are resolved, or those two notes must be removed from the `citations` list and relegated to a separate internal-project pack.
