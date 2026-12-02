# Team SafeDose — Master Project Plan (`HFE Team Project 1 v2.0`)

**Team Name:** SafeDose (6 Members) | **Course:** Human Factors Engineering in Medical Device Design  
**Instructor:** Prof. Yasser M. Kadah | **TA:** Ghaidaa Eldeeb  
**Reference Brief:** `HFE_Team_Project_1_v2.pdf` (128 Tracked Requirements, 9 Deliverables, 100 Marks)

---

## 1. Strategic Architecture: Three Directions of Use-Related Risk Management

| Module | Device & Setting | Team Role | Reasoning Direction | Core Evidence | Marks |
|---|---|---|---|---|---|
| **Shared** | All 3 Devices | Risk Governance Team (**R3** coord. R0; **R1+R6** SP.1) | Policy declaration *a priori* before any scoring | Brief §4, App. A–E | **4** |
| **Module 1** | **KestrelDose K3** (Home AID: pump, set, KS10 CGM, phone app, clinic portal) | Human-Factors & Risk Team at Talvera Biomedical (3 mo before design freeze) | **Forward:** Intended use $\to$ hazards $\to$ controls $\to$ freeze recommendation | Brief §5 (D1–D8) + Doc 2 (`K3 IFU`, 47 W/C) | **22** |
| **Module 2** | **FormaFlow F200** (Hospital adult volumetric pump, SW 1.4, Al Noor Hospital) | Engineering Team advising hospital on replacing legacy interface | **Evidence-Driven:** Evidence $\to$ hazards $\to$ redesign $\to$ formative eval $\to$ lifecycle change | Brief §7 (Obs.) + Doc 3 (`F200 IFU`) + Real MAUDE `FRN` / Recalls / Real IFU | **42** |
| **Module 3** | **Northgate PCA-500** (Hospital opioid PCA overdose, Ward 7B, Westbrook Hospital) | Joint Clinical-Engineering & HFE Investigation Team for PSC | **Backward:** Harm ($5\times$ morphine overdose) $\to$ causal reconstruction $\to$ dual memos | Brief §9 (Exhibits `X1–X12`) + Real MAUDE `MEA` / openFDA / Guidance | **20** |
| **Integration & Individual** | Cross-Module Synthesis, Oral Defense & Teamwork | Whole Team (**R6** coord. Sec. 11 & logs) | **Synthesis:** M3 $\to$ M1, M2 $\to$ M1/M3, M1/M3 $\to$ M2 + ISO 14971 shared responsibility | All 3 Risk Files + Logs + Cross-Reviews | **12** *(4 Int + 4 Def + 4 Refl/Coop)* |

**Individual Mark Formula (Brief §14.1):**
$$\text{Individual Score} = (\text{Team Written Mark [out of 92]} \times \text{Peer Factor } [0.80 \text{ to } 1.10]) + \text{Oral Defense } [0\text{--}4] + \text{Reflection & Cooperation } [0\text{--}4]$$
*Notice:* Even if written work scores 90/92, a weak cross-task oral defense, missing cross-reviews, or missing logs can drag an individual grade down via the 0.80 multiplier!

---

## 2. Team Roster, Exact Lead Allocations, Peer-Review & Verification Matrix

| Role & Member | Student ID | M1 Lead (Pts) | M2 Lead (Pts) | M3 Lead (Pts) | Peer Reviews Assigned | Special Governance Duty |
|---|---|---|---|---|---|---|
| **R1 — Mohamed Badawy** | `91240644` | **K1** (3) | **SP.1** (w/ R6), **F2** (7) | **PCA-4** (4) | Reviews **K3**, **F3 & F4a**, **PCA-3** | Maintains shared `FRN` search log & deduplication |
| **R2 — Rowida Mohamed Reda** | `91240303` | **K2** (4) | **F4b** (5) | **PCA-5** (3) | Reviews **SP.1**, **K6**, **F1(R6)**, **F2**, **F3 & F4a**, **PCA-6** | **Verification Check (d)**: Residual-risk decisions obey R0 (w/ R3) |
| **R3 — Ziad Osama Ismail** | `91240310` | **R0 Coord.** (4), **K3** (3) | **F3** (5), **F4a** (4) | **PCA-3** (3) | Reviews **SP.1**, **K1**, **F2**, **F4b**, **PCA-4** | **Verification Check (b)**: Every req/control traces via FTA to H-ID/E-ID |
| **R4 — Aya Emad Abdellatef** | `91240199` | **K4** (4) | **F1 Part 1** (Spec, Workflow, Input; share of 5) | **PCA-2** (3) | Reviews **K5**, **F1(R6)**, **F5 & F6**, **PCA-1**, **PCA-5** | **Verification Check (c)**: Evaluation tasks match use problems & criteria |
| **R5 — Menna Atef** | `91240790` | **K5** (4) | **F5** (6, prototype coord.), **F6** (6) | **PCA-1** (3) | Reviews **K4**, **F1(R4)**, **F4b**, **PCA-2** | Coordinates prototype fidelity & IFU revisions |
| **R6 — Nada Mostafa** | `91240813` | **K6** (3), **K7 Coord.** (1), M1 Coord. | **SP.1** (w/ R1), **F1 Part 2** (Audit/Reqs), **M2 Traceability**, **F7 Coord.** (4) | **PCA-6** (2), **PCA-7 Coord.** (2), M3 Coord. | Reviews **K2**, **F1(R4)**, **F5 & F6** | **Integration Sec. 11 Coord.** (4); **Check (a)** oversight; Weekly & Contribution Logs |

**Mandatory Peer-Review Standard (Brief §3.3 & Interim P03–P05):** Every assigned reviewer writes a **half-page peer review** per task listing **at least 2 substantive technical issues** and **exactly how each was resolved** before the task counts as 100% Complete.

---

## 3. Cross-Task Dependency Graph

```mermaid
flowchart TD
    R0["R0 v1.1 Signed by All 6 (Gate)"] --> SP1["SP.1 Search Protocol Frozen (R1+R6)"]
    R0 --> K1["K1 Use Spec & Boundary (R1)"]
    R0 --> K2["K2 Priorities, 8-Prin Audit, D6 (R2)"]
    R0 --> F1a["F1a Spec, Workflow, Input (R4)"]
    R0 --> F1b["F1b 8-Prin Audit & Reqs R01+ (R6)"]
    R0 --> PCA1["PCA-1 Causal Chain & Math (R5)"]

    K1 --> K3["K3 15+ Hazard Chains & P1/P2 (R3)"]
    K1 --> K5["K5 HTA & 18+ URRA (R5)"]
    K3 --> K4["K4 TE-K1 Quant & TE-K2 Qual (R4)"]
    K3 --> K5
    K5 --> K4
    K2 --> K6["K6 Controls, Re-est, Benefit-Risk (R6)"]
    K4 --> K6
    K5 --> K6
    K6 --> K7["K7 DRB Memo + M1 Short Review (All/R6)"]

    SP1 --> F2["F2 Real Evidence FRN & Synth (R1)"]
    SP1 --> PCA6["PCA-6 Real Evidence MEA & openFDA (R6)"]
    F1a --> F2
    F1a --> F3["F3 18+ Hazard Register (R3)"]
    F1b --> F3
    F2 --> F3
    F3 --> F4a["F4a 18+ FMEA (R3)"]
    F3 --> F4b["F4b Two FTAs & 6 Quant Calcs (R2)"]
    F4a --> F4b
    F4b --> DR1["M2 Design Review 1 (All/R6)"]
    DR1 --> F5["F5 Redesign, Prototype, IFU, Matrix (R5+All)"]
    F5 --> F6["F6 >=72 Trials + Error Retest (R5)"]
    F6 --> F7["F7 Change Card G1-G5 & DR2 (All/R6)"]

    PCA1 --> PCA2["PCA-2 10+ Violations & P-Pr-E (R4)"]
    PCA1 --> PCA3["PCA-3 X10/X11 Critique & Just Culture (R3)"]
    PCA1 --> PCA5["PCA-5 Process URRA >=15 (R2)"]
    PCA5 --> PCA4["PCA-4 TE-PCA Tree & 3 Recomputes (R1)"]
    PCA1 --> PCA4
    PCA2 & PCA3 & PCA4 & PCA5 & PCA6 --> PCA7["PCA-7 Dual Memos & M3 Short Review (All/R6)"]

    K7 & F7 & PCA7 --> INT["Section 11 Integration 3pp (All/R6)"]
    INT --> FINAL["Deliverables D1-D9 + Appendix E + Oral Defense"]
```

---

## 4. Accelerated Recovery Sprint Plan (Starting 02 Dec 2026)

Because Interim Report 1 showed Module 1 overdue as of 14 Nov 2026, Team SafeDose executes **four tight, parallelized sprints** instead of waiting sequentially across 12 calendar weeks:

| Sprint | Target Window | Parallel Workstreams | Hard Exit Gate |
|---|---|---|---|
| **Sprint 0: Foundation Lock** | **Days 1–2** | - All 6 run R5's 3-scenario scoring calibration (15 min) & personally sign **R0 v1.1** via `stamp_r0_signatures.py`<br>- **R1 + R6** draft & freeze **SP.1** (reviewed by R3, R2)<br>- **R6** opens Weekly Log #1 & Contribution Log<br>- **R5** starts **PCA-1**; **R4** starts **F1a** (recruit user roles); **R1** starts **K1**; **R2** starts **K2**; **R6** starts **F1b** | Read-only `R0_Risk_Management_Plan_v1.1_SIGNED.pdf` in `D1`; `SP.1` frozen; Weekly Log #1 signed. |
| **Sprint 1: Module 1 Complete + F2/F3/PCA-2 Start** | **Days 3–6** | - Finish & cross-review **K1** & **K2** $\to$ **R3** completes **K3** (15+ chains, 5× P1/P2) $\to$ **R5** & **R4** co-reconcile **K5** & **K4** $\to$ **R6** completes **K6** & coordinates **K7** + **M1 Short Design Review**.<br>- *In parallel:* **R1** executes real **F2** searches; **R5** finishes **PCA-1** $\to$ **R4** drafts **PCA-2**; **R4** completes **F1a**; **R6** finishes **F1b**. | **Module 1 Report + Workbook (`D2`)** complete, cross-reviewed, M1 DR signed. `F1` & `F2` & `PCA-1` complete. |
| **Sprint 2: Module 2 Analysis + Module 3 Core** | **Days 7–10** | - **R3** completes **F3** (18+ hazards) & **F4a** (18+ FMEA) $\to$ **R2** completes **F4b** (2 trees + 6 quant calcs) $\to$ **Hold M2 Design Review 1 (DR1)**.<br>- *In parallel:* **R3** writes **PCA-3**; **R2** writes **PCA-5** (10-stage workflow + 15+ URRA) $\to$ **R1** computes **PCA-4** (TE-PCA + Ward + Team); **R6** starts **PCA-6** (`MEA` + openFDA). | **F1–F4b** complete & cross-reviewed; **DR1 signed**; **PCA-1–PCA-5** complete. |
| **Sprint 3: Prototype, Testing & Module 3 Close** | **Days 11–14** | - **R5 + Whole Team** build **F5** (8+ controls, 8+ connected screens, state-transition diagram, baseline + redesigned prototype, 2 IFU sections + quick ref, R6 updates M2 Traceability Matrix).<br>- **R5** runs **F6** pilot + 6 surrogate volunteers (72 trials counterbalanced) + critical-error revision & retest ($\ge 2$ participants).<br>- **R6** finishes **PCA-6** + coordinates **PCA-7** (2 memos) + **M3 Short Review**. | **F5 & F6** raw logs + retest complete; **Module 3 (`D3`)** complete & reviewed. |
| **Sprint 4: Lifecycle Card, Integration & Defense** | **Days 15–17** | - **Whole Team (R6 coord.)** pulls Change Card (**G1–G5**), executes **F7** updates & **M2 Design Review 2 (DR2)**.<br>- **Whole Team (R6 coord.)** writes **Section 11 Integration** (3 pages, $\ge 6$ cross-module lessons + closing paragraph) & finalizes **D4 Integrated Report** + **D5 Excel Registers** + **Appendix E Check**.<br>- Each student writes **250–350 word reflection**, AI-use disclosure, builds **15-min slides (`D9`)**, & holds mock **Oral Defense** (cross-task Q&A). | All **9 Deliverables (`D1–D9`)** verified against Appendix E; every member passes mock cross-task oral defense! |

---

## 5. Complete Deliverables Assembly Map (Brief Section 13.1 — Items 1–9)

| # | Brief Deliverable | Assembly Folder | Target Length / Format | Primary Owner |
|---|---|---|---|---|
| **1** | Signed R0 Risk Management Plan (`v1.1`) + Frozen Shared Search Protocol (`SP.1`) | `D1_R0_and_Search_Protocol` | **5 pages max** (R0) + `D1_02_SP1...md` | **R3** (R0) + **R1/R6** (SP.1) |
| **2** | Module 1 Report (`K1–K7`) + Risk Workbook | `D2_Module1_KestrelDose_K3` | `sections/00..08*.md` $\to$ `M1_KestrelDose_K3_REPORT_COMPILED.md` (**20 pages max** excl. app.) | **R6** (coord.) + M1 leads |
| **3** | Module 3 Report (`PCA-1–PCA-6`) + Two Memos (`PCA-7`) | `D3_Module3_Northgate_PCA500` | `sections/00..09*.md` $\to$ `M3_Northgate_PCA500_REPORT_COMPILED.md` (**15 pages max** + two **$\le 2$-p** memos) | **R6** (coord.) + M3 leads |
| **4** | Integrated Final Report: Module 2 (`F1–F7`) + Integration (`Sec. 11`, **3 pages**) + Limitations | `D4_Module2_FormaFlow_F200_and_Integration` | `sections/00..11*.md` $\to$ `M2_FormaFlow_F200_INTEGRATED_REPORT_COMPILED.md` (**20–30 pages** excl. app.) | **R6** (coord.) + M2 leads |
| **5** | Editable Registers (complete rows, never selected examples): Evidence, Search Log, Hazard Register, FMEA, Traceability Matrices | `D5_Editable_Registers` | 25 single-owner CSVs in `csv_sources/` $\to$ 4 `.xlsx` workbooks built by `scripts/build_all_deliverables.py` | **R6 / R1 / R3 / R2 / R5** |
| **6** | Readable Fault Trees (all 5 trees: TE-K1, TE-K2, F4b-1, F4b-2, TE-PCA), State-Transition Diagram, Baseline & Redesigned Prototype, Eval Script, Task Cards, Anonymized Logs | `D6_Diagrams_Prototype_and_Evaluation` | `.mmd` + SVG/PNG/PDF + HTML prototypes (`v1`/`v2`) + `F6_Evaluation_Script_and_TaskCards_R5_Menna.md` | **R4 / R2 / R1 / R5** |
| **7** | Two Revised F200 IFU Sections + 1-Page Quick Reference (versioned & dated) | `D7_Revised_F200_IFU_and_QuickRef` | `sections/01..04*.md` $\to$ `D7_Revised_F200_IFU_COMPILED.md` | **R5** (with **R6** check) |
| **8** | Governance Appendix: Weekly Team Logs, 26 Single-Owner Cross-Reviews, Contribution Log, 4 Design-Review Records, 6 Reflections (250–350w), AI Disclosures, Appendix E Checklist | `D8_Governance_Logs_Reviews_Reflections` | Modular `Weekly_Logs/`, `Cross_Reviews/`, `Design_Reviews/`, `Individual_Reflections/` $\to$ `D8_Governance_Appendix_COMPILED.md` | **R6** (coord.) + All 6 |
| **9** | Presentation (15 min, every member speaks) & Oral Defense Prep | `D9_Presentation_and_Oral_Defense` | `slides_sections/S01..S06*.md` $\to$ `D9_15Min_Presentation_Deck_COMPILED.md` + `Oral_Defense_Preparation_Guide.md` | **All 6 Members** |

---

## 6. Design Reviews & Rotating Challenge Role Schedule

Brief §3.3 requires **4 documented Design Reviews**, each with a **rotating Challenge Role** whose sole job is to hunt for disconfirming evidence, forcing **at least one recorded assumption to be revised** per review:

| Review Point | Timing | Scope Reviewed | Rotating Challenge Role | Facilitator |
|---|---|---|---|---|
| **DR-M1** | End of Sprint 1 (after K6/K7) | Module 1 K3 Freeze Decision, D7 P1/P2 assumptions, CCF1 | **R2 — Rowida** *(challenges K3/K4/K6 assumptions)* | **R6 — Nada** |
| **DR-M2-1** | End of Sprint 2 (after F4b, pre-F5/F6) | Module 2 Baseline Hazards, FMEA, F4b Sensitivity & Controls | **R1 — Mohamed** *(brings disconfirming MAUDE report F2.7!)* | **R5 / R6** |
| **DR-M3** | End of Sprint 3 (after PCA-6/PCA-7) | Module 3 Causal Chain, X10/X11 Critiques, TE-PCA Control Set | **R4 — Aya** *(challenges ward/manufacturer boundary & PB1/PB2)* | **R6 — Nada** |
| **DR-M2-2** | Early Sprint 4 (after F7 Change Card) | F7 Change Card (`G1–G5`) Impacts, Revised Residual Risks, Final Rec | **R3 — Ziad** *(challenges residual-risk acceptability & workarounds)* | **R6 — Nada** |

---

## 7. Unified ID Scheme & Naming Conventions (Brief Appendix D & R0 §8)

- **File Naming:** `<Module>_<TaskID>_<ShortTitle>_v<X.Y>_<YYYY-MM-DD>.<ext>` (e.g., `M1_K4_FTA_TE_K1_v1.0_2026-12-06.md`).
- **Role Codes vs M2 Requirements:** Write roles as `R1`–`R6` (with title on first use) and Module 2 design requirements strictly with leading zeros: **`R01`, `R02`, ... `R12`**.
- **Cross-File Traceability IDs:**
  - `E01, E02, ...` = Shared External Evidence Register (F2 & PCA-6)
  - `U01, U02, ...` = M2 User Needs
  - `H-K3-01...` / `H-F200-01...` / `HC-01...` = Hazard Chains / Hazard Register entries
  - `URRA-K5-01...` / `FMEA-F4a-01...` / `URRA-PCA-01...` = FMEA / URRA rows
  - `I1–I6, G1–G3, H1–H4, CCF1` (K4); `A, B|A, C, D|C, H|T, F4b-T1-..., F4b-T2-...` (F4b); `PA1–PA4, PB1–PB3, PC1–PC3` (PCA-4)
  - `C-K3-01...` / `C-F200-01...` / `C-PCA-01...` = Risk Controls
  - `T1–T6` = F6 Formative Evaluation Tasks; `P01–P06` = Anonymized Surrogate Participants (plus `P07–P08` if fresh retest participants)
  - `V-01...` = Verification Record IDs

---

## 8. Top Mark-Loss Traps to Avoid (Brief §14.4 Checklist)

1. Never invent references, MAUDE report IDs, F1.3 user interviews, or F6 test data.
2. Never treat MAUDE report counts as FTA probabilities ($P_1$) or compare manufacturer safety by raw report counts.
3. Never write an injury ("patient dies") as an FMEA *failure mode*—a failure mode is the specific way the task step or function fails (e.g., *"wrong unit retained across new case"*).
4. Never blame "user carelessness" as a root cause without analysing interface/system interaction (`Perceive -> Process -> Execute`).
5. Never use the rare-event sum $\sum p_i$ when conditional probabilities exceed $0.01$—use $1 - \prod(1 - p_i)$.
6. Never treat dependent checks (e.g., Pump + Phone with Sync ON, or Nurse A + Nurse B reading same screen) as independent.
7. Never accept an $S \ge 9$ risk solely because RPN is low, never treat a proposed control as verified (`PROJECTED` until tested!), and never reduce Severity $S'$ unless the harm endpoint changes.
8. Never silently improve the F200 baseline prototype (`F5`/`F6`) or adjust `R0` criteria after scoring.
