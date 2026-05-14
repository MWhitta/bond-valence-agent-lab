---
schema_version: "0.1"
id: run-20260512T000000Z-coder_creator-registry-v1
type: run_manifest
title: "Build scripts/registry.py v1 (schema validator + ID minter)"
status: completed
created: "2026-05-12"
updated: "2026-05-12"
owners:
  - coder_creator
scope:
  allowed_reads:
    - design/0001-agentic-discovery-framework.md
    - design/0002-artifact-taxonomy-and-schema.md
    - design/0003-registry-and-schema-validator.md
    - prompts/coder_creator.md
    - prompts/coder_verifier.md
    - artifacts/evidence_notes/
    - artifacts/context_packs/
    - artifacts/status_summaries/
    - artifacts/run_manifests/
  allowed_writes:
    - scripts/registry.py
    - scripts/tests/test_registry.py
    - requirements.txt
    - artifacts/run_manifests/run-20260512T000000Z-coder_creator-registry-v1.md
source_provenance:
  external_sources: []
  read_records:
    - source_id: design/0003-registry-and-schema-validator.md
      method: file_read
      coverage: full_file
      notes: Spec for the v1 build.
    - source_id: design/0002-artifact-taxonomy-and-schema.md
      method: file_read
      coverage: full_file
      notes: Source of the type / status / threshold tables and the legacy-field migration history.
    - source_id: design/0001-agentic-discovery-framework.md
      method: file_read
      coverage: relevant_sections
      notes: Pre-authorization basis (the registry tool was carried over as a pre-authorized open item).
    - source_id: prompts/coder_creator.md
      method: file_read
      coverage: full_file
      notes: Role prompt defining behavior rules and first-task signature.
    - source_id: artifacts/evidence_notes/evi-0001-pauling-1929-principles.md
      method: file_read
      coverage: frontmatter_only
      notes: Sample of live evidence_note shape for grounding the validator.
    - source_id: artifacts/context_packs/ctx-0002-yukawa-screened-coulomb-foundations.md
      method: file_read
      coverage: frontmatter_only
      notes: Sample of live context_pack shape, including `gates:` block.
    - source_id: artifacts/status_summaries/sum-0001-historian-classification-round1.md
      method: file_read
      coverage: frontmatter_only
      notes: Sample of live status_summary shape (provenance and citation block).
    - source_id: artifacts/run_manifests/run-20260510T000000Z-historian_creator-initial-scan.md
      method: file_read
      coverage: frontmatter_only
      notes: Sample of live run_manifest shape (timestamp ID, scope-block conventions).
    - source_id: design/0001-agentic-discovery-framework.md
      method: file_read
      coverage: relevant_sections
      notes: Confirmed that `dec-NNNN-slug` IDs map to filename `NNNN-slug.md` (without `dec-` prefix).
inputs:
  - dec-0001-agentic-discovery-framework
  - dec-0002-artifact-taxonomy-and-schema
  - dec-0003-registry-and-schema-validator
citations: []
links:
  produced:
    - run-20260512T000000Z-coder_creator-registry-v1
  parent_decision: dec-0003-registry-and-schema-validator
---

## Agent and task

`coder_creator` implementing the v1 registry / schema validator named in
[design/0003-registry-and-schema-validator.md](../../design/0003-registry-and-schema-validator.md).
This is the first formal coder-pair task under framework discipline. The
registry tool was pre-authorized as a carried-over open item in ADR 0001,
so no separate `frontier` artifact was minted before the build; ADR 0003
itself is the spec.

Per ADR 0003 §"Coder-pair workflow" and the coder_creator behavior rules,
this run produces the implementation, tests, and a dependency pin only.
Running the validator over the live corpus is deferred to coder_verifier.

## Imported context

- `dec-0003-registry-and-schema-validator` (spec)
- `dec-0002-artifact-taxonomy-and-schema` (source of type tables, status
  vocabularies, per-type promotion thresholds, legacy-field history)
- `dec-0001-agentic-discovery-framework` (pre-authorization for the tool,
  decision_record filename convention)
- `prompts/coder_creator.md` and `prompts/coder_verifier.md` (role
  contracts; the latter to anticipate audit axes)

Live artifacts read for grounding (frontmatter only — no body content was
consumed for this build): `evi-0001`, `ctx-0002`, `sum-0001`, and the
two existing historian `run_manifest`s. The build did not read frozen
evidence PDFs.

## Produced artifacts

- `run-20260512T000000Z-coder_creator-registry-v1` (this manifest)

No new typed artifacts (`empirical_check`, `critique`, etc.) were
produced — the deliverable is the tool itself, which is non-artifact code
referenced via this manifest.

## Files written outside artifacts/

- [scripts/registry.py](../../scripts/registry.py) — single-file CLI
  with subcommands `validate`, `mint`, `list`, `check-citations`,
  `check-gates`. Uses stdlib + `pyyaml`. Default invocation is `validate`
  over the full corpus.
- [scripts/tests/test_registry.py](../../scripts/tests/test_registry.py)
  — pytest suite with one fixture per check and a smattering of
  cross-file fixtures.
- [requirements.txt](../../requirements.txt) — added `pyyaml>=6.0` and
  `pytest>=8.0`.

## Implementation notes (decisions made within ADR 0003 latitude)

ADR 0003 lists four "Open questions" left to v1 implementer judgment.
The decisions made here:

1. **Per-type gate sets**: not prescribed by ADR 0002, so v1 enforces
   "any gate present in `gates:` must be non-`pending` once the citation
   gate fires for the artifact." Artifacts that omit `gates:` entirely
   are treated as gate-free. This keeps the v1 behavior consistent with
   the existing corpus (some artifacts have `gates:`, some don't) and
   defers per-type gate-set prescription to a future ADR.
2. **Body-section validation**: skipped in v1 (warn-only would be
   premature; the verifier can flag missing body sections by hand for
   now). Documented as an open item in ADR 0003.
3. **Source-provenance vs. citations cross-check**: deferred to v2 per
   ADR 0003.
4. **Citation references that are not artifact IDs** (e.g.,
   `README.md`, `AGENTS.md` cited from ADRs): treated as a special case.
   At pre-threshold, emits an `info` finding. At-or-above threshold,
   emits a `warn` (not `error`), to surface the drift between the rule
   ("citations must be evi/ctx") and the existing ADR practice of
   citing repo rule files. The verifier and PM-creator can decide
   whether to relax the rule, change the citations, or both.

Other notable v1 choices not in ADR 0003 but worth flagging for the
verifier:

- **Decision-record filename convention** is `NNNN-slug.md` (no `dec-`
  prefix) per the existing `design/` layout. The `id:` carries the
  `dec-` prefix. The filename-consistency check has an explicit
  exception for `decision_record`.
- **Run-manifest IDs** use the timestamp form
  `run-YYYYMMDDThhmmssZ-<agent>-<slug>` per ADR 0002 §"ID Convention".
  The `mint` subcommand explicitly refuses `run_manifest` (the
  4-digit-sequence ID format doesn't apply); run_manifests are emitted
  by hand or by the runner script.
- **`design/README.md`** is excluded from discovery (no frontmatter by
  design).
- **Discovery is filename-glob-based** (`artifacts/**/*.md` +
  `design/*.md`), then filtered by frontmatter `type`. This catches
  misfiled artifacts (e.g., a `hyp-NNNN-...md` file dropped under
  `evidence_notes/`) via the type/directory check.
- **Output line numbers** are best-effort: the validator scans the
  frontmatter block for the first line containing `<key>:` and uses
  that. For findings that are not field-specific (file-level errors,
  parse failures), line is 1.
- **`mint` writes a stub with body sections** drawn from ADR 0002
  §"Required Body Sections". The `title:` is a literal `"TODO"` and
  the user is expected to fill it in before the file is committed.
- **No third-party schema library** (jsonschema / pydantic) — see
  ADR 0003 §"Discussion" point 1.

## Commands or tools used

```bash
source .venv/bin/activate
pip install pyyaml pytest
python -m py_compile scripts/registry.py
python -m py_compile scripts/tests/test_registry.py
python -c "import sys; sys.path.insert(0, 'scripts'); import registry"
```

The compile/import sanity checks confirm both files parse and the
`registry` module imports cleanly under Python 3.13 with `pyyaml`
installed. The pytest suite was **not run** by coder_creator — that
hand-off is the verifier's first action.

## Output paths

- `scripts/registry.py`
- `scripts/tests/test_registry.py`
- `requirements.txt`
- (this manifest)

## Hand-off to coder_verifier

Per ADR 0003 §"Coder-pair workflow", the verifier should:

1. Set up a fresh `.venv` (or reuse the existing one) with
   `pip install -r requirements.txt`.
2. Run `pytest scripts/tests/test_registry.py -v` and confirm all tests
   pass.
3. Run `python scripts/registry.py validate` over the live corpus and
   record the findings somewhere durable (likely a follow-up
   `status_summary` for PM-verifier triage; the findings themselves are
   *not* a critique against this build, they're corpus debt).
4. Audit `scripts/registry.py` per the 6-axis rubric in
   `prompts/coder_verifier.md` §"Asymmetry within the pair":
   correctness vs. ADR 0003, docstring-vs-behavior pairwise on every
   public function, security (path traversal in `mint`'s slug
   handling, YAML deserialization safety — `yaml.safe_load` is used),
   maintainability, dependency hygiene, reproducibility from a clean
   `.venv`.
5. Cross-check the four implementer judgment calls under
   "Implementation notes" above against ADR 0003's open-questions
   section; if any of those calls warrant a different default, file a
   `critique` (severity `major`, since none of them block the v1's
   spec compliance).
6. If all clean, advance ADR 0003's status to `decided` and attach an
   audit note to this manifest.

If a critique is filed, this manifest's `status` should remain
`completed` (the build itself completed) but the parent decision
(`dec-0003-...`) does not advance until critiques resolve.
