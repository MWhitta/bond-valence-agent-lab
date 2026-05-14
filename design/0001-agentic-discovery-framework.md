---
schema_version: "0.1"
id: dec-0001-agentic-discovery-framework
type: decision_record
title: "Agentic discovery framework: cast, pairing, curation"
status: open
created: "2026-05-10"
updated: "2026-05-11"
owners:
  - mwhittaker
inputs: []
citations:
  - README.md
  - AGENTS.md
links:
  supersedes: []
  superseded_by: []
---

# 0001 — Agentic discovery framework: cast, pairing, curation

## Context

Goal of the lab: agents that independently discover new physics and materials
chemistry while keeping speculative theory separate from production manuscript
claims. This repository treats `CriticalMineralProject` as read-only evidence
until a mature result is promoted through a reviewed patch, and requires frozen
evidence or source notes for factual claims (source: `README.md`; `AGENTS.md`;
`evidence/repo_snapshot_notes.md`).

Before we instantiate any agents, we need to settle *what makes a good
agentic discovery framework* — the cast, how they interact, who curates the
context, and where the falsifiability gates sit. This document captures the
design discussion.

## Discussion

### 2026-05-10 — Initial proposal (mwhittaker)

Proposed cast: **two each** of the following generalist agents:

1. Physicist
2. Chemist
3. Mathematician
4. Bond valence expert
5. Historian / curator
6. Artist / designer
7. Project manager

Properties of the proposal:

- Each class develops its own context (physics textbooks, bond-valence
  text/manuscripts, etc.) with the help of the historians.
- Duplicate agents within a class take **creator vs. verifier** roles. The
  creator pushes boundaries; the verifier ensures rigor.

### 2026-05-10 — Pushback / load-bearing design questions (Claude)

The cast and creator/verifier pairing are sound — multidisciplinary, mirrors
red-team/blue-team, and explicit per-class context curation is the move most
agentic systems skip and pay for. Seven things to settle before wiring it up:

1. **The unit of work is a triad/quartet, not a pair.** Creator/verifier
   within a class is internal rigor. New physics emerges at the *seam*
   between classes — physicist + bond-valence-expert + mathematician
   triangulating, with a chemist sanity-checking. The framework needs
   explicit "when does a cross-class council convene, and on what artifact."
   Otherwise pairs reinforce within-class blind spots.

2. **Differentiate the two within each class.** Same role + same context
   pack + same model = correlated errors. Concretely: physicist-creator
   reads more theory/condensed-matter; physicist-verifier reads more
   experimental/measurement literature. The verifier role isn't just "be
   skeptical" — it's "approach from a different epistemic stance with a
   different reading list." Historians should curate *two* packs per class.

3. **The historian/curator is the highest-leverage role; don't underweight
   it.** Whoever defines "what counts as established prior art" defines the
   search space. They need: frozen primary sources, versioned context packs,
   and explicit `known_unknowns.md` ledgers per class. They are also the
   ones who decide when a new result gets *promoted into context* (admitted
   as background for the next round) — that gate matters.

4. **Project manager = scientific director, not ticket-mover.** PM picks
   the next frontier from the discovery agenda, declares when a hypothesis
   is "done" (rejected / provisional / promoted), and protects against the
   failure mode of agents converging on plausible-sounding consensus
   without empirical contact. If PM is just scheduling, drop the role.

5. **Artist/designer earns the seat if their output forces
   operationalization.** Diagrams of partition-function flow, phase-diagram
   sketches, parameter-space maps — these compress and expose hidden
   assumptions. If the role is decorative, cut it; if it's "make the
   abstract concrete," keep it and give them tools (matplotlib, tikz,
   mermaid).

6. **Falsifiability is a gate, not a role.** The repository workflow already
   has an empirical-checker role (source: `AGENTS.md`;
   `prompts/empirical_checker.md`). In the new framework, every hypothesis
   must pass through a frozen-evidence numerical check before promotion. The
   empirical check is a *gate the council enforces*, not one of the 14 voices.

7. **Memory and context decay.** Agents are stateless per call. The
   framework needs durable artifacts: hypothesis notes, critique logs, and
   evidence pointers in the existing `hypotheses/` and `evidence/` structure
   (source: `README.md`; `AGENTS.md`). It also needs a rule for when stale
   context is refreshed. Otherwise the historians' packs rot.

### 2026-05-10 — Recommended next step (Claude)

Bootstrap order proposal — *not yet decided*:

1. Settle the seven questions above (this doc).
2. Stand up the historians first; their context packs gate everything else.
3. Stand up one class end-to-end (suggest **bond-valence expert** pair,
   foundations are nearest at hand) as a working example.
4. Only then instantiate the remaining classes.

Rationale: trying to spin up all 14 personas at once is the path to 14
half-built voices and no working loop.

### 2026-05-10 — Artifact-centered revision (Codex)

The creator/verifier discipline pairs are useful, but the framework should be
organized around auditable artifacts rather than private agent conversation.
The current repository already defines the core scientific workflow:
Conjecturer -> Skeptic -> Empirical Checker -> Integrator (source:
`AGENTS.md`; `prompts/conjecturer.md`; `prompts/skeptic.md`;
`prompts/empirical_checker.md`). The discipline pairs should act as lenses
inside that workflow, not replace it.

Working model:

1. **Historians freeze context first.** Historians/curators create source
   notes, evidence snapshots, and versioned context packs before other agents
   use a source as background. A context pack is shared infrastructure, not an
   agent's private memory. It should cite the local source note or evidence
   artifact behind each factual claim (source: `AGENTS.md`;
   `evidence/repo_snapshot_notes.md`).
2. **Creators write artifacts, not opinions.** A creator may push boundaries,
   but the output must be a hypothesis note, derivation sketch, diagram spec,
   or empirical-check proposal. For theory work, the first durable object lives
   in `hypotheses/` and includes assumptions and falsifiers (source:
   `AGENTS.md`; `prompts/conjecturer.md`).
3. **Verifiers attack the artifact.** The verifier records objections against
   the durable object: non-identifiability, reuse of the same statistical
   signal, pathological coordination-number cases, site aggregation bias, and
   selection effects (source: `AGENTS.md`; `prompts/skeptic.md`).
4. **Empirical checking is a promotion gate.** Every promoted hypothesis needs
   a minimal check using frozen evidence. Run outputs belong in `results/`;
   reusable reasoning belongs in `hypotheses/` (source: `AGENTS.md`;
   `README.md`; `prompts/empirical_checker.md`).
5. **Integrators record status without laundering uncertainty.** After review,
   the hypothesis status is one of `rejected`, `provisional`, or `promote for
   review`. Failed assumptions stay visible (source: `AGENTS.md`).

Implications for the proposed cast:

- **Physicist, chemist, mathematician, and bond-valence pairs** are discipline
  lenses. Their creators propose domain-shaped hypotheses or derivation moves;
  their verifiers challenge the same artifact from a deliberately different
  stance or reading list.
- **Historian/curator pairs** are evidence stewards. The creator builds source
  maps and context packs; the verifier audits provenance, overbroad summaries,
  and whether a conjecture is being smuggled into background context.
- **Artist/designer pairs** are representation agents, not decoration. The
  creator makes diagrams, concept maps, figure specs, and visual counterexample
  sketches that force operationalization; the verifier checks whether the
  visual reuses a signal, hides uncertainty, or implies a stronger claim than
  the evidence supports.
- **Project-manager pairs** should be closer to scientific directors than
  ticket movers. The creator proposes the next frontier and convenes councils;
  the verifier enforces status gates, stale-context review, and "not promoted
  yet" discipline.

Cross-class councils should convene around artifacts, not on a schedule. Good
triggers:

- A hypothesis depends on more than one discipline lens.
- A verifier identifies non-identifiability, hidden signal reuse, or a
  pathological case that needs another domain's expertise.
- An empirical check passes, fails, or is inconclusive and the next status is
  unclear.
- A historian proposes promoting a result into a reusable context pack.

The minimum council input is the artifact under review plus cited source notes.
The minimum council output is a status update and a next artifact: revised
hypothesis, critique, check spec, context-pack patch, or rejection note.

### 2026-05-10 — Convergence and what feels settled (Claude)

The artifact-centered revision (Codex) and my earlier seven-question pushback
have converged. Re-reading the discussion, the following look settled enough
to lift into `Decision` once the owner confirms — none of them is contested
between the three turns above:

1. **Framework is artifact-centered**, not agent-centered. Every agent
   action produces or critiques a durable, typed object.
2. **Eight classes, all paired creator/verifier (16 agents).** Pair
   members are named `<class>_creator` and `<class>_verifier`
   (snake_case), e.g. `historian_creator`, `historian_verifier`. Pairs
   work asymmetrically: creator may speculate / push boundaries;
   verifier audits along the `prompts/skeptic.md` axes (assumptions,
   non-identifiability, signal reuse, pathological CN cases, site
   aggregation bias, selection effects) plus discipline-specific failure
   modes. Each class may further specialize the asymmetry to fit its work
   (e.g., for historians, creator = literature scout, verifier =
   classifier and provenance auditor), but the creator/verifier labels
   are fixed at the framework level. (Revised twice 2026-05-10: a transient
   neutral-label proposal was considered to allow per-class asymmetry naming,
   then reverted — owner preferred creator/verifier as the stable
   framework-level names. See "Reaffirm creator/verifier naming" below.)
3. **The four-step Conjecturer / Skeptic / Empirical Checker / Integrator
   pattern survives as artifact emission templates and `status` field
   values, not as agent roles or a separate lifecycle.** The 14 agents
   emit and critique typed artifacts directly; the artifact's `status`
   field encodes lifecycle position. (Revised 2026-05-10 — see "Lens-overlay
   framing is wrong" turn below; previously: "Discipline pairs are lenses
   inside the existing workflow.")
4. **Historians own shared, citable context.** Per-class working notes are
   allowed; only historian-curated evidence is citable in promoted
   artifacts. No parallel belief systems.
5. **Empirical checking is a promotion gate**, realized as a required
   `empirical_check` artifact attached to the hypothesis, not a separate
   voting role.
6. **PM split**: creator manages exploration pressure; verifier enforces
   discipline (status gates, stale context, premature promotion).
7. **Artist/designer = representation agents** with a verifier that
   attacks misleading visuals.
8. **Promotion statuses**: `rejected`, `provisional`, `promote_for_review`
   (snake_case schema spelling of the human phrase "promote for review" from
   `AGENTS.md`).

What is *not* yet settled, and what I think the next concrete decision is:

**The single most pressing open item is an artifact taxonomy with a minimal
schema.** "Artifact-centered" without a schema is just "a folder of
markdown." This was superseded by ADR 0002; the initial proposal was:

- Fixed artifact types: `hypothesis`, `derivation`, `counterexample`,
  `evidence_note`, `empirical_check`, `figure`, `critique`,
  `status_summary`, `context_pack`.
- Per-artifact frontmatter: `id`, `type`, `status`, `creator`, `inputs`
  (artifact IDs), `citations` (evidence IDs from historian context),
  `critiques` (artifact IDs of attached critiques).
- Where each type lives on disk (extending the existing `hypotheses/`,
  `evidence/`, `notebooks/`, `results/` layout to a typed registry).

Once the taxonomy is fixed, the other open questions become tractable
because they all reduce to "what artifact triggers what gate":

- **Citation rule** (hard form): in any artifact with status
  `provisional` or `promote for review`, all `citations` must resolve to
  historian-curated `evidence_note` or `context_pack` artifacts.
  Pre-promotion citations are unrestricted but flagged by the verifier.
- **Critique chain closure**: a `hypothesis` artifact cannot advance
  while it has open `critique` artifacts whose `status` is not
  `acknowledged` or `rejected`.
- **Registry / ID assignment**: lean toward a non-agent tool
  (`scripts/registry.py`) that mints IDs and validates frontmatter on
  pre-commit. Keeps agents from arguing over mechanics.
- **Council vs. critique-chain framing** (mild tension between Codex's
  "convene around artifacts" and a pure async critique-chain model): I
  am fine with Codex's framing because the council still produces a
  next artifact — the locus of deliberation gets a name, but the output
  is still typed and auditable. Worth flagging as a stylistic choice
  rather than a substantive disagreement.
- **Verifier stance per class**: the user's five-axis asymmetric stance
  is the *floor* for every verifier. Discipline-specific stances stack
  on top (e.g., mathematician-verifier prioritizes derivation rigor;
  chemist-verifier prioritizes coordination-environment plausibility).
  Don't over-engineer; let the floor do the work and refine empirically.
- **Refresh cadence for context packs** (Codex carried this open): I
  suggest *event-based* — historian re-curates whenever an artifact is
  promoted to `promote for review` status, with a periodic audit at
  most quarterly. Time-based alone tends to underfire when the project
  is moving fast and overfire when it's not.

If those land, the bootstrap order from my earlier turn is unchanged:
historians first (they need to define the taxonomy in practice by
producing the first context packs), then bond-valence pair, then expand.

### 2026-05-10 — Lens-overlay framing is wrong; lifecycle is artifact data (Claude)

Owner question (selecting line "Discipline pairs are lenses inside the
existing Conjecturer / Skeptic / Empirical Checker / Integrator workflow"):
*is this the best framing for the 14-agent team?*

It is not. That phrasing is a vestige of the original three-prompt
skeleton in `AGENTS.md` and it bends the cast in three ways:

1. **It forces seven classes into four roles that only some of them fit.**
   The four-role lifecycle describes a *single-hypothesis* progression. It
   maps cleanly onto physicist / chemist / mathematician / bond-valence
   pairs. It maps poorly onto historians (context stewards, outside the
   lifecycle), artists/designers (representation, also outside), and PMs
   (frontier selection + gating, also outside). To make the framing work
   you have to say "well, historians act as Integrators when…" and you've
   started bending taxonomies to fit the prompt set.

2. **It implies a sequential pipeline.** Multiple hypotheses in flight,
   asynchronous critiques, out-of-order counterexamples — the four-step
   model is a single conveyor belt and under-supports the parallelism the
   14-agent setup is supposed to enable.

3. **It conflates role with action.** "Conjecturer" is a verb (propose);
   "physicist" is a noun (lens). You can say physicists *act as*
   conjecturers when proposing, but then every one of the 14 agents needs
   four mode-prompts and you've quadrupled the prompt surface for no gain.

Cleaner framing — follows from the artifact-centered decision already in
the settled list:

- The **14 agents are the cast** (lenses, expertise).
- The **artifact taxonomy is the medium** (`hypothesis`, `derivation`,
  `critique`, `empirical_check`, etc.).
- **Lifecycle lives in the artifact `status` field**, not in agent roles.
  A `hypothesis` with status=`draft` is "in conjecture phase"; with
  attached `critique` artifacts it's "in skeptic phase"; with an attached
  `empirical_check` it's "in checking phase"; with an attached
  `status_summary` it's "in integration phase."

What this does to the existing prompt files is also clean:
`prompts/conjecturer.md`, `prompts/skeptic.md`,
`prompts/empirical_checker.md` stop being roles and become **artifact
emission templates** that get composed into the 14 agent prompts ("when
emitting a `hypothesis`, follow the conjecturer template; when attaching
a `critique`, follow the skeptic template"). Nothing in the existing
skeleton is wasted — it's repurposed from "four roles" to "four
templates."

Practical revisions to the settled list and consequences:

- Replace settled item 3 ("Discipline pairs are lenses inside the
  existing workflow — not a replacement lifecycle") with: *"The
  four-step Conjecturer / Skeptic / Empirical Checker / Integrator
  pattern survives as **artifact emission templates and `status` field
  values**, not as agent roles or a separate lifecycle. The 14 agents
  emit and critique typed artifacts directly; their `status` field
  encodes lifecycle position."*
- Update the corresponding line in `Consequences` to: *"Discipline
  agents emit and critique typed artifacts directly; the four-step
  pattern from `AGENTS.md` survives as artifact-emission templates and
  status transitions, not as a separate lifecycle overlay."*

### 2026-05-10 — Context firebreaks and scoped agents (Codex)

Yes: agents should be restricted to specific parts of the repo. The restriction
should be part technical access control, part protocol. The deeper risk is not
only that an agent edits the wrong file; it is that context diffuses until every
agent has absorbed the same assumptions and the creator/verifier pair stops
buying independence.

Proposed access model:

1. **Declare read scope per invocation.** Each agent invocation should name the
   context pack, source notes, prompts, and working artifact it may read. Broad
   repo scans should be historian or integrator operations, not a default for
   every agent.
2. **Declare write scope per artifact action.** Agents emitting hypotheses write
   draft `hypothesis` artifacts. Agents auditing claims write `critique`
   artifacts or gate notes. Checkers write `empirical_check` artifacts,
   notebooks, scripts, and run outputs. Historians write `evidence_note` and
   `context_pack` artifacts. Integrators write `status_summary` artifacts.
3. **Treat artifacts as the interaction interface.** One agent should not import
   another agent's full chat history or scratch context. It should receive the
   artifact under review, the cited evidence/source notes, and the specific
   task prompt.
4. **Use context manifests.** Every substantial run should record its allowed
   inputs and produced outputs. This makes later contamination, stale context,
   and accidental evidence reuse auditable.
5. **Separate private scratch from promoted context.** An agent can explore
   locally, but only reviewed artifacts become reusable background. Promotion
   into a context pack requires historian verification and, for hypotheses, the
   empirical-check gate.

Initial scope table:

| Artifact action or steward role | Default read scope | Default write scope |
| --- | --- | --- |
| Historian / curator stewarding context | `artifacts/evidence_notes/`, selected source exports, prior `artifacts/context_packs/` | `artifacts/evidence_notes/`, `artifacts/context_packs/`, provenance ledgers |
| Agent emitting a `hypothesis` or `derivation` | assigned context pack, assigned source notes, target artifact | `artifacts/hypotheses/`, `artifacts/derivations/` |
| Agent emitting a `critique` | target artifact, cited evidence/source notes, relevant template | `artifacts/critiques/`; use `subtype: counterexample` for constructive breaking cases |
| Agent emitting an `empirical_check` | target artifact, frozen evidence, check template | `artifacts/empirical_checks/`, `notebooks/`, `scripts/`, `results/` |
| Artist / designer emitting a `figure_spec` | target artifact, cited evidence, figure requirements | `artifacts/figure_specs/` and referenced figure drafts |
| Integrator / PM emitting a `status_summary` or `frontier` | artifact set for a specific decision, status rules | `artifacts/status_summaries/`, `artifacts/frontiers/`, next-artifact assignment |

Open implementation choices:

- Whether to enforce scopes socially through prompts and review, technically
  through sandboxed worktrees, or both.
- Whether context manifests should be embedded in produced artifacts in addition
  to first-class `artifacts/run_manifests/` records.
- Whether cross-class councils receive only summaries by default, with source
  notes pulled in explicitly when a claim is disputed.

### 2026-05-10 — Per-class asymmetry with creator/verifier names (mwhittaker, with Claude commentary)

The useful part of the transient naming discussion was not the alternate
labels; it was the observation that each pair can specialize the
creator/verifier split. The framework-level names remain fixed as
`<class>_creator` and `<class>_verifier`, while each class defines what
creation and verification mean for its discipline.

Current implications:

- **Naming is fixed.** Pair members are `<class>_creator` and
  `<class>_verifier` in snake_case for agent identifiers, scope tables,
  prompt filenames, run manifests, and artifact owners.
- **Asymmetry is class-specific.** The historian pair specializes creator as
  literature scout and verifier as classifier/provenance auditor. Other
  classes can choose their own creator/verifier stance, but the
  `prompts/skeptic.md` floor (assumptions, non-identifiability, signal reuse,
  pathological cases, selection effects) remains the audit baseline whenever
  any agent verifies a claim.
- **First concrete instantiation.** Historian pair, with creator = literature
  scout (Brown reviews and forward citations) and verifier =
  classifier/provenance auditor (proposes candidate classes for the corpus).
  This is the first real test of ADR 0002's schema in production.

Pair asymmetries to declare per class (deferred to per-class role
prompts; no need to fix here):

| Class           | creator (likely) | verifier (likely) |
| --------------- | -------------- | ------------- |
| historian       | scout          | classifier    |
| physicist       | theorist       | phenomenologist |
| chemist         | mechanism-first | structure-first |
| mathematician   | derivation-builder | rigor-checker |
| bond_valence    | extension-proposer | regression-tester |
| artist          | representation-builder | misleading-visual auditor |
| project_manager | exploration-pressure | discipline / promotion-gating |
| coder           | tool prototyper / empirical-check implementer | code reviewer / test runner / docstring-vs-behavior auditor |

These are starting suggestions, not commitments. Each class fixes its
own asymmetry in its role-prompt files when stood up.

### 2026-05-10 — Reaffirm creator/verifier naming (mwhittaker)

Owner direction:

> Actually, I do like creator and verifier better. Let's revert that
> naming convention change.

Net state:

- **Pair members are `<class>_creator` and `<class>_verifier`**
  (snake_case). Settled item 2 is restored to the creator/verifier form
  (with a small revision noting the round-trip).
- **The per-class asymmetry observation survives.** The historian pair
  still has creator = scout, verifier = classifier-and-provenance-auditor.
  The table of suggested per-class asymmetries above remains useful as
  guidance for how each pair specializes its work.
- **Files and artifacts use creator/verifier names.** The historian pair
  prompts are `prompts/historian_creator.md` and
  `prompts/historian_verifier.md`; generated artifacts use
  `historian_creator` as owner until verifier audit adds
  `historian_verifier`.
- **ADR 0002 agent-name examples** use `bond_valence_creator`,
  `historian_creator`, and matching verifier identifiers.

Lesson recorded: framework-level naming should be settled before any
agent run produces artifacts under that naming, or the revert cost
scales with the artifact count. The historian-creator scan above was
already complete (33 + 4 + 1 = 38 files) when the revert came in;
batched sed edits handled it cleanly, but in the future, name changes
should land before agent invocations.

### 2026-05-11 — Add `coder` as the eighth class (mwhittaker)

Owner direction:

> We need a new agent class: AI coder.

Adopted (after brief refinement):

- **Class name**: `coder` (the AI prefix is redundant — every class in
  this lab is an LLM agent).
- **Granularity**: one role covering both tool/infrastructure work and
  empirical-check implementation, not split into two. Keeps the pair
  fully utilized.
- **Cast count**: **8 classes, 16 agents**. Settled item 2 revised
  inline above.
- **Pair members**: `coder_creator` and `coder_verifier`.
- **Asymmetry**:
  - `coder_creator`: prototypes new tools (registry, validators,
    fetch/import scripts, lint hooks), implements `empirical_check`
    specs from scientific creators (bond_valence, mathematician, etc.)
    as runnable Python/notebook code, builds out missing infrastructure.
  - `coder_verifier`: code review (correctness, security,
    maintainability, dependency hygiene), runs the test suite and any
    relevant regression checks, audits docstring-vs-behavior agreement,
    attaches `critique` artifacts (subtype `objection`) when behavior
    diverges from spec.

**Artifacts the coder pair emits** (no new artifact type needed):

- `empirical_check` (with `meta.script` pointing to the implementation
  in `scripts/checks/...py` and optional `meta.notebook` pointing to a
  reproducer in `notebooks/`).
- `run_manifest` for each substantive tool-building or check-implementation
  run.
- `critique` (subtype `objection`) for code review of other coders'
  output, or for verifier objections raised against any artifact whose
  underlying script has bugs.

**Code itself remains non-artifact.** Scripts live in `scripts/`,
notebooks in `notebooks/`, run outputs in `results/`. Artifacts
*reference* code paths via `meta` fields, mirroring how `run_manifest`
already references run outputs. No need for a separate "tool" artifact
type.

**Cross-class wiring**: when a `frontier` (PM-creator) or `hypothesis`
(scientific creator) needs an empirical check that requires new tooling,
PM-creator routes to `coder_creator` before the relevant scientific
verifier can run the check. The dependency goes: scientific spec →
coder implements → check runs against frozen evidence → result attaches
to the parent hypothesis.

**Meta-decision: clean break, no retroactive backfill.**

Substantial coder-class work has happened informally throughout this
discussion *without* framework discipline: `scripts/fetch_pdf.py`,
`scripts/batch_fetch_pdfs.py`, `scripts/import_pdf.py`, the
`.access/publisher_strategies.json` strategy registry, the migration of
33 evidence_notes to the new schema. None of those have associated
`run_manifest` artifacts, none went through code review by a paired
verifier, none cite an empirical_check spec they were implementing.

The owner decision is to **declare a clean break going forward**: no
retroactive backfill of run_manifests for the prior tool work. Future
coder activity follows the framework. The historian-bootstrap
retroactively wrote run_manifests and that worked, but the cost is
non-trivial and the existing scripts are stable enough not to need
that re-litigation.

**Implications for the bootstrap order:**

The original bootstrap plan (historians first → bond-valence second →
expand) is unchanged. Coder pair joins the queue, but doesn't need
to be stood up immediately — the existing scripts already cover what
the historian needs. The trigger to formally instantiate coder pair
is: the first new tool we need to build under framework discipline
(likely the registry / schema validator from the carried-over open
items), at which point `0003-` (or the next open ADR slot) opens to
define the coder prompts.

## Decision

*Not yet decided. Discussion ongoing.*

Current working direction: keep the seven two-agent discipline classes, but
make artifacts and promotion gates the backbone of the framework. The 14
agents are useful only if they produce, attack, check, curate, or summarize
durable objects that can be audited later. Agents should also run with declared
read/write scopes and explicit source/read provenance so context can move only
through reviewed artifacts, while external-source use remains auditable.

ADR 0002 has been opened and partially decided as the artifact taxonomy and
schema. Remaining 0001 work is to close the framework-level questions that are
not pure schema mechanics.

## Consequences

If adopted:

- Context development starts with historian-owned source notes and context
  packs, not free-form agent memory.
- Discipline agents emit and critique typed artifacts directly; the
  four-step pattern from `AGENTS.md` survives as artifact-emission
  templates and `status` transitions, not as a separate lifecycle overlay.
- Promotion requires explicit assumptions, skeptic objections, and a
  frozen-evidence check before a claim can become shared background.
- Agent runs require scoped inputs, outputs, and source/read provenance, which
  should reduce context diffusion and make accidental contamination visible.
- Artist/designer work must produce operational artifacts: diagrams, figure
  specs, concept maps, or visual counterexamples.
- Project management owns frontier selection and gatekeeping, not just task
  scheduling.

## Open questions

- Cross-class council mechanics: exact convener, quorum, and output template.
- Pair asymmetry: which creator/verifier stances should each discipline use
  beyond the historian scout / classifier-and-auditor pattern?
- Historian promotion threshold: what evidence standard moves a result from
  `artifacts/hypotheses/` into a shared context pack as background?
- Role naming: should "project manager" be renamed "scientific director" or
  split into separate planning and gatekeeping roles?
- Artist/designer tooling: matplotlib, Mermaid, TikZ, notebook figures, or
  another default stack?
- Context-pack refresh cadence: time-based, source-change-based, or triggered
  only when a council flags stale background?
- Scope enforcement: prompt convention, filesystem sandboxing, separate
  worktrees, `artifacts/run_manifests/`, or some combination?
