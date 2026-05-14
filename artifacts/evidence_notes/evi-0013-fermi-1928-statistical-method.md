---
schema_version: "0.1"
id: evi-0013-fermi-1928-statistical-method
type: evidence_note
title: "Eine statistische Methode zur Bestimmung einiger Eigenschaften des Atoms"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0013-fermi-1928-statistical-method.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "doi:10.1007/BF01351576"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0013.pdf
  read_records:
    - source_id: primary
      method: secondary_summary
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0002-yukawa-screened-coulomb-foundations]
meta:
  source_type: journal_article
  authors: [Fermi, E.]
  year: 1928
  venue: Zeitschrift für Physik
  extraction_method: secondary_summary
  external_refs:
    doi: 10.1007/BF01351576
    bib_refs:
      prl: Fermi1928
  scope_tags: [Thomas_Fermi, atomic_structure, screening, electron_density, statistical_model, foundational]
---

## Source identity
Fermi, E. (1928). Eine statistische Methode zur Bestimmung einiger Eigenschaften des Atoms und ihre Anwendung auf die Theorie des periodischen Systems der Elemente. *Zeitschrift für Physik*, 48(1–2), 73–79. DOI: 10.1007/BF01351576

## Frozen artifact path or export
External only (Springer; DOI stable). German text.

## Extraction method
Bib metadata + universal secondary literature. Arrived independently at the Thomas-Fermi model (Thomas 1927); together, these two papers are cited as "Thomas-Fermi theory" throughout the literature. Original German text not read.

## Supported factual claims
- Independently derived the Thomas-Fermi statistical model of the atom, extending it to applications in the periodic table (title states "application to the theory of the periodic system of elements").
- The Thomas-Fermi model treats the electron cloud as a degenerate Fermi gas in the electrostatic potential of the nucleus, yielding a screening length that scales as Z^{-1/3} with atomic number Z (in the atom context).

## Known limitations
- Original text not read.
- This is the Fermi half of Thomas-Fermi; should always be cited alongside Thomas 1927 per standard practice.
- Application of Thomas-Fermi screening in bulk solids (Ashcroft-Mermin context) differs from the atomic context of the original paper.

## Refresh trigger
Historical document; no new edition.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0013.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

