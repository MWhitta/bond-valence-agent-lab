---
schema_version: "0.1"
id: evi-0028-chen-wong-adams-2019-softbv-tool
type: evidence_note
title: "SoftBV: a software tool for screening the materials genome of inorganic fast ion conductors"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0028-chen-wong-adams-2019-softbv-tool.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://onlinelibrary.wiley.com/doi/abs/10.1107/S2052520618015718"
      source_type: software
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0028.pdf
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
  source_type: software
  authors: [Chen, H., Wong, L.L., Adams, S.]
  year: 2019
  venue: Acta Crystallographica Section B
  extraction_method: search_result
  external_refs:
    doi: 10.1107/S2052520618015718
    url: https://onlinelibrary.wiley.com/doi/abs/10.1107/S2052520618015718
  scope_tags: [softBV, software, fast_ion_conductors, bond_valence_force_field, high_throughput, ionic_conduction]
---

## Source identity
Chen, H., Wong, L. L., and Adams, S. (2019). SoftBV — a software tool for screening the materials genome of inorganic fast ion conductors. *Acta Crystallographica Section B*, 75, 18–33. DOI: 10.1107/S2052520618015718

## Frozen artifact path or export
External only (IUCr; DOI stable). PDF available at NUS: https://www.dmse.nus.edu.sg/asn/download/Chen_wong_Adams_Acta_Cryst_B_2019.pdf

## Extraction method
Web-search discovery. Bib metadata confirmed via Wiley and Semantic Scholar. Abstract read from multiple sources.

## Supported factual claims
- Describes the softBV software tool for rapid prediction of migration barriers, attempt frequencies, conductivities, and surface energies for solid ion conductors.
- Exploits a bond-valence-based adaptable force field derived from the softBV parameters (Chen & Adams 2017).
- Enables high-throughput screening of inorganic fast ion conductors at 10³–10⁵ times lower computational cost than DFT.
- Primary reference for the softBV code; the command-line version is available at https://www.dmse.nus.edu.sg/asn/softBVCL.html

## Known limitations
- Abstract/description read; full text not verified page-by-page.
- Software applicability is primarily for mobile ion conductors; performance for other crystal types is not characterized here.

## Refresh trigger
New major softBV version release or new Adams-group software paper. Watch the softBV website and NUS group publications.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0028.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

