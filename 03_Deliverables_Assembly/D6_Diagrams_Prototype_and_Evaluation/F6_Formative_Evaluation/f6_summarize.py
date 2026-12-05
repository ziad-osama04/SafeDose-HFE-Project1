#!/usr/bin/env python3
"""F6 summary helper (R5 Menna). Reads the REAL observation log and prints the
per-task table for D4 section F6.1-F6.5. It invents nothing: blank rows are
reported as 'not run'. Pilot-01 is excluded.

Usage:  python3 f6_summarize.py path/to/M2_06_F6_Evaluation_Log_R5_Menna.csv

Fill the CSV like this:
  Outcome = Success / Assisted / Fail
  Safety Error? = Y or N
  Close Call / Recovery = free text (non-empty = a close call happened)
  Time (sec) = number
  Assistance / IFU Lookup = number of lookups first (e.g. "2 - Sec B")
  Ease / Confidence (1-5) = "4/5"  (ease/confidence)
"""
import csv, re, sys, statistics as st

path = sys.argv[1] if len(sys.argv) > 1 else "M2_06_F6_Evaluation_Log_R5_Menna.csv"
rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
K = {k.split(" (")[0].split("?")[0].strip(): k for k in rows[0].keys()}
g = lambda r, name: (r[K[name]] or "").strip()

def num(x):
    m = re.search(r"-?\d+(\.\d+)?", x or "")
    return float(m.group()) if m else None

data = [r for r in rows if "PILOT" not in g(r, "Participant ID").upper()
        and g(r, "Outcome")]
tot = sum(1 for r in rows if "PILOT" not in g(r, "Participant ID").upper())
print(f"Scored trials filled: {len(data)} of {tot} (72 expected)\n")

def cell(rs, f):
    return f(rs) if rs else "not run"

print("| Task | Cond | n | success / safety err / assisted+fail (sum=n) [close call] | time median (range) s | ease / confidence mean | IFU lookups |")
print("|---|---|---|---|---|---|---|")
wbc = []
for t in range(1, 7):
    for cond in ("Baseline", "Redesign"):
        rs = [r for r in data if g(r, "Task ID & Variant").startswith(f"T{t} ") and g(r, "Condition") == cond]
        if not rs:
            print(f"| T{t} | {cond} | 0 | not run | not run | not run | not run |"); continue
        succ = sum(g(r, "Outcome").lower() == "success" for r in rs)
        se = sum(g(r, "Outcome").lower() == "fail" and g(r, "Safety Error").upper().startswith("Y") for r in rs)
        other_fail = len(rs) - succ - se
        cc = sum(bool(g(r, "Close Call / Recovery")) for r in rs)
        ts = [num(g(r, "Time")) for r in rs if num(g(r, "Time")) is not None]
        ec = [g(r, "Ease / Confidence").replace(" ", "").split("/") for r in rs]
        ea = [num(x[0]) for x in ec if len(x) == 2 and num(x[0]) is not None]
        co = [num(x[1]) for x in ec if len(x) == 2 and num(x[1]) is not None]
        lk = [num(g(r, "Assistance / IFU Lookup")) or 0 for r in rs]
        tm = f"{st.median(ts):.0f} ({min(ts):.0f}-{max(ts):.0f})" if ts else "n/a"
        print(f"| T{t} | {cond} | {len(rs)} | {succ} / {se} / {other_fail} ({succ + se + other_fail}) [{cc}] | {tm} | "
              f"{(sum(ea)/len(ea)):.1f} / {(sum(co)/len(co)):.1f} | {int(sum(lk))} |"
              if ea and co else f"| T{t} | {cond} | {len(rs)} | {succ} / {se} / {other_fail} ({succ + se + other_fail}) [{cc}] | {tm} | n/a | {int(sum(lk))} |")
        for r, x in zip(rs, ec):
            bad = g(r, "Outcome").lower() != "success" or g(r, "Safety Error").upper().startswith("Y")
            if bad and len(x) == 2 and (num(x[1]) or 0) >= 4:
                wbc.append(g(r, "Trial ID"))
print("\nWrong-but-confident trials (error/fail with confidence >= 4):", ", ".join(wbc) or "none observed")
print("\nReminder: report counts, not percentages; no statistical or clinical claim; AC1-AC5 need the observer notes.")
