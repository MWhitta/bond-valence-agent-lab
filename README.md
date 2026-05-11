# Bond Valence Agent Lab

Private experimental workspace for agent-assisted bond-valence theory discovery.

This repository is deliberately separate from `CriticalMineralProject`. Treat the
main project as read-only evidence unless a mature result is explicitly promoted
back through a normal reviewed patch.

## Purpose

- Explore speculative bond-valence derivations.
- Run multi-agent conjecture / critique / empirical-check workflows.
- Preserve prompts, assumptions, failed hypotheses, and run notes.
- Keep production analyses and manuscript history clean.

## Layout

- `prompts/`: reusable agent role prompts.
- `evidence/`: frozen excerpts, exported tables, and notes from source repos.
- `hypotheses/`: one markdown note per theory candidate.
- `notebooks/`: scratch notebooks for numerical checks.
- `scripts/`: lightweight reproducibility helpers.
- `results/`: generated agent-run outputs and eval artifacts.

## Promotion Rule

Nothing here is production theory. A result graduates only after:

1. The derivation is written in `hypotheses/`.
2. A skeptic pass records assumptions, degeneracies, and likely biases.
3. An empirical check is reproduced from frozen evidence.
4. A focused patch is opened against `CriticalMineralProject`.
