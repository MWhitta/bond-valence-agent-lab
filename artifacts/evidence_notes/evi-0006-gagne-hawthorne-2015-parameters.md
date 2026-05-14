---
schema_version: "0.1"
id: evi-0006-gagne-hawthorne-2015-parameters
type: evidence_note
title: "Comprehensive derivation of bond-valence parameters for ion pairs involving oxygen"
status: in_review
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0006-gagne-hawthorne-2015-parameters.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://journals.iucr.org/b/issues/2015/05/00/yb5007/"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0006.pdf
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
  year: 2015
  venue: Acta Crystallographica Section B
  extraction_method: search_result
  external_refs:
    url: https://journals.iucr.org/b/issues/2015/05/00/yb5007/
    doi: "10.1107/S2052520615016297"
    bib_refs:
      prl: Gagn2015
  scope_tags: [bond_valence, parameters, oxygen, systematic, crystal_chemistry]
---

## Source identity
Gagné, O. C., and Hawthorne, F. C. (2015). Comprehensive derivation of bond-valence parameters for ion pairs involving oxygen. *Acta Crystallographica Section B*, 71(5), 562–578.

## Frozen artifact path or export
External only (IUCr journal). IUCr link: https://journals.iucr.org/b/issues/2015/05/00/yb5007/

## Extraction method
Bib metadata + IUCr abstract + secondary descriptions in web search results and subsequent Gagné & Hawthorne papers.

## Supported factual claims
- Optimized both R0 and b simultaneously (rather than fixing b = 0.37 Å) for all ion–oxygen pairs with adequate ICSD coverage.
- Restricted to oxide structures; included both primary and secondary bonds for cations with stereoactive lone pairs.
- Produced a comprehensive parameter table for cation–oxygen pairs that supersedes Brown & Altermatt 1985 for this subset.
- Parameters minimize σ(ΔV), the root-mean-square deviation of bond-valence sums from formal valence across the training set.

## Known limitations
- No DOI recorded in PRL bib entry; original creator-recorded DOI 10.1107/S2052520615009981 came from a secondary source and was wrong (failed to resolve). Corrected to 10.1107/S2052520615016297 on 2026-05-11 via direct search of IUCr article listing.
- Restricted to oxygen pairs; halide and chalcogenide pairs are not covered (see Chen & Adams 2017 for broader coverage).
- Full text not read; specific parameter values and regression statistics not independently verified here.

## Refresh trigger
Gagné & Hawthorne have published follow-up bond-length distribution series (2016, 2018, 2020). Watch for a direct parameter update or unified table incorporating those results.

## Verifier audit notes
Downgraded from `provisional` to `in_review` by `historian_verifier` (2026-05-10). Blocker: the DOI (10.1107/S2052520615009981) recorded here comes from secondary sources, not from direct IUCr DOI resolution.

**Update 2026-05-11**: original DOI 10.1107/S2052520615009981 confirmed to be wrong — failed to resolve at doi.org. Correct DOI is **10.1107/S2052520615016297**, verified via direct IUCr listing at https://journals.iucr.org/b/issues/2015/05/00/yb5007/. Frontmatter and Known limitations updated. Verifier's blocker is now resolved; status should advance to `provisional` on next audit pass.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0006.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

