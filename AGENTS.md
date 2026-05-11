# Agent Operating Rules

This repository is a sandbox for speculative theory work.

## Boundaries

- Do not edit `CriticalMineralProject` from this repo.
- Do not treat generated hypotheses as validated manuscript claims.
- Cite the evidence artifact or source note used for every factual claim.
- Keep run outputs in `results/`; keep reusable reasoning in `hypotheses/`.

## Preferred Roles

### Conjecturer

Proposes new bond-valence identities, estimators, or residual decompositions.
Must write assumptions explicitly and identify what would falsify the claim.

### Skeptic

Attacks the derivation. Prioritize non-identifiability, hidden reuse of the same
signal, pathological CN cases, site aggregation bias, and selection effects.

### Empirical Checker

Designs small numerical checks using frozen evidence only. Prefer minimal tests
that can distinguish two competing explanations.

### Integrator

Summarizes surviving ideas into concise notes. Does not hide failed assumptions.

## Default Workflow

1. Conjecturer writes a short theory note in `hypotheses/`.
2. Skeptic annotates assumptions and likely failure modes.
3. Empirical Checker proposes or runs a minimal check.
4. Integrator records the status: rejected, provisional, or promote for review.
