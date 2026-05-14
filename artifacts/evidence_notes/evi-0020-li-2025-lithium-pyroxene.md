---
schema_version: "0.1"
id: evi-0020-li-2025-lithium-pyroxene
type: evidence_note
title: "Lithium Pyroxene Formation Threshold Predicted by Data-Driven Global Bond Valence"
status: draft
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0020-li-2025-lithium-pyroxene.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "bib_key:Li2025"
      source_type: journal_article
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
  source_type: journal_article
  authors: [Li, C., Katyal, N., Kunz, M., Zarzycki, P., Leinbach, L., Brugman, B., Navrotsky, A., Whittaker, M.L.]
  year: 2026
  venue: American Mineralogist
  extraction_method: bib_metadata_only
  external_refs:
    bib_refs:
      prl: Li2025
  scope_tags: [bond_valence, global_BV, lithium_pyroxene, mineralogy, data_driven, application]
---

## Source identity
Li, C., Katyal, N., Kunz, M., Zarzycki, P., Leinbach, L., Brugman, B., Navrotsky, A., and Whittaker, M. L. (2026). Lithium Pyroxene Formation Threshold Predicted by Data-Driven Global Bond Valence. *American Mineralogist* (accepted).

## Frozen artifact path or export
External only (MSA journal; not yet in print as of 2026-05-10). No DOI yet.

## Extraction method
Bib metadata only. Paper is noted as "accepted" in the PRL bib file (Li2025 key, year 2026). Content inferred from title and co-author overlap with the PRL team.

## Supported factual claims
- Applies the data-driven global bond-valence framework (developed in the PRL) to predict the formation threshold of lithium pyroxene.
- This is an application paper demonstrating the utility of the Yukawa/screened-Coulomb-derived bond-valence parameters in a mineralogical context.

## Known limitations
- Paper accepted but not yet published (no DOI, no page numbers). Status is draft until DOI is available.
- Content is inferred from title; no abstract or full text accessed.
- The bib key is "Li2025" but the year in the bib is 2026 (noted in the PRL .bib as "accepted"); the year discrepancy should be resolved when the paper is published.

## Refresh trigger
Freeze this note when the paper is published in American Mineralogist and a DOI is assigned.

## Verifier audit notes
Confirmed `draft` by `historian_verifier` (2026-05-10). The paper is recorded as "accepted" in the PRL bib file with key Li2025 and year 2026. No DOI, URL, or page numbers exist yet. The note's supported factual claims are entirely inferred from the title; no independent verification is possible until publication. The year discrepancy (bib key "Li2025" vs. content year 2026) should be resolved at publication. This note blocks promotion of ctx-0004 to `current`.
