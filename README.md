# Team SafeDose — HFE Team Project 1 (`SafeDose_Final_Project`)

**Course:** Human Factors Engineering in Medical Device Design  
**Instructor:** Prof. Yasser M. Kadah | **TA:** Ghaidaa Eldeeb  
**Team Name:** SafeDose (6 Members) | **Brief:** Version 2.0 (100 Marks)  
**Setup Date:** 2026-12-02

---

## What This Folder Contains

| File / Folder | Purpose |
|---|---|
| [`GITHUB_WORKFLOW_GUIDE.md`](file:///c:/Users/Lap%20Market/Desktop/human%20factor1/SafeDose_Final_Project/GITHUB_WORKFLOW_GUIDE.md) | **Direct-to-`main` GitHub Rules** — single-owner file ownership, `git pull --rebase` habit, and GitHub Actions auto-build (`.github/workflows/build_deliverables.yml`). |
| [`scripts/build_all_deliverables.py`](file:///c:/Users/Lap%20Market/Desktop/human%20factor1/SafeDose_Final_Project/scripts/build_all_deliverables.py) | Compiles modular `.md` sections into master `*_COMPILED.md` deliverables (`D2`, `D3`, `D4`, `D7`, `D8`, `D9`), rebuilds all 4 `.xlsx` workbooks from `D5/csv_sources/*.csv`, and checks `[TODO]` progress. |
| [`00_MASTER_PROJECT_PLAN.md`](file:///c:/Users/Lap%20Market/Desktop/human%20factor1/SafeDose_Final_Project/00_MASTER_PROJECT_PLAN.md) | Complete blueprint covering all 128 brief requirements, 9 deliverables, mark breakdown, task dependencies, accelerated recovery sprints, ID rules, design reviews, and Appendix E final check. |
| [`00_SHARED_AGENT_SYSTEM_RULES.md`](file:///c:/Users/Lap%20Market/Desktop/human%20factor1/SafeDose_Final_Project/00_SHARED_AGENT_SYSTEM_RULES.md) | **Universal AI Agent Guardrails** — EVERY member must attach/paste this alongside their personal `AGENT_INSTRUCTIONS_*.md`. Locks in R0 v1.1 scales, ISO 14971 vocabulary, Chapter 0 principles, anti-fabrication rules, and Oral Defense quizzes. |
| [`04_Reference_Documents_Index.md`](file:///c:/Users/Lap%20Market/Desktop/human%20factor1/SafeDose_Final_Project/04_Reference_Documents_Index.md) | Exact section map to the Project Brief, Document 2 (K3 IFU), Document 3 (F200 IFU), Module 3 Exhibits `X1–X12`, and Section 12 openFDA/MAUDE endpoints. |
| `01_Shared_Foundation_R0_and_Search_Protocol/` | Forensic audit of `last task` ([`R0_Audit_and_Review_Report.md`](file:///c:/Users/Lap%20Market/Desktop/human%20factor1/SafeDose_Final_Project/01_Shared_Foundation_R0_and_Search_Protocol/R0_Audit_and_Review_Report.md)), finalized 5-page [`R0_Risk_Management_Plan_v1.1_FINAL.pdf`](file:///c:/Users/Lap%20Market/Desktop/human%20factor1/SafeDose_Final_Project/01_Shared_Foundation_R0_and_Search_Protocol/R0_Risk_Management_Plan_v1.1_FINAL.pdf) (+ `.html`, `.tex`), [`stamp_r0_signatures.py`](file:///c:/Users/Lap%20Market/Desktop/human%20factor1/SafeDose_Final_Project/01_Shared_Foundation_R0_and_Search_Protocol/stamp_r0_signatures.py), untampered v1.0 archive, and [`SP1_Shared_Search_Protocol_TEMPLATE.md`](file:///c:/Users/Lap%20Market/Desktop/human%20factor1/SafeDose_Final_Project/01_Shared_Foundation_R0_and_Search_Protocol/SP1_Shared_Search_Protocol_TEMPLATE.md). |
| `02_Team_Members/` | **6 named member folders** (`R1_Mohamed_Badawy...` through `R6_Nada_Mostafa...`). Inside each: `ROLE_AND_TASKS_*.md` + `AGENT_INSTRUCTIONS_*.md` pointing directly to that member's exact template files inside `D1`–`D9`. |
| `03_Deliverables_Assembly/` | Subfolders **`D1` through `D9`** containing **pre-scaffolded modular member templates** (`sections/`, `csv_sources/`, `Fault_Trees/`, `Workflow_and_Boundary_Diagrams/`, `Cross_Reviews/`, `Design_Reviews/`, `Individual_Reflections/`, `slides_sections/`) plus compiled outputs. |

---

## Immediate 48-Hour Launch Checklist (Do This First!)

Because Interim Report 1 (14 Nov 2026) showed **4.2% progress** with Module 1 overdue and SP.1 unfrozen, follow these 4 immediate steps in order:

1. **All 6 Members Review & Sign `R0 v1.1` (Today — 30 min total):**
   - Read [`R0_Risk_Management_Plan_v1.1_FINAL.pdf`](file:///c:/Users/Lap%20Market/Desktop/human%20factor1/SafeDose_Final_Project/01_Shared_Foundation_R0_and_Search_Protocol/R0_Risk_Management_Plan_v1.1_FINAL.pdf) (strictly **5 pages**).
   - Score R5's 3 quick calibration scenarios (Thermometer, BP Monitor, Bed-rail Alarm in `Archive_v1.0_and_Role_Reviews/R5_R0_FMEA_Review (2).tex` Sec. 9) and verify team scores align within $\le 2$ points. Log the result in Weekly Team Log #1.
   - Once each member personally confirms, run `stamp_r0_signatures.py` with everyone's personal dates to produce the read-only `R0_Risk_Management_Plan_v1.1_SIGNED.pdf` inside `01_Shared_Foundation_R0_and_Search_Protocol/` and `03_Deliverables_Assembly/D1_R0_and_Search_Protocol/`.
2. **R1 (Mohamed) & R6 (Nada) Freeze `SP.1` (Within 24 hours):**
   - Complete [`SP1_Shared_Search_Protocol_TEMPLATE.md`](file:///c:/Users/Lap%20Market/Desktop/human%20factor1/SafeDose_Final_Project/01_Shared_Foundation_R0_and_Search_Protocol/SP1_Shared_Search_Protocol_TEMPLATE.md), get R3 (Ziad) and R2 (Rowida) peer sign-off, mark FROZEN with date. **No F2 or PCA-6 database queries count until SP.1 is frozen!**
3. **Start Parallel Entry Tasks Across All 3 Modules Immediately:**
   - **R1 (Mohamed):** Launch `K1` (K3 users/environments/boundary diagram/FUS critique) AND `F2` real searches (once SP.1 freezes).
   - **R2 (Rowida):** Launch `K2` (home vs hospital priorities, $\ge 16$ violations, 8-step staircase on all 47 IFU items, D6 audit).
   - **R3 (Ziad):** Finalize `R0` signing + begin mapping `K3` hazard evidence sources (D7, Doc 2, lit).
   - **R4 (Aya):** Launch `F1 Part 1` (F200 use spec, $\ge 12$-step workflow, structured role interviews) & `PCA-2` (once PCA-1 draft lands).
   - **R5 (Menna):** Launch `PCA-1` (independent from K1/K2! Morphine arithmetic, ISO chain, timeline, inconsistencies, X8 loss) AND start HTA structure for `K5`.
   - **R6 (Nada):** Start `Weekly Team Log` & `Contribution Log`, co-freeze `SP.1`, launch `F1 Part 2` (F200 8-principle audit + `R01+` reqs), and prepare `D5` traceability sheets.

---

## Six Non-Negotiable Rules for Every Member & Their AI Agent

1. **Your Own Engineering Reasoning (Brief §15):** Never ask an AI agent to blindly invent hazard lists, scores, or critiques and submit them unverified. Use your agent to structure, cross-check against Documents 2/3 & Exhibits X1–X12, compute algebra, and **quiz you orally**. You *will* be asked to re-derive calculations and defend tasks you did *not* lead!
2. **Zero Fabricated Evidence (Brief §14.4 & §15):** NEVER invent MAUDE report numbers, FDA recalls, F1.3 user interviews, or F6 usability trial results. Real `FRN` / `MEA` records in F2 and PCA-6 must actually exist and be retrievable by Prof. Kadah / TA Ghaidaa.
3. **Strict ID & Naming Discipline:** Keep roles (`R1–R6`) distinct from Module 2 requirements (`R01, R02...`). Write all outputs **directly into your assigned pre-named template files in `03_Deliverables_Assembly/D1..D9`** and push straight to `main` (edit `.csv` files in `D5/csv_sources/` rather than `.xlsx` directly—GitHub Actions or R6 rebuilds compiled files automatically!).
4. **R0 First, No Post-Hoc Criteria Changes:** R0 `v1.1` defines the exact brief Appendix A scales (`< 10^-6`..`>= 10^-3` per use; `< 10^-4`..`>= 10^-1` per user-yr) and `S >= 9` design-control override.
5. **Baseline Faithfulness (F200):** Never silently "fix" the F200 baseline prototype (`F5`/`F6`)—it must reflect Document 3 SW 1.4 flaws accurately.
6. **Always Write the AI Disclosure Paragraph:** Every final deliverable report (M1, M2 Integrated, M3) requires a concise, honest 1-paragraph AI-use disclosure statement.
