# GitHub Direct-to-`main` Workflow Guide — Team SafeDose

This repository uses a **Direct-to-`main` Single-Owner File Architecture**: every team member pushes commits **directly to `main`** because every deliverable section, CSV register, diagram, **individual cross-review (`26` single-owner files)**, reflection, and slide section lives in its own member-named file.

---

## 1. Repository URL & Teammate Clone Setup

- **Official Repository:** `https://github.com/ziad-osama04/SafeDose-HFE-Project1.git`

### For Teammates Joining the Repo (One-Time Setup):
*(First ensure Ziad added your GitHub username under **Settings $\to$ Collaborators**.)*
```bash
git clone https://github.com/ziad-osama04/SafeDose-HFE-Project1.git
cd SafeDose-HFE-Project1
```

### Initial Push Reference (Already Executed on Initial Upload):
```bash
git init
git branch -M main
git add .
git commit -m "chore: initialize Team SafeDose direct-to-main modular D1-D9 project"
git remote add origin https://github.com/ziad-osama04/SafeDose-HFE-Project1.git
git push -u origin main
```

### Enable Automatic GitHub Actions Rebuild (1-Time Setting — 10 Seconds!)
1. On GitHub, open your repo $\to$ **Settings** $\to$ **Actions** $\to$ **General**.
2. Under **Workflow permissions**, select **Read and write permissions** $\to$ click **Save**.
3. Now whenever *any* teammate pushes `.md`, `.csv`, `.mmd`, or `.html` edits to `main`, `.github/workflows/build_deliverables.yml` automatically runs `python scripts/build_all_deliverables.py` and commits updated `*_COMPILED.md` and `D5/*.xlsx` files cleanly with `[skip ci]`. *(Fallback: if Actions are not enabled, only **R6 Nada** runs and commits `build_all_deliverables.py` outputs at the end of each sprint.)*

---

## 2. The 5-Step Direct-to-`main` Habit for Every Member

Follow this exact sequence every time you work so you never hit a merge conflict:

```bash
# 1. Always pull latest changes (including GitHub Actions rebuilds!) before editing
git pull --rebase origin main

# 2. Edit ONLY your own assigned .md / .csv / .mmd / .html files in 03_Deliverables_Assembly/
#    (Check your ROLE_AND_TASKS_*.md for your exact file list!)

# 3. Stage ONLY your own edited files (NEVER stage .xlsx or *_COMPILED.md!)
git add 03_Deliverables_Assembly/D2_.../your_file.md 03_Deliverables_Assembly/D5_Editable_Registers/csv_sources/your_file.csv

# 4. Commit with your role prefix
git commit -m "R1: complete K1 user profiles and boundary diagram"

# 5. Rebase onto any teammate push that happened while you worked, then push!
git pull --rebase origin main
git push origin main
```

---

## 3. Three Golden Rules for Conflict-Free Direct-to-`main`

1. **NEVER Commit `.xlsx` or `*_COMPILED.md` Manually:**
   - Binary `.xlsx` files cannot be auto-merged by Git. Edit **only** your single-owner UTF-8 `.csv` files in `D5_Editable_Registers/csv_sources/` (keeping Row 1 headers untouched!) and your modular `.md`/`.mmd`/`.html` files.
   - If you run `python scripts/build_all_deliverables.py` locally to inspect your `.xlsx` preview or check your `[TODO]` count, run `git checkout -- 03_Deliverables_Assembly/D5_Editable_Registers/*.xlsx 03_Deliverables_Assembly/*/*_COMPILED.md` before `git add`, letting GitHub Actions (or R6) update the compiled binaries cleanly on `main`.
2. **Edit ONLY Your Own Files:**
   - All **26 Cross-Reviews** (`D8/Cross_Reviews/`), all report sections (`D2`, `D3`, `D4`, `D7`), all `25` CSVs (except `Shared_01`), all `6` reflections, and all `6` slide sections are strictly **single-owner**.
3. **Coordinate Before Touching the Few Team-Wide Files:**
   - Announce in the group chat before editing:
     - `D1_02_SP1_Shared_Search_Protocol_R1_Mohamed_R6_Nada.md` & `Shared_01_Protocol_Summary...csv` (**R1 & R6**)
     - `D8/Weekly_Logs/Week01..04_Team_Log.md` & `D8/Design_Reviews/DR1..DR4*.md` (**R6 edits; teammates confirm**)
     - `D6/F200_Prototype_v1_Baseline/index.html` & `v2_Redesigned/index.html` (**R5 coordinates**)
     - `01_Shared_Foundation.../stamp_r0_signatures.py` (**R3 runs after all 6 confirm**)

---

## 4. Accidental Binary Conflict Recovery (Just in Case)

If someone accidentally committed an `.xlsx` or `*_COMPILED.md` locally before pulling:
```bash
git checkout --theirs 03_Deliverables_Assembly/D5_Editable_Registers/*.xlsx
git checkout --theirs 03_Deliverables_Assembly/*/*_COMPILED.md
git pull --rebase origin main
python scripts/build_all_deliverables.py
```
