---
schema_version: "0.1"
id: evi-0022-yukawa-screening-repo
type: evidence_note
title: "YukawaScreening: code and data for the Yukawa screening derivation of the bond-valence rule"
status: draft
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0022-yukawa-screening-repo.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://github.com/MWhitta/YukawaScreening"
      source_type: software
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
  source_type: software
  authors: [Whittaker, M.L., Wang, P., Li, C., Katyal, N., Zarzycki, P.]
  year: 2026
  venue: GitHub (https://github.com/MWhitta/YukawaScreening)
  extraction_method: bib_metadata_only
  external_refs:
    url: https://github.com/MWhitta/YukawaScreening
    bib_refs:
      prl: YukawaScreeningRepo
  scope_tags: [software, code, bond_valence, Yukawa, screening, DFT, data_driven, reproducibility]
---

## Source identity
Whittaker, M. L., Wang, P., Li, C., Katyal, N., and Zarzycki, P. (2026). YukawaScreening: code and data for the Yukawa screening derivation of the bond-valence rule. GitHub. https://github.com/MWhitta/YukawaScreening

## Frozen artifact path or export
External only (GitHub repository). URL: https://github.com/MWhitta/YukawaScreening

## Extraction method
Bib metadata only. Repository not inspected in this run (outside scope of allowed reads). The repository is cited in the PRL as the reproducibility companion for the manuscript.

## Supported factual claims
- Contains code and data supporting the PRL derivation of the bond-valence rule from Yukawa/screened-Coulomb physics.
- Cited as the reference for all computational details not in the main PRL text.

## Known limitations
- Repository not read; its actual contents, README, data formats, and code structure are not documented here.
- No DOI pinning (GitHub URL, not a Zenodo/figshare deposit); if the repository is moved or deleted, provenance is lost.
- Status draft until the repository is inspected and a stable DOI (e.g., Zenodo archive) is confirmed.

## Refresh trigger
Freeze when the repository receives a stable DOI deposit and the contents are inspected.

## Verifier audit notes
Confirmed `draft` by `historian_verifier` (2026-05-10). The GitHub URL is a valid locator but is not stable (a repository can be renamed, made private, or deleted without notice). The repository content was not read in the creator's run (outside allowed scope). No Zenodo or figshare DOI exists. This note cannot advance to `provisional` until: (1) the repository is inspected and README/contents are documented, and (2) a stable DOI is deposited. Priority: this is the PRL's primary reproducibility artifact.
