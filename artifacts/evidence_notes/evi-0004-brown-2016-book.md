---
schema_version: "0.1"
id: evi-0004-brown-2016-book
type: evidence_note
title: "The Chemical Bond in Inorganic Chemistry: The Bond Valence Model (2nd ed.)"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0004-brown-2016-book.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://global.oup.com/academic/product/the-chemical-bond-in-inorganic-chemistry-9780198742951"
      source_type: book
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0004/
  read_records:
    - source_id: primary
      method: secondary_summary
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0001-brown-bond-valence-canon]
meta:
  source_type: book
  authors: [Brown, I.D.]
  year: 2016
  venue: Oxford University Press (IUCr Monographs on Crystallography, No. 27)
  extraction_method: secondary_summary
  external_refs:
    url: https://global.oup.com/academic/product/the-chemical-bond-in-inorganic-chemistry-9780198742951
    bib_refs:
      prl: Brown2016
    isbn: "978-0-19-874295-1"
  scope_tags: [bond_valence, book, ionic_conduction, crystal_chemistry, foundational, IUCr]
---

## Source identity
Brown, I. D. (2016). *The Chemical Bond in Inorganic Chemistry: The Bond Valence Model* (2nd ed.). Oxford University Press. ISBN: 978-0-19-874295-1. IUCr Monographs on Crystallography, No. 27. 330 pp.

## Frozen artifact path or export
External only (OUP; ISBN 9780198742951). Internet Archive scan of first edition available at https://archive.org/details/chemicalbondinin0000brow_z6l0

## Extraction method
Bib metadata + publisher description + ResearchGate review abstract. Full text not read; content described via secondary literature and publisher table of contents.

## Supported factual claims
- The 2nd edition updates the IUCr monograph to cover developments through approximately 2015, including new parameter tables and expanded applications.
- Publisher description states: "Shows how chemical properties arise from the conflict between the constraints of chemistry and three-dimensional space; derives the rules of the bond valence model and other bonding models."
- Covers applications to crystals, liquids, glasses, and surfaces—broader scope than Brown 2009 review.

## Known limitations
- Full text not read. Specific chapter/page claims cannot be made without access.
- No DOI; ISBN is the stable identifier.
- The 2nd edition content relative to the 1st (2002) is described only at a high level here.

## Refresh trigger
A 3rd edition of the IUCr monograph would supersede this note. Also watch for updated online bond-valence parameter tables from IUCr (https://www.iucr.org/resources/data/datasets/bond-valence-parameters).

## Local PDF acquired (2026-05-11)

15 chapter PDFs available in directory `artifacts/source_pdfs/evi-0004/` (`pt01.pdf` - `pt15.pdf`, ~30 MB total). The OUP edition served only individual chapter downloads, not a single book PDF; chapter ordering follows download order (mtime), which should correspond to the table of contents but should be verified before citing. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific chapter and page anchors. Status may then advance per the standard audit lifecycle.

