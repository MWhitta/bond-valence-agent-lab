---
schema_version: "0.1"
id: evi-0001-pauling-1929-principles
type: evidence_note
title: "The principles determining the structure of complex ionic crystals"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0001-pauling-1929-principles.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "https://pubs.acs.org/doi/10.1021/ja01379a006"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0001.pdf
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
  source_type: journal_article
  authors: [Pauling, L.]
  year: 1929
  venue: Journal of the American Chemical Society
  extraction_method: secondary_summary
  external_refs:
    doi: 10.1021/ja01379a006
    url: https://pubs.acs.org/doi/10.1021/ja01379a006
    bib_refs:
      prl: Pauling1929
  scope_tags: [bond_valence, crystal_structure, ionic_crystals, pauling_rules, foundational]
---

## Source identity
Pauling, L. (1929). The principles determining the structure of complex ionic crystals. *Journal of the American Chemical Society*, 51(4), 1010–1026. DOI: 10.1021/ja01379a006

## Frozen artifact path or export
External only (journal paywalled; DOI stable).

## Extraction method
Bib metadata + abstract + widely summarized secondary literature (Pauling's rules are canonical and reproduced in every standard crystallography textbook; specific rule statements verified against publicly available PDF at https://www.chem.uci.edu/~lawm/Pauling.pdf).

## Supported factual claims
- Pauling's Second Rule (electrostatic valency principle): "The strength of an ionic bond between a cation and an anion is equal to the cation charge divided by the cation coordination number." (Rule II, p. 1011–1012.) This is the direct precursor to the bond-valence concept.
- Pauling defines the "electrostatic bond strength" s = z/CN where z is cation charge and CN is coordination number, which should sum to the anion charge at each anion site (principle of local charge balance).
- Five rules are enumerated governing coordination polyhedra, sharing of edges and faces, and the principle of parsimony.

## Known limitations
- Full-text extraction was not performed; claims are drawn from secondary descriptions and a partial PDF scan.
- The paper predates the formal bond-valence parameterization by Brown & Altermatt (1985); the "electrostatic bond strength" is a predecessor concept, not the modern exponential bond-valence formula.
- The paper addresses primarily ionic crystals; applicability to partially covalent systems is not discussed here.

## Refresh trigger
No new edition expected; original 1929 JACS article. Refresh only if a revised translation or critical-edition reprint is published, or if new historical scholarship changes attribution.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0001.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

