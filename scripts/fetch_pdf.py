#!/usr/bin/env python3
"""
fetch_pdf.py — open an evidence_note's DOI/URL in a controlled Chromium
session whose downloads land in `artifacts/source_pdfs/`, capture the
downloaded PDF, rename it to `<evi-id>.pdf`, and update the evidence_note
artifact's `source_provenance.snapshot` field.

Why this exists:
- Many bond-valence sources are paywalled but available to LBL via
  publisher portals + VPN. Agents can't authenticate; a human at the
  terminal must do the actual download.
- We want the PDF to land at a predictable path in the corpus, named to
  match the evidence_note ID, with the artifact's frontmatter updated to
  reflect that local snapshot exists.
- Playwright's persistent_context lets us set the downloads directory
  per session AND persist cookies across runs, so LBL/publisher logins
  survive between fetches. A bare `open <url>` in the default browser
  can do neither cleanly.

Usage:
    source .venv/bin/activate
    python scripts/fetch_pdf.py <evi-id>

Example:
    source .venv/bin/activate
    python scripts/fetch_pdf.py evi-0005

One-time setup (uses Homebrew Python 3.13; system python3 is CommandLineTools 3.9 which is past EOL):
    /opt/homebrew/bin/python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    playwright install chromium

The first run will open a fresh Chromium with no logins. Log into LBL
VPN/library proxy and the publisher in that browser; cookies persist in
`.chrome_pdf_session/` (gitignored) for subsequent runs.

This tool requires a human at the terminal. Do not invoke from
autonomous batch agent runs — it will block on user interaction.
"""

from __future__ import annotations

import argparse
import json
import sys
import re
import datetime
from pathlib import Path
from typing import List, Optional
from urllib.parse import quote, urlparse


# Library proxy URL templates with optional prelogin step. UC Berkeley uses
# EZproxy; the documented proxy format is
# https://libproxy.berkeley.edu/login?qurl=<encoded-target-url>
# (source: https://www.lib.berkeley.edu/help/proxy-server). The qurl-only
# entry sometimes doesn't trigger the CAS redirect cleanly when the script's
# Chromium session has no prior CalNet cookie, so we navigate to CalNet
# first (https://auth.berkeley.edu/cas/login), wait for the user to sign in,
# then navigate to the proxied article. The CalNet session cookie persists
# in .chrome_pdf_session/ so subsequent runs skip the prelogin (just press
# Enter immediately when prompted).
#
# LBL doesn't have subscriptions to all the publishers we care about
# (e.g., IUCr); UCB does, and LBL staff with CalNet IDs have remote UCB
# library access via the EZproxy. Use --via berkeley when LBL fails.
PROXY_URL_TEMPLATES = {
    "berkeley": {
        "url": "https://libproxy.berkeley.edu/login?qurl={url}",
        # Bare https://auth.berkeley.edu/cas/login fails with
        # "Authorization Failed - You attempted authentication without
        # specifying the target application" because CAS requires a
        # service= parameter naming the post-login redirect target.
        # The libproxy menu page is a valid auth target — visiting it
        # while unauthenticated redirects to CAS with the right service
        # param, the user signs in with CalNet, and the libproxy session
        # cookie is established. Subsequent navigation to the proxied
        # article URL then "just works".
        "prelogin": "https://libproxy.berkeley.edu/menu",
        "prelogin_label": "CalNet (via libproxy menu)",
    },
}

REPO = Path(__file__).resolve().parent.parent
EVI_DIR = REPO / "artifacts" / "evidence_notes"
PDF_DIR = REPO / "artifacts" / "source_pdfs"
PROFILE_DIR = REPO / ".chrome_pdf_session"
PUBLISHER_STRATEGIES_PATH = REPO / ".access" / "publisher_strategies.json"


def find_evi_file(evi_id: str) -> Path:
    matches = sorted(EVI_DIR.glob(f"{evi_id}-*.md"))
    if not matches:
        sys.exit(f"No evidence_note matching {evi_id} in {EVI_DIR}")
    if len(matches) > 1:
        sys.exit(f"Multiple files match {evi_id}: {[m.name for m in matches]}")
    return matches[0]


def extract_url(evi_path: Path) -> Optional[str]:
    """Extract a navigable URL from the evidence_note. Prefer external_refs.doi
    > external_refs.url > external_refs.arxiv > source_provenance.locator."""
    text = evi_path.read_text()

    # Find the external_refs sub-block: lines indented 4 spaces directly under
    # `  external_refs:` at meta-indent level.
    er_match = re.search(
        r"^  external_refs:\n((?:    [^\n]+\n)+)", text, re.MULTILINE
    )
    if er_match:
        block = er_match.group(1)
        for key in ("doi", "url", "arxiv"):
            m = re.search(rf'^    {key}:\s*"?([^"\n]+)"?\s*$', block, re.MULTILINE)
            if m:
                val = m.group(1).strip().strip('"')
                if val and val.lower() != "null":
                    if key == "doi":
                        return f"https://doi.org/{val}"
                    if key == "arxiv":
                        return f"https://arxiv.org/abs/{val}"
                    return val

    # Fall back to source_provenance.external_sources[].locator
    loc_match = re.search(
        r'^      locator:\s*"?([^"\n]+)"?\s*$', text, re.MULTILINE
    )
    if loc_match:
        loc = loc_match.group(1).strip().strip('"')
        if loc.startswith("http"):
            return loc
        if loc.startswith("10."):
            return f"https://doi.org/{loc}"
        # bib_key:Foo style — not a URL; return None so caller can prompt
    return None


def parse_publisher_key(url: str) -> str:
    """Extract a stable lookup key from a URL. Prefer DOI prefix (e.g.
    `10.1107` for IUCr DOIs); fall back to lowercased hostname for
    non-DOI links."""
    p = urlparse(url)
    host = (p.hostname or "").lower()
    if host == "doi.org":
        path = p.path.lstrip("/").split("/", 1)
        if path and path[0].startswith("10."):
            return path[0]
    return host


def lookup_strategy(url: str):
    """Return (strategy_name, info_dict_or_None, lookup_key) for a URL.
    Reads .access/publisher_strategies.json. The strategy name is one of
    'direct', or any key in PROXY_URL_TEMPLATES (currently 'berkeley').
    info_dict is the publisher record (with 'publisher', 'reason', and
    optional 'usage' counts) when found, else None."""
    if not PUBLISHER_STRATEGIES_PATH.exists():
        return "direct", None, parse_publisher_key(url)
    cfg = json.loads(PUBLISHER_STRATEGIES_PATH.read_text())
    key = parse_publisher_key(url)
    info = cfg.get("publishers", {}).get(key)
    default = cfg.get("default_strategy", "direct")
    if info:
        return info.get("strategy", default), info, key
    return default, None, key


def format_usage(info: Optional[dict]) -> List[str]:
    """Format the usage block of a publisher record into display lines.
    Returns [] if there's no usage info to show — caller should print a
    'never tried' hint in that case."""
    if not info:
        return []
    usage = info.get("usage") or {}
    if not usage:
        return []
    lines = []
    for strat, stats in usage.items():
        n = stats.get("success_count", 0)
        last = stats.get("last_success")
        last_evi = stats.get("last_evi_id")
        suffix = ""
        if last:
            suffix = f" (last: {last}"
            if last_evi:
                suffix += f", {last_evi}"
            suffix += ")"
        lines.append(f"{strat}: {n} success{'es' if n != 1 else ''}{suffix}")
    return lines


def record_success(url: str, strategy: str, evi_id: str):
    """Increment the success counter for (publisher_key, strategy) in
    publisher_strategies.json. Creates a new publisher entry if the
    lookup key isn't yet recorded. Returns (publisher_record, was_new).

    Conservative policy: NEVER auto-change a publisher's recorded
    `strategy` field on subsequent successes — only update counts. This
    avoids one-off successes flipping a defensible default. To re-pin
    a publisher's default, edit the JSON manually."""
    if not PUBLISHER_STRATEGIES_PATH.parent.exists():
        PUBLISHER_STRATEGIES_PATH.parent.mkdir(parents=True)

    if PUBLISHER_STRATEGIES_PATH.exists():
        cfg = json.loads(PUBLISHER_STRATEGIES_PATH.read_text())
    else:
        cfg = {"default_strategy": "direct", "publishers": {}}

    key = parse_publisher_key(url)
    pubs = cfg.setdefault("publishers", {})
    was_new = key not in pubs
    rec = pubs.setdefault(key, {"strategy": strategy})

    usage = rec.setdefault("usage", {})
    stats = usage.setdefault(strategy, {"success_count": 0})
    stats["success_count"] = stats.get("success_count", 0) + 1
    stats["last_success"] = datetime.date.today().isoformat()
    stats["last_evi_id"] = evi_id

    PUBLISHER_STRATEGIES_PATH.write_text(json.dumps(cfg, indent=2) + "\n")
    return rec, was_new


def apply_proxy(url: str, via: Optional[str]):
    """Wrap the target URL in a library proxy URL when --via was specified.
    Returns (proxied_url, prelogin_url_or_None, prelogin_label_or_None).
    With via=None, returns (url, None, None) unchanged."""
    if not via:
        return url, None, None
    cfg = PROXY_URL_TEMPLATES.get(via)
    if not cfg:
        sys.exit(
            f"Unknown --via target: {via!r}. "
            f"Known: {list(PROXY_URL_TEMPLATES)}"
        )
    return (
        cfg["url"].format(url=quote(url, safe="")),
        cfg.get("prelogin"),
        cfg.get("prelogin_label"),
    )


def ensure_pdf_external_download_pref(profile_dir: Path) -> None:
    """Patch Chrome's Preferences in the persistent profile so PDFs always
    trigger a real download instead of rendering in Chrome's built-in PDF
    viewer. Without this, IUCr / many other publishers serve
    Content-Type: application/pdf, Chrome renders inline, and the user's
    "Save" click goes through Chrome's internal save path that does NOT
    fire Playwright's download event — so save_as() never runs and the
    UUID staging file gets garbage-collected on context close."""
    default_dir = profile_dir / "Default"
    default_dir.mkdir(parents=True, exist_ok=True)
    prefs_path = default_dir / "Preferences"

    prefs = {}
    if prefs_path.exists():
        try:
            prefs = json.loads(prefs_path.read_text())
        except json.JSONDecodeError:
            print(
                f"  warning: existing Preferences at {prefs_path} is not "
                "valid JSON; replacing with a minimal one."
            )
            prefs = {}

    prefs.setdefault("plugins", {})["always_open_pdf_externally"] = True
    prefs_path.write_text(json.dumps(prefs))


def fetch_with_browser(
    url: str,
    evi_id: str,
    prelogin_url: Optional[str] = None,
    prelogin_label: Optional[str] = None,
) -> Optional[Path]:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit(
            "playwright not installed. One-time setup:\n"
            "    pip install playwright\n"
            "    playwright install chromium"
        )

    PDF_DIR.mkdir(parents=True, exist_ok=True)
    PROFILE_DIR.mkdir(exist_ok=True)
    ensure_pdf_external_download_pref(PROFILE_DIR)
    target = PDF_DIR / f"{evi_id}.pdf"

    if target.exists():
        ans = input(f"{target.name} already exists. Overwrite? [y/N] ").strip().lower()
        if ans != "y":
            sys.exit("Aborted.")

    saved: List[Path] = []
    pre_existing_files = set(PDF_DIR.iterdir())

    with sync_playwright() as p:
        # channel="chrome" launches the user's installed Google Chrome rather
        # than Playwright's bundled Chromium / Chrome Headless Shell. Cloudflare
        # and other bot-detection systems fingerprint the headless-shell build
        # and the automation markers in stock Chromium; real Chrome avoids that.
        # The custom user_data_dir keeps this an isolated profile so the user's
        # normal Chrome data is untouched, while persisting LBL/publisher
        # cookies across runs.
        ctx = p.chromium.launch_persistent_context(
            str(PROFILE_DIR),
            channel="chrome",
            headless=False,
            accept_downloads=True,
            downloads_path=str(PDF_DIR),
            args=[
                "--no-first-run",
                # Removes navigator.webdriver === true, the most-checked
                # automation fingerprint. Cloudflare Turnstile reads this and
                # loops the challenge if it's true.
                "--disable-blink-features=AutomationControlled",
            ],
            # Default Playwright launches Chrome with --enable-automation,
            # which (a) shows the "Chrome is being controlled by automated
            # test software" infobar and (b) is itself a fingerprint Cloudflare
            # picks up. Suppressing it removes both.
            ignore_default_args=["--enable-automation"],
        )

        def handle_download(download):
            # If the user downloads a supplemental as well, save with -supp suffix
            base = target if not saved else PDF_DIR / f"{evi_id}-supp{len(saved)}.pdf"
            download.save_as(str(base))
            saved.append(base)
            print(f"  saved: {base.relative_to(REPO)}")

        # Bind to the context, not the page — many publishers (IUCr, Wiley,
        # Springer, etc.) open the PDF in a new tab via target="_blank", which
        # creates a new page object whose download events page.on(...) on the
        # original page would miss.
        ctx.on("download", handle_download)
        page = ctx.new_page()

        if prelogin_url:
            label = prelogin_label or "the proxy auth"
            try:
                page.goto(prelogin_url, wait_until="domcontentloaded", timeout=30000)
            except Exception as e:
                print(f"Prelogin navigation warning (continuing anyway): {e}")
            print(f"\n{label} login page opened: {prelogin_url}")
            print(
                f"If prompted, sign in with your {label} credentials. "
                f"Cookies persist for next time so you can press Enter "
                f"immediately on subsequent runs.\n"
                f"Press Enter when authenticated (or already signed in) "
                f"to navigate to the article."
            )
            try:
                input()
            except (EOFError, KeyboardInterrupt):
                pass

        try:
            page.goto(url, wait_until="domcontentloaded", timeout=30000)
        except Exception as e:
            print(f"Navigation warning (continuing anyway): {e}")

        print(f"\nBrowser opened to: {url}")
        print(f"Downloads will land at: {target.relative_to(REPO)}")
        print(
            "Click the publisher's download button. "
            "Cookies persist in .chrome_pdf_session/ for next time.\n"
            "Press Enter here when the download is complete (or close the "
            "browser to abort)."
        )
        try:
            input()
        except (EOFError, KeyboardInterrupt):
            pass

        # Filesystem fallback (defense in depth): some publishers serve
        # PDFs that bypass Playwright's download event entirely (Chrome's
        # internal Save-from-PDF-viewer path is the main offender; the
        # always_open_pdf_externally pref usually prevents this, but
        # belt-and-suspenders). Any new file in PDF_DIR that wasn't
        # claimed via save_as is renamed here BEFORE ctx.close() — which
        # is when Playwright garbage-collects unclaimed download UUIDs.
        post_existing_files = set(PDF_DIR.iterdir())
        unclaimed = sorted(
            (f for f in post_existing_files - pre_existing_files
             if f.is_file() and f not in saved),
            key=lambda f: f.stat().st_mtime,
        )
        # Decide naming layout based on total captured count (claimed + unclaimed).
        total = len(saved) + len(unclaimed)
        if total > 1:
            # Multi-part: move everything into artifacts/source_pdfs/<evi-id>/
            multi_dir = PDF_DIR / evi_id
            multi_dir.mkdir(exist_ok=True)
            all_files = sorted(
                saved + unclaimed,
                key=lambda f: f.stat().st_mtime,
            )
            saved.clear()
            for i, f in enumerate(all_files, start=1):
                new_name = multi_dir / f"pt{i:02d}.pdf"
                if new_name.exists():
                    new_name.unlink()
                f.rename(new_name)
                saved.append(new_name)
                print(f"  saved (part {i}): {new_name.relative_to(REPO)}")
        else:
            for f in unclaimed:
                if f.name.startswith(evi_id) and f.suffix.lower() == ".pdf":
                    saved.append(f)
                    continue
                new_name = target
                f.rename(new_name)
                saved.append(new_name)
                print(f"  saved (filesystem fallback): {new_name.relative_to(REPO)}")

        ctx.close()

    if not saved:
        return None
    # Multi-part case: all saved files share parent (artifacts/source_pdfs/<evi-id>/)
    if len(saved) > 1 and saved[0].parent != PDF_DIR:
        return saved[0].parent
    return saved[0]


def update_evidence_note(evi_path: Path, pdf_path: Path) -> None:
    """Update the evidence_note frontmatter to reflect the local PDF:
    - Set source_provenance.external_sources[0].snapshot to the relative path
    - Bump updated: to today
    - Append a body section noting the PDF is available for verifier re-read
    """
    text = evi_path.read_text()
    is_dir = pdf_path.is_dir()
    rel_path = str(pdf_path.relative_to(REPO)) + ("/" if is_dir else "")
    today = datetime.date.today().isoformat()

    # Update updated: field (handles both quoted and unquoted forms)
    new_text, n = re.subn(
        r'^(updated:\s*)("?)([^"\n]*)\2',
        f'\\1"{today}"',
        text,
        count=1,
        flags=re.MULTILINE,
    )
    if n:
        text = new_text

    # Update or insert snapshot field. The snapshot lives inside
    # source_provenance.external_sources[0] at 6-space indent.
    if re.search(r"^      snapshot:", text, re.MULTILINE):
        text = re.sub(
            r"^(      snapshot:)\s*.*$",
            f"\\1 {rel_path}",
            text,
            count=1,
            flags=re.MULTILINE,
        )
    else:
        # Try to insert just after the first source_provenance.external_sources
        # access_date line, which all alpha-emitted notes carry.
        text, n = re.subn(
            r"^(      access_date:[^\n]*\n)",
            f"\\1      snapshot: {rel_path}\n",
            text,
            count=1,
            flags=re.MULTILINE,
        )
        if not n:
            print(
                "  warning: could not find a place to insert snapshot field; "
                "frontmatter not updated. PDF is at "
                f"{pdf_path.relative_to(REPO)} — please add manually."
            )

    # Append body note if not already present
    note_header = f"## Local PDF acquired ({today})"
    if note_header not in text:
        if is_dir:
            n_parts = sum(1 for _ in pdf_path.glob("pt*.pdf"))
            note_body = (
                f"{n_parts} part PDF(s) available in directory `{rel_path}` "
                f"(`pt01.pdf` - `pt{n_parts:02d}.pdf`). Multiple parts indicate "
                f"the publisher served the source as separate files (often "
                f"chapter-by-chapter for textbooks). Part ordering follows "
                f"download order; verify against the source's table of "
                f"contents before citing."
            )
        else:
            note_body = f"PDF available at `{rel_path}`."
        note = (
            f"\n\n{note_header}\n\n"
            f"{note_body} The verifier should re-read this "
            f"source, update `meta.extraction_method` to `full_text`, and "
            f"refine the supported factual claims with specific page or "
            f"section anchors. Status may then advance per the standard "
            f"audit lifecycle.\n"
        )
        text = text.rstrip() + note + "\n"

    evi_path.write_text(text)
    print(f"  updated: {evi_path.name} (snapshot, updated date, body note)")


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Fetch a PDF for an evidence_note via a controlled Chromium "
            "session and update the artifact frontmatter."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python scripts/fetch_pdf.py evi-0001\n"
            "  python scripts/fetch_pdf.py evi-0002 --via berkeley\n\n"
            "Use --via berkeley for resources LBL doesn't subscribe to "
            "(e.g., IUCr) — LBL staff have UC Berkeley library access via\n"
            "the LBL/UC relationship; CalNet auth is required on first use."
        ),
    )
    parser.add_argument("evi_id", help="Evidence-note ID, e.g. evi-0001")
    parser.add_argument(
        "--via",
        choices=["direct"] + sorted(PROXY_URL_TEMPLATES),
        default=None,
        help=(
            "Force a specific access strategy. Omit to auto-select via "
            ".access/publisher_strategies.json (DOI-prefix or hostname "
            "lookup). 'direct' = no proxy (works for open access OR when on "
            "LBNL IP / VPN); 'berkeley' = UCB libproxy + CalNet."
        ),
    )
    args = parser.parse_args()

    evi_path = find_evi_file(args.evi_id)
    print(f"Target evidence_note: {evi_path.relative_to(REPO)}")

    raw_url = extract_url(evi_path)
    if not raw_url:
        sys.exit(
            f"No DOI/URL/arxiv found in {evi_path.name}. "
            "Add one to meta.external_refs (or to source_provenance.external_sources[].locator) "
            "and re-run."
        )
    print(f"Resolved URL: {raw_url}")

    # Determine which strategy to use: explicit --via wins; otherwise look
    # up the publisher in .access/publisher_strategies.json.
    if args.via is not None:
        chosen = args.via
        source = "explicit --via"
        info = None
        key = parse_publisher_key(raw_url)
    else:
        chosen, info, key = lookup_strategy(raw_url)
        source = "auto" + (f" (matched {key!r})" if info else f" (no match for {key!r}; using default)")

    print(f"Strategy: {chosen} ({source})")
    if info:
        print(f"  publisher: {info.get('publisher', '?')}")
        print(f"  reason:    {info.get('reason', '')}")
        usage_lines = format_usage(info)
        if usage_lines:
            print(f"  usage:")
            for line in usage_lines:
                print(f"    {line}")
        else:
            print(f"  usage:     (no recorded successes yet — curated entry)")
        print(f"  override with: --via direct  (or --via berkeley, etc.)")

    # 'direct' means no proxy; pass via=None into apply_proxy.
    proxy_via = None if chosen == "direct" else chosen
    url, prelogin_url, prelogin_label = apply_proxy(raw_url, proxy_via)
    if proxy_via:
        print(f"Routing via {proxy_via} library proxy:\n  {url}")
        if prelogin_url:
            print(f"Prelogin: will open {prelogin_label} ({prelogin_url}) first.")

    pdf_path = fetch_with_browser(
        url, args.evi_id,
        prelogin_url=prelogin_url, prelogin_label=prelogin_label,
    )
    if pdf_path is None or not pdf_path.exists():
        sys.exit("No PDF downloaded. Aborting.")

    update_evidence_note(evi_path, pdf_path)
    print(
        f"\nDone. {args.evi_id} now has a local PDF at "
        f"{pdf_path.relative_to(REPO)} and the artifact frontmatter has been updated."
    )

    # Auto-learning: record this success in publisher_strategies.json so
    # future fetches see the count grow. Conservative — does not flip
    # the recorded `strategy` field (manual edit required for that).
    try:
        rec, was_new = record_success(raw_url, chosen, args.evi_id)
        new_count = (
            rec.get("usage", {}).get(chosen, {}).get("success_count", 0)
        )
        publisher_key = parse_publisher_key(raw_url)
        if was_new:
            print(
                f"\nLearned: new publisher key {publisher_key!r} → "
                f"{chosen} (success #{new_count}). Edit "
                f".access/publisher_strategies.json to add 'publisher' "
                f"and 'reason' fields for context. With one success, "
                f"this is a one-off — pattern stabilizes after a few "
                f"more successful fetches from the same publisher."
            )
        else:
            print(
                f"\nLearned: {chosen} success #{new_count} for "
                f"{publisher_key!r} (recorded strategy unchanged; "
                f"edit JSON manually to flip)."
            )
    except Exception as e:
        print(f"  (warning: failed to record success: {e})")


if __name__ == "__main__":
    main()
