---
schema_version: "0.1"
id: evi-0018-materials-project-database
type: evidence_note
title: "The Materials Project database"
status: draft
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0018-materials-project-database.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://materialsproject.org/"
      source_type: database
      access_date: "2026-05-10"
      snapshot: null
  read_records:
    - source_id: primary
      method: bib_metadata_only
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0004-prl-internal-foundations]
meta:
  source_type: database
  authors: [Materials Project]
  year: 2026
  venue: materialsproject.org
  extraction_method: bib_metadata_only
  external_refs:
    url: https://materialsproject.org/
    bib_refs:
      prl: MaterialsProject
  scope_tags: [materials_project, database, DFT, crystal_structures, high_throughput, computed_properties]
---

## Source identity
Materials Project. (2026). The Materials Project database. Retrieved from https://materialsproject.org/

## Frozen artifact path or export
External only (web database; continuously updated). No DOI in PRL bib entry; cite by URL.

## Extraction method
Bib metadata only (the bib entry is a @misc with URL). The Materials Project is a widely known high-throughput DFT database; its scope and content are described in Horton et al. 2025 (evi-0019).

## Supported factual claims
- The Materials Project provides DFT-computed crystal structures, energies, band gaps, and other materials properties for > 150,000 inorganic compounds (figure approximate as of 2024; live database count changes).
- Used by the PRL manuscript as the source of crystal structure data for fitting bond-valence parameters across the periodic table.

## Known limitations
- No DOI and no version pinning in the PRL bib entry; the database changes continuously, making reproducibility dependent on access date.
- The specific query, API version, and snapshot date used in the PRL analysis are not documented in this note; these should be extracted from the YukawaScreeningRepo.
- Status is draft because the database version used in the PRL cannot be determined from the bib entry alone.

## Refresh trigger
Materials Project database updates frequently. Refresh this note when the PRL specifies the exact API call, query date, and materials count used.

## Verifier audit notes
Confirmed `draft` by `historian_verifier` (2026-05-10). The source is independently identifiable by URL (materialsproject.org), but the note correctly flags that no version pin, API version, or access-date snapshot is available. The database is continuously updated, so any claim about structure count or content is access-date-dependent. This note cannot advance to `provisional` until the PRL analysis section or the YukawaScreeningRepo README specifies the exact query parameters and snapshot date.
