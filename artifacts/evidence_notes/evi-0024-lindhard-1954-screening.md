---
schema_version: "0.1"
id: evi-0024-lindhard-1954-screening
type: evidence_note
title: "On the properties of a gas of charged particles"
status: provisional
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0024-lindhard-1954-screening.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "citation:On the properties of a gas of charged particles"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: null
  read_records:
    - source_id: primary
      method: search_result
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0002-yukawa-screened-coulomb-foundations]
meta:
  source_type: journal_article
  authors: [Lindhard, J.]
  year: 1954
  venue: Danske Matematisk-fysiske Meddelelser
  extraction_method: search_result
  scope_tags: [Lindhard, dielectric_function, RPA, screening, Fermi_gas, foundational, condensed_matter]
---

## Source identity
Lindhard, J. (1954). On the properties of a gas of charged particles. *Danske Matematisk-fysiske Meddelelser*, 28(8), 1–57. (No DOI; pre-DOI journal.)

## Frozen artifact path or export
External only (historical Danish journal). Not widely digitized; content is universally reproduced in solid-state physics textbooks and review articles.

## Extraction method
Web-search discovery. Not in PRL bib but is a foundational reference that the PRL's Thomas-Fermi / screened-Coulomb framework implicitly relies upon. Content confirmed via Wikipedia (Lindhard theory), Ashcroft & Mermin Ch. 17 descriptions, and multiple review sources.

## Supported factual claims
- Derived the quantum-mechanical dielectric function ε(q, ω) for a free-electron gas (Lindhard function) within the random phase approximation (RPA).
- The static Lindhard function (ω → 0) reduces to Thomas-Fermi screening at long wavelengths (q → 0) and gives Friedel oscillations at 2k_F.
- The Lindhard screening is more accurate than Thomas-Fermi at short distances (bond distances), because it captures the quantum particle-hole excitations at the Fermi surface.
- The Thomas-Fermi screening length is the long-wavelength limit of Lindhard theory.

## Known limitations
- Original text not read (rare Danish journal).
- No DOI; provenance confirmed by author/year/journal alone.
- Not in the PRL bib; whether the PRL implicitly invokes the Thomas-Fermi limit only (not full Lindhard) needs verification from the manuscript.

## Refresh trigger
Historical document; no new edition. This note should be linked to Ashcroft & Mermin (evi-0017) as the textbook treatment of the same theory.
