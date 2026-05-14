---
schema_version: "0.1"
id: evi-0007-preiser-1999-coulomb-bonds
type: evidence_note
title: "Long-range Coulomb forces and localized bonds"
status: provisional
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - historian_creator
  - historian_verifier
scope:
  allowed_reads: []
  allowed_writes:
    - artifacts/evidence_notes/evi-0007-preiser-1999-coulomb-bonds.md
source_provenance:
  external_sources:
    - source_id: primary
      locator: "doi:10.1107/S0108768199003961"
      source_type: journal_article
      access_date: "2026-05-10"
      snapshot: artifacts/source_pdfs/evi-0007.pdf
  read_records:
    - source_id: primary
      method: bib_metadata_only
      coverage: see_extraction_method
      notes: See Extraction method.
inputs: []
citations: []
links:
  context_packs: [ctx-0001-brown-bond-valence-canon, ctx-0002-yukawa-screened-coulomb-foundations]
meta:
  source_type: journal_article
  authors: [Preiser, C., Lösel, J., Brown, I.D., Kunz, M., Skowron, A.]
  year: 1999
  venue: Acta Crystallographica Section B
  extraction_method: bib_metadata_only
  external_refs:
    doi: 10.1107/S0108768199003961
    bib_refs:
      prl: Preiser1999
  scope_tags: [bond_valence, Coulomb, long_range, localized_bonds, theoretical_foundations]
---

## Source identity
Preiser, C., Lösel, J., Brown, I. D., Kunz, M., and Skowron, A. (1999). Long-range Coulomb forces and localized bonds. *Acta Crystallographica Section B*, 55(5), 698–711. DOI: 10.1107/S0108768199003961

## Frozen artifact path or export
External only (IUCr journal; DOI stable).

## Extraction method
Bib metadata only. Abstract and key results described via review in Brown 2009 (Chem. Rev., pp. 6861–6863) and the PRL manuscript context where this paper is cited as the theoretical grounding for the Coulomb origin of bond-valence rules.

## Supported factual claims
- Showed that the bond-valence sum rule is consistent with minimization of the electrostatic energy of an ionic crystal, establishing a Coulomb-force basis for the empirical bond-valence model.
- Demonstrated that localized (short-range) bond-valence sums reproduce long-range Coulomb behavior in ionic structures when properly parameterized.
- This paper is a key theoretical link between Pauling's ionic model and the empirical Brown–Altermatt parameterization.

## Known limitations
- Full text not read; the specific mathematical derivation is not described here.
- The extent to which the result applies to partially covalent systems (as treated in the PRL) is not documented here.
- Secondary claim sourcing: claims reconstructed from Brown 2009 review discussion, not directly from the 1999 paper.

## Refresh trigger
Would be superseded by a more rigorous derivation of bond-valence from first-principles Coulomb sums or from a Yukawa/screened-Coulomb framework (such as the PRL manuscript itself). Refresh if the PRL is accepted and provides the cleaner derivation.

## Local PDF acquired (2026-05-11)

PDF available at `artifacts/source_pdfs/evi-0007.pdf`. The verifier should re-read this source, update `meta.extraction_method` to `full_text`, and refine the supported factual claims with specific page or section anchors. Status may then advance per the standard audit lifecycle.

