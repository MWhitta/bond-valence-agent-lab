"""
test_registry.py — per-check fixtures for scripts/registry.py.

Each test constructs a small synthetic corpus in a tmp_path, invokes the
relevant rule directly, and asserts that the right Findings come out.

Tests are organized one-fixture-per-check so that when the spec evolves a
single test maps to a single rule.
"""

from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

import pytest

# Make scripts/ importable.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import registry  # noqa: E402


# ---------------------------------------------------------------------------
# Helpers for building tmp corpora
# ---------------------------------------------------------------------------

EVI_TEMPLATE = """\
---
schema_version: "0.1"
id: {id}
type: evidence_note
title: "Test"
status: {status}
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - tester
inputs: []
citations: {citations}
links: {links}
{extra}---

## Source identity
Test only.
"""

CTX_TEMPLATE = """\
---
schema_version: "0.1"
id: {id}
type: context_pack
title: "Test pack"
status: {status}
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - tester
inputs: []
citations: {citations}
links: {{}}
{extra}---

## Scope
Test only.
"""

HYP_TEMPLATE = """\
---
schema_version: "0.1"
id: {id}
type: hypothesis
title: "Test hypothesis"
status: {status}
created: "2026-05-10"
updated: "2026-05-10"
owners:
  - tester
inputs: []
citations: {citations}
links: {{}}
{extra}---

## Claim
Test only.
"""


def _write(path: Path, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")


def _make_evi(
    tmp: Path,
    seq: int,
    *,
    slug: str = "thing",
    status: str = "draft",
    citations: str = "[]",
    links: str = "{}",
    extra: str = "",
) -> Path:
    aid = f"evi-{seq:04d}-{slug}"
    p = tmp / "artifacts" / "evidence_notes" / f"{aid}.md"
    _write(p, EVI_TEMPLATE.format(
        id=aid, status=status, citations=citations, links=links, extra=extra,
    ))
    return p


def _make_ctx(
    tmp: Path,
    seq: int,
    *,
    slug: str = "ctx",
    status: str = "draft",
    citations: str = "[]",
    extra: str = "",
) -> Path:
    aid = f"ctx-{seq:04d}-{slug}"
    p = tmp / "artifacts" / "context_packs" / f"{aid}.md"
    _write(p, CTX_TEMPLATE.format(
        id=aid, status=status, citations=citations, extra=extra,
    ))
    return p


def _make_hyp(
    tmp: Path,
    seq: int,
    *,
    slug: str = "claim",
    status: str = "draft",
    citations: str = "[]",
    extra: str = "",
) -> Path:
    aid = f"hyp-{seq:04d}-{slug}"
    p = tmp / "artifacts" / "hypotheses" / f"{aid}.md"
    _write(p, HYP_TEMPLATE.format(
        id=aid, status=status, citations=citations, extra=extra,
    ))
    return p


def _parse(path: Path) -> registry.Artifact:
    art, errs = registry.parse_artifact(path)
    assert art is not None, f"parse failed: {errs}"
    return art


# ---------------------------------------------------------------------------
# parse_artifact
# ---------------------------------------------------------------------------

def test_parse_missing_frontmatter(tmp_path: Path) -> None:
    p = tmp_path / "no_fm.md"
    p.write_text("just body, no frontmatter\n", encoding="utf-8")
    art, errs = registry.parse_artifact(p)
    assert art is None
    assert any("missing YAML frontmatter" in f.msg for f in errs)


def test_parse_unterminated_frontmatter(tmp_path: Path) -> None:
    p = tmp_path / "open_fm.md"
    p.write_text("---\nid: evi-0001-foo\nbody never closed\n", encoding="utf-8")
    art, errs = registry.parse_artifact(p)
    assert art is None
    assert any("unterminated" in f.msg for f in errs)


def test_parse_yaml_error(tmp_path: Path) -> None:
    p = tmp_path / "bad.md"
    p.write_text("---\nid: [unclosed\n---\nbody\n", encoding="utf-8")
    art, errs = registry.parse_artifact(p)
    assert art is None
    assert any("YAML parse error" in f.msg for f in errs)


def test_parse_happy_path(tmp_path: Path) -> None:
    p = _make_evi(tmp_path, 1)
    art, errs = registry.parse_artifact(p)
    assert errs == []
    assert art is not None
    assert art.id == "evi-0001-thing"
    assert art.type == "evidence_note"


def test_line_for_field(tmp_path: Path) -> None:
    p = _make_evi(tmp_path, 1)
    art = _parse(p)
    # `id:` is line 3 (after `---` and `schema_version`).
    assert art.line_for("id") == 3
    assert art.line_for("status") == 6


# ---------------------------------------------------------------------------
# check_required_fields
# ---------------------------------------------------------------------------

def test_required_fields_all_present(tmp_path: Path) -> None:
    p = _make_evi(tmp_path, 1)
    art = _parse(p)
    assert registry.check_required_fields(art) == []


def test_required_fields_missing(tmp_path: Path) -> None:
    body = """\
---
schema_version: "0.1"
id: evi-0001-foo
type: evidence_note
title: "Missing several"
---
body
"""
    p = tmp_path / "artifacts" / "evidence_notes" / "evi-0001-foo.md"
    _write(p, body)
    art = _parse(p)
    msgs = [f.msg for f in registry.check_required_fields(art)]
    for k in ("status", "created", "updated", "owners", "inputs",
              "citations", "links"):
        assert any(k in m for m in msgs), f"missing finding for {k}"


# ---------------------------------------------------------------------------
# check_id_format
# ---------------------------------------------------------------------------

def test_id_format_valid(tmp_path: Path) -> None:
    p = _make_evi(tmp_path, 7, slug="my-test-doc")
    art = _parse(p)
    assert registry.check_id_format(art) == []


def test_id_format_bad_prefix(tmp_path: Path) -> None:
    body = """\
---
schema_version: "0.1"
id: foo-0001-bar
type: evidence_note
title: t
status: draft
created: "2026-05-10"
updated: "2026-05-10"
owners: [t]
inputs: []
citations: []
links: {}
---
"""
    p = tmp_path / "artifacts" / "evidence_notes" / "foo-0001-bar.md"
    _write(p, body)
    art = _parse(p)
    findings = registry.check_id_format(art)
    assert findings, "expected an id-format finding"
    assert any("unknown id prefix" in f.msg or "does not match" in f.msg
               for f in findings)


def test_id_format_prefix_type_mismatch(tmp_path: Path) -> None:
    body = """\
---
schema_version: "0.1"
id: ctx-0001-foo
type: evidence_note
title: t
status: draft
created: "2026-05-10"
updated: "2026-05-10"
owners: [t]
inputs: []
citations: []
links: {}
---
"""
    p = tmp_path / "artifacts" / "evidence_notes" / "ctx-0001-foo.md"
    _write(p, body)
    art = _parse(p)
    findings = registry.check_id_format(art)
    assert any("implies type" in f.msg for f in findings)


def test_id_format_run_manifest_timestamp(tmp_path: Path) -> None:
    body = """\
---
schema_version: "0.1"
id: run-20260511T120000Z-tester-test
type: run_manifest
title: t
status: completed
created: "2026-05-11"
updated: "2026-05-11"
owners: [tester]
inputs: []
citations: []
links: {}
---
"""
    p = (tmp_path / "artifacts" / "run_manifests"
         / "run-20260511T120000Z-tester-test.md")
    _write(p, body)
    art = _parse(p)
    assert registry.check_id_format(art) == []


def test_id_format_run_manifest_rejects_4digit(tmp_path: Path) -> None:
    body = """\
---
schema_version: "0.1"
id: run-0001-tester-test
type: run_manifest
title: t
status: completed
created: "2026-05-11"
updated: "2026-05-11"
owners: [tester]
inputs: []
citations: []
links: {}
---
"""
    p = tmp_path / "artifacts" / "run_manifests" / "run-0001-tester-test.md"
    _write(p, body)
    art = _parse(p)
    findings = registry.check_id_format(art)
    assert any("timestamp" in f.msg for f in findings)


# ---------------------------------------------------------------------------
# check_id_filename_consistency
# ---------------------------------------------------------------------------

def test_filename_consistency_match(tmp_path: Path) -> None:
    p = _make_evi(tmp_path, 1)
    art = _parse(p)
    assert registry.check_id_filename_consistency(art) == []


def test_filename_consistency_mismatch(tmp_path: Path) -> None:
    body = EVI_TEMPLATE.format(
        id="evi-0001-thing", status="draft", citations="[]", links="{}",
        extra="",
    )
    p = tmp_path / "artifacts" / "evidence_notes" / "evi-0001-OTHER.md"
    _write(p, body)
    art = _parse(p)
    findings = registry.check_id_filename_consistency(art)
    assert findings
    assert "filename stem" in findings[0].msg


def test_filename_consistency_decision_record(tmp_path: Path) -> None:
    body = """\
---
schema_version: "0.1"
id: dec-0042-test-decision
type: decision_record
title: t
status: open
created: "2026-05-11"
updated: "2026-05-11"
owners: [tester]
inputs: []
citations: []
links: {}
---
"""
    # Filename intentionally drops the `dec-` prefix, per ADR convention.
    p = tmp_path / "design" / "0042-test-decision.md"
    _write(p, body)
    # parse_artifact requires we point at the file; relocate REPO is not
    # needed since this check works on art.path directly.
    art = _parse(p)
    assert registry.check_id_filename_consistency(art) == []


def test_filename_consistency_decision_record_mismatch(tmp_path: Path) -> None:
    body = """\
---
schema_version: "0.1"
id: dec-0042-test-decision
type: decision_record
title: t
status: open
created: "2026-05-11"
updated: "2026-05-11"
owners: [tester]
inputs: []
citations: []
links: {}
---
"""
    p = tmp_path / "design" / "0042-WRONG-slug.md"
    _write(p, body)
    art = _parse(p)
    findings = registry.check_id_filename_consistency(art)
    assert findings
    assert "decision_record filename stem" in findings[0].msg


# ---------------------------------------------------------------------------
# check_status_allowed
# ---------------------------------------------------------------------------

def test_status_allowed_ok(tmp_path: Path) -> None:
    p = _make_evi(tmp_path, 1, status="provisional")
    art = _parse(p)
    assert registry.check_status_allowed(art) == []


def test_status_disallowed_for_type(tmp_path: Path) -> None:
    # `current` is valid for context_pack but not for evidence_note.
    p = _make_evi(tmp_path, 1, status="current")
    art = _parse(p)
    findings = registry.check_status_allowed(art)
    assert findings
    assert "not allowed" in findings[0].msg


def test_status_legacy_frozen(tmp_path: Path) -> None:
    p = _make_evi(tmp_path, 1, status="frozen")
    art = _parse(p)
    findings = registry.check_status_allowed(art)
    assert findings
    assert "legacy status" in findings[0].msg


# ---------------------------------------------------------------------------
# check_no_legacy_fields
# ---------------------------------------------------------------------------

def test_legacy_meta_bib_key_flagged(tmp_path: Path) -> None:
    extra = "meta:\n  bib_key: SomeKey1985\n"
    p = _make_evi(tmp_path, 1, extra=extra)
    art = _parse(p)
    findings = registry.check_no_legacy_fields(art)
    assert findings
    assert "meta.bib_key" in findings[0].msg


def test_legacy_meta_doi_flagged(tmp_path: Path) -> None:
    extra = "meta:\n  doi: 10.1000/foo\n"
    p = _make_evi(tmp_path, 1, extra=extra)
    art = _parse(p)
    findings = registry.check_no_legacy_fields(art)
    assert findings
    assert "meta.doi" in findings[0].msg


def test_new_external_refs_doi_not_flagged(tmp_path: Path) -> None:
    extra = "meta:\n  external_refs:\n    doi: 10.1000/foo\n"
    p = _make_evi(tmp_path, 1, extra=extra)
    art = _parse(p)
    assert registry.check_no_legacy_fields(art) == []


# ---------------------------------------------------------------------------
# check_unknown_fields (warning)
# ---------------------------------------------------------------------------

def test_unknown_top_level_field_warns(tmp_path: Path) -> None:
    extra = "wibble: yes\n"
    p = _make_evi(tmp_path, 1, extra=extra)
    art = _parse(p)
    findings = registry.check_unknown_fields(art)
    assert findings
    assert findings[0].severity == "warn"
    assert "wibble" in findings[0].msg


# ---------------------------------------------------------------------------
# check_dates
# ---------------------------------------------------------------------------

def test_dates_updated_before_created(tmp_path: Path) -> None:
    body = EVI_TEMPLATE.format(
        id="evi-0001-thing", status="draft", citations="[]", links="{}",
        extra="",
    ).replace('updated: "2026-05-10"', 'updated: "2026-05-09"')
    p = tmp_path / "artifacts" / "evidence_notes" / "evi-0001-thing.md"
    _write(p, body)
    art = _parse(p)
    findings = registry.check_dates(art, today=date(2026, 5, 11))
    assert any("before `created`" in f.msg for f in findings)


def test_dates_stale_warning(tmp_path: Path) -> None:
    body = EVI_TEMPLATE.format(
        id="evi-0001-thing", status="in_review", citations="[]", links="{}",
        extra="",
    ).replace('updated: "2026-05-10"', 'updated: "2025-01-01"')
    p = tmp_path / "artifacts" / "evidence_notes" / "evi-0001-thing.md"
    _write(p, body)
    art = _parse(p)
    findings = registry.check_dates(art, today=date(2026, 5, 11))
    assert any("stale" in f.msg for f in findings)


def test_dates_terminal_status_no_stale(tmp_path: Path) -> None:
    body = EVI_TEMPLATE.format(
        id="evi-0001-thing", status="superseded", citations="[]", links="{}",
        extra="",
    ).replace('updated: "2026-05-10"', 'updated: "2024-01-01"')
    p = tmp_path / "artifacts" / "evidence_notes" / "evi-0001-thing.md"
    _write(p, body)
    art = _parse(p)
    findings = registry.check_dates(art, today=date(2026, 5, 11))
    assert not any("stale" in f.msg for f in findings)


def test_dates_invalid_format(tmp_path: Path) -> None:
    body = EVI_TEMPLATE.format(
        id="evi-0001-thing", status="draft", citations="[]", links="{}",
        extra="",
    ).replace('updated: "2026-05-10"', 'updated: "not-a-date"')
    p = tmp_path / "artifacts" / "evidence_notes" / "evi-0001-thing.md"
    _write(p, body)
    art = _parse(p)
    findings = registry.check_dates(art)
    assert any("not a valid YYYY-MM-DD" in f.msg for f in findings)


# ---------------------------------------------------------------------------
# check_full_text_snapshot
# ---------------------------------------------------------------------------

def test_full_text_without_snapshot_warns(tmp_path: Path) -> None:
    extra = (
        "source_provenance:\n"
        "  external_sources:\n"
        "    - source_id: primary\n"
        "      locator: https://example.org/x\n"
        "      source_type: journal_article\n"
        "      access_date: \"2026-05-10\"\n"
        "      snapshot: null\n"
        "  read_records: []\n"
        "meta:\n"
        "  extraction_method: full_text\n"
    )
    p = _make_evi(tmp_path, 1, extra=extra)
    art = _parse(p)
    findings = registry.check_full_text_snapshot(art)
    assert findings
    assert findings[0].severity == "warn"


def test_full_text_with_snapshot_ok(tmp_path: Path) -> None:
    extra = (
        "source_provenance:\n"
        "  external_sources:\n"
        "    - source_id: primary\n"
        "      locator: https://example.org/x\n"
        "      source_type: journal_article\n"
        "      access_date: \"2026-05-10\"\n"
        "      snapshot: artifacts/source_pdfs/evi-0001.pdf\n"
        "  read_records: []\n"
        "meta:\n"
        "  extraction_method: full_text\n"
    )
    p = _make_evi(tmp_path, 1, extra=extra)
    art = _parse(p)
    assert registry.check_full_text_snapshot(art) == []


# ---------------------------------------------------------------------------
# check_id_uniqueness (cross-file)
# ---------------------------------------------------------------------------

def test_uniqueness_duplicate_ids(tmp_path: Path) -> None:
    p1 = _make_evi(tmp_path, 1, slug="a")
    # Force a duplicate ID by writing a second file with same id but
    # different slug suffix in filename.
    body = EVI_TEMPLATE.format(
        id="evi-0001-a", status="draft", citations="[]", links="{}", extra="",
    )
    p2 = tmp_path / "artifacts" / "evidence_notes" / "evi-0001-a-dup.md"
    _write(p2, body)
    arts = [_parse(p1), _parse(p2)]
    findings = registry.check_id_uniqueness(arts)
    assert findings
    assert any("not unique" in f.msg for f in findings)


# ---------------------------------------------------------------------------
# check_links_resolve (cross-file)
# ---------------------------------------------------------------------------

def test_links_resolve_known(tmp_path: Path) -> None:
    target = _make_evi(tmp_path, 1, slug="target")
    citing = _make_ctx(
        tmp_path, 1,
        extra="",
    )
    # Add a link reference manually.
    body = citing.read_text(encoding="utf-8").replace(
        "links: {}",
        "links:\n  evidence_notes:\n    - evi-0001-target",
    )
    citing.write_text(body, encoding="utf-8")
    arts = [_parse(target), _parse(citing)]
    assert registry.check_links_resolve(arts) == []


def test_links_resolve_unknown(tmp_path: Path) -> None:
    citing = _make_ctx(tmp_path, 1)
    body = citing.read_text(encoding="utf-8").replace(
        "links: {}",
        "links:\n  evidence_notes:\n    - evi-9999-ghost",
    )
    citing.write_text(body, encoding="utf-8")
    arts = [_parse(citing)]
    findings = registry.check_links_resolve(arts)
    assert findings
    assert "unknown id" in findings[0].msg


# ---------------------------------------------------------------------------
# check_citations_resolve_at_threshold (cross-file)
# ---------------------------------------------------------------------------

def test_citation_pre_threshold_unresolved_is_warn(tmp_path: Path) -> None:
    # Hypothesis at draft (pre-threshold) cites a non-existent evi.
    h = _make_hyp(tmp_path, 1, status="draft",
                  citations='["evi-9999-ghost"]')
    arts = [_parse(h)]
    findings = registry.check_citations_resolve_at_threshold(arts)
    assert findings
    assert all(f.severity == "warn" for f in findings)


def test_citation_at_threshold_unresolved_is_error(tmp_path: Path) -> None:
    # Hypothesis at provisional (threshold fires) cites a non-existent evi.
    h = _make_hyp(tmp_path, 1, status="provisional",
                  citations='["evi-9999-ghost"]')
    arts = [_parse(h)]
    findings = registry.check_citations_resolve_at_threshold(arts)
    assert findings
    assert any(f.severity == "error" for f in findings)


def test_citation_at_threshold_target_below_threshold_is_error(
    tmp_path: Path,
) -> None:
    # Hypothesis at provisional cites an evi at draft (below evi threshold).
    e = _make_evi(tmp_path, 1, status="draft")
    h = _make_hyp(tmp_path, 1, status="provisional",
                  citations='["evi-0001-thing"]')
    arts = [_parse(e), _parse(h)]
    findings = registry.check_citations_resolve_at_threshold(arts)
    assert findings
    assert any("at-or-above" in f.msg for f in findings)


def test_citation_at_threshold_target_at_threshold_ok(tmp_path: Path) -> None:
    e = _make_evi(tmp_path, 1, status="provisional")
    h = _make_hyp(tmp_path, 1, status="provisional",
                  citations='["evi-0001-thing"]')
    arts = [_parse(e), _parse(h)]
    assert registry.check_citations_resolve_at_threshold(arts) == []


def test_citation_at_threshold_wrong_target_type_is_error(
    tmp_path: Path,
) -> None:
    # Hyp citing another hyp: wrong target type once gate fires.
    h_target = _make_hyp(tmp_path, 1, slug="target", status="provisional")
    h_citing = _make_hyp(tmp_path, 2, slug="citing", status="provisional",
                         citations='["hyp-0001-target"]')
    arts = [_parse(h_target), _parse(h_citing)]
    findings = registry.check_citations_resolve_at_threshold(arts)
    assert any("only" in f.msg and "allowed" in f.msg for f in findings)


def test_citation_repo_file_at_threshold_warns(tmp_path: Path) -> None:
    # Citing README.md (not an artifact ID) at threshold → warn (not error).
    h = _make_hyp(tmp_path, 1, status="provisional",
                  citations='["README.md"]')
    arts = [_parse(h)]
    findings = registry.check_citations_resolve_at_threshold(arts)
    assert findings
    assert all(f.severity == "warn" for f in findings)


def test_citation_repo_file_pre_threshold_is_info(tmp_path: Path) -> None:
    h = _make_hyp(tmp_path, 1, status="draft",
                  citations='["AGENTS.md"]')
    arts = [_parse(h)]
    findings = registry.check_citations_resolve_at_threshold(arts)
    assert findings
    assert all(f.severity == "info" for f in findings)


# ---------------------------------------------------------------------------
# check_gates_not_pending
# ---------------------------------------------------------------------------

def test_gates_pending_pre_threshold_no_finding(tmp_path: Path) -> None:
    extra = "gates:\n  citation_audit: pending\n"
    p = _make_evi(tmp_path, 1, status="draft", extra=extra)
    arts = [_parse(p)]
    assert registry.check_gates_not_pending(arts) == []


def test_gates_pending_at_threshold_is_error(tmp_path: Path) -> None:
    extra = "gates:\n  citation_audit: pending\n"
    p = _make_evi(tmp_path, 1, status="provisional", extra=extra)
    arts = [_parse(p)]
    findings = registry.check_gates_not_pending(arts)
    assert findings
    assert "is `pending`" in findings[0].msg


def test_gates_cleared_at_threshold_ok(tmp_path: Path) -> None:
    extra = "gates:\n  citation_audit: passed\n"
    p = _make_evi(tmp_path, 1, status="provisional", extra=extra)
    arts = [_parse(p)]
    assert registry.check_gates_not_pending(arts) == []


# ---------------------------------------------------------------------------
# CLI: mint
# ---------------------------------------------------------------------------

def test_mint_creates_stub(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # Repoint the registry's REPO/dir constants at tmp_path.
    monkeypatch.setattr(registry, "REPO", tmp_path)
    monkeypatch.setattr(registry, "ARTIFACTS_DIR", tmp_path / "artifacts")
    monkeypatch.setattr(registry, "DESIGN_DIR", tmp_path / "design")
    monkeypatch.setattr(registry, "TYPE_DIRS", {
        k: (tmp_path / "design" if k == "decision_record"
            else tmp_path / "artifacts" / v.name)
        for k, v in registry.TYPE_DIRS.items()
    })

    args = type("A", (), {"artifact_type": "hypothesis", "slug": "first"})()
    rc = registry.cmd_mint(args)
    assert rc == 0
    minted = tmp_path / "artifacts" / "hypotheses" / "hyp-0001-first.md"
    assert minted.exists()
    art = _parse(minted)
    assert art.id == "hyp-0001-first"
    assert art.type == "hypothesis"
    assert art.status == "draft"


def test_mint_decision_record_filename_drops_prefix(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(registry, "REPO", tmp_path)
    monkeypatch.setattr(registry, "ARTIFACTS_DIR", tmp_path / "artifacts")
    monkeypatch.setattr(registry, "DESIGN_DIR", tmp_path / "design")
    monkeypatch.setattr(registry, "TYPE_DIRS", {
        k: (tmp_path / "design" if k == "decision_record"
            else tmp_path / "artifacts" / v.name)
        for k, v in registry.TYPE_DIRS.items()
    })

    args = type("A", (), {"artifact_type": "decision_record",
                          "slug": "test-adr"})()
    rc = registry.cmd_mint(args)
    assert rc == 0
    minted = tmp_path / "design" / "0001-test-adr.md"
    assert minted.exists()
    art = _parse(minted)
    assert art.id == "dec-0001-test-adr"


def test_mint_increments_sequence(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(registry, "REPO", tmp_path)
    monkeypatch.setattr(registry, "ARTIFACTS_DIR", tmp_path / "artifacts")
    monkeypatch.setattr(registry, "DESIGN_DIR", tmp_path / "design")
    monkeypatch.setattr(registry, "TYPE_DIRS", {
        k: (tmp_path / "design" if k == "decision_record"
            else tmp_path / "artifacts" / v.name)
        for k, v in registry.TYPE_DIRS.items()
    })

    # Pre-existing hyp-0007 should bump the next mint to 0008.
    _make_hyp(tmp_path, 7, slug="prior")
    args = type("A", (), {"artifact_type": "hypothesis", "slug": "next"})()
    rc = registry.cmd_mint(args)
    assert rc == 0
    assert (tmp_path / "artifacts" / "hypotheses" / "hyp-0008-next.md").exists()
