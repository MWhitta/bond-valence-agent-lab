---
schema_version: "0.1"
id: evi-0021-suppmat-prl
type: evidence_note
title: "Supplemental Material: B–R0 atlas, full parameter table, and DFT details (PRL submission)"
status: draft
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0021-suppmat-prl.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "bib_key:suppmat"
      source_type: dataset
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
  source_type: dataset
  authors: [Whittaker, M.L., Wang, P., Li, C., Katyal, N., Zarzycki, P.]
  year: 2026
  venue: Physical Review Letters (supplemental)
  extraction_method: bib_metadata_only
  external_refs:
    bib_refs:
      prl: suppmat
  scope_tags: [supplemental_material, bond_valence, parameters, DFT, fit_atlas]
---

## Source identity
Supplemental Material for the PRL submission (Whittaker et al. 2026). To be deposited at journal URL (inserted by publisher). Contains: B–R0 fit-line atlas, full (R0*, B*, λ*) table for all 103 species, and DFT centroid-construction and null-model details.

## Frozen artifact path or export
Not yet published. The bib entry (key: suppmat) notes "[URL will be inserted by publisher]." The associated data and code repository is YukawaScreeningRepo (evi-0022).

## Extraction method
Bib metadata only. Supplemental material for an in-submission paper; content inferred from the bib note and the PRL manuscript context.

## Supported factual claims
- Will contain the full (R0*, B*, λ*) parameter table for all 103 species fitted in the PRL analysis.
- Will contain the B–R0 fit-line atlas (presumably a figure or table showing the regression lines for each cation–anion pair).
- Will contain DFT centroid-construction methodology and null-model details.

## Known limitations
- Not yet published; URL not known. Status must remain draft until the paper is accepted and supplemental is deposited.
- Content is inferred from the bib note; specific format (table, figure, SI PDF) not documented.

## Refresh trigger
Freeze when the PRL paper is accepted and the supplemental URL is assigned by the publisher.

## Verifier audit notes
Confirmed `draft` by `historian_verifier` (2026-05-10). This note is for a supplemental material document that does not yet exist as a public artifact. No DOI, no URL, no accessible content. The supported factual claims are future-state inferences from the bib note. The source locator "bib_key:suppmat" is not an independently resolvable locator; it depends on a private bib file. This note cannot advance until the PRL is accepted and the supplemental is publicly deposited.
