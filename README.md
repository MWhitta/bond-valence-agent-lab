# Bond Valence Agent Lab

Private experimental workspace for agent-assisted bond-valence theory discovery.

This repository is deliberately separate from `CriticalMineralProject`. Treat the
main project as read-only evidence unless a mature result is explicitly promoted
back through a normal reviewed patch.

## Current Status

The lab is moving from folder-specific notes (`hypotheses/`, `evidence/`) to a
typed artifact registry defined in `design/0002-artifact-taxonomy-and-schema.md`.
New agent outputs should use `artifacts/<type>/` paths and YAML frontmatter with
stable artifact IDs. Existing pre-schema notes remain in place until migrated.
`scope.allowed_reads` is a permission record, not yet an enforcement guarantee:
new source-bearing artifacts should also record `source_provenance.external_sources`
and `source_provenance.read_records` so external evidence use is auditable.

The first concrete agent pair is the historian pair:

- `historian_creator`: literature scout.
- `historian_verifier`: classifier and provenance auditor.

## Purpose

- Explore speculative bond-valence derivations.
- Run multi-agent artifact emission, critique, and empirical-check workflows.
- Preserve prompts, assumptions, failed hypotheses, run notes, and provenance.
- Keep production analyses and manuscript history clean.

## Layout

- `artifacts/`: target home for typed artifacts, created as new artifacts are
  emitted (`artifacts/hypotheses/`, `artifacts/evidence_notes/`,
  `artifacts/context_packs/`, etc.).
- `prompts/`: reusable agent and artifact-emission prompts.
- `design/`: ADR-style records of framework design decisions.
- `evidence/`: legacy/pre-schema frozen excerpts, exported tables, and source
  notes.
- `hypotheses/`: legacy/pre-schema theory notes.
- `notebooks/`: scratch notebooks for numerical checks.
- `scripts/`: lightweight reproducibility helpers.
- `results/`: generated run outputs and eval artifacts referenced by
  `run_manifest` artifacts.

## Promotion Rule

Nothing here is production theory. A result graduates only after:

1. The claim is written as a `hypothesis` artifact.
2. Assumptions, falsifiers, critiques, and likely biases are recorded.
3. An `empirical_check` artifact is reproduced from frozen evidence.
4. Citations resolve to historian-curated `evidence_note` or `context_pack`
   artifacts.
5. A focused patch is opened against `CriticalMineralProject`.
