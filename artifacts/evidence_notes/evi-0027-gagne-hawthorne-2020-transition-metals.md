---
schema_version: "0.1"
id: evi-0027-gagne-hawthorne-2020-transition-metals
type: evidence_note
title: "Bond-length distributions for ions bonded to oxygen: results for the transition metals and quantification of the factors underlying bond-length variation"
status: in_review
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0027-gagne-hawthorne-2020-transition-metals.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://journals.iucr.org/m/issues/2020/04/00/lt5028/"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0027.pdf
  read_records:
    - source_id: primary
      method: search_result
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0001-brown-bond-valence-canon]
meta:
  source_type: journal_article
  authors: [Gagné, O.C., Hawthorne, F.C.]
  year: 2020
  venue: IUCrJ
  extraction_method: abstract_only
  external_refs:
    url: https://journals.iucr.org/m/issues/2020/04/00/lt5028/
  scope_tags: [bond_length_distributions, transition_metals, oxygen, crystal_chemistry, statistics, bond_length_variation]
---

## Source identity
Gagné, O. C., and Hawthorne, F. C. (2020). Bond-length distributions for ions bonded to oxygen: results for the transition metals and quantification of the factors underlying bond-length variation in inorganic solids. *IUCrJ*, 7(4). URL: https://journals.iucr.org/m/issues/2020/04/00/lt5028/

## Frozen artifact path or export
External only (IUCr; URL stable). PubMed: https://pubmed.ncbi.nlm.nih.gov/32695408/

## Extraction method
Web-search discovery (fifth and final paper in the Gagné-Hawthorne series). Bib metadata confirmed via IUCr and PubMed. Abstract read.

## Supported factual claims
- Reports bond-length distributions for 63 transition-metal ions bonded to O²⁻ in 147 configurations.
- Dataset: 41,488 bond lengths from 7522 coordination polyhedra, from 3814 crystal structure refinements.
- This is the fifth and last paper of the series; the complete series covers 135 ions bonded to oxygen in 460 configurations, using 177,446 bond lengths from 9210 crystal structures refined since 1975.
- Quantifies the factors underlying bond-length variation: oxidation state, coordination number, electronic configuration, and structural constraints.

## Known limitations
- Abstract read, not full text; the specific quantification of factors (e.g., relative contributions of oxidation state vs. CN vs. electronic config.) not extracted here.
- DOI not confirmed from web search; IUCr URL provided instead.

## Refresh trigger
Series is complete. Refresh if a new comprehensive bond-length study for transition metals bonded to oxygen supersedes this analysis.

## Verifier audit notes
Downgraded from `provisional` to `in_review` by `historian_verifier` (2026-05-10). Blocker: the note flags "DOI not confirmed from web search; IUCr URL provided instead." The frontmatter records `doi: null`. The IUCr URL (https://journals.iucr.org/m/issues/2020/04/00/lt5028/) and PubMed entry confirm the paper exists and the abstract was read. The expected IUCr DOI is 10.1107/S2052252520007404 (from IUCrJ vol 7 no 4 2020, unverified here). Creator should confirm the DOI and add it to the `meta.external_refs.doi` field before promotion to `provisional`.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0027.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

