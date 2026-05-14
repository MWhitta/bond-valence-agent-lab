---
schema_version: "0.1"
id: evi-0003-brown-2009-review
type: evidence_note
title: "Recent developments in the methods and applications of the bond valence model"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0003-brown-2009-review.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://pubs.acs.org/doi/10.1021/cr900053k"
      source_type: review
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0003.pdf
  read_records:
    - source_id: primary
      method: abstract_only
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0001-brown-bond-valence-canon]
meta:
  source_type: review
  authors: [Brown, I.D.]
  year: 2009
  venue: Chemical Reviews
  extraction_method: abstract_only
  external_refs:
    doi: 10.1021/cr900053k
    url: https://pubs.acs.org/doi/10.1021/cr900053k
    bib_refs:
      prl: Brown2009
  scope_tags: [bond_valence, review, applications, ionic_conduction, crystal_chemistry, foundational]
---

## Source identity
Brown, I. D. (2009). Recent developments in the methods and applications of the bond valence model. *Chemical Reviews*, 109(12), 6858–6919. DOI: 10.1021/cr900053k

## Frozen artifact path or export
External only (ACS; DOI stable). Open-access PMC copy at https://pmc.ncbi.nlm.nih.gov/articles/PMC2791485/

## Extraction method
Abstract + PMC open-access full-text scan (partial). Key section headings and claims verified. This is a 62-page review and the single most comprehensive survey of the bond-valence model up to 2009; treatment is thorough but not exhaustive here.

## Supported factual claims
- Review covers work published 2000–2008; states that the bond-valence model "provides a simple yet accurate way of describing the geometry of the chemical bond in ionic and polar covalent compounds." (Abstract.)
- Defines bond valence s_ij = exp((R0 − R_ij)/b) and the bond-valence sum rule V_i = Σ_j s_ij ≈ formal valence. (Section 2, p. 6860.)
- Discusses the bond-valence vector model, the global instability index (GII), applications to ferroelectrics, ionic conductors, surfaces, and disordered systems.
- Describes extension to the "bond-valence energy landscape" used as a proxy for ion-migration pathways.
- Provides tabulated R0 and b values for many cation–anion pairs up to 2009.

## Known limitations
- Review covers 2000–2008 only; does not include Gagné & Hawthorne 2015, Adams/Chen 2017, or post-2009 parameter updates.
- PMC full-text reading was partial; specific page references for all claims not recorded here; historian_verifier should deepen.

## Refresh trigger
Superseded in scope by Brown 2016 (2nd edition IUCr book) and Gagné & Hawthorne 2015 for parameter tables, but remains the definitive review for 2000–2008 developments.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0003.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

