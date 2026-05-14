---
schema_version: "0.1"
id: evi-0002-brown-altermatt-1985-parameters
type: evidence_note
title: "Bond-valence parameters obtained from a systematic analysis of the Inorganic Crystal Structure Database"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0002-brown-altermatt-1985-parameters.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "doi:10.1107/S0108768185002063"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0002.pdf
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
  authors: [Brown, I.D., Altermatt, D.]
  year: 1985
  venue: Acta Crystallographica Section B
  extraction_method: bib_metadata_only
  external_refs:
    doi: 10.1107/S0108768185002063
    bib_refs:
      prl: Brown1985
  scope_tags: [bond_valence, parameters, ICSD, bond_length, empirical, foundational]
---

## Source identity
Brown, I. D., and Altermatt, D. (1985). Bond-valence parameters obtained from a systematic analysis of the Inorganic Crystal Structure Database. *Acta Crystallographica Section B*, 41(4), 244–247. DOI: 10.1107/S0108768185002063

## Frozen artifact path or export
External only (IUCr journal; DOI stable).

## Extraction method
Bib metadata only. The paper is short (4 pp.) and its content is thoroughly described in review literature (Brown 2009 Chem. Rev.; Brown & Poeppelmeier 2014 Springer volume). Key results are reproduced across the bond-valence literature.

## Supported factual claims
- Introduced the exponential bond-valence formula s = exp((R0 − R)/b), where R is the observed bond length, R0 is a tabulated reference bond length for each cation–anion pair, and b is a universal constant initially set to 0.37 Å (per review summaries in Brown 2009, p. 6860).
- Tabulated R0 values for a large set of cation–oxygen and cation–other-anion pairs by systematic regression against ICSD data.
- Established that the bond-valence sum (BVS) at each atom approximately equals its formal oxidation state, providing a quantitative form of Pauling's second rule.

## Known limitations
- Full text not read; specific table values and regression details not independently verified here.
- The b = 0.37 Å universal constant was later shown to be pair-dependent (Adams 2001; Gagné & Hawthorne 2015); this paper treats it as universal.
- The ICSD subset used for regression is not fully documented in secondary sources consulted.

## Refresh trigger
This paper is itself the reference; refresh if a new ICSD-based regression supersedes it (Gagné & Hawthorne 2015 is a successor for oxygen pairs; this note may be superseded in scope).

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0002.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

