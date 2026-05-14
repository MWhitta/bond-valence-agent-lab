# Design Decision Log

Persistent record of design choices for the agent discovery framework.

## Why this exists

Framework choices accumulate fast and become invisible once code is written.
This log keeps the *reasoning* — what was proposed, what was pushed back on,
what was decided and why, what was deferred — so future contributors (and
future agents) can audit the framework instead of inheriting it as folklore.

## Format

One file per topic, numbered and dated. ADR-style:

- **Status**: `open` (under discussion) | `partially_decided` | `decided` | `superseded` | `rejected`
- **Context**: what prompted the discussion
- **Discussion**: the back-and-forth, attributed
- **Decision**: the call, once made
- **Consequences**: what this implies for the rest of the lab
- **Open questions**: things deferred to later docs

Append to the discussion section over time. When a decision is reached, fill
in `Decision` and update `Status`. Do not rewrite history — supersede with a
new file and link it.

## Quality bar

Every framework ADR should make the operating surface auditable:

- Name the durable artifact affected: prompt, context pack, hypothesis note,
  critique, empirical-check spec, run output, integrator summary, or source
  note.
- Declare the agent scopes affected: allowed read roots, allowed write roots,
  required input artifacts, and approved output artifacts.
- Cite the local source note, evidence artifact, or repo rule behind factual
  claims. This follows the repository rule that generated hypotheses are not
  validated manuscript claims and that factual claims need cited evidence
  artifacts or source notes (source: `AGENTS.md`).
- Separate conjecture from gatekeeping. An exploratory agent may speculate, but
  promotion requires recorded assumptions, critique artifacts, and a
  frozen-evidence empirical check (source: `AGENTS.md`; `README.md`).
- Prefer append-only discussion history. If a prior decision was wrong, mark
  it superseded or rejected rather than editing away the reasoning.

## Index

- [0001 — Agentic discovery framework: cast, pairing, curation](0001-agentic-discovery-framework.md) — `open`
- [0002 — Artifact taxonomy and schema](0002-artifact-taxonomy-and-schema.md) — `partially_decided`
- [0003 — Registry and schema validator (first coder-pair work)](0003-registry-and-schema-validator.md) — `open`
