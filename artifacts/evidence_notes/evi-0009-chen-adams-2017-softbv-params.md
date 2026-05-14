---
schema_version: "0.1"
id: evi-0009-chen-adams-2017-softbv-params
type: evidence_note
title: "Bond softness sensitive bond-valence parameters for crystal structure plausibility tests"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0009-chen-adams-2017-softbv-params.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://journals.iucr.org/m/issues/2017/05/00/yc5011/"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0009.pdf
  read_records:
    - source_id: primary
      method: search_result
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0003-modern-bv-extensions-and-software]
meta:
  source_type: journal_article
  authors: [Chen, H., Adams, S.]
  year: 2017
  venue: IUCrJ
  extraction_method: abstract_only
  external_refs:
    doi: 10.1107/S2052252517010211
    url: https://journals.iucr.org/m/issues/2017/05/00/yc5011/
    bib_refs:
      prl: Chen2017
  scope_tags: [bond_valence, softBV, parameters, crystal_structure, plausibility, softness]
---

## Source identity
Chen, H., and Adams, S. (2017). Bond softness sensitive bond-valence parameters for crystal structure plausibility tests. *IUCrJ*, 4(5), 614–625. DOI: 10.1107/S2052252517010211

## Frozen artifact path or export
External only (IUCr open access; PMC copy at https://pmc.ncbi.nlm.nih.gov/articles/PMC5619853/).

## Extraction method
Bib metadata + IUCr/PMC abstract + secondary descriptions from web search (softBV website; Semantic Scholar entry). Open-access paper; abstract fully read.

## Supported factual claims
- Determined consistent sets of bond-valence parameters comprising R0, b, R_cutoff, and average coordination numbers N_C for 706 cation–anion pairs using three different conventions.
- Parameters derived from 15,523 reliable cation environments from the ICSD.
- Softness-sensitive variable b values are pair-specific, extending Adams 2001 to a much larger set.
- Parameters include interactions beyond the first coordination shell up to a cutoff distance of 4–8.5 Å.
- Intended for crystal structure plausibility testing and as input to the softBV force field.

## Known limitations
- Full text read only partially (abstract + description from PMC); specific regression methodology details not verified page-by-page.
- Coverage of 706 pairs is broader than Gagné & Hawthorne 2015 (oxygen only) but the two datasets use different selection criteria; cross-comparison not documented here.

## Refresh trigger
A new release of the softBV parameter set (e.g., via the softBV website or a new Chen/Adams paper) would supersede this note's parameter-count claims.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0009.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

