#!/usr/bin/env python3
"""
registry.py — schema validator and ID minter for the bond-valence-agent-lab corpus.

Implements the v1 spec from design/0003-registry-and-schema-validator.md.
Reads YAML frontmatter from artifacts under `artifacts/` plus decision_records
under `design/`, and reports schema-level findings without touching artifact
bodies. Read-only by design (the `mint` subcommand is the only write path, and
it only creates new stub files).

Subcommands:
    validate          Validate frontmatter across artifacts (default)
    mint <type> <slug>  Mint next sequential ID for a type, write stub file
    list              Inventory artifacts (filterable by --type, --status)
    check-citations   Standalone citation-resolution check
    check-gates       Standalone promotion-gate check

Exit code: 1 on any error finding (or any warning under --strict), else 0.

Per-finding output format:
    <relative-path>:<line>: <severity>: <message>

Severities: error, warn, info.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Iterable

try:
    import yaml
except ImportError:
    sys.exit(
        "pyyaml is required. Activate .venv and run "
        "`pip install -r requirements.txt`."
    )


# ---------------------------------------------------------------------------
# Repo geometry
# ---------------------------------------------------------------------------

REPO = Path(__file__).resolve().parent.parent
ARTIFACTS_DIR = REPO / "artifacts"
DESIGN_DIR = REPO / "design"


# ---------------------------------------------------------------------------
# Type tables (mirror ADR 0002)
# ---------------------------------------------------------------------------

# type_name -> ID prefix
TYPE_PREFIXES: dict[str, str] = {
    "evidence_note": "evi",
    "context_pack": "ctx",
    "hypothesis": "hyp",
    "derivation": "drv",
    "critique": "cri",
    "empirical_check": "chk",
    "figure_spec": "fig",
    "status_summary": "sum",
    "frontier": "fro",
    "run_manifest": "run",
    "decision_record": "dec",
}
PREFIX_TO_TYPE: dict[str, str] = {v: k for k, v in TYPE_PREFIXES.items()}

# type_name -> directory (relative to repo root)
TYPE_DIRS: dict[str, Path] = {
    "evidence_note": ARTIFACTS_DIR / "evidence_notes",
    "context_pack": ARTIFACTS_DIR / "context_packs",
    "hypothesis": ARTIFACTS_DIR / "hypotheses",
    "derivation": ARTIFACTS_DIR / "derivations",
    "critique": ARTIFACTS_DIR / "critiques",
    "empirical_check": ARTIFACTS_DIR / "empirical_checks",
    "figure_spec": ARTIFACTS_DIR / "figure_specs",
    "status_summary": ARTIFACTS_DIR / "status_summaries",
    "frontier": ARTIFACTS_DIR / "frontiers",
    "run_manifest": ARTIFACTS_DIR / "run_manifests",
    "decision_record": DESIGN_DIR,
}

# Common status set (ADR 0002 §"Status Values").
COMMON_STATUSES: set[str] = {
    "draft",
    "in_review",
    "blocked",
    "rejected",
    "provisional",
    "promote_for_review",
    "promoted",
    "superseded",
}

# Allowed status set per type. None means "use COMMON_STATUSES".
TYPE_STATUSES: dict[str, set[str]] = {
    "evidence_note": {"draft", "in_review", "provisional", "promoted",
                      "rejected", "superseded"},
    "context_pack": {"draft", "in_review", "current", "superseded"},
    "hypothesis": COMMON_STATUSES,
    "derivation": COMMON_STATUSES | {"verified"},
    "critique": {"open", "acknowledged", "resolved", "rejected"},
    "empirical_check": {"proposed", "ready", "running", "passed", "failed",
                        "inconclusive", "superseded"},
    "figure_spec": {"draft", "in_review", "final", "superseded"},
    "status_summary": {"draft", "accepted", "superseded"},
    "frontier": {"proposed", "active", "parked", "closed"},
    "run_manifest": {"planned", "completed", "failed", "aborted"},
    "decision_record": {"open", "partially_decided", "decided",
                        "superseded", "rejected"},
}

# Per-type promotion threshold: the SET of statuses at-or-above which the
# citation gate fires. Sourced from ADR 0002 §"Citation gate" table.
PROMOTION_THRESHOLD_STATUSES: dict[str, set[str]] = {
    "evidence_note": {"provisional", "promoted"},
    "context_pack": {"current"},
    "hypothesis": {"provisional", "promote_for_review", "promoted"},
    "derivation": {"provisional", "promote_for_review", "promoted",
                   "verified"},
    "critique": {"acknowledged", "resolved"},
    "empirical_check": {"passed", "failed", "inconclusive"},
    "figure_spec": {"final"},
    "status_summary": {"accepted"},
    "frontier": {"active", "closed"},
    "decision_record": {"decided", "partially_decided"},
    # run_manifest: not subject (per ADR 0002 table).
}

# Citation-gate rule restricts citation targets to historian-curated types.
CITATION_TARGET_TYPES: set[str] = {"evidence_note", "context_pack"}

# Top-level frontmatter keys we recognize. Anything else warns.
KNOWN_TOP_LEVEL_KEYS: set[str] = {
    "schema_version", "id", "type", "title", "status", "created", "updated",
    "owners", "scope", "source_provenance", "inputs", "citations", "links",
    "gates", "meta",
}

REQUIRED_TOP_LEVEL_KEYS: set[str] = {
    "schema_version", "id", "type", "title", "status", "created", "updated",
    "owners", "inputs", "citations", "links",
}

# Legacy fields that ADR 0002 has migrated away from. Each entry maps a
# detection key (dotted path inside the frontmatter dict) to a migration
# pointer string.
LEGACY_META_FIELDS: dict[str, str] = {
    "bib_key": "Use `meta.external_refs.bib_refs.<file>: <key>` instead "
               "(ADR 0002, 2026-05-11).",
    "doi": "Use `meta.external_refs.doi` instead (ADR 0002, 2026-05-11).",
    "url": "Use `meta.external_refs.url` instead (ADR 0002, 2026-05-11).",
}

LEGACY_STATUSES: dict[str, str] = {
    "frozen": "Use `provisional` (or `in_review` if not yet citable). "
              "ADR 0002, 2026-05-10 reconciliation.",
    "unfrozen": "Use `in_review` or `draft`. ADR 0002, 2026-05-10 "
                "reconciliation.",
}

# ID format. Matches `<prefix>-<NNNN>-<slug>` where slug is lowercase
# alphanumerics-and-hyphens. run_manifest may carry a timestamp instead of a
# 4-digit sequence.
ID_RE = re.compile(
    r"^(?P<prefix>[a-z]{3})-"
    r"(?P<seq>\d{4}|\d{8}T\d{6}Z)"
    r"(?:-(?P<slug>[a-z0-9][a-z0-9-]*))?$"
)
# An "ID-like" string for the citation parser — same shape but not anchored
# to a real artifact yet.
ID_LIKE_RE = re.compile(r"^[a-z]{3}-(?:\d{4}|\d{8}T\d{6}Z)(?:-[a-z0-9-]+)?$")


# ---------------------------------------------------------------------------
# Findings
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Finding:
    path: Path
    line: int
    severity: str  # "error" | "warn" | "info"
    msg: str

    def render(self, root: Path) -> str:
        try:
            rel = self.path.relative_to(root)
        except ValueError:
            rel = self.path
        return f"{rel}:{self.line}: {self.severity}: {self.msg}"


# ---------------------------------------------------------------------------
# Frontmatter parsing
# ---------------------------------------------------------------------------

@dataclass
class Artifact:
    path: Path
    frontmatter: dict
    body_offset_line: int  # 1-indexed line where body starts (after second ---)
    raw_lines: list[str]

    @property
    def id(self) -> str | None:
        return self.frontmatter.get("id")

    @property
    def type(self) -> str | None:
        return self.frontmatter.get("type")

    @property
    def status(self) -> str | None:
        return self.frontmatter.get("status")

    def line_for(self, key: str) -> int:
        """Best-effort: line of the first top-level `key:` occurrence inside
        the frontmatter block. Falls back to line 1."""
        pat = re.compile(rf"^{re.escape(key)}\s*:")
        # Frontmatter is between line 1 (the opening ---) and body_offset_line.
        for i in range(1, min(self.body_offset_line, len(self.raw_lines) + 1)):
            if pat.match(self.raw_lines[i - 1]):
                return i
        return 1


def parse_artifact(path: Path) -> tuple[Artifact | None, list[Finding]]:
    """Parse YAML frontmatter from a Markdown file. Returns (Artifact, []) on
    success, or (None, [finding]) on parse failure."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return None, [Finding(path, 1, "error", f"unreadable file: {exc}")]

    lines = text.splitlines(keepends=False)
    if not lines or lines[0].rstrip() != "---":
        return None, [Finding(
            path, 1, "error",
            "missing YAML frontmatter (file must start with `---` line)",
        )]

    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].rstrip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None, [Finding(
            path, 1, "error",
            "unterminated YAML frontmatter (no closing `---` line)",
        )]

    fm_text = "\n".join(lines[1:end_idx])
    try:
        fm = yaml.safe_load(fm_text)
    except yaml.YAMLError as exc:
        return None, [Finding(
            path, 1, "error", f"YAML parse error in frontmatter: {exc}",
        )]

    if not isinstance(fm, dict):
        return None, [Finding(
            path, 1, "error", "frontmatter must be a YAML mapping",
        )]

    return (
        Artifact(
            path=path,
            frontmatter=fm,
            body_offset_line=end_idx + 2,  # 1-indexed line after second ---
            raw_lines=lines,
        ),
        [],
    )


# ---------------------------------------------------------------------------
# Discovery
# ---------------------------------------------------------------------------

def discover_artifact_paths(roots: Iterable[Path] | None = None) -> list[Path]:
    """Find all candidate Markdown files under artifacts/ and design/.

    `design/README.md` is excluded (it has no frontmatter by design).
    """
    if roots is None:
        roots = [ARTIFACTS_DIR, DESIGN_DIR]

    paths: list[Path] = []
    seen: set[Path] = set()
    for root in roots:
        if root.is_file() and root.suffix == ".md":
            if root not in seen:
                paths.append(root)
                seen.add(root)
            continue
        if not root.exists():
            continue
        for p in sorted(root.rglob("*.md")):
            # Skip design/README.md and any artifact-area README/index.
            if p.name.lower() == "readme.md":
                continue
            if p in seen:
                continue
            paths.append(p)
            seen.add(p)
    return paths


# ---------------------------------------------------------------------------
# Per-artifact checks
# ---------------------------------------------------------------------------

def check_required_fields(art: Artifact) -> list[Finding]:
    findings: list[Finding] = []
    for key in sorted(REQUIRED_TOP_LEVEL_KEYS):
        if key not in art.frontmatter:
            findings.append(Finding(
                art.path, 1, "error",
                f"missing required frontmatter field `{key}`",
            ))
    return findings


def check_id_format(art: Artifact) -> list[Finding]:
    aid = art.id
    if not aid:
        return []  # required-fields check already complained
    if not isinstance(aid, str):
        return [Finding(art.path, art.line_for("id"), "error",
                        "`id` must be a string")]
    m = ID_RE.match(aid)
    if not m:
        return [Finding(
            art.path, art.line_for("id"), "error",
            f"id `{aid}` does not match `<prefix>-<NNNN>-<slug>` "
            f"(or `<prefix>-<YYYYMMDDThhmmssZ>-<slug>` for run_manifest)",
        )]
    declared_type = art.type
    prefix = m.group("prefix")
    if declared_type and prefix not in PREFIX_TO_TYPE:
        return [Finding(
            art.path, art.line_for("id"), "error",
            f"unknown id prefix `{prefix}-`",
        )]
    if declared_type and prefix in PREFIX_TO_TYPE:
        expected_type = PREFIX_TO_TYPE[prefix]
        if expected_type != declared_type:
            return [Finding(
                art.path, art.line_for("type"), "error",
                f"id prefix `{prefix}-` implies type "
                f"`{expected_type}` but `type:` says `{declared_type}`",
            )]
    if prefix == "run":
        if not re.match(r"^\d{8}T\d{6}Z$", m.group("seq")):
            return [Finding(
                art.path, art.line_for("id"), "error",
                f"run_manifest id `{aid}` must use timestamp "
                f"`YYYYMMDDThhmmssZ`, not 4-digit sequence",
            )]
    return []


def check_id_filename_consistency(art: Artifact) -> list[Finding]:
    aid = art.id
    if not isinstance(aid, str):
        return []
    declared_type = art.type
    stem = art.path.stem
    if declared_type == "decision_record":
        # Filename omits the `dec-` prefix; ID carries it.
        # E.g., file `0001-foo.md`, id `dec-0001-foo`.
        if not aid.startswith("dec-"):
            return []  # id-format check already complained
        expected_stem = aid[len("dec-"):]
        if stem != expected_stem:
            return [Finding(
                art.path, art.line_for("id"), "error",
                f"decision_record filename stem `{stem}` does not match "
                f"id (without `dec-` prefix) `{expected_stem}`",
            )]
        return []
    if stem != aid:
        return [Finding(
            art.path, art.line_for("id"), "error",
            f"filename stem `{stem}` does not match id `{aid}`",
        )]
    return []


def check_type_directory(art: Artifact) -> list[Finding]:
    declared_type = art.type
    if declared_type not in TYPE_DIRS:
        if declared_type is None:
            return []
        return [Finding(
            art.path, art.line_for("type"), "error",
            f"unknown type `{declared_type}`",
        )]
    expected_dir = TYPE_DIRS[declared_type].resolve()
    actual_dir = art.path.parent.resolve()
    if actual_dir != expected_dir:
        return [Finding(
            art.path, art.line_for("type"), "error",
            f"type `{declared_type}` should live under "
            f"{expected_dir.relative_to(REPO)}/, found in "
            f"{actual_dir.relative_to(REPO) if actual_dir.is_relative_to(REPO) else actual_dir}/",
        )]
    return []


def check_status_allowed(art: Artifact) -> list[Finding]:
    declared_type = art.type
    status = art.status
    if status is None:
        return []
    if not isinstance(status, str):
        return [Finding(art.path, art.line_for("status"), "error",
                        "`status` must be a string")]
    if status in LEGACY_STATUSES:
        return [Finding(
            art.path, art.line_for("status"), "error",
            f"legacy status `{status}`. {LEGACY_STATUSES[status]}",
        )]
    if declared_type not in TYPE_STATUSES:
        return []
    allowed = TYPE_STATUSES[declared_type]
    if status not in allowed:
        return [Finding(
            art.path, art.line_for("status"), "error",
            f"status `{status}` not allowed for type `{declared_type}`. "
            f"Allowed: {sorted(allowed)}",
        )]
    return []


def check_no_legacy_fields(art: Artifact) -> list[Finding]:
    findings: list[Finding] = []
    meta = art.frontmatter.get("meta")
    if isinstance(meta, dict):
        for legacy_key, msg in LEGACY_META_FIELDS.items():
            if legacy_key in meta:
                findings.append(Finding(
                    art.path, art.line_for("meta"), "error",
                    f"legacy field `meta.{legacy_key}`. {msg}",
                ))
    return findings


def check_unknown_fields(art: Artifact) -> list[Finding]:
    findings: list[Finding] = []
    for key in art.frontmatter.keys():
        if key not in KNOWN_TOP_LEVEL_KEYS:
            findings.append(Finding(
                art.path, art.line_for(key), "warn",
                f"unknown top-level frontmatter field `{key}` "
                f"(documented set: {sorted(KNOWN_TOP_LEVEL_KEYS)})",
            ))
    return findings


def _to_date(value) -> date | None:
    if isinstance(value, date) and not isinstance(value, datetime):
        return value
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError:
            return None
    return None


def check_dates(art: Artifact, today: date | None = None) -> list[Finding]:
    findings: list[Finding] = []
    today = today or date.today()
    created = _to_date(art.frontmatter.get("created"))
    updated = _to_date(art.frontmatter.get("updated"))
    if "created" in art.frontmatter and created is None:
        findings.append(Finding(
            art.path, art.line_for("created"), "error",
            "`created` is not a valid YYYY-MM-DD date",
        ))
    if "updated" in art.frontmatter and updated is None:
        findings.append(Finding(
            art.path, art.line_for("updated"), "error",
            "`updated` is not a valid YYYY-MM-DD date",
        ))
    if created and updated and updated < created:
        findings.append(Finding(
            art.path, art.line_for("updated"), "warn",
            f"`updated` ({updated}) is before `created` ({created})",
        ))
    # Stale-update warning: only for non-terminal statuses on rule-bearing
    # types. Skip run_manifest and superseded/rejected/closed/promoted.
    terminal = {"superseded", "rejected", "closed", "promoted",
                "passed", "failed", "inconclusive", "completed", "aborted"}
    status = art.status
    if (
        updated
        and status not in terminal
        and art.type != "run_manifest"
        and (today - updated).days > 180
    ):
        findings.append(Finding(
            art.path, art.line_for("updated"), "warn",
            f"`updated` is {(today - updated).days} days stale "
            f"(status `{status}`); refresh-cadence hint",
        ))
    return findings


def check_full_text_snapshot(art: Artifact) -> list[Finding]:
    if art.type != "evidence_note":
        return []
    meta = art.frontmatter.get("meta") or {}
    if not isinstance(meta, dict):
        return []
    if meta.get("extraction_method") != "full_text":
        return []
    sp = art.frontmatter.get("source_provenance") or {}
    if not isinstance(sp, dict):
        return []
    sources = sp.get("external_sources") or []
    if not isinstance(sources, list):
        return []
    has_snapshot = any(
        isinstance(s, dict) and s.get("snapshot")
        for s in sources
    )
    if not has_snapshot:
        return [Finding(
            art.path, art.line_for("source_provenance"), "warn",
            "`extraction_method: full_text` but no "
            "`source_provenance.external_sources[].snapshot` is set",
        )]
    return []


# ---------------------------------------------------------------------------
# Cross-file checks
# ---------------------------------------------------------------------------

def check_id_uniqueness(arts: list[Artifact]) -> list[Finding]:
    findings: list[Finding] = []
    by_id: dict[str, list[Artifact]] = {}
    for art in arts:
        aid = art.id
        if isinstance(aid, str):
            by_id.setdefault(aid, []).append(art)
    for aid, group in by_id.items():
        if len(group) > 1:
            paths = sorted(str(a.path.relative_to(REPO)) for a in group)
            for art in group:
                others = [p for p in paths if p != str(art.path.relative_to(REPO))]
                findings.append(Finding(
                    art.path, art.line_for("id"), "error",
                    f"id `{aid}` is not unique; also defined in {others}",
                ))
    return findings


def _collect_link_ids(value) -> list[str]:
    """Walk a `links:` mapping, yielding any string that looks like an ID."""
    out: list[str] = []
    if isinstance(value, str):
        if ID_LIKE_RE.match(value):
            out.append(value)
    elif isinstance(value, list):
        for item in value:
            out.extend(_collect_link_ids(item))
    elif isinstance(value, dict):
        for v in value.values():
            out.extend(_collect_link_ids(v))
    return out


def check_links_resolve(arts: list[Artifact]) -> list[Finding]:
    findings: list[Finding] = []
    known_ids: set[str] = {a.id for a in arts if isinstance(a.id, str)}
    for art in arts:
        links = art.frontmatter.get("links")
        if not isinstance(links, dict):
            continue
        for sub_key, sub_val in links.items():
            for ref in _collect_link_ids(sub_val):
                if ref not in known_ids:
                    findings.append(Finding(
                        art.path, art.line_for("links"), "error",
                        f"`links.{sub_key}` references unknown id `{ref}`",
                    ))
    return findings


def _gate_fires(art: Artifact) -> bool:
    declared_type = art.type
    if declared_type not in PROMOTION_THRESHOLD_STATUSES:
        return False
    return art.status in PROMOTION_THRESHOLD_STATUSES[declared_type]


def check_citations_resolve_at_threshold(
    arts: list[Artifact],
) -> list[Finding]:
    """For each citing artifact, check `citations` per the per-type gate.

    Pre-threshold: if a citation is ID-like but unresolved, emit a warning;
    if it doesn't look like an ID (e.g. README.md), emit an info note.
    At-or-above threshold:
      - every ID-like citation must resolve to a known artifact;
      - the cited artifact must be an evidence_note or context_pack
        (per ADR 0002 §"Provisional citation-gate rule");
      - the cited artifact must itself be at-or-above its own promotion
        threshold;
      - non-ID-like citations (e.g. file paths) emit a warning rather than
        an error to surface drift without breaking the existing ADR
        practice of citing repo rule files.
    """
    findings: list[Finding] = []
    by_id: dict[str, Artifact] = {
        a.id: a for a in arts if isinstance(a.id, str)
    }
    for art in arts:
        cites = art.frontmatter.get("citations")
        if not isinstance(cites, list):
            continue
        line = art.line_for("citations")
        gate = _gate_fires(art)
        for c in cites:
            if not isinstance(c, str):
                findings.append(Finding(
                    art.path, line,
                    "error" if gate else "warn",
                    f"citation entry is not a string: {c!r}",
                ))
                continue
            if not ID_LIKE_RE.match(c):
                # Not an artifact ID — likely a repo file or external ref.
                findings.append(Finding(
                    art.path, line,
                    "warn" if gate else "info",
                    f"citation `{c}` is not an artifact ID; the citation gate "
                    f"expects historian-curated evidence_note / context_pack",
                ))
                continue
            target = by_id.get(c)
            if target is None:
                findings.append(Finding(
                    art.path, line,
                    "error" if gate else "warn",
                    f"citation `{c}` does not resolve to a known artifact",
                ))
                continue
            if not gate:
                continue
            # Gate fires: enforce target type and target threshold.
            if target.type not in CITATION_TARGET_TYPES:
                findings.append(Finding(
                    art.path, line, "error",
                    f"citation `{c}` resolves to type `{target.type}`; "
                    f"only {sorted(CITATION_TARGET_TYPES)} are allowed once "
                    f"the citation gate fires (status `{art.status}`)",
                ))
                continue
            target_thresh = PROMOTION_THRESHOLD_STATUSES.get(
                target.type, set()
            )
            if target.status not in target_thresh:
                findings.append(Finding(
                    art.path, line, "error",
                    f"citation `{c}` is at status `{target.status}`; "
                    f"must be at-or-above {sorted(target_thresh)} to be "
                    f"cited from a `{art.type}` at status `{art.status}`",
                ))
    return findings


def check_gates_not_pending(arts: list[Artifact]) -> list[Finding]:
    """At-or-above the per-type promotion threshold, no gate may be
    `pending`. Pre-threshold, gates are advisory (no finding)."""
    findings: list[Finding] = []
    for art in arts:
        if not _gate_fires(art):
            continue
        gates = art.frontmatter.get("gates")
        if not isinstance(gates, dict):
            continue
        for gate_name, gate_val in gates.items():
            if gate_val == "pending":
                findings.append(Finding(
                    art.path, art.line_for("gates"), "error",
                    f"gate `{gate_name}` is `pending` but status "
                    f"`{art.status}` is at-or-above the promotion threshold "
                    f"for type `{art.type}`",
                ))
    return findings


# ---------------------------------------------------------------------------
# Subcommand: validate
# ---------------------------------------------------------------------------

PER_ARTIFACT_CHECKS = (
    check_required_fields,
    check_id_format,
    check_id_filename_consistency,
    check_type_directory,
    check_status_allowed,
    check_no_legacy_fields,
    check_unknown_fields,
    check_dates,
    check_full_text_snapshot,
)
CROSS_ARTIFACT_CHECKS = (
    check_id_uniqueness,
    check_links_resolve,
    check_citations_resolve_at_threshold,
    check_gates_not_pending,
)


def run_validate(
    paths: list[Path] | None,
    type_filter: str | None,
    strict: bool,
) -> tuple[list[Finding], list[Artifact]]:
    """Validate artifacts. Returns (findings, parsed_artifacts).

    `paths`: explicit file list (overrides default discovery). When None,
    discovers all artifacts under artifacts/ + design/.
    `type_filter`: if set, only artifacts of this type produce findings; the
    full corpus is still parsed because cross-file checks need it.
    `strict`: promote warnings to errors at output time (severity field is
    not mutated; the caller filters on it).
    """
    discovered = paths or discover_artifact_paths()
    parsed: list[Artifact] = []
    findings: list[Finding] = []
    for p in discovered:
        art, errs = parse_artifact(p)
        findings.extend(errs)
        if art is not None:
            parsed.append(art)

    # We need the full corpus for cross-file checks even if a type filter is
    # active. Parse everything; filter findings at the end by `art.type`.
    if paths is not None:
        full_corpus = list(parsed)
        for p in discover_artifact_paths():
            if p in discovered:
                continue
            extra, _ = parse_artifact(p)
            if extra is not None:
                full_corpus.append(extra)
    else:
        full_corpus = parsed

    for art in parsed:
        if type_filter and art.type != type_filter:
            continue
        for check in PER_ARTIFACT_CHECKS:
            findings.extend(check(art))

    cross_findings: list[Finding] = []
    for check in CROSS_ARTIFACT_CHECKS:
        cross_findings.extend(check(full_corpus))
    if type_filter:
        wanted = {a.path for a in parsed if a.type == type_filter}
        cross_findings = [f for f in cross_findings if f.path in wanted]
    findings.extend(cross_findings)

    return findings, parsed


def cmd_validate(args: argparse.Namespace) -> int:
    paths = [Path(p).resolve() for p in args.paths] if args.paths else None
    findings, _ = run_validate(paths, args.type, args.strict)
    return _emit_and_exit(findings, args.strict)


def _emit_and_exit(findings: list[Finding], strict: bool) -> int:
    findings = sorted(
        findings,
        key=lambda f: (str(f.path), f.line, f.severity),
    )
    for f in findings:
        print(f.render(REPO))
    n_err = sum(1 for f in findings if f.severity == "error")
    n_warn = sum(1 for f in findings if f.severity == "warn")
    n_info = sum(1 for f in findings if f.severity == "info")
    print(
        f"\n{n_err} errors, {n_warn} warnings, {n_info} info "
        f"(strict={'on' if strict else 'off'})"
    )
    if n_err > 0:
        return 1
    if strict and n_warn > 0:
        return 1
    return 0


# ---------------------------------------------------------------------------
# Subcommand: mint
# ---------------------------------------------------------------------------

# Body stub per type. Required body sections come from ADR 0002.
BODY_STUBS: dict[str, str] = {
    "evidence_note": """
## Source identity
<full citation>

## Supported factual claims
- TODO

## Known limitations
- TODO

## Refresh trigger
- TODO
""",
    "context_pack": """
## Scope
<one paragraph>

## Included evidence notes
- TODO

## Established background
- TODO

## Known unknowns
- TODO

## Exclusions
- TODO

## Refresh trigger
- TODO

## Curator audit notes
- TODO
""",
    "hypothesis": """
## Claim
<one sentence>

## Assumptions
- TODO

## Derivation sketch
<short>

## Falsifiers
- TODO

## Evidence used
- TODO

## Open critiques
- TODO

## Empirical checks
- TODO

## Status notes
- TODO
""",
    "derivation": """
## Statement
<what is derived>

## Assumptions
- TODO

## Derivation
<steps>

## Result
- TODO

## Notes
- TODO
""",
    "critique": """
## Target artifact
<parent ID + summary>

## Subtype
objection | counterexample

## Objection or case description
- TODO

## Severity
blocking | major | minor

## Failure mode
- TODO

## Minimal resolving check
- TODO

## Resolution status
- TODO
""",
    "empirical_check": """
## Target artifact
<parent ID>

## Testable prediction
- TODO

## Required input artifacts
- TODO

## Exact computation
- TODO

## Expected result if right
- TODO

## Observed result
<filled in after running>

## Confounders
- TODO

## Reproduction notes
- TODO
""",
    "figure_spec": """
## Target artifact
<parent ID>

## Intended claim or distinction
- TODO

## Inputs
- TODO

## Encoding choices
- TODO

## Failure modes / misleading readings
- TODO

## Output paths
- TODO
""",
    "status_summary": """
## Artifact set reviewed
- TODO

## Decision
- TODO

## Open blockers
- TODO

## Accepted limitations
- TODO

## Next artifact assignment
- TODO
""",
    "frontier": """
## Question
<what to investigate>

## Motivation
- TODO

## Discipline lenses likely to engage
- TODO

## Initial source pointers
- TODO

## Success criteria
- TODO

## Status notes
- TODO
""",
    "run_manifest": """
## Agent and task
<what was run, why>

## Imported context
- TODO

## Produced artifacts
- TODO

## Commands or tools used
- TODO

## Output paths
- TODO
""",
    "decision_record": """
## Context
- TODO

## Discussion
- TODO

## Decision
- TODO

## Consequences
- TODO

## Open questions
- TODO
""",
}


def _next_seq_for_type(declared_type: str) -> int:
    """Scan existing files in the type's directory for the highest 4-digit
    sequence and return next + 1. Returns 1 if none exist."""
    type_dir = TYPE_DIRS[declared_type]
    if not type_dir.exists():
        return 1
    prefix = TYPE_PREFIXES[declared_type]
    if declared_type == "decision_record":
        # Filenames are NNNN-slug.md, no `dec-` prefix.
        seq_re = re.compile(r"^(\d{4})-")
    else:
        seq_re = re.compile(rf"^{re.escape(prefix)}-(\d{{4}})-")
    max_seq = 0
    for p in type_dir.glob("*.md"):
        m = seq_re.match(p.stem)
        if m:
            max_seq = max(max_seq, int(m.group(1)))
    return max_seq + 1


def cmd_mint(args: argparse.Namespace) -> int:
    declared_type = args.artifact_type
    if declared_type not in TYPE_PREFIXES:
        sys.exit(
            f"unknown type `{declared_type}`. "
            f"Valid: {sorted(TYPE_PREFIXES)}"
        )
    if declared_type == "run_manifest":
        sys.exit(
            "`mint` does not support run_manifest (use timestamp ID, "
            "not 4-digit sequence; emit by hand or via the runner script)"
        )
    slug = args.slug.strip().lower()
    if not re.match(r"^[a-z0-9][a-z0-9-]*$", slug):
        sys.exit(
            f"slug `{slug}` must be lowercase alphanumerics-and-hyphens, "
            f"starting with alphanumeric"
        )
    seq = _next_seq_for_type(declared_type)
    prefix = TYPE_PREFIXES[declared_type]
    aid = f"{prefix}-{seq:04d}-{slug}"
    type_dir = TYPE_DIRS[declared_type]
    type_dir.mkdir(parents=True, exist_ok=True)
    if declared_type == "decision_record":
        filename = f"{seq:04d}-{slug}.md"
    else:
        filename = f"{aid}.md"
    target = type_dir / filename
    if target.exists():
        sys.exit(f"target already exists: {target.relative_to(REPO)}")
    today = date.today().isoformat()
    fm_lines = [
        "---",
        'schema_version: "0.1"',
        f"id: {aid}",
        f"type: {declared_type}",
        f'title: "TODO"',
        "status: draft",
        f'created: "{today}"',
        f'updated: "{today}"',
        "owners:",
        "  - TODO",
        "inputs: []",
        "citations: []",
        "links: {}",
        "---",
    ]
    body = BODY_STUBS.get(declared_type, "\n## TODO\n")
    target.write_text("\n".join(fm_lines) + body, encoding="utf-8")
    rel = target.relative_to(REPO)
    print(f"minted {aid} -> {rel}")
    return 0


# ---------------------------------------------------------------------------
# Subcommand: list
# ---------------------------------------------------------------------------

def cmd_list(args: argparse.Namespace) -> int:
    paths = discover_artifact_paths()
    rows: list[tuple[str, str, str, str]] = []
    for p in paths:
        art, _ = parse_artifact(p)
        if art is None:
            continue
        if args.type and art.type != args.type:
            continue
        if args.status and art.status != args.status:
            continue
        rel = str(p.relative_to(REPO))
        rows.append((art.id or "?", art.type or "?", art.status or "?", rel))
    rows.sort()
    if not rows:
        print("(no artifacts match)")
        return 0
    w_id = max(len(r[0]) for r in rows)
    w_type = max(len(r[1]) for r in rows)
    w_status = max(len(r[2]) for r in rows)
    for aid, t, s, rel in rows:
        print(f"{aid.ljust(w_id)}  {t.ljust(w_type)}  {s.ljust(w_status)}  {rel}")
    return 0


# ---------------------------------------------------------------------------
# Subcommands: check-citations and check-gates
# ---------------------------------------------------------------------------

def cmd_check_citations(args: argparse.Namespace) -> int:
    paths = [Path(p).resolve() for p in args.paths] if args.paths else None
    arts = _parse_corpus(paths)
    findings = check_citations_resolve_at_threshold(arts)
    return _emit_and_exit(findings, strict=False)


def cmd_check_gates(args: argparse.Namespace) -> int:
    paths = [Path(p).resolve() for p in args.paths] if args.paths else None
    arts = _parse_corpus(paths)
    findings = check_gates_not_pending(arts)
    return _emit_and_exit(findings, strict=False)


def _parse_corpus(paths: list[Path] | None) -> list[Artifact]:
    """Parse all discoverable artifacts (always full corpus, even if `paths`
    narrows the user's focus, so cross-file refs resolve)."""
    discovered = discover_artifact_paths()
    if paths:
        # Ensure the user's focus paths are also included (in case they
        # passed something outside the default roots).
        for p in paths:
            if p not in discovered and p.exists():
                discovered.append(p)
    arts: list[Artifact] = []
    for p in discovered:
        art, _ = parse_artifact(p)
        if art is not None:
            arts.append(art)
    return arts


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="bond-valence-agent-lab artifact registry / validator",
    )
    sub = parser.add_subparsers(dest="cmd")

    p_val = sub.add_parser("validate", help="Validate frontmatter")
    p_val.add_argument("paths", nargs="*",
                       help="Specific files to validate (default: full corpus)")
    p_val.add_argument("--strict", action="store_true",
                       help="Treat warnings as errors")
    p_val.add_argument("--type", default=None,
                       help="Restrict findings to one artifact type")
    p_val.set_defaults(func=cmd_validate)

    p_mint = sub.add_parser("mint", help="Mint next sequential ID and stub")
    p_mint.add_argument("artifact_type", choices=sorted(TYPE_PREFIXES.keys()),
                        help="Artifact type to mint")
    p_mint.add_argument("slug", help="Short slug, lowercase-with-hyphens")
    p_mint.set_defaults(func=cmd_mint)

    p_list = sub.add_parser("list", help="Inventory artifacts")
    p_list.add_argument("--type", default=None)
    p_list.add_argument("--status", default=None)
    p_list.set_defaults(func=cmd_list)

    p_cc = sub.add_parser("check-citations",
                          help="Standalone citation-resolution check")
    p_cc.add_argument("paths", nargs="*")
    p_cc.set_defaults(func=cmd_check_citations)

    p_cg = sub.add_parser("check-gates",
                          help="Standalone promotion-gate check")
    p_cg.add_argument("paths", nargs="*")
    p_cg.set_defaults(func=cmd_check_gates)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    if argv is None:
        argv = sys.argv[1:]
    if not argv:
        # No args -> default to `validate` over the full corpus.
        argv = ["validate"]
    args = parser.parse_args(argv)
    if not hasattr(args, "func"):
        parser.print_help()
        return 2
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
