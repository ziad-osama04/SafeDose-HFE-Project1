# Role & Tasks Guide — R2: Rowida Mohamed Reda (`91240303`)

**Role Title:** Design Principles Analyst  
**GitHub Workflow:** Direct-to-`main` (`git pull --rebase` before edit & push; see `GITHUB_WORKFLOW_GUIDE.md`)  
**Folder:** `02_Team_Members/R2_Rowida_Mohamed_Reda_Design_Principles_Analyst/`  
**Marks Directly Led:** **12 Marks** (`K2` = 4, `F4b` = 5, `PCA-5` = 3) + Whole-Team shares (`R0` 4, `K7`, `F5` prototype, `F7` 4, `PCA-7` 2, `INT` 4) + Individual (`Oral Defense` 4, `Reflection/Coop` 4).

---

## 0. Your Exact Owned Files Inside the 9 Deliverables (`D1`–`D9`)

> **GitHub Zero-Conflict Rule:** Write ALL outputs directly into the pre-created template files below and push straight to `main` (`git pull --rebase origin main`). NEVER stage/commit `.xlsx` or `*_COMPILED.md` manually—GitHub Actions rebuilds them automatically (run `python scripts/build_all_deliverables.py` locally only to preview/check `[TODO]` counts)!

| Deliverable | Exact File Path You Own & Edit (`03_Deliverables_Assembly/...`) | Contents / Purpose |
|---|---|---|
| **D2 (M1)** | `D2_Module1_KestrelDose_K3/sections/02_K2_Design_Priorities_and_Principle_Audit_R2_Rowida.md` | Complete `K2` section (`K2.1–K2.4`) |
| **D3 (M3)** | `D3_Module3_Northgate_PCA500/sections/05_PCA5_Process_URRA_PCA_Workflow_R2_Rowida.md` | Complete `PCA-5` section (`PCA-5.1–PCA-5.3`) |
| **D4 (M2)** | `D4_Module2_FormaFlow_F200_and_Integration/sections/06_F4b_Fault_Trees_and_Quantitative_Sensitivity_R2_Rowida.md` | Complete `F4b` section (`F4b.1–F4b.11`) |
| **D5 (CSVs)** | `D5_Editable_Registers/csv_sources/M2_04_F4b_FTA_Quant_Sensitivity_R2_Rowida.csv`<br>`D5_Editable_Registers/csv_sources/M3_04_PCA5_Process_URRA_R2_Rowida.csv` | `F4b` quantitative sensitivity rows + `PCA-5` 15+ URRA rows |
| **D6 (Diagrams)** | `D6_Diagrams_Prototype_and_Evaluation/Fault_Trees/M2_F4b_Tree1_IncorrectSetting_R2_Rowida.mmd`<br>`D6_Diagrams_Prototype_and_Evaluation/Fault_Trees/M2_F4b_Tree2_UndetectedInterruption_R2_Rowida.mmd`<br>`D6_Diagrams_Prototype_and_Evaluation/Workflow_and_Boundary_Diagrams/M3_PCA5_WorkflowMap_R2_Rowida.mmd` | Two F4b fault trees + 10-stage PCA workflow diagram |
| **D8 (Reviews & Refl)** | `D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_SP1_SearchProtocol_Rev_R2_Rowida.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M1_K6_Controls_Rev_R2_Rowida.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M2_F1b_AuditReqs_Rev_R2_Rowida.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M2_F2_RealEvidence_Rev_R2_Rowida.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M2_F3_F4a_HazardsFMEA_Rev_R2_Rowida.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M3_PCA6_PostMarket_Rev_R2_Rowida.md`<br>`D8_Governance_Logs_Reviews_Reflections/Design_Reviews/DR1_M1_ShortReview_Challenger_R2_Rowida.md`<br>`D8_Governance_Logs_Reviews_Reflections/Individual_Reflections/Reflection_R2_Rowida_Mohamed_Reda.md` | Your 6 assigned peer reviews + Check (d) notes, your DR-M1 Challenge Role record, & your 250–350w reflection |
| **D9 (Slides)** | `D9_Presentation_and_Oral_Defense/slides_sections/S05_R2_Rowida_K2_F4b_PCA5.md` | Your 2m 30s presentation slides & speaker notes |

---

## 1. Your Exact Responsibility Summary

| Task | Scope & Module | Marks | Depends On | Your Peer Reviewer(s) | Exact Target File(s) |
|---|---|---|---|---|---|
| **R0 (Sign-Off)** | Verify matrix/override in `R0 v1.1`, score calibration scenarios, sign personally | Shared (4) | Nothing (Day 1) | Whole team | `01_Shared_Foundation.../stamp_r0_signatures.py` |
| **Task K2** (`K2.1–K2.4`) | Module 1 (K3): Home vs hospital priorities, $\ge 16$ principle violations ($\ge 2$/principle), 8-step staircase on ALL IFU/dossier controls + D4 critique, D6 row-by-row audit | **4** | `K1` (Mohamed) | **R6 (Nada)** | `D2/sections/02_K2...md` |
| **Task F4b** (`F4b.1–F4b.11`) | Module 2 (F200): 2 Fault Trees (setting error & $>5$ min interruption), MCS, $\ge 4$ FMEA cross-links, all **6 quantitative calculations** on teaching dataset | **5** | `F3`, `F4a` (Ziad) | **R3 (Ziad)** & **R5 (Menna)** | `D4/sections/06_F4b...md`, `D6/Fault_Trees/M2_F4b*.mmd`, `D5/csv_sources/M2_04...csv` |
| **Task PCA-5** (`PCA-5.1–PCA-5.3`) | Module 3 (PCA-500): 10-stage PCA workflow map, $\ge 15$ Process URRA rows ($\ge 6$ stages incl. shortage, proxy, alarm vol), mapping to `PCA-4` + FTA/FMEA complementarity | **3** | `PCA-1` (Menna), `R0` | **R4 (Aya)** | `D3/sections/05_PCA5...md`, `D6/.../M3_PCA5*.mmd`, `D5/csv_sources/M3_04...csv` |

---

## 2. Detailed Requirement Checklist (18 Lead Tracker Rows)

### Module 1 — `K2`: Design Priorities & Eight-Principle Audit (4 Marks, Sprint 1)
- [ ] **K2.1 (Principle 2 Priorities):** Rank K3 design priorities explicitly for **home use** (patients 7+, caregivers, unsupervised sleep/school/travel, no bedside nurse) AND explain specifically how the ranking would shift for a **hospital-only insulin pump** (multiple patients/shifts, shared ward stock, frequent programming changes, handover, central alarms).
- [ ] **K2.2 ($\ge 16$ Principle Violations):** Audit Dossier `D1–D4` and Document 2 (`K3 IFU`) against **all 8 Chapter 0 principles** (**minimum 2 violations per principle**). Each violation MUST cite exact evidence (`D3.1`, `IFU §4.3 W-16`), name the exact **use-error mechanism** (e.g., *negative transfer, mode confusion, confirmation fatigue, habituation, prospective memory failure, spatial proximity trap*), and state the clinical consequence.
- [ ] **K2.3 (8-Step Staircase & D4 Critique):** Classify **every existing risk control** in Dossier D1–D4 and K3 IFU (all **47 warnings/cautions** `W-01`–`W-35` & `C-01`–`C-12`, plus device guards/interlocks/alerts) onto the **8-step safety-control staircase** (Notes §0.6). Calculate the **exact percentage/proportion at Steps 5–8** vs Steps 1–4, and critically dismantle Talvera's statement in D4 (*"use-related risks are adequately controlled by comprehensive training and labelling"*).
- [ ] **K2.4 (Dossier D6 Row-by-Row Audit):** Review `R-01` to `R-06` row by row. For each, judge soundness and assign named error categories (*user blame, misclassifying use error as abnormal use, treating absence of evidence as absence of risk, wrong system boundary, confusing reliability with safety, relying on weak controls*). Also list **all 6 missing topics** noted under D6 (display units, clinic portal, remote-bolus retry, mode transitions, Training Mode, child access).

### Module 2 — `F4b`: Two Complementary Fault Trees & Quantitative Sensitivity Analysis (5 Marks, Sprint 2)
- [ ] **F4b.1 (`Tree 1`):** *"An incorrect programmed delivery setting reaches simulated administration"* — exposure basis = **per programming opportunity**; AND/OR logic; $\ge 6$ distinct basic events; explicit **safeguard-failure branch**; readable IDs; no always-required exposure placed in an OR gate.
- [ ] **F4b.2 (`Tree 2`):** *"A therapy interruption is not detected and recovered within the case time limit (5 min)"* — exposure basis = **per interruption event**; AND/OR logic; $\ge 6$ distinct basic events; safeguard-failure branch; readable IDs.
- [ ] **F4b.3:** Classify every basic event (*use action/omission, design condition, technical failure, external condition*), list **Minimal Cut Sets**, explain shared events, dependence & common causes (using identical IDs where repeated—never double-count as independent!).
- [ ] **F4b.4 (`>= 4` Cross-Links):** Cross-link $\ge 4$ `F4a` FMEA rows to `F4b` FTA events. Explicitly identify **1 interacting cause revealed by FTA** (that FMEA alone missed) and **1 additional failure mode revealed by FMEA** (that FTA omitted).
- [ ] **F4b.5:** Separate occurrence probability of an unsafe setting/interruption from patient harm; state conditional $P(H|T)$ separately; **NEVER add probabilities across Tree 1 and Tree 2** (different exposure denominators!).
- [ ] **F4b.6 (`Calc 1` Baseline):** Using teaching dataset ($A=0.020, B|A=0.25, C=0.010, D|C=0.40, H|T=0.10$): compute $P(U)=A\cdot B|A$, $P(V)=C\cdot D|C$, exact union $P(T)=1-(1-P(U))(1-P(V))$, $P(\text{Harm})=P(T)\cdot P(H|T)$, and expected harmed cases per **10,000 programming opportunities**.
- [ ] **F4b.7 (`Calc 2` Projected):** Repeat using projected dataset ($A'=0.008, B|A'=0.10, C'=0.003, D|C'=0.15, H|T=0.10$); compute **absolute and relative reductions**; label strictly as **model projections**, not measured clinical outcomes.
- [ ] **F4b.8 (`Calc 3` Rare-Event Error):** Compare exact union $1-(1-P(U))(1-P(V))$ vs rare-event sum $P(U)+P(V)$ for BOTH baseline and projected cases; show absolute and % approximation error.
- [ ] **F4b.9 (`Calc 4` Dependence Bounds):** Relax independence between $U$ and $V$: Lower bound $= \max(P(U), P(V))$, Upper bound $= \min(1, P(U)+P(V))$. Explain how ward workload, fatigue, or handover breaks apparent independence.
- [ ] **F4b.10 (`Calc 5` Sensitivity):** One-at-a-time halving of baseline $A$, $B|A$, $C$, and $D|C$ individually (holding others at baseline); rank numerical leverage on $P(T)$ & $P(\text{Harm})$; explain why severity, feasibility, workarounds/bypass, and new risks still drive real-world control choice.
- [ ] **F4b.11 (`Calc 6` Classroom vs Clinical):** Explain rigorously why `F6` classmate task-error proportions cannot replace clinical probabilities, and list exact denominator & exposure data real hospital practice would require.

### Module 3 — `PCA-5`: Process URRA of the PCA Workflow (3 Marks, Sprint 2)
- [ ] **PCA-5.1 (`10` Workflow Stages):** Map full workflow: *prescribe $\to$ dispense/stock $\to$ retrieve $\to$ program $\to$ verify $\to$ start $\to$ monitor $\to$ respond to alarms $\to$ educate visitors $\to$ change syringe*.
- [ ] **PCA-5.2 (`>= 15` Process URRA Rows):** Cover $\ge 6$ stages using **R0 v1.1** 10-pt S/O/D scales (O evidence tag required; S$\ge$9 override flagged). MUST include explicit rows for: **(1) shortage substitution**, **(2) proxy PCA (visitor pressing button)**, and **(3) bedside alarm-volume setting (`3/10`)**.
- [ ] **PCA-5.3 (FTA Mapping & Complementarity):** Map URRA rows to Mohamed's `PCA-4` basic events (`PA1–PA4`, `PB1–PB3`, `PC1–PC3`); highlight URRA rows with NO `PCA-4` tree counterpart (e.g., under-dose, syringe change, non-overdose process defects) and explain **FTA vs. FMEA complementarity** (Notes §1.7).

---

## 3. Your Peer-Review, Verification & Challenge Role Duties

- **Official Peer Reviewer for 6 Tasks:** Write half-page reviews ($\ge 2$ substantive issues + resolutions) for:
  - **SP.1** (Mohamed & Nada)
  - **K6** (Nada — check hierarchy, S$\ge$9 controls, TE-K1 re-estimation & single-fault/benefit-risk)
  - **F1 Part 2** (Nada — 8-principle audit & `R01+` requirements)
  - **F2** (Mohamed — real evidence & synthesis)
  - **F3 & F4a** (Ziad — hazard register & FMEA)
  - **PCA-6** (Nada — MAUDE `MEA`, openFDA counts, MedWatch/NCMDR draft)
- **Verification Check (d) Owner (with Ziad):** Verify EVERY residual-risk acceptance decision across Modules 1–3 strictly obeys `R0 v1.1` (matrix region, $S \ge 9$ override, unknown-data rule, no RPN-only acceptance, unresolved serious risks have owners/actions).
- **Challenge Role in `DR-M1`:** Act as the designated devil's advocate at the end of Module 1 to challenge K3 assumptions!
- **Whole-Team Deliverables:** Weekly logs, 4 Design Reviews, `K7`, `F5` prototype, `F7`, `PCA-7`, `Integration Sec. 11`, **250–350 word reflection**, ~2.5 min presentation slice, Oral Defense prep.
