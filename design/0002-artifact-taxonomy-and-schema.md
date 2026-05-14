---
schema_version: "0.1"
id: dec-0002-artifact-taxonomy-and-schema
type: decision_record
title: "Artifact taxonomy and schema"
status: partially_decided
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - mwhittaker
inputs:
  - dec-0001-agentic-discovery-framework
citations:
  - AGENTS.md
  - README.md
links:
  supersedes: []
  superseded_by: []
---

# 0002 — Artifact taxonomy and schema

## Context

ADR 0001 converges on an artifact-centered discovery framework: agents are the
cast, artifacts are the medium, and lifecycle state lives in artifact metadata
rather than in fixed agent roles (source:
`design/0001-agentic-discovery-framework.md`). The repository also requires
frozen evidence for empirical checks, citations to evidence artifacts or source
notes for factual claims, reusable reasoning in hypothesis artifacts, and run
outputs in `results/` (source: `AGENTS.md`; `README.md`).

The schema therefore needs to support three things at once:

- scientific traceability: what claim came from what evidence;
- context control: what each agent was allowed to read and write;
- adaptation: artifact types can evolve without a heavy database or rigid
  ontology.

## Decisions applied (2026-05-10)

The owner accepted the following from the open-questions list:

1. **`counterexample` collapses into `critique`** with a `subtype` field
   (`objection` | `counterexample`). A counterexample is a critique whose
   resolving condition is a specific case rather than an analytical
   argument.
2. **`frontier` stays as its own type** (research-direction proposal,
   distinct from a `hypothesis` claim).
3. **File layout: Option A** — unified `artifacts/<type>/` tree.
   `decision_record` is the only exception, kept at top-level `design/`
   for human discoverability.
4. **snake_case** for status names and agent identifiers.
5. **Which statuses count as "post-promotion" for the citation rule**:
   decided 2026-05-11. The single mixed list was replaced by a per-type
   promotion-threshold table (see "Citation gate: post-promotion
   threshold per type" section in Status Values below). Each type names
   the lowest status at which the citation gate fires; below that
   threshold, citations are unrestricted but the verifier flags
   uncurated refs. The bootstrap surfaced the friction (mixed-status
   context_packs citing draft evidence_notes) that prompted the
   per-type fix.

The body of the proposal below has been revised to reflect these
decisions; superseded text is preserved in version history rather than
inline strikethrough.

## Proposal

Use a thin, versioned YAML frontmatter schema on Markdown artifacts. The
frontmatter records identity, provenance, scope, lifecycle status, and links.
The Markdown body carries the scientific content and inline citations. A later
validator can read the frontmatter without constraining the prose too early.

### Design principles

1. **Stable IDs over stable paths.** Artifact IDs are permanent; files may move
   as the repository layout matures.
2. **Small required core, typed extensions.** Every artifact shares a minimal
   frontmatter core. Type-specific fields and body sections add structure only
   where useful.
3. **Citations are both indexed and local.** The `citations` field lists the
   evidence artifacts used by the document, but factual claims still cite the
   relevant evidence inline in the body.
4. **Context moves through artifact IDs.** Agent scratch context and chat
   history are not reusable inputs unless summarized into an artifact.
5. **Run manifests are first-class artifacts.** Substantial runs record allowed
   reads, allowed writes, imported artifacts, and produced artifacts.
6. **Unknown fields warn, not fail, during exploration.** The schema should
   preserve exploratory speed while making promotion gates strict.

## Core Frontmatter

All artifacts should use this core shape:

```yaml
---
schema_version: "0.1"
id: hyp-0001-beta0-anchor
type: hypothesis
title: Beta0 anchor
status: draft
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - bond_valence_creator
scope:
  allowed_reads:
    - ctx-0001-bond-valence-foundations
    - evi-0001-prl-source-snapshot
  allowed_writes:
    - artifacts/hypotheses/hyp-0001-beta0-anchor.md
source_provenance:
  external_sources: []
  read_records:
    - source_id: ctx-0001-bond-valence-foundations
      method: artifact_read
      coverage: full_artifact
      notes: Context imported through a curated artifact.
inputs:
  - ctx-0001-bond-valence-foundations
citations:
  - evi-0001-prl-source-snapshot
links:
  critiques: []
  empirical_checks: []
  figure_specs: []
  status_summaries: []
  supersedes: []
  superseded_by: []
gates:
  citation_audit: pending
  critique: pending
  empirical_check: pending
  historian_review: pending
---
```

Required for every artifact:

- `schema_version`
- `id`
- `type`
- `title`
- `status`
- `created`
- `updated`
- `owners`
- `inputs`
- `citations`
- `links`

Required for artifacts produced by scoped agent runs:

- `scope.allowed_reads`
- `scope.allowed_writes`

Required before treating `scope.allowed_reads` as an enforcement surface:

- `source_provenance.external_sources`: external URLs, DOIs, local files,
  repositories, databases, search queries, or other non-artifact sources used
  directly by the run or artifact;
- `source_provenance.read_records`: what was actually read or sampled, with
  method and coverage. `scope.allowed_reads` records permission; read
  provenance records use.

Allowed `read_records.method` values start as:

- `artifact_read`
- `file_read`
- `full_text`
- `abstract_only`
- `bib_metadata_only`
- `table_of_contents`
- `search_result`
- `secondary_summary`
- `not_read`
- `see_extraction_method`

Provisional citation-gate rule for artifacts seeking `provisional`,
`promote_for_review`, or `promoted` status:

- all `citations` resolve to historian-curated `evidence_note` or
  `context_pack` artifacts;
- factual claims in the body cite evidence inline;
- source-bearing artifacts have non-empty read provenance for every external
  source used to support factual claims;
- relevant `gates` are no longer `pending`.

## Artifact Types

Initial artifact types:

| Type | Prefix | Default location | Purpose |
| --- | --- | --- | --- |
| `evidence_note` | `evi` | `artifacts/evidence_notes/` | Frozen source identity, extraction notes, and supported factual claims. |
| `context_pack` | `ctx` | `artifacts/context_packs/` | Historian-curated shared background for a role, topic, or source family. |
| `hypothesis` | `hyp` | `artifacts/hypotheses/` | A speculative claim with assumptions, falsifiers, and linked critiques/checks. |
| `derivation` | `drv` | `artifacts/derivations/` | A derivation that needs independent lifecycle or reuse across hypotheses. |
| `critique` | `cri` | `artifacts/critiques/` | Challenge attached to another artifact. Carries a `subtype` field: `objection` (analytical argument) or `counterexample` (specific case). |
| `empirical_check` | `chk` | `artifacts/empirical_checks/` | Testable prediction, required inputs, computation, results, and confounders. |
| `figure_spec` | `fig` | `artifacts/figure_specs/` | Visual explanation, plot spec, diagram, or visual counterexample. |
| `status_summary` | `sum` | `artifacts/status_summaries/` | Integrator or council decision and next-artifact assignment. |
| `frontier` | `fro` | `artifacts/frontiers/` | A research-direction proposal — what to investigate next. Asks a question rather than claiming an answer. |
| `run_manifest` | `run` | `artifacts/run_manifests/` | Scoped execution record: allowed context, produced artifacts, and outputs. (Run *outputs* like CSVs/JSONs still live in `results/`, referenced by the manifest.) |
| `decision_record` | `dec` | `design/` | An ADR like this one. Lives at top-level for human discoverability rather than under `artifacts/`. |

The default locations are normative if this ADR is accepted (Option A,
unified `artifacts/<type>/` tree, decision 3 above). Existing files can
migrate gradually by adding frontmatter in place and relocating once the
registry tool exists.

## ID Convention

Use stable, human-readable IDs:

```text
<prefix>-<four-digit-sequence>-<short-slug>
```

Examples:

- `hyp-0001-beta0-anchor`
- `evi-0003-iucrj-bv-parameter-table`
- `ctx-0002-bond-valence-foundations`
- `cri-0004-hyp-0001-cn-pathology`
- `chk-0002-hyp-0001-frozen-table-test`

Run manifests may include timestamps because they are event records. If an
agent identifier appears in a run ID, preserve its snake_case form:

```text
run-20260510T204500Z-bond_valence_creator-hyp-0001
```

IDs are globally unique across the repository. Paths are secondary.

## Status Values

Use machine-readable status strings. The repository's human status phrase
`promote for review` maps to `promote_for_review` (source: `AGENTS.md`).

Common statuses:

- `draft`
- `in_review`
- `blocked`
- `rejected`
- `provisional`
- `promote_for_review`
- `promoted`
- `superseded`

Type-specific statuses may be added when the common set is too coarse:

- `evidence_note`: `draft` → `in_review` → `provisional` (citable by other
  artifacts) → optionally `promoted` (canonical reference, rare for evidence
  notes); `superseded`, `rejected` as terminal states. (Reconciled 2026-05-10
  — earlier drafts used `frozen` / `unfrozen`; superseded by the common
  vocabulary so all artifact lifecycles share one status set.)
- `context_pack`: `draft`, `in_review`, `current`, `superseded`
- `critique`: `open`, `acknowledged`, `resolved`, `rejected`
- `empirical_check`: `proposed`, `ready`, `running`, `passed`, `failed`,
  `inconclusive`, `superseded`
- `frontier`: `proposed`, `active`, `parked`, `closed`
- `status_summary`: `draft`, `accepted`, `superseded`
- `run_manifest`: `planned`, `completed`, `failed`, `aborted`
- `decision_record`: `open`, `partially_decided`, `decided`, `superseded`,
  `rejected`

### Citation gate: post-promotion threshold per type

The earlier draft of the citation rule said "in any artifact whose status
is in the post-promotion set (`provisional`, `promote_for_review`,
`promoted`, `current`, `verified`, `final`, `passed`, `confirmed`,
`decided`, `active`), every id in `citations` must resolve to a curated
`evidence_note` or `context_pack`." That single mixed list conflates
multiple type-specific status vocabularies. **Decision 5 of the
top-of-document Decisions Applied list** (deferred 2026-05-10) was to
fix this once the historian bootstrap surfaced where it bites.

Per-type promotion threshold (the lowest status at which the citation
gate fires — i.e., from this status upward, `citations` must resolve to
historian-curated artifacts at or above their own threshold):

| Type              | Promotion threshold (citation gate fires at this status and above) | Pre-threshold statuses (free citation, verifier flags uncurated refs) |
| ----------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------- |
| `hypothesis`      | `provisional`                                                      | `draft`, `in_review`                                                    |
| `derivation`      | `provisional` (or `verified` if used)                              | `draft`, `in_review`                                                    |
| `critique`        | `acknowledged` or `resolved`                                       | `open`                                                                  |
| `evidence_note`   | `provisional`                                                      | `draft`, `in_review`                                                    |
| `context_pack`    | `current`                                                          | `draft`, `in_review`                                                    |
| `empirical_check` | `passed`, `failed`, `inconclusive` (terminal)                      | `proposed`, `ready`, `running`                                          |
| `figure_spec`     | `final`                                                            | `draft`                                                                 |
| `status_summary`  | `accepted`                                                         | `draft`                                                                 |
| `frontier`        | `active` or `closed`                                               | `proposed`                                                              |
| `decision_record` | `decided` (and `partially_decided` for the items already settled)  | `open`                                                                  |
| `run_manifest`    | not subject — manifests record what was used; they don't make claims that need a citation gate | n/a                                                                     |

**Reading the table.** "Threshold fires at this status *and above*" means:
- `hypothesis` at `draft` → free citation; verifier may flag uncurated refs but they don't block.
- `hypothesis` at `provisional` → every id in `citations` must resolve to an `evidence_note` at `provisional` or higher OR a `context_pack` at `current`.
- Same logic for every type, with its own threshold.

**Why per-type rather than a single set.** Each type has a distinct
"first status where downstream artifacts will treat this as established
background." For a `hypothesis` that's `provisional` (it's now a
candidate result). For a `context_pack` it's `current` (it's now the
shared background). For an `empirical_check` it's any terminal state
(the result is now part of the record). Mixing these into one global
list lost the per-type semantics.

**Open carry-forward**: `derivation` uses common-vocabulary statuses
since the recent reconciliation, but earlier drafts had a type-specific
`verified`. Either is acceptable; if the type-specific vocab returns,
the threshold is `verified`.

Promotion gates decide which statuses are valid for a given type.

## Required Body Sections

The frontmatter should stay compact. The body template carries the disciplinary
substance.

### `hypothesis`

- Claim
- Assumptions
- Derivation sketch
- Falsifiers
- Evidence used
- Open critiques
- Empirical checks
- Status notes

### `evidence_note`

- Source identity (full citation)
- `meta.source_type` (controlled vocabulary): `journal_article`, `book`,
  `book_chapter`, `review`, `thesis`, `dataset`, `preprint`, `software`,
  `database`. (Added `book` and `database` 2026-05-10 — historian_creator's
  initial scan flagged that whole books like Brown 2016 and Ashcroft &
  Mermin 1976 had no clean source_type, and that databases like the
  Materials Project and the IUCr BV parameter database needed their own
  category distinct from `dataset`.)
- `meta.extraction_method` (controlled vocabulary): `full_text`,
  `abstract_only`, `bib_metadata_only`, `table_of_contents`,
  `search_result`, `secondary_summary`, `not_read`. Same vocabulary as
  `source_provenance.read_records[].method` minus the artifact-internal
  values (`artifact_read`, `file_read`) which don't apply to extraction
  from external sources. (Promoted from prose to controlled enum
  2026-05-11.)
- `meta.external_refs` (replaces the earlier `meta.bib_key` field
  2026-05-11, and absorbs the earlier top-level `meta.doi` / `meta.url`
  fields 2026-05-11): a map of identifier-type → identifier-value.
  `external_refs` is the **canonical** home for all external identifiers;
  do not duplicate them at meta top-level. Keys are optional and
  omitted when absent (no null placeholders). Standard keys:
  - `doi` — DOI string when available (universal stable identifier)
  - `url` — stable resolvable URL
  - `isbn` — ISBN-13 for `book` / `book_chapter` source types
  - `arxiv` — arXiv ID for preprints
  - `bib_refs` — sub-map of tracked-bib-file → key, e.g.
    `{prl: Brown1985}`. Add new tracked .bib files as new sub-keys.
  Earlier `meta.bib_key: <value>` and `meta.bib_key: null` are
  superseded; existing artifacts have been migrated.
- `source_provenance.external_sources` and
  `source_provenance.read_records`
- `source_provenance.external_sources[].snapshot` — relative path to a
  local frozen copy of the source. Convention:
  - **single-file**: `artifacts/source_pdfs/<evi-id>.pdf`
  - **multi-part** (textbooks served chapter-by-chapter, multi-volume
    proceedings, etc.): `artifacts/source_pdfs/<evi-id>/` directory
    containing `pt01.pdf` through `ptNN.pdf` ordered by download time
    (verifier should confirm part order matches the source's table of
    contents before citing).
  Snapshot is populated by `scripts/fetch_pdf.py <evi-id>` (single-paper)
  or `scripts/batch_fetch_pdfs.py` (batch). Playwright-controlled Chromium
  with `downloads_path` set to the source_pdfs dir; cookies persisted
  across runs in `.chrome_pdf_session/`. Both directories are gitignored
  because PDFs are copyrighted. The snapshot field is what
  `extraction_method: full_text` audits should cite. For sources whose
  publisher auth flow conflicts with Playwright (Springer OAuth + system
  password manager has been observed to deadlock), use the manual fallback
  `scripts/import_pdf.py <evi-id> <local-pdf-path>`.
- Supported factual claims (with section/page anchors when
  `extraction_method: full_text`)
- Known limitations
- Refresh trigger

### `context_pack`

- Scope
- Included evidence notes
- Established background
- Known unknowns
- Exclusions
- Refresh trigger
- Curator audit notes

### `critique`

- Target artifact
- Subtype: `objection` (analytical argument) or `counterexample` (specific case that breaks or bounds the claim)
- Objection or case description
- Severity: `blocking`, `major`, `minor`
- Failure mode
- Minimal resolving check
- Resolution status

### `empirical_check`

- Target artifact
- Testable prediction
- Required input artifacts
- Exact computation
- Expected result if right
- Observed result
- Confounders
- Reproduction notes

### `figure_spec`

- Target artifact
- Intended claim or distinction
- Inputs
- Encoding choices
- Failure modes / misleading readings
- Output paths

### `status_summary`

- Artifact set reviewed
- Decision
- Open blockers
- Accepted limitations
- Next artifact assignment

### `frontier`

- Question (what to investigate)
- Motivation (why now; ties to existing hypotheses, open critiques, or
  identified gaps in `context_pack`s)
- Discipline lenses likely to engage (e.g., physicist + bond_valence)
- Initial source pointers
- Success criteria (what would close this frontier)
- Status notes (`active` | `parked` | `closed` with reason)

### `decision_record`

ADRs follow the format documented in [design/README.md](README.md):
context, discussion (append-only, attributed turns), decision,
consequences, open questions. The `frontmatter` core (id `dec-NNNN-slug`,
status, owners) still applies. ADRs live in `design/` rather than
`artifacts/decision_records/` so they remain discoverable to human
contributors as the framework's reasoning trail.

### `run_manifest`

- Agent and task
- Allowed read artifacts / roots
- Allowed write artifacts / roots
- External sources and actual read records
- Imported context
- Produced artifacts
- Commands or tools used
- Output paths

## Promotion Gates

Minimal gates for `hypothesis`:

| Target status | Required conditions |
| --- | --- |
| `draft` | Valid core frontmatter and body sections started. |
| `in_review` | Assumptions and falsifiers present; at least one critique-producing agent or reviewer assigned. |
| `provisional` | Blocking critiques are acknowledged or resolved; citations resolve to curated evidence or context artifacts. |
| `promote_for_review` | At least one empirical check is attached, reproduced from frozen evidence, and interpreted in the status notes. |
| `promoted` | Owner decision plus integrator summary; result may be proposed as a patch outside this lab. |
| `rejected` | Rejection reason and failed assumption or falsifier recorded. |

Minimal gates for `context_pack`:

- all source claims trace to `evidence_note` artifacts;
- a `historian_verifier` or assigned auditor review is attached;
- known unknowns and exclusions are explicit;
- refresh trigger is recorded.

Minimal gates for `figure_spec`:

- intended claim or distinction is stated;
- input artifacts are listed;
- misleading interpretations are reviewed by an assigned auditor before promotion.

## Run Manifest Example

```yaml
---
schema_version: "0.1"
id: run-20260510T204500Z-bond_valence_creator-hyp-0001
type: run_manifest
title: Draft beta0 anchor hypothesis
status: completed
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - bond_valence_creator
scope:
  allowed_reads:
    - ctx-0001-bond-valence-foundations
    - evi-0001-prl-source-snapshot
  allowed_writes:
    - artifacts/hypotheses/hyp-0001-beta0-anchor.md
source_provenance:
  external_sources: []
  read_records:
    - source_id: ctx-0001-bond-valence-foundations
      method: artifact_read
      coverage: full_artifact
      notes: Imported as scoped artifact context.
    - source_id: evi-0001-prl-source-snapshot
      method: artifact_read
      coverage: full_artifact
      notes: Used as citable evidence artifact.
inputs:
  - ctx-0001-bond-valence-foundations
  - evi-0001-prl-source-snapshot
citations: []
links:
  produced:
    - hyp-0001-beta0-anchor
---
```

## Validation Path

1. **Manual phase.** Add frontmatter to new artifacts and review by convention.
2. **Registry phase.** Add a small validator that checks ID uniqueness,
   required fields, link targets, allowed statuses, and citation resolution.
3. **Gate phase.** Make promotion commands fail if required gates are missing.

The validator should warn on unknown optional fields during `draft` and
`in_review` states, then enforce stricter checks for `provisional`,
`promote_for_review`, and `promoted`.

## Decision

**Partially decided (2026-05-10).** The owner accepted decisions 1–4 from
the Open Questions list (counterexample collapse, frontier separate, file
layout Option A, snake_case naming). Decision 5 (which statuses are
post-promotion for the citation rule) is deferred until the historian
bootstrap reveals where the rule actually bites.

Adopted: the versioned Markdown-plus-frontmatter schema as
`schema_version: "0.1"`, stable artifact IDs as the interaction layer,
unified `artifacts/<type>/` tree with `design/` exception for
decision_records, hard validation deferred until several hand-written
artifacts exist.

## Consequences

As adopted, with remaining open questions:

- Agent context can be constrained by artifact IDs rather than broad folder
  reads once `scope.allowed_reads` is paired with explicit external-source and
  read provenance.
- Promotion gates become machine-checkable without blocking early exploration.
- The existing prompt files become artifact-emission templates instead of
  permanent agent roles.
- Existing notes can migrate gradually by adding frontmatter before any folder
  reorganization.
- A future registry script can validate IDs, citations, links, statuses, and
  promotion gates without changing the scientific prose.

## Open Questions

- Should `derivation` be emitted as a separate file during the historian and
  bond-valence bootstraps, or remain an available type used only when reuse
  forces extraction from a `hypothesis`?
- Should `status_summary` and council decisions share one type or split later?
- Should context manifests be embedded in produced artifacts, represented only
  as `run_manifest` artifacts, or both?
- Should the first validator live in `scripts/registry.py` as suggested in ADR
  0001, or should it wait until several hand-written artifacts exist?
