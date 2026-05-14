---
schema_version: "0.1"
id: run-20260510T000000Z-historian_creator-initial-scan
type: run_manifest
title: "historian_creator initial bond-valence literature scan"
status: completed
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
scope:
  allowed_reads:
    - /Users/mwhittaker/Projects/github/bond-valence-agent-lab/prompts/historian_creator.md
    - /Users/mwhittaker/Projects/github/bond-valence-agent-lab/design/0002-artifact-taxonomy-and-schema.md
    - /Users/mwhittaker/Projects/github/bond-valence-agent-lab/design/0001-agentic-discovery-framework.md
    - /Users/mwhittaker/Projects/github/CriticalMineralProject/docs/theory/prl/references.bib
  allowed_writes:
    - /Users/mwhittaker/Projects/github/bond-valence-agent-lab/artifacts/evidence_notes/
    - /Users/mwhittaker/Projects/github/bond-valence-agent-lab/artifacts/context_packs/
    - /Users/mwhittaker/Projects/github/bond-valence-agent-lab/artifacts/run_manifests/
source_provenance:
  external_sources:
    - source_id: prl_references_bib
      locator: /Users/mwhittaker/Projects/github/CriticalMineralProject/docs/theory/prl/references.bib
      source_type: local_file
      access_date: "2026-05-10"
      snapshot: null
    - source_id: web_search
      locator: web_search_queries_below
      source_type: web_search
      access_date: "2026-05-10"
      snapshot: null
  read_records:
    - source_id: prompts/historian_creator.md
      method: file_read
      coverage: full_file
      notes: Role prompt for the run.
    - source_id: design/0002-artifact-taxonomy-and-schema.md
      method: file_read
      coverage: full_file
      notes: Schema used to emit artifacts.
    - source_id: design/0001-agentic-discovery-framework.md
      method: file_read
      coverage: full_file
      notes: Framework context used to scope the scan.
    - source_id: prl_references_bib
      method: file_read
      coverage: full_file
      notes: Seed bibliography read from the adjacent project as read-only evidence.
    - source_id: web_search
      method: search_result
      coverage: queries_listed_below
      notes: Search results used for discovery and metadata triage.
inputs:
  - /Users/mwhittaker/Projects/github/bond-valence-agent-lab/prompts/historian_creator.md
  - /Users/mwhittaker/Projects/github/bond-valence-agent-lab/design/0002-artifact-taxonomy-and-schema.md
  - /Users/mwhittaker/Projects/github/bond-valence-agent-lab/design/0001-agentic-discovery-framework.md
  - /Users/mwhittaker/Projects/github/CriticalMineralProject/docs/theory/prl/references.bib
citations: []
links:
  produced:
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
    - ctx-0001-brown-bond-valence-canon
    - ctx-0002-yukawa-screened-coulomb-foundations
    - ctx-0003-modern-bv-extensions-and-software
    - ctx-0004-prl-internal-foundations
---

## Agent and task
Agent: `historian_creator` (literature scout role, per prompts/historian_creator.md)
Task: First-pass literature scan of bond-valence and screened-Coulomb physics, as specified in the agent task prompt.

## Allowed read artifacts / roots
1. `/Users/mwhittaker/Projects/github/bond-valence-agent-lab/prompts/historian_creator.md` — role prompt
2. `/Users/mwhittaker/Projects/github/bond-valence-agent-lab/design/0002-artifact-taxonomy-and-schema.md` — artifact schema
3. `/Users/mwhittaker/Projects/github/bond-valence-agent-lab/design/0001-agentic-discovery-framework.md` — framework context
4. `/Users/mwhittaker/Projects/github/CriticalMineralProject/docs/theory/prl/references.bib` — PRL bibliography (22 entries)

## Allowed write artifacts / roots
- `artifacts/evidence_notes/` — one file per source
- `artifacts/context_packs/` — one file per curated bundle
- `artifacts/run_manifests/` — this file

## Imported context
All four reads above; no prior context packs (directories were empty at run start).

## Produced artifacts

### Evidence notes (33 total)

**From PRL references.bib (22 bib entries → 22 notes, evi-0001 through evi-0022):**

| ID | Bib key | Title (abbreviated) | Status |
|----|---------|---------------------|--------|
| evi-0001 | Pauling1929 | Principles of complex ionic crystals | frozen |
| evi-0002 | Brown1985 | BV parameters from ICSD | frozen |
| evi-0003 | Brown2009 | Recent developments in BV model (Chem. Rev.) | frozen |
| evi-0004 | Brown2016 | Chemical Bond in Inorganic Chemistry (book, 2nd ed.) | frozen |
| evi-0005 | Adams2001 | Bond valence and bond softness of alkali halides | draft (no DOI in bib) |
| evi-0006 | Gagn2015 | Comprehensive BV parameters for oxygen pairs | frozen |
| evi-0007 | Preiser1999 | Long-range Coulomb forces and localized bonds | frozen |
| evi-0008 | Bosi2014 | Mean bond-length variation in crystal structures | frozen |
| evi-0009 | Chen2017 | Softness-sensitive BV parameters (IUCrJ) | frozen |
| evi-0010 | Yukawa1935 | On the interaction of elementary particles. I | frozen |
| evi-0011 | Debye1923 | Zur Theorie der Elektrolyte | frozen |
| evi-0012 | Thomas1927 | The calculation of atomic fields | frozen |
| evi-0013 | Fermi1928 | Eine statistische Methode... | frozen |
| evi-0014 | Shannon1976 | Revised effective ionic radii | frozen |
| evi-0015 | Aryasetiawan2004 | Frequency-dependent local interactions (cRPA) | frozen |
| evi-0016 | Shih2012 | Screened Coulomb interaction from first principles | frozen |
| evi-0017 | AshcroftMermin1976 | Solid State Physics (textbook) | frozen |
| evi-0018 | MaterialsProject | The Materials Project database | draft (no version pin) |
| evi-0019 | Horton2025 | Accelerated data-driven materials science (Nature Materials) | frozen |
| evi-0020 | Li2025 | Lithium Pyroxene Formation Threshold (Am. Min., accepted) | draft (no DOI yet) |
| evi-0021 | suppmat | PRL Supplemental Material | draft (no publisher URL) |
| evi-0022 | YukawaScreeningRepo | YukawaScreening code and data repository | draft (no DOI deposit) |

**From web-search expansion (11 notes, evi-0023 through evi-0033):**

| ID | Source | Title (abbreviated) | Status |
|----|--------|---------------------|--------|
| evi-0023 | — | Brese & O'Keeffe 1991 (Acta Cryst. B) | frozen |
| evi-0024 | — | Lindhard 1954 (Dan. Mat.-Fys. Medd.) | frozen |
| evi-0025 | — | Gagné & Hawthorne 2016, alkali/alkaline-earth (Acta Cryst. B) | frozen |
| evi-0026 | — | Gagné & Hawthorne 2018, metalloids (Acta Cryst. B) | frozen |
| evi-0027 | — | Gagné & Hawthorne 2020, transition metals (IUCrJ) | frozen |
| evi-0028 | — | Chen, Wong & Adams 2019 softBV tool (Acta Cryst. B) | frozen |
| evi-0029 | — | IUCr BV parameter database (online) | draft (no version) |
| evi-0030 | — | Brown & Poeppelmeier 2014, Springer vol. 158 | frozen |
| evi-0031 | — | High-throughput BV + DFT for Li conductors 2015 (Sci. Rep.) | draft (authors unknown) |
| evi-0032 | — | ML screening factor in softBV 2024 (Digital Discovery) | draft (authors unknown) |
| evi-0033 | — | Bond Valence Pathway Analyzer 2021 (Chem. Mater.) | draft (authors unknown) |

### Context packs (4 total, all draft)

| ID | Title | Evidence notes cited |
|----|-------|----------------------|
| ctx-0001 | Brown Bond-Valence Canon | 13 notes |
| ctx-0002 | Yukawa and Screened-Coulomb Foundations | 9 notes |
| ctx-0003 | Modern Bond-Valence Extensions and Software | 8 notes |
| ctx-0004 | PRL Internal Foundations | 5 notes |

## Commands or tools used
- Read: 4 files (prompts/historian_creator.md, design/0002, design/0001, references.bib)
- WebSearch: 10 queries (listed below)
- Write: 33 evidence notes + 4 context packs + this run manifest = 38 files written

## Web-search queries used
1. "bond valence model review articles 2015 2020 2025 Brown Gagné Hawthorne"
2. "softBV Adams bond valence software parameters 2018 2020"
3. "Brese O'Keeffe 1991 bond valence parameters update acta crystallographica"
4. "Lindhard 1954 dielectric function screening theory solid state physics"
5. "bond valence model ferroelectric lithium-ion battery applications 2018 2022"
6. "Gagné Hawthorne bond-length distributions ion bonded oxygen 2016 2018 2020 series"
7. "Chen Wong Adams softBV 2019 Acta Crystallographica bond valence pathway analyzer fast ion conductors"
8. "bond valence sum global instability index GII crystal structure review"
9. "constrained random phase approximation cRPA Hubbard U screening 2004 2012 review"
10. "bond valence machine learning 2020 2022 2024 neural network prediction crystal structure"
11. "Pauling rules crystal structure 1929 JACS ionic crystals principles historical"
12. "Brown 2009 Chemical Reviews bond valence model review IUCr book 2016 Oxford University Press ISBN"
13. "bond valence Adams 2013 Bond Valences Springer book chapter review"
14. "Gagné Hawthorne 2016 bond-length distributions alkali alkaline-earth IUCrJ Acta Crystallographica"

## Output paths
All artifacts written to:
- `/Users/mwhittaker/Projects/github/bond-valence-agent-lab/artifacts/evidence_notes/` (33 files)
- `/Users/mwhittaker/Projects/github/bond-valence-agent-lab/artifacts/context_packs/` (4 files)
- `/Users/mwhittaker/Projects/github/bond-valence-agent-lab/artifacts/run_manifests/` (this file)
