---
schema_version: '0.1'
id: ctx-0004-prl-internal-foundations
type: context_pack
title: PRL Internal Foundations (Whittaker et al. 2026)
status: draft
created: '2026-05-10'
updated: "2026-05-10"
owners:
- historian_creator
- historian_verifier
scope:
  allowed_reads:
  - evi-0018-materials-project-database
  - evi-0019-horton-2025-materials-project
  - evi-0020-li-2025-lithium-pyroxene
  - evi-0021-suppmat-prl
  - evi-0022-yukawa-screening-repo
  allowed_writes:
  - artifacts/context_packs/ctx-0004-prl-internal-foundations.md
source_provenance:
  external_sources: []
  read_records:
    - source_id: evi-0018-materials-project-database
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0019-horton-2025-materials-project
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0020-li-2025-lithium-pyroxene
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0021-suppmat-prl
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
    - source_id: evi-0022-yukawa-screening-repo
      method: artifact_read
      coverage: full_artifact
      notes: Synthesized into this context pack.
inputs: []
citations:
- evi-0018-materials-project-database
- evi-0019-horton-2025-materials-project
- evi-0020-li-2025-lithium-pyroxene
- evi-0021-suppmat-prl
- evi-0022-yukawa-screening-repo
links:
  evidence_notes:
  - evi-0018-materials-project-database
  - evi-0019-horton-2025-materials-project
  - evi-0020-li-2025-lithium-pyroxene
  - evi-0021-suppmat-prl
  - evi-0022-yukawa-screening-repo
  supersedes: []
  superseded_by: []
gates:
  historian_review: pending
  citation_audit: pending
meta:
  scope_tags:
  - PRL
  - self_reference
  - data_driven
  - Materials_Project
  - Yukawa_screening
  - supplemental
  - code_repository
---

## Scope
This pack captures the PRL manuscript's own supporting infrastructure: the data source (Materials Project), the companion application paper (Li et al. 2026 on Li pyroxene), the supplemental material, and the code/data repository (YukawaScreeningRepo). It is a self-reference pack — it exists so that downstream agents can cite the PRL's own foundations without pulling in the broader bond-valence or screened-Coulomb packs. It deliberately excludes the foundational physics (ctx-0002) and empirical BV literature (ctx-0001) that the PRL itself cites.

## Included evidence notes
- evi-0018 — Materials Project database (materialsproject.org, 2026): primary crystal structure data source for the global BV fit in the PRL. [Draft — no version pin.]
- evi-0019 — Horton et al. 2025 (Nature Materials): platform paper for the Materials Project; DOI-stable reference for the database.
- evi-0020 — Li et al. 2026 (American Mineralogist, accepted): application of global data-driven BV to Li pyroxene formation threshold. [Draft — awaiting publication DOI.]
- evi-0021 — PRL Supplemental Material: B–R0 atlas, full (R0*, B*, λ*) table for 103 species, DFT details. [Draft — awaiting publisher URL.]
- evi-0022 — YukawaScreeningRepo (GitHub): code and data for the PRL derivation and fits. [Draft — no DOI deposit yet.]

## Established background
1. The Materials Project provides DFT-computed crystal structures used as the training set for the PRL's global bond-valence parameterization.
2. Horton et al. 2025 is the stable, DOI-citable reference for the Materials Project database as used in the PRL.
3. The full (R0*, B*, λ*) parameter table for 103 species is in the PRL supplemental material; the B–R0 fit-line atlas is also there.
4. All code and data supporting the PRL derivation are in the YukawaScreeningRepo (GitHub).

## Known unknowns
- The exact Materials Project API query, access date, and materials count used in the PRL (needed for reproducibility).
- Whether the YukawaScreeningRepo will receive a stable Zenodo DOI before or after PRL acceptance.
- The final published form of Li et al. 2026 (American Mineralogist; pending acceptance decision at time of this scan).

## Exclusions
- The PRL manuscript itself is not an evidence note in this pack; it is the document being supported, not a citable prior source.
- The broader BV empirical literature cited by the PRL → ctx-0001.
- The screened-Coulomb physics cited by the PRL → ctx-0002.

## Refresh trigger
PRL acceptance and publication (will assign DOIs to supplemental and the paper itself); Zenodo deposit of YukawaScreeningRepo; publication of Li et al. 2026 in American Mineralogist.

## Curator audit notes
**historian_creator note (pre-audit):** All five evidence notes in this pack are draft. This pack cannot be promoted to current until the PRL is accepted and stable DOIs exist for the supplemental and repository.

**historian_verifier audit (2026-05-10):** This pack remains at `draft`. All five cited evidence_notes (evi-0018, evi-0019 is actually `provisional`, evi-0020, evi-0021, evi-0022) are not all at `provisional`. Correction: evi-0019 (Horton 2025) is `provisional`. The remaining four (evi-0018 draft, evi-0020 draft, evi-0021 draft, evi-0022 draft) block promotion. This pack is correctly framed as a self-reference pack for an in-submission PRL; the blocking is expected and not resolvable until PRL acceptance. No smuggled conjecture detected: background claim #1-#4 accurately reflect what the draft notes contain without overstating. **Blocker path to `current`**: PRL must be accepted; DOIs assigned for supplemental (evi-0021) and repository (evi-0022); evi-0018 requires version pin from the PRL analysis details; evi-0020 requires publication DOI.
