---
schema_version: "0.1"
id: evi-0025-gagne-hawthorne-2016-alkali
type: evidence_note
title: "Bond-length distributions for ions bonded to oxygen: alkali and alkaline-earth metals"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0025-gagne-hawthorne-2016-alkali.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://journals.iucr.org/b/issues/2016/04/00/yb5012/index.html"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0025.pdf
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
  year: 2016
  venue: Acta Crystallographica Section B
  extraction_method: abstract_only
  external_refs:
    doi: 10.1107/S2052520616008507
    url: https://journals.iucr.org/b/issues/2016/04/00/yb5012/index.html
  scope_tags: [bond_length_distributions, alkali_metals, alkaline_earth, oxygen, crystal_chemistry, statistics]
---

## Source identity
Gagné, O. C., and Hawthorne, F. C. (2016). Bond-length distributions for ions bonded to oxygen: alkali and alkaline-earth metals. *Acta Crystallographica Section B*, 72(4). DOI: 10.1107/S2052520616008507

## Frozen artifact path or export
External only (IUCr; DOI stable). PubMed: https://pubmed.ncbi.nlm.nih.gov/27484381/

## Extraction method
Web-search discovery (first paper in the Gagné-Hawthorne series). Bib metadata confirmed via PubMed and IUCr links. Abstract read.

## Supported factual claims
- Examined bond-length distributions for 55 configurations of alkali-metal ions and 29 configurations of alkaline-earth-metal ions bonded to oxygen.
- Dataset comprises 4859 coordination polyhedra and 38,594 bond distances for alkali metals; 3038 polyhedra and 24,487 bond distances for alkaline-earth metals.
- Bond lengths show a positively skewed Gaussian distribution arising from the asymmetry of the Born repulsion and Coulomb attraction as a function of interatomic distance.
- This is the first paper of a five-part series; the series culminates in the 2020 transition-metals paper.

## Known limitations
- Abstract read, not full text; specific tabulated values and distribution parameters not extracted here.
- This series provides empirical bond-length data; it complements but does not replace the bond-valence parameterization of Gagné & Hawthorne 2015.

## Refresh trigger
The five-part series is complete (2016–2020); refresh if a new comprehensive bond-length analysis supersedes the series.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0025.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

