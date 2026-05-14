---
schema_version: "0.1"
id: evi-0008-bosi-2014-mean-bond-length
type: evidence_note
title: "Mean bond-length variation in crystal structures: a bond-valence approach"
status: in_review
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0008-bosi-2014-mean-bond-length.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "doi:10.1107/S2052520614011470"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0008.pdf
  read_records:
    - source_id: primary
      method: bib_metadata_only
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0001-brown-bond-valence-canon]
meta:
  source_type: journal_article
  authors: [Bosi, F.]
  year: 2014
  venue: Acta Crystallographica Section B
  extraction_method: bib_metadata_only
  external_refs:
    doi: 10.1107/S2052520614011470
    bib_refs:
      prl: Bosi2014
  scope_tags: [bond_valence, mean_bond_length, crystal_chemistry, tourmaline, distortion]
---

## Source identity
Bosi, F. (2014). Mean bond-length variation in crystal structures: a bond-valence approach. *Acta Crystallographica Section B*, 70(4), 697–704. DOI: 10.1107/S2052520614011470

## Frozen artifact path or export
External only (IUCr journal; DOI stable).

## Extraction method
Bib metadata only. No abstract accessed directly; context from PRL citation use and title.

## Supported factual claims
- Investigates the relationship between mean bond lengths and bond-valence sums at crystallographic sites.
- Provides a bond-valence framework for analyzing mean bond-length distortions, particularly relevant for minerals with mixed occupancy at a single site.
- Cited by the PRL as relevant to the treatment of bond-valence parameter variation across the periodic table.

## Known limitations
- Abstract and full text not read. Supported claims above are inferred from the title and PRL citation context; they are plausible but not independently verified.
- The specific minerals studied (tourmaline group is likely given Bosi's research program) are not confirmed here.
- historian_verifier should access the full text or abstract before this note is used for factual claims in promoted artifacts.

## Refresh trigger
Superseded by new Bosi analyses of mean bond-length variation, or by new coordination-chemistry studies that refine the bond-valence framework for mixed-occupancy sites.

## Verifier audit notes
Downgraded from `provisional` to `in_review` by `historian_verifier` (2026-05-10). Blocker: the note's "Extraction method" states "Bib metadata only. No abstract accessed directly; context from PRL citation use and title." The factual claims in the "Supported factual claims" section (including which minerals were studied) are acknowledged as inferred from the title, not verified from any direct read of the source. The creator's own note flags this: "historian_verifier should access the full text or abstract before this note is used for factual claims in promoted artifacts." DOI is present (10.1107/S2052520614011470) and independently identifiable; provenance blocker is insufficient extraction depth, not missing identifier. Promote to `provisional` once the creator reads the IUCr abstract and confirms or corrects the supported claims.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0008.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

