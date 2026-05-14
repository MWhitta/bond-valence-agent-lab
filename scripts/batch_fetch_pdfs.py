#!/usr/bin/env python3
"""
batch_fetch_pdfs.py — fetch PDFs for many evidence_notes in one browser
session. Reuses fetch_pdf.py's helpers (URL extraction, strategy lookup,
download capture, artifact update, success recording).

Why this exists:
- One browser context across the whole batch keeps the warm session for
  CalNet, publishers, Cloudflare. The user signs in once for berkeley
  papers, not per paper.
- Strategies are grouped: all `berkeley` fetches go through one CalNet
  prelogin; all `direct` fetches just navigate.
- The user only does the per-paper click-download-Enter step. Everything
  else (rename, frontmatter update, counter tick) happens automatically.

Selection (combinable):
- Positional evi-ids:        explicit list
- --no-snapshot              only evi-ids without a local PDF yet
- --doi-prefix PREFIX        only DOIs starting with this prefix (e.g. 10.1107)
- --status STATUS            only artifacts at this status (draft|in_review|provisional)
- --via VIA                  filter to a specific recommended strategy
- --dry-run                  print the plan and exit; don't open browser

Per-paper interactive controls (at the Enter prompt):
- (Enter)                    capture downloads, update artifact, move to next
- s + Enter                  skip this paper without updating
- q + Enter                  quit batch immediately

Usage:
    source .venv/bin/activate
    python scripts/batch_fetch_pdfs.py evi-0003 evi-0007 evi-0008
    python scripts/batch_fetch_pdfs.py --no-snapshot --doi-prefix 10.1107
    python scripts/batch_fetch_pdfs.py --no-snapshot --dry-run
    python scripts/batch_fetch_pdfs.py --status in_review
"""

from __future__ import annotations

import argparse
import re
import sys
import time
from pathlib import Path
from typing import List, Optional

# Reuse fetch_pdf.py's helpers.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_pdf import (  # noqa: E402
    REPO,
    EVI_DIR,
    PDF_DIR,
    PROFILE_DIR,
    apply_proxy,
    ensure_pdf_external_download_pref,
    extract_url,
    find_evi_file,
    lookup_strategy,
    parse_publisher_key,
    record_success,
    update_evidence_note,
)


def all_evi_ids() -> List[str]:
    """Every evi-NNNN-* artifact id in the corpus, sorted."""
    ids = []
    for p in EVI_DIR.glob("evi-*.md"):
        m = re.match(r"^(evi-\d+)-", p.name)
        if m:
            ids.append(m.group(1))
    return sorted(ids)


def get_status(evi_path: Path) -> Optional[str]:
    """Read the `status:` field from frontmatter."""
    text = evi_path.read_text()
    m = re.search(r'^status:\s*"?([^"\n]+)"?\s*$', text, re.MULTILINE)
    return m.group(1).strip() if m else None


def has_local_pdf(evi_id: str) -> bool:
    return (PDF_DIR / f"{evi_id}.pdf").exists()


def build_plan(args) -> List[dict]:
    """Resolve args into an ordered list of fetch tasks."""
    if args.evi_ids:
        candidates = list(args.evi_ids)
    else:
        candidates = all_evi_ids()

    plan = []
    for evi_id in candidates:
        try:
            evi_path = find_evi_file(evi_id)
        except SystemExit:
            print(f"  skip {evi_id}: not found")
            continue

        if args.no_snapshot and has_local_pdf(evi_id):
            continue
        if args.status:
            actual = get_status(evi_path)
            if actual != args.status:
                continue

        url = extract_url(evi_path)
        if not url:
            print(f"  skip {evi_id}: no DOI/URL in artifact")
            continue

        if args.via:
            strategy = args.via
            info = None
            key = parse_publisher_key(url)
        else:
            strategy, info, key = lookup_strategy(url)

        if args.doi_prefix and key != args.doi_prefix:
            continue

        plan.append({
            "evi_id": evi_id,
            "evi_path": evi_path,
            "raw_url": url,
            "strategy": strategy,
            "publisher": (info or {}).get("publisher", "?"),
            "key": key,
        })

    return plan


def print_plan(plan: List[dict]) -> None:
    if not plan:
        print("No fetches planned. Adjust filters and try again.")
        return

    by_strategy = {}
    for item in plan:
        by_strategy.setdefault(item["strategy"], []).append(item)

    print(f"\nPlan: {len(plan)} fetch(es) across {len(by_strategy)} strateg(ies):\n")
    for strategy in sorted(by_strategy):
        items = by_strategy[strategy]
        print(f"  [{strategy}] {len(items)} paper(s):")
        for item in items:
            print(
                f"    {item['evi_id']:14}  key={item['key']:14}  "
                f"{item['publisher'][:50]}"
            )
        print()


def fetch_one_in_batch(
    page,
    item: dict,
    proxy_via: Optional[str],
) -> Optional[Path]:
    """Navigate to a paper's URL inside an existing browser page, wait for
    the user to download, capture+rename via filesystem snapshot, update
    the artifact, record the success. Returns the captured PDF path or
    None on skip/abort."""
    evi_id = item["evi_id"]
    target = PDF_DIR / f"{evi_id}.pdf"

    if target.exists():
        ans = input(f"  {evi_id}: PDF already exists. Overwrite? [y/N/s=skip] ").strip().lower()
        if ans == "s":
            return None
        if ans != "y":
            return None

    pre_files = set(PDF_DIR.iterdir())
    url, _, _ = apply_proxy(item["raw_url"], proxy_via)

    print(f"\n[{evi_id}] {item['publisher']}")
    print(f"  navigating to: {url}")
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
    except Exception as e:
        print(f"  navigation warning (continuing): {e}")

    print(
        f"  → click the publisher's PDF link, then press Enter "
        f"(s=skip, q=quit batch)."
    )
    try:
        cmd = input("  ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        cmd = "q"

    if cmd == "q":
        raise KeyboardInterrupt("user quit batch")
    if cmd == "s":
        print(f"  ⊘ skipped {evi_id}")
        return None

    # Brief pause to let any in-flight write complete before we snapshot.
    time.sleep(0.5)

    post_files = set(PDF_DIR.iterdir())
    new_files = sorted(
        (f for f in post_files - pre_files if f.is_file()),
        key=lambda f: f.stat().st_mtime,
    )

    if not new_files:
        print(f"  ⚠ no new PDF detected for {evi_id}; skipping.")
        return None

    # Naming policy:
    #   1 file  → artifacts/source_pdfs/<evi-id>.pdf
    #   N files → artifacts/source_pdfs/<evi-id>/pt01.pdf … ptNN.pdf
    # The N-file case is common for textbooks served as individual chapters
    # (e.g., OUP IUCr book, Springer reference works). Files are ordered by
    # mtime (= download order); the verifier should confirm chapter order
    # before citing.
    if len(new_files) == 1:
        only = new_files[0]
        if only.name != f"{evi_id}.pdf":
            if target.exists():
                target.unlink()
            only.rename(target)
            print(f"  ✓ saved: {target.relative_to(REPO)}")
        else:
            print(f"  ✓ saved (download event fired): {only.relative_to(REPO)}")
        snapshot_for_artifact = target
    else:
        # Multi-part: subdirectory layout
        if target.exists():
            target.unlink()  # remove single-file form if it lingers from a prior run
        multi_dir = PDF_DIR / evi_id
        multi_dir.mkdir(exist_ok=True)
        for i, f in enumerate(new_files, start=1):
            new_name = multi_dir / f"pt{i:02d}.pdf"
            if new_name.exists():
                new_name.unlink()
            f.rename(new_name)
        print(f"  ✓ saved {len(new_files)} parts to: {multi_dir.relative_to(REPO)}/")
        for f in sorted(multi_dir.iterdir()):
            print(f"      {f.name}")
        snapshot_for_artifact = multi_dir

    update_evidence_note(item["evi_path"], snapshot_for_artifact)

    try:
        rec, was_new = record_success(item["raw_url"], item["strategy"], evi_id)
        n = rec.get("usage", {}).get(item["strategy"], {}).get("success_count", 0)
        marker = " (new publisher)" if was_new else ""
        print(f"  ↑ {item['strategy']} success #{n} for {item['key']!r}{marker}")
    except Exception as e:
        print(f"  ⚠ failed to record success: {e}")

    return target


def main():
    parser = argparse.ArgumentParser(
        description="Batch-fetch PDFs for many evidence_notes in one browser session.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__.split("Usage:", 1)[-1],
    )
    parser.add_argument("evi_ids", nargs="*", help="Specific evi-ids to fetch.")
    parser.add_argument("--no-snapshot", action="store_true",
                        help="Only include evi-ids without a local PDF.")
    parser.add_argument("--doi-prefix", default=None,
                        help="Only DOIs with this prefix, e.g. 10.1107.")
    parser.add_argument("--status", default=None,
                        help="Only artifacts at this status (draft, in_review, provisional, …).")
    parser.add_argument("--via", choices=["direct", "berkeley"], default=None,
                        help="Force strategy for the whole batch.")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print the plan and exit.")
    args = parser.parse_args()

    if not args.evi_ids and not (args.no_snapshot or args.doi_prefix or args.status):
        parser.error(
            "Specify evi-ids positionally, or pass at least one filter "
            "(--no-snapshot, --doi-prefix, --status)."
        )

    plan = build_plan(args)
    print_plan(plan)
    if args.dry_run or not plan:
        return

    confirm = input(f"Proceed with {len(plan)} fetch(es)? [Y/n] ").strip().lower()
    if confirm and confirm != "y":
        print("Aborted.")
        return

    PDF_DIR.mkdir(parents=True, exist_ok=True)
    PROFILE_DIR.mkdir(exist_ok=True)
    ensure_pdf_external_download_pref(PROFILE_DIR)

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit(
            "playwright not installed. Run: pip install -r requirements.txt && "
            "playwright install chromium"
        )

    # Group fetches by strategy so prelogin happens once per strategy.
    grouped = {}
    for item in plan:
        grouped.setdefault(item["strategy"], []).append(item)

    captured = 0
    skipped = 0

    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            str(PROFILE_DIR),
            channel="chrome",
            headless=False,
            accept_downloads=True,
            downloads_path=str(PDF_DIR),
            args=[
                "--no-first-run",
                "--disable-blink-features=AutomationControlled",
            ],
            ignore_default_args=["--enable-automation"],
        )

        # Defensively claim downloads via the event handler too — most
        # work is done by the filesystem-snapshot fallback in
        # fetch_one_in_batch, but if save_as fires it skips a rename.
        ctx.on("download", lambda d: None)  # accept the event, let file land in PDF_DIR

        try:
            for strategy in sorted(grouped):
                items = grouped[strategy]
                proxy_via = None if strategy == "direct" else strategy

                # Prelogin (only when proxy_via is set)
                if proxy_via:
                    _, prelogin_url, prelogin_label = apply_proxy(
                        "https://example.com", proxy_via
                    )
                    if prelogin_url:
                        page = ctx.new_page()
                        try:
                            page.goto(prelogin_url, wait_until="domcontentloaded", timeout=30000)
                        except Exception as e:
                            print(f"prelogin navigation warning: {e}")
                        print(
                            f"\n=== {strategy} prelogin ===\n"
                            f"If prompted, sign in to {prelogin_label}.\n"
                            f"Cookies persist; on subsequent batches just press Enter.\n"
                            f"Press Enter when authenticated (or already signed in) "
                            f"to begin the {strategy} batch."
                        )
                        try:
                            input()
                        except (EOFError, KeyboardInterrupt):
                            print("Aborted at prelogin.")
                            return
                        page.close()

                print(f"\n=== {strategy} batch: {len(items)} paper(s) ===")
                for i, item in enumerate(items, start=1):
                    print(f"\n--- [{i}/{len(items)}] in {strategy} group ---")
                    page = ctx.new_page()
                    try:
                        result = fetch_one_in_batch(page, item, proxy_via)
                        if result:
                            captured += 1
                        else:
                            skipped += 1
                    except KeyboardInterrupt:
                        print(f"\n⊗ User quit batch.")
                        page.close()
                        raise
                    finally:
                        try:
                            page.close()
                        except Exception:
                            pass
        except KeyboardInterrupt:
            pass
        finally:
            ctx.close()

    print(f"\n=== Batch complete: {captured} captured, {skipped} skipped, "
          f"{len(plan) - captured - skipped} unprocessed ===")


if __name__ == "__main__":
    main()
