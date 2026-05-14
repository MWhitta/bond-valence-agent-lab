---
schema_version: "0.1"
id: dec-0003-registry-and-schema-validator
type: decision_record
title: "Registry and schema validator (first coder-pair work)"
status: open
created: "2026-05-11"
updated: "2026-05-11"
owners:
  - mwhittaker
inputs:
  - dec-0001-agentic-discovery-framework
  - dec-0002-artifact-taxonomy-and-schema
citations:
  - AGENTS.md
  - README.md
links:
  supersedes: []
  superseded_by: []
---

# 0003 — Registry and schema validator (first coder-pair work)

## Context

ADR 0001 names the registry tool as a non-agent script that "mints IDs
and validates frontmatter on pre-commit" (source:
`design/0001-agentic-discovery-framework.md`, §"Registry / ID
assignment"). ADR 0002 sketches a 3-phase validation path — manual,
registry, gate — and leaves as an open question whether the validator
should land now or wait for "several hand-written artifacts" (source:
`design/0002-artifact-taxonomy-and-schema.md`, §"Validation Path" and
§"Open Questions").

That open question now resolves itself empirically: the corpus has 33
`evidence_note`, 4 `context_pack`, 3 `run_manifest`, 1 `status_summary`,
and a handful of other artifacts (40+ total). Several rounds of
hand-editing have already exposed the kind of friction the validator is
supposed to catch:

- the `bib_key` → `external_refs` migration (ADR 0002, 2026-05-11) had
  to be done by sed across 33 files because nothing rejected the old
  field shape;
- the `frozen` / `unfrozen` → `draft` / `in_review` reconciliation (ADR
  0002, 2026-05-10) had the same character;
- the alpha/beta → creator/verifier revert (ADR 0001, 2026-05-11)
  required bulk renaming of 38 files because no validator caught the
  agent-identifier inconsistency.

Each of these would have been a one-line lint failure under a registry
tool. Continuing to defer the tool means every future schema decision
pays the same migration cost.

The other trigger is the coder-pair standup. Per ADR 0001 (2026-05-11),
the formal instantiation of the coder pair waits for "the first new tool
we need to build under framework discipline (likely the registry /
schema validator)." That moment is now: prompts exist
([prompts/coder_creator.md](../prompts/coder_creator.md),
[prompts/coder_verifier.md](../prompts/coder_verifier.md)), the
validator is the canonical first task, and PM-creator implicitly emits
the frontier (the registry was pre-authorized as a carried-over open
item in ADR 0001, so no separate `frontier` artifact is needed before
build).

## Proposal

### Tool identity

`scripts/registry.py` — a single-file Python CLI run from the repo root.
Subcommands rather than monolithic invocation, so behavior composes:

```text
python scripts/registry.py validate [--strict] [--type <T>] [<paths>...]
python scripts/registry.py mint <type> <slug>
python scripts/registry.py list [--type <T>] [--status <S>]
python scripts/registry.py check-citations [<paths>...]
python scripts/registry.py check-gates [<paths>...]
```

Default behavior with no args: `validate` over all of `artifacts/` plus
`design/` (for `decision_record` files).

### What `validate` checks

The validator runs the full set on every artifact unless `--type` or an
explicit path list narrows scope. Checks are partitioned into three
severities so the pre-promotion / post-promotion semantics from ADR 0002
work as intended:

**Always-error (regardless of status):**

1. **Required core frontmatter present**: `schema_version`, `id`,
   `type`, `title`, `status`, `created`, `updated`, `owners`, `inputs`,
   `citations`, `links` (per ADR 0002 §"Core Frontmatter").
2. **ID well-formed**: matches `<prefix>-<NNNN>-<slug>` for the type's
   prefix (per ADR 0002 §"ID Convention"; `run_manifest` allows the
   timestamp variant).
3. **ID matches filename stem** (single source of truth; no shadowing).
4. **ID globally unique across the repo.**
5. **Type matches directory** (e.g., `evi-*` lives in
   `artifacts/evidence_notes/`, except `decision_record` which lives in
   `design/`).
6. **Status is in the type-specific allowed set** (per ADR 0002
   §"Status Values").
7. **`links.supersedes` / `links.superseded_by` IDs resolve** to
   existing artifacts.
8. **No legacy fields**: `meta.bib_key`, `meta.doi` at meta-top-level,
   `meta.url` at meta-top-level, status values `frozen` / `unfrozen` —
   all listed by name so the validator can produce a precise migration
   pointer instead of a generic "unknown field" warning.

**Error at or above the per-type citation-gate threshold (per ADR 0002
table):**

9. **Every id in `citations` resolves** to an existing artifact.
10. **Cited artifacts meet their own promotion threshold** (e.g., a
    `provisional` hypothesis can only cite `provisional`-or-higher
    `evidence_note`s and `current` `context_pack`s).
11. **`gates.*` fields are not `pending`** for the gates that the type
    requires (per ADR 0002 §"Promotion Gates"; per-type gate set
    derives from the body sections that ADR 0002 names as required).

**Always-warn (never blocks; surfaces drift):**

12. **Unknown frontmatter fields** outside the documented schema —
    warned but allowed during `draft` / `in_review` per ADR 0002
    principle 6.
13. **`updated` < `created`**, or `updated` more than ~180 days stale
    on a non-terminal artifact (refresh-cadence hint, not a hard rule).
14. **`evidence_note` with `extraction_method: full_text` but no
    `external_sources[].snapshot`** — not strictly wrong (snapshot
    might be in flight) but worth flagging.

`--strict` promotes warnings to errors. CI uses `--strict`; humans
running locally do not.

### What `mint` does

Given a type and slug, mint the next sequential ID for that type,
create a stub file at the correct location with required frontmatter
filled in (today's date, owner derived from `git config user.name`), and
print the path. The stub does not get committed automatically; the
caller fills in the body and commits when ready.

### What `list` does

Read-only inventory. Useful for council/PM-creator queries
("show me all `frontier` artifacts that are still `proposed`") and for
the coder pair to find target artifacts when implementing checks.

### What `check-citations` and `check-gates` do

Standalone subcommands wrapping checks (9)–(11). Useful when running
manual reviews on a subset of files without running the full validator
suite.

### Implementation notes

- **Python 3.13**, single file, stdlib + `pyyaml` only. No pyproject
  changes beyond adding `pyyaml>=6.0` to `requirements.txt`.
- **No third-party schema library** (jsonschema, pydantic) for v1. The
  rules are concrete enough that an explicit dispatch is clearer and
  easier to extend than an external schema. Revisit if the rule count
  passes ~30.
- **Frontmatter parsing**: read up to the second `---`, parse with
  `yaml.safe_load`. Reject artifacts whose frontmatter has tabs, BOMs,
  or unparseable YAML with a clear message.
- **Discovery**: glob `artifacts/**/*.md` + `design/*.md`; filter by
  `type` field, not by directory. (Catches misfiled artifacts.)
- **Output**: one line per finding, `<path>:<line>: <severity>: <msg>`,
  plus a final summary `N errors, M warnings`. Exit 1 on any error
  (or any warning under `--strict`).
- **Precommit hook** (separate, deferred until after the v1 validator
  ships and is run manually for a few rounds): `pre-commit` config that
  runs `python scripts/registry.py validate --strict` on staged
  artifact files only.

### Coder-pair workflow for this build

This is a **frontier-driven tool build**, not an `empirical_check`
implementation, so the coder pair's first-task signature applies in
"frontier" mode:

1. **PM-creator → coder_creator** hand-off: the registry tool is
   pre-authorized in ADR 0001's carried-over open items, so no separate
   `frontier` artifact needs to be minted. coder_creator references
   *this ADR* (`dec-0003-...`) as the spec when emitting the build's
   `run_manifest`.
2. **coder_creator** writes `scripts/registry.py`, adds
   `pyyaml>=6.0` to `requirements.txt`, writes
   `scripts/tests/test_registry.py` (basic per-check fixtures),
   emits a `run_manifest` for the build (`run-<ts>-coder_creator-registry-v1.md`),
   and stops short of running the validator over the corpus (that's
   the verifier's job to confirm).
3. **coder_verifier** sets up a fresh `.venv`, installs requirements,
   runs `pytest scripts/tests/test_registry.py`, runs
   `python scripts/registry.py validate` over the live corpus, audits
   the script per the 6-axis rubric, audits docstring-vs-behavior
   pairwise on every public function, and either:
   - emits `critique` artifacts for any blocking findings (severity
     `blocking`, `failure_mode: spec_drift` if behavior diverges from
     this ADR, or the appropriate code-quality axis), or
   - attaches a brief audit-pass note to the `run_manifest`'s
     `status_summary` and the build is considered complete.
4. **Corpus migration is a separate run.** The first validator pass
   over the live corpus will surface real findings (legacy `bib_key`
   leftovers — already migrated but worth confirming, citation-gate
   violations from pre-rule artifacts, missing required fields on
   older notes). Those findings get triaged by PM-verifier and
   resolved as a follow-up batch, not folded into the registry build
   itself. The validator's job is to *report*; the corpus's job is to
   *comply*.

### Scope boundaries

- **Out of scope for v1**: gate enforcement that *modifies* artifacts
  (e.g., auto-bumping `updated:` timestamps, auto-resolving citations).
  v1 is read-only validation. Mutation belongs in a follow-up tool.
- **Out of scope for v1**: rendering / linting the *body* of artifacts
  (whether the "Claim" section in a `hypothesis` is well-written, etc.).
  That's a scientific verifier's job, not the registry's.
- **Out of scope for v1**: gates that require running code (e.g.,
  whether a check's referenced script actually executes). The
  empirical-check status field already records execution state; the
  registry just verifies the field is consistent with the artifact's
  status.

## Discussion

### 2026-05-11 — Open (mwhittaker)

Triggered by completion of the coder pair prompts and the user's
direction to open `0003-` on the registry tool as the coder pair's
first work under framework discipline. The proposal above is the
opening position; subsequent turns from Codex / Claude / mwhittaker
should append here.

Three points likely to attract pushback:

1. **No third-party schema library.** Could argue jsonschema /
   pydantic gives free type-checking for the cost of one dependency.
   Counter-argument is in the proposal: the rule set is concrete and
   small, and a hand-rolled dispatch makes the per-type and
   per-status branches readable. Revisit at ~30 rules.
2. **Subcommands vs. monolithic.** Could argue `validate` alone is
   enough for v1 and `mint` / `list` / `check-citations` /
   `check-gates` should wait. Counter: `mint` removes a real friction
   (next-sequential-ID lookup is currently `ls artifacts/<type>/ |
   sort | tail -1` arithmetic), and `list` is the natural query
   surface for PM-creator and other agents that need to find target
   artifacts. Cost is small.
3. **Precommit hook not in v1.** Could argue the hook is the whole
   point and should ship with the validator. Counter: the validator
   over the live corpus will surface unknown failure modes; landing
   the hook before those are triaged would block all commits and
   create pressure to weaken rules. Hook ships in a follow-up after
   the corpus is clean.

## Decision

*Not yet decided. Discussion open.*

## Consequences

If adopted as proposed:

- The coder pair has a concrete first task with a well-bounded spec.
- All subsequent schema migrations (e.g., `schema_version: 0.1` →
  `0.2`) become enforceable instead of rolling-out by sed-and-hope.
- Per-type citation-gate semantics from ADR 0002 become machine-checked
  rather than verifier-eyeballed.
- Future ADRs that touch the artifact schema (vocabularies, gates,
  link types) become validator-update tickets, which is a cleaner
  surface than free-text "remember to update agents to do X."
- The corpus inherits a small ongoing maintenance cost (validator must
  pass on PRs); the existing 40+ artifacts will surface real findings
  on first pass that need triage.

## Open questions

- **Exact gate set per type.** ADR 0002's "Promotion Gates" section
  lists `hypothesis`, `context_pack`, and `figure_spec` explicitly but
  is silent on others. The validator needs to either treat the silent
  types as gate-free or extract gate sets from each type's required
  body sections. Picking one is a v1 decision.
- **Body-section validation.** Required body sections per type are
  listed in ADR 0002 (`## Claim`, `## Assumptions`, etc.). Should v1
  check that those headings are present? Pro: catches stub artifacts
  promoted prematurely. Con: brittle against legitimate prose
  variation. Suggested default: warn on missing required sections,
  error only at promotion threshold.
- **Source provenance vs. citations.** ADR 0002 distinguishes
  `scope.allowed_reads` (permission), `source_provenance.read_records`
  (use), and `citations` (claim support). v1 validator cross-checks
  citations only; cross-checking that every cited artifact also
  appears in `source_provenance` would be useful but requires
  thinking about the case where the same artifact is read and cited
  vs. read but not cited. Defer to v2.
- **Pre-commit hook scope.** When the hook lands, should it run on
  staged files only (fast, may miss cross-file consistency issues like
  citation resolution) or on the full corpus (slow, complete)?
  Suggested: staged + a CI job that runs the full pass. Decide when
  the hook lands.
