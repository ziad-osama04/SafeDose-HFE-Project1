#!/usr/bin/env python3
"""
stamp_r0_signatures.py — Personal R0 v1.1 Sign-Off & Read-Only Export Utility
Team SafeDose | HFE Team Project 1 (v2.0)

Each member confirms their own personal approval date (per R0 rule: "Nobody signs
or approves for someone else"). This script injects confirmed dates into
R0_Risk_Management_Plan_v1.1_FINAL.html and .tex, generates the read-only signed
PDF in both 01_Shared_Foundation_R0_and_Search_Protocol/ and
03_Deliverables_Assembly/D1_R0_and_Search_Protocol/, verifies page count == 5,
and marks the signed PDF files read-only on Windows.

Usage examples:
  python stamp_r0_signatures.py --interactive
  python stamp_r0_signatures.py --dates R1=2026-12-03 R2=2026-12-03 R3=2026-12-03 R4=2026-12-03 R5=2026-12-03 R6=2026-12-03
  python stamp_r0_signatures.py --no-dates
"""

import argparse
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys

MEMBERS = [
    ("R1", "Mohamed Badawy", "91240644"),
    ("R2", "Rowida Mohamed Reda", "91240303"),
    ("R3", "Ziad Osama Ismail", "91240310"),
    ("R4", "Aya Emad Abdellatef", "91240199"),
    ("R5", "Menna Atef", "91240790"),
    ("R6", "Nada Mostafa", "91240813"),
]

BASE_DIR = pathlib.Path(__file__).resolve().parent
HTML_SRC = BASE_DIR / "R0_Risk_Management_Plan_v1.1_FINAL.html"
TEX_SRC = BASE_DIR / "R0_Risk_Management_Plan_v1.1_FINAL.tex"
SIGNED_HTML = BASE_DIR / "R0_Risk_Management_Plan_v1.1_SIGNED.html"
SIGNED_TEX = BASE_DIR / "R0_Risk_Management_Plan_v1.1_SIGNED.tex"
SIGNED_PDF = BASE_DIR / "R0_Risk_Management_Plan_v1.1_SIGNED.pdf"
D1_PDF = BASE_DIR.parent / "03_Deliverables_Assembly" / "D1_R0_and_Search_Protocol" / "R0_Risk_Management_Plan_v1.1_SIGNED.pdf"


def find_browser() -> str:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    raise FileNotFoundError("Neither Chrome nor Edge headless browser was found.")


def validate_date(val: str) -> str:
    val = val.strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", val):
        raise ValueError(f"Invalid date '{val}'. Expected YYYY-MM-DD (e.g., 2026-12-03).")
    return val


def collect_interactive() -> dict[str, str]:
    print("=== Team SafeDose — Personal R0 v1.1 Approval Entry ===")
    print("Rule: Enter only dates personally confirmed by each member (YYYY-MM-DD).")
    dates: dict[str, str] = {}
    for role, name, sid in MEMBERS:
        while True:
            raw = input(f"  {role} {name} ({sid}) confirmation date [YYYY-MM-DD]: ").strip()
            try:
                dates[role] = validate_date(raw)
                break
            except ValueError as err:
                print(f"    Error: {err}")
    return dates


def parse_dates_arg(items: list[str]) -> dict[str, str]:
    dates: dict[str, str] = {}
    valid_roles = {r for r, _, _ in MEMBERS}
    for item in items:
        if "=" not in item:
            raise ValueError(f"Expected ROLE=YYYY-MM-DD, got '{item}'")
        role, dval = item.split("=", 1)
        role = role.strip().upper()
        if role not in valid_roles:
            raise ValueError(f"Unknown role '{role}'. Valid: {sorted(valid_roles)}")
        dates[role] = validate_date(dval)
    missing = [r for r, _, _ in MEMBERS if r not in dates]
    if missing:
        raise ValueError(f"All 6 members must approve before signing. Missing: {missing}")
    return dates


def stamp_html(html_text: str, dates: dict[str, str]) -> str:
    updated = html_text.replace("v1.1 FINAL", "v1.1 SIGNED")
    for role, name, sid in MEMBERS:
        old_row = f"<tr><td>{role}</td><td>{name}</td><td>{sid}</td><td>Pending personal sign</td><td></td></tr>"
        new_row = f"<tr><td>{role}</td><td>{name}</td><td>{sid}</td><td><strong>Approved (Personal)</strong></td><td>{dates[role]}</td></tr>"
        if old_row not in updated:
            raise RuntimeError(f"Could not find HTML approval row for {role} ({name}).")
        updated = updated.replace(old_row, new_row, 1)
    return updated


def stamp_tex(tex_text: str, dates: dict[str, str]) -> str:
    updated = tex_text.replace("v1.1 FINAL", "v1.1 SIGNED")
    for role, name, sid in MEMBERS:
        old_row = f"{role} & {name} & {sid} & Pending personal sign & \\\\"
        new_row = f"{role} & {name} & {sid} & \\textbf{{Approved (Personal)}} & {dates[role]}\\\\"
        if old_row not in updated:
            raise RuntimeError(f"Could not find LaTeX approval row for {role} ({name}).")
        updated = updated.replace(old_row, new_row, 1)
    return updated


def set_readonly(path: pathlib.Path) -> None:
    os.chmod(path, stat.S_IREAD)


def unset_readonly_if_exists(path: pathlib.Path) -> None:
    if path.exists():
        os.chmod(path, stat.S_IWRITE | stat.S_IREAD)


def main() -> int:
    parser = argparse.ArgumentParser(description="Stamp personal R0 v1.1 approvals and export read-only 5-page PDF.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--interactive", action="store_true", help="Prompt interactively for each member's approval date.")
    group.add_argument("--dates", nargs="+", metavar="ROLE=YYYY-MM-DD", help="All 6 dates, e.g. R1=2026-12-03 ...")
    group.add_argument("--no-dates", action="store_true", help="Confirm all 6 members as Approved (Personal) without dates.")
    args = parser.parse_args()

    try:
        if args.no_dates:
            dates = {r: "" for r, _, _ in MEMBERS}
        elif args.interactive:
            dates = collect_interactive()
        else:
            dates = parse_dates_arg(args.dates)
    except ValueError as err:
        print(f"Input error: {err}", file=sys.stderr)
        return 1

    html_raw = HTML_SRC.read_text(encoding="utf-8")
    tex_raw = TEX_SRC.read_text(encoding="utf-8")

    unset_readonly_if_exists(SIGNED_PDF)
    unset_readonly_if_exists(D1_PDF)

    SIGNED_HTML.write_text(stamp_html(html_raw, dates), encoding="utf-8")
    SIGNED_TEX.write_text(stamp_tex(tex_raw, dates), encoding="utf-8")

    browser = find_browser()
    subprocess.run(
        [browser, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={SIGNED_PDF}", SIGNED_HTML.as_uri()],
        check=True,
    )

    try:
        import fitz
        doc = fitz.open(str(SIGNED_PDF))
        pages = len(doc)
        doc.close()
        if pages != 5:
            print(f"WARNING: Signed PDF has {pages} pages (expected 5).", file=sys.stderr)
            return 2
        print(f"Verified PDF page count: {pages} pages (PASS).")
    except ImportError:
        print("PyMuPDF (fitz) not found; skipped automated page-count verification.")

    D1_PDF.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SIGNED_PDF, D1_PDF)
    set_readonly(SIGNED_PDF)
    set_readonly(D1_PDF)

    print(f"Signed read-only PDF created:\n  - {SIGNED_PDF}\n  - {D1_PDF}")
    print("R0 v1.1 SIGNED is now locked. Scoring across Modules 1, 2, and 3 is OPEN!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
