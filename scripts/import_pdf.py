#!/usr/bin/env python3
"""
import_pdf.py — manual import of an externally-downloaded PDF into the corpus.

Use this when fetch_pdf.py's browser-driven flow can't be used (no UCB
CalNet, no LBL VPN access to the right publisher, paywall too aggressive,
on-campus-only resource that you grabbed in person, ResearchGate / arXiv
preprint in lieu of the publisher version, etc.). You download the PDF
however works for you; this script does the corpus integration:

- Copies (or moves) the PDF to `artifacts/source_pdfs/<evi-id>.pdf`
- Updates the evidence_note's source_provenance.snapshot field
- Bumps `updated:` to today
- Appends the same `## Local PDF acquired (<date>)` body section that
  fetch_pdf.py would, flagging the note for verifier re-read

Usage:
    source .venv/bin/activate
    python scripts/import_pdf.py <evi-id> <path-to-pdf> [--move]

Examples:
    python scripts/import_pdf.py evi-0002 ~/Downloads/yc5004.pdf
    python scripts/import_pdf.py evi-0002 ~/Downloads/yc5004.pdf --move

Default behavior is COPY (leaves your original in ~/Downloads/). Pass
--move to move instead. Existing PDFs at the target path will not be
overwritten without confirmation.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

# Reuse fetch_pdf.py's helpers (they live next to this script).
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_pdf import REPO, PDF_DIR, find_evi_file, update_evidence_note  # noqa: E402


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Import an externally-downloaded PDF into the corpus and update "
            "the evidence_note frontmatter."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python scripts/import_pdf.py evi-0002 ~/Downloads/yc5004.pdf\n"
            "  python scripts/import_pdf.py evi-0002 ~/Downloads/yc5004.pdf --move"
        ),
    )
    parser.add_argument("evi_id", help="Evidence-note ID, e.g. evi-0002")
    parser.add_argument(
        "pdf_paths",
        nargs="+",
        help=(
            "One or more paths to downloaded PDFs. Multiple paths trigger the "
            "multi-part layout: artifacts/source_pdfs/<evi-id>/pt01.pdf … ptNN.pdf "
            "(in the order given). Use this for textbooks served chapter-by-chapter."
        ),
    )
    parser.add_argument(
        "--move",
        action="store_true",
        help="Move the source PDFs rather than copying (default: copy).",
    )
    args = parser.parse_args()

    sources = []
    for raw in args.pdf_paths:
        src = Path(raw).expanduser().resolve()
        if not src.exists():
            sys.exit(f"PDF not found: {src}")
        if not src.is_file():
            sys.exit(f"Not a file: {src}")
        if src.suffix.lower() != ".pdf":
            ans = input(
                f"Warning: {src.name} does not have a .pdf extension. Continue? [y/N] "
            ).strip().lower()
            if ans != "y":
                sys.exit("Aborted.")
        sources.append(src)

    evi_path = find_evi_file(args.evi_id)
    print(f"Target evidence_note: {evi_path.relative_to(REPO)}")

    PDF_DIR.mkdir(parents=True, exist_ok=True)

    op = (lambda s, d: shutil.move(str(s), d)) if args.move else shutil.copy2
    op_label = "moved" if args.move else "copied"

    if len(sources) == 1:
        target = PDF_DIR / f"{args.evi_id}.pdf"
        if target.exists():
            ans = input(
                f"{target.relative_to(REPO)} already exists. Overwrite? [y/N] "
            ).strip().lower()
            if ans != "y":
                sys.exit("Aborted.")
        op(sources[0], target)
        print(f"  {op_label}: {sources[0]} -> {target.relative_to(REPO)}")
        snapshot = target
    else:
        # Multi-part layout: artifacts/source_pdfs/<evi-id>/ptNN.pdf
        multi_dir = PDF_DIR / args.evi_id
        if multi_dir.exists() and any(multi_dir.iterdir()):
            ans = input(
                f"{multi_dir.relative_to(REPO)}/ already contains files. Replace? [y/N] "
            ).strip().lower()
            if ans != "y":
                sys.exit("Aborted.")
            for f in multi_dir.iterdir():
                if f.is_file():
                    f.unlink()
        # Also remove a single-file form if it lingers from a prior import
        single = PDF_DIR / f"{args.evi_id}.pdf"
        if single.exists():
            single.unlink()
        multi_dir.mkdir(exist_ok=True)
        for i, src in enumerate(sources, start=1):
            dst = multi_dir / f"pt{i:02d}.pdf"
            op(src, dst)
            print(f"  {op_label} (part {i}): {src.name} -> {dst.relative_to(REPO)}")
        snapshot = multi_dir

    update_evidence_note(evi_path, snapshot)
    print(
        f"\nDone. {args.evi_id} snapshot now points to "
        f"{snapshot.relative_to(REPO)}{'/' if snapshot.is_dir() else ''} and the "
        f"artifact frontmatter has been updated."
    )


if __name__ == "__main__":
    main()
