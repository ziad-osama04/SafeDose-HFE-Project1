# Role & Tasks Guide — R6: Nada Mostafa (`91240813`)

**Role Title:** Risk Control and Risk-File Coordinator  
**GitHub Workflow:** Direct-to-`main` (`git pull --rebase` before edit & push; see `GITHUB_WORKFLOW_GUIDE.md`)  
**Folder:** `02_Team_Members/R6_Nada_Mostafa_Risk_Control_and_Risk_File_Coordinator/`  
**Marks Directly Led:** **~15.5+ Marks Directly + Master Coordination Across All 3 Modules & Integration** (`SP.1` co-lead, `K6` = 3, `K7 Coord.` = 1, `F1 Part 2` [Audit/Reqs] + `M2 Traceability`, `F7 Coord.` = 4, `PCA-6` = 2, `PCA-7 Coord.` = 2, `Integration Sec. 11 Coord.` = 4) + Whole-Team shares + Individual (`Oral Defense` 4, `Reflection/Coop` 4).

---

## 0. Your Exact Owned Files Inside the 9 Deliverables (`D1`–`D9`)

> **GitHub Zero-Conflict Rule:** Write ALL outputs directly into the pre-created template files below and push straight to `main` (`git pull --rebase origin main`). GitHub Actions automatically rebuilds all `*_COMPILED.md` reports and all 4 `.xlsx` workbooks on push to `main` (run `python scripts/build_all_deliverables.py` manually as coordinator only if Actions are disabled)!

| Deliverable | Exact File Path You Own & Edit (`03_Deliverables_Assembly/...`) | Contents / Purpose |
|---|---|---|
| **D1** | `D1_R0_and_Search_Protocol/D1_02_SP1_Shared_Search_Protocol_R1_Mohamed_R6_Nada.md` | Co-lead `SP.1` protocol (freeze w/ R1 before searching) |
| **D2 (M1)** | `D2_Module1_KestrelDose_K3/sections/00_M1_Cover_and_Executive_Summary_R6_Nada.md`<br>`D2_Module1_KestrelDose_K3/sections/06_K6_Risk_Control_Residual_Risk_Benefit_Risk_R6_Nada.md`<br>`D2_Module1_KestrelDose_K3/sections/07_K7_Design_Review_Board_Memo_All_Coord_R6_Nada.md` | M1 Cover/Exec, `K6` (`K6.1–K6.7`), & `K7` 2-p DRB Memo |
| **D3 (M3)** | `D3_Module3_Northgate_PCA500/sections/00_M3_Cover_and_Executive_Summary_R6_Nada.md`<br>`D3_Module3_Northgate_PCA500/sections/06_PCA6_Post_Market_Database_Study_R6_Nada.md`<br>`D3_Module3_Northgate_PCA500/sections/07_PCA7_Memo1_Westbrook_PSC_All_Coord_R6_Nada.md`<br>`D3_Module3_Northgate_PCA500/sections/08_PCA7_Memo2_Northgate_Medical_All_Coord_R6_Nada.md` | M3 Cover/Exec, `PCA-6` study + unsubmitted MedWatch/NCMDR, & `PCA-7` Dual Memos |
| **D4 (M2 & Int)** | `D4_Module2_FormaFlow_F200_and_Integration/sections/00_M2_Cover_and_Executive_Recommendation_R6_Nada.md`<br>`D4_Module2_FormaFlow_F200_and_Integration/sections/02_F1b_Eight_Principle_Audit_and_Requirements_R6_Nada.md`<br>`D4_Module2_FormaFlow_F200_and_Integration/sections/09_F7_Lifecycle_Change_and_Final_Recommendation_All_Coord_R6_Nada.md`<br>`D4_Module2_FormaFlow_F200_and_Integration/sections/10_INT_What_Each_Case_Teaches_The_Others_All_Coord_R6_Nada.md` | M2 Cover/Exec, `F1 Part 2` (audit & `R01+`), `F7` Change Card, & 3-p **Section 11 Integration** |
| **D5 (CSVs)** | `D5_Editable_Registers/csv_sources/Shared_01_Protocol_Summary_R1_Mohamed_R6_Nada.csv`<br>`D5_Editable_Registers/csv_sources/Shared_03_Search_Log_PCA6_R6_Nada.csv`<br>`D5_Editable_Registers/csv_sources/Shared_05_Evidence_Register_PCA6_R6_Nada.csv` *(Use IDs `E21+`!)*<br>`D5_Editable_Registers/csv_sources/M1_05_K6_Risk_Controls_and_ReEst_R6_Nada.csv`<br>`D5_Editable_Registers/csv_sources/M1_06_M1_Traceability_Matrix_R6_Nada.csv`<br>`D5_Editable_Registers/csv_sources/M2_01_F1_Principle_Audit_and_Reqs_R6_Nada.csv`<br>`D5_Editable_Registers/csv_sources/M2_07_F7_Change_Card_Updates_R6_Nada.csv`<br>`D5_Editable_Registers/csv_sources/M2_08_M2_Master_Traceability_Matrix_R6_Nada.csv`<br>`D5_Editable_Registers/csv_sources/M3_05_PCA6_MAUDE_and_openFDA_R6_Nada.csv`<br>`D5_Editable_Registers/csv_sources/M3_06_M3_Traceability_Matrix_R6_Nada.csv` | Shared PCA-6 logs (`E21+`), M1 controls + traceability, M2 reqs + F7 + 13-col Master Traceability Matrix, M3 openFDA + traceability |
| **D8 (Gov & Refl)** | `D8_Governance_Logs_Reviews_Reflections/Contribution_Log_R6_Nada.md`<br>`D8_Governance_Logs_Reviews_Reflections/Appendix_E_Checklist_R6_Nada.md`<br>`D8_Governance_Logs_Reviews_Reflections/Weekly_Logs/Week01..04_Team_Log.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M1_K2_PrincipleAudit_Rev_R6_Nada.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M2_F1a_SpecWorkflow_Rev_R6_Nada.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M2_F5_F6_PrototypeEval_Rev_R6_Nada.md`<br>`D8_Governance_Logs_Reviews_Reflections/Individual_Reflections/Reflection_R6_Nada_Mostafa.md` | Governance logs, App. E final audit, your 3 assigned peer reviews, & your 250–350w reflection |
| **D9 (Slides)** | `D9_Presentation_and_Oral_Defense/slides_sections/S06_R6_Nada_Controls_Integration.md` | Your 2m 45s closing slides & speaker notes |

---

## 1. Your Exact Responsibility Summary

| Task | Scope & Module | Marks | Depends On | Your Peer Reviewer(s) | Exact Target File(s) |
|---|---|---|---|---|---|
| **R0 (Sign-Off)** | Verify governance/verification/feedback rules in `R0 v1.1`, score calibration scenarios, sign personally | Shared (4) | Nothing (Day 1) | Whole team | `01_Shared_Foundation.../stamp_r0_signatures.py` |
| **SP.1** *(co-lead w/ R1)* | Shared Search Protocol & Shared Evidence Register for F2 + PCA-6 | Gate (0) | `R0` scope | **R3 (Ziad)** & **R2 (Rowida)** | `D1/D1_02_SP1...md` & `D5/csv_sources/Shared_01,03,05*.csv` |
| **Task K6** (`K6.1–K6.7`) | Module 1 (K3): Controls for all K3–K5 risks, 6 mandatory redesigns, verification + new risk each, re-estimate `TE-K1`, 2 single-faults, safety vs reliability, 1-p benefit-risk | **3** | `K2, K3, K4, K5` | **R2 (Rowida)** | `D2/sections/06_K6...md` & `D5/csv_sources/M1_05,06*.csv` |
| **Task K7** *(Coord.)* | Module 1 (K3): Coordinate 2-page DRB Recommendation Memo + top 5 changes + M1 Short Design Review | **1** *(Team)* | `K1–K6` | Whole team | `D2/sections/07_K7...md` |
| **Task F1 Part 2 & M2 Matrix** | Module 2 (F200): `F1.4` 8-principle audit, `F1.5` $\ge 5$ prioritized reqs (`R01+`) w/ 2 trade-offs + **Master Traceability Matrix (App. D, 13 fields)** | Part of **5** | `R0`, `F1a–F6` | **R4 (Aya)** & **R2 (Rowida)** | `D4/sections/02_F1b...md` & `D5/csv_sources/M2_01,08*.csv` |
| **Task PCA-6** (`PCA-6.1–6.5`) | Module 3 (PCA-500): $\ge 8$ real MAUDE `MEA` reports + 2nd DB, openFDA `MEA` counts chart, $\ge 4$ limitations, 1 published rec vs `PCA-7`, **draft regulator report (DO NOT SUBMIT)** | **2** | `SP.1` frozen, `F2` shared | **R2 (Rowida)** | `D3/sections/06_PCA6...md` & `D5/csv_sources/Shared_03,05*, M3_05*.csv` |
| **Task PCA-7** *(Coord.)* | Module 3: Coordinate two $\le 2$-p Memos (Westbrook PSC & Northgate Medical w/ ISO 14971 clauses) + M3 Short Review | **2** *(Team)* | `PCA-1–PCA-6` | Whole team | `D3/sections/07_PCA7...md` & `08_PCA7...md` |
| **Task F7** *(Coord.)* | Module 2: Pull 1 Change Card (`G1–G5`) AFTER DR1, coordinate risk/req/FTA/eval updates, DR2, residual risk & lifecycle monitoring plan | **4** *(Team)* | `F1–F6`, `DR1` | Whole team | `D4/sections/09_F7...md` & `D5/csv_sources/M2_07*.csv` |
| **Integration Sec. 11** *(Coord.)* | All Modules: Coordinate 3-page *"What each case teaches the others"* ($\ge 6$ bidirectional lessons + closing ISO 14971 responsibility paragraph) & final package (`D1–D9`) | **4** *(Team)* | Modules 1–3 | Whole team | `D4/sections/10_INT...md` & `scripts/build_all_deliverables.py` |

---

## 2. Detailed Requirement Checklist (34 Lead/Coord Tracker Rows)

### Module 1 — `K6` & `K7` (4 Marks, Sprint 1)
- [ ] **K6.1 (Full Coverage):** Propose controls for every unacceptable or further-reduction-required risk in `K3–K5`, citing: `ISO 14971 level (L1/L2/L3) | Ch. 0 Principle | K3/K4/K5 ID acted on | Effect on P1, P2, or Severity`.
- [ ] **K6.2 (`6` Mandatory Redesigns):** Include at minimum redesigns for: *(1) bolus entry & dose display, (2) remote-bolus confirmation, (3) Fill Tubing step, (4) unit handling across portal/pump/app, (5) mode-transition indication, (6) alert architecture incl. `CCF1` path*.
- [ ] **K6.3 (Verification & New Risks):** For EVERY control state concrete verification method AND **$\ge 1$ newly introduced risk** (Notes §1.7, e.g., alert fatigue, confirmation fatigue, delayed bolus, lockout workaround).
- [ ] **K6.4 (`TE-K1` Re-Estimation):** Re-estimate `TE-K1` with justified post-control probabilities (`PROJECTED`!) and display **Before vs. After in ONE table** (per user-yr & per 12,000 users).
- [ ] **K6.5 (`2` Single-Fault Safety Analyses):** Analyse 2 single faults (e.g., stuck physical Wake/Home button & loss of Bluetooth connectivity) showing whether **basic safety and essential performance** are maintained.
- [ ] **K6.6 (`2` Safety vs Reliability):** Give 1 K3 example of *reliable-but-unsafe* (e.g., motor accurately delivering a 25 U mis-scrolled bolus or Sync Alert Settings reliably silencing both channels) and 1 of *safe-but-unreliable* (e.g., aggressive sensor disconnect forcing frequent Safe Basal/Manual fallback with high false alerts).
- [ ] **K6.7 (1-Page Benefit-Risk):** Style of Worked Example 1.6 covering residual risks remaining in Further Reduction.
- [ ] **K7.1 (2-Page DRB Memo + M1 Short Review):** Recommend `freeze as is` / `freeze with mandatory changes` / `return for redesign` backed by quantitative `TE-K1` numbers & top 5 priority changes. Document **DR-M1** (Rowida as Challenge Role).

### Module 2 — `F1 Part 2`, `M2 Traceability Matrix` & `F7` (Sprints 1–4)
- [ ] **F1.4 (`8`-Principle Audit):** One row per Chapter 0 principle citing specific baseline F200 feature/workflow, consequence, and measurable requirement (`R01+`).
- [ ] **F1.5 (`>= 5` Prioritized Requirements `R01+`):** Clearly numbered `R01, R02...` (leading zero!); explain **2 concrete trade-offs** (e.g., speed vs confirmation; customization vs cross-ward consistency); distinguish preferences from limitations & safety needs.
- [ ] **F5.9 (Master Traceability Matrix — Appendix D):** Build & maintain all **13 required columns** in `D5/SafeDose_Module2_F200_Registers_and_Traceability.xlsx`: `User Need U-ID | Principle | Evidence E-ID | Hazard H-ID | FMEA Row | FTA Event | Req R01+ | Control C-ID | Prototype Screen | Verification Record | Eval Task T1–T6 | Result | Residual-Risk Decision`. Version Baseline vs Redesign cleanly!
- [ ] **F7.1–F7.7 (Change Card `G1–G5` & Lifecycle Plan — Sprint 4):**
  - Pick **1 Change Card (`G1–G5`) AFTER DR1**; identify challenged assumptions/reqs/hazards/controls;
  - Update **$\ge 3$ risk entries, $\ge 2$ requirements/controls, $1$ FTA branch (where relevant), $2$ evaluation tasks**;
  - Check **new risks** (workarounds, excessive lockouts, nuisance alarms, delays, automation over-reliance);
  - Explicitly separate **demonstrated implementation**, **observed usability**, **modelled reductions**, and **unverified projections**;
  - Re-evaluate individual & overall residual risk (owner + next action for every unresolved serious risk; never accept on RPN alone);
  - Final recommendation (*proceed / proceed with conditions / redesign*) + missing evidence;
  - **Lifecycle monitoring plan** (data collected, complaint owner, cadence, reopening triggers, SW/IFU version control, escalation). Document **DR-M2-2** (Ziad Challenge Role).

### Module 3 — `PCA-6`, `PCA-7` & Integration (`Sec. 11`) (Sprints 3–4)
- [ ] **PCA-6.1 (`>= 8` Real `MEA` Reports + 2nd Database):** Share `SP.1` & `Evidence_Register_Shared` (`E01+`) with Mohamed; open real MAUDE `MEA` records + at least 1 other Section 12 DB (e.g., MHRA, Health Canada, TGA DAEN, SFDA warnings, ICIJ); record exact reproducible steps & hit counts; classify use-related vs device-failure. **ZERO fabricated IDs!**
- [ ] **PCA-6.2 (openFDA `MEA` Counts Chart):** Query real openFDA API (`count=event_type.exact` over stated 5-yr window) and plot real counts (`death`, `injury`, `malfunction`) in a chart.
- [ ] **PCA-6.3 (`>= 4` Limitations):** Explain under-reporting, missing denominator, unverified causality, duplicates/follow-ups, *"no device problem"* coding, and why counts CANNOT convert to `PCA-4` `P1` probabilities!
- [ ] **PCA-6.4:** Compare 1 real published safety recommendation (`ISMP Canada`, `Joint Commission SEA 49`, or regulator alert) against `PCA-7` recommendations.
- [ ] **PCA-6.5 (Draft Regulator Report):** Draft hospital report headings (`SFDA NCMDR` or `FDA MedWatch 3500`) — mark clearly **DRAFT FOR REPORT ONLY — DO NOT SUBMIT!**
- [ ] **PCA-7.1 & PCA-7.2 (Two $\le 2$-Page Memos):** (1) Westbrook PSC (system controls ranked by hierarchy + `PCA-4` event impacted, owner, target date, verification, new risk); (2) Northgate Medical (design controls linked to Ch. 0 + ISO 14971 clauses requiring RMF revision). Document **DR-M3** (Aya Challenge Role).
- [ ] **INT.1–INT.3 (`Section 11` Integration — 3 Pages):** Title *"What each case teaches the others"*; $\ge 6$ lessons ($\ge 2$ each: `M3 -> M1`, `M2 -> M1 & M3`, `M1 & M3 -> M2`) naming exact risk-file changes + closing ISO 14971 shared-responsibility paragraph.

---

## 3. Your Governance & Peer-Review Duties

- **Peer Reviewer for:** `K2` (Rowida), `F1 Part 1` (Aya), `F5 & F6` (Menna) — half-page review w/ $\ge 2$ issues each.
- **Governance Lead (`P01, P02, P06–P09, P11, P14, P20`):** Maintain Weekly Team Logs (`1 p/wk`, signed by all 6), Contribution Log, 4 Design Review Records, Issues & Clarifications Log, Final Deliverables Assembly (`D1–D9`), and Appendix E Check.
- **Whole-Team Deliverables:** `250–350 word reflection`, ~2.5 min presentation slice, Oral Defense prep.
