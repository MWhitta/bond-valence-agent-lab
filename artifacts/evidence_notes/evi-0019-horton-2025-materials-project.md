---
schema_version: "0.1"
id: evi-0019-horton-2025-materials-project
type: evidence_note
title: "Accelerated data-driven materials science with the Materials Project"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0019-horton-2025-materials-project.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://doi.org/10.1038/s41563-025-02272-0"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0019.pdf
  read_records:
    - source_id: primary
      method: abstract_only
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0004-prl-internal-foundations]
meta:
  source_type: journal_article
  authors: [Horton, M.K., Huck, P., Yang, R.X., Munro, J.M., Dwaraknath, S.]
  year: 2025
  venue: Nature Materials
  extraction_method: abstract_only
  external_refs:
    doi: 10.1038/s41563-025-02272-0
    url: https://doi.org/10.1038/s41563-025-02272-0
    bib_refs:
      prl: Horton2025
  scope_tags: [materials_project, high_throughput, DFT, data_driven, materials_informatics]
---

## Source identity
Horton, M. K., Huck, P., Yang, R. X., Munro, J. M., Dwaraknath, S., and others. (2025). Accelerated data-driven materials science with the Materials Project. *Nature Materials*, 24, 1522–1532. DOI: 10.1038/s41563-025-02272-0

## Frozen artifact path or export
External only (Nature; DOI stable). URL: https://doi.org/10.1038/s41563-025-02272-0

## Extraction method
Bib metadata + DOI-resolved abstract (title and journal confirmed). Full text not read.

## Supported factual claims
- Describes the Materials Project infrastructure for accelerated materials discovery, including the database, API, and high-throughput DFT workflows.
- The PRL cites this paper as the primary reference for the Materials Project database used in the bond-valence global fit.

## Known limitations
- Abstract only; specific data-access procedures, API version, and materials count not extracted here.
- The 2025 paper may describe a version of the Materials Project that differs slightly from the version queried for the PRL analysis; the PRL should specify the access date.

## Refresh trigger
Next major Materials Project platform paper or database version announcement.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0019.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

