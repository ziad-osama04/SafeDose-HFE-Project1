# Role & Tasks Guide — R3: Ziad Osama Ismail (`91240310`)

**Role Title:** Hazard Analyst & R0 Coordinator  
**GitHub Workflow:** Direct-to-`main` (`git pull --rebase` before edit & push; see `GITHUB_WORKFLOW_GUIDE.md`)  
**Folder:** `02_Team_Members/R3_Ziad_Osama_Ismail_Hazard_Analyst/`  
**Marks Directly Led:** **19 Marks** (`R0 Coord.` = 4, `K3` = 3, `F3` = 5, `F4a` = 4, `PCA-3` = 3) + Whole-Team shares (`K7`, `F5` prototype, `F7` 4, `PCA-7` 2, `INT` 4) + Individual (`Oral Defense` 4, `Reflection/Coop` 4).

---

## 0. Your Exact Owned Files Inside the 9 Deliverables (`D1`–`D9`)

> **GitHub Zero-Conflict Rule:** Write ALL outputs directly into the pre-created template files below and push straight to `main` (`git pull --rebase origin main`). NEVER stage/commit `.xlsx` or `*_COMPILED.md` manually—GitHub Actions rebuilds them automatically (run `python scripts/build_all_deliverables.py` locally only to preview/check `[TODO]` counts)!

| Deliverable | Exact File Path You Own & Edit (`03_Deliverables_Assembly/...`) | Contents / Purpose |
|---|---|---|
| **D1 (R0)** | `01_Shared_Foundation_R0_and_Search_Protocol/stamp_r0_signatures.py` $\to$ `D1_R0_and_Search_Protocol/R0_Risk_Management_Plan_v1.1_SIGNED.pdf` | Collect all 6 personal approval dates & export read-only 5-page R0 PDF |
| **D2 (M1)** | `D2_Module1_KestrelDose_K3/sections/03_K3_Hazard_Identification_and_Causal_Chains_R3_Ziad.md` | Complete `K3` section (`K3.1–K3.6`) |
| **D3 (M3)** | `D3_Module3_Northgate_PCA500/sections/03_PCA3_Critique_Ward_RCA_and_Manufacturer_R3_Ziad.md` | Complete `PCA-3` section (`PCA-3.1–PCA-3.4`) |
| **D4 (M2)** | `D4_Module2_FormaFlow_F200_and_Integration/sections/04_F3_Hazard_Analysis_R3_Ziad.md`<br>`D4_Module2_FormaFlow_F200_and_Integration/sections/05_F4a_Use_Related_and_Process_FMEA_R3_Ziad.md` | Complete `F3` & `F4a` sections |
| **D5 (CSVs)** | `D5_Editable_Registers/csv_sources/M1_01_K3_Hazard_Chains_R3_Ziad.csv`<br>`D5_Editable_Registers/csv_sources/M1_02_K3_P1_P2_Estimates_R3_Ziad.csv`<br>`D5_Editable_Registers/csv_sources/M2_02_F3_Hazard_Register_R3_Ziad.csv`<br>`D5_Editable_Registers/csv_sources/M2_03_F4a_FMEA_R3_Ziad.csv` | K3 15+ chains + 5 P1/P2 estimates, F3 18+ hazards, F4a 18+ FMEA rows |
| **D8 (Reviews & Refl)** | `D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_SP1_SearchProtocol_Rev_R3_Ziad.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M1_K1_UseSpec_Rev_R3_Ziad.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M2_F2_RealEvidence_Rev_R3_Ziad.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M2_F4b_FTAQuant_Rev_R3_Ziad.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M3_PCA4_FaultTree_Rev_R3_Ziad.md`<br>`D8_Governance_Logs_Reviews_Reflections/Design_Reviews/DR4_M2_PostChangeCard_Challenger_R3_Ziad.md`<br>`D8_Governance_Logs_Reviews_Reflections/Individual_Reflections/Reflection_R3_Ziad_Osama_Ismail.md` | Your 5 assigned peer reviews + Check (b) traceability sign-offs, DR-M2-2 Challenge Role record, & your 250–350w reflection |
| **D9 (Slides)** | `D9_Presentation_and_Oral_Defense/slides_sections/S01_R3_Ziad_R0_K3_PCA3.md` | Your 2m 15s opening presentation slides & speaker notes |

---

## 1. Your Exact Responsibility Summary

| Task | Scope & Module | Marks | Depends On | Your Peer Reviewer(s) | Exact Target File(s) |
|---|---|---|---|---|---|
| **R0 Finalization** (`R0.1–R0.9`) | Collect personal approval dates on `R0 v1.1` (from all 6 members), run `stamp_r0_signatures.py`, lock read-only PDF in `D1` | **4** *(shared)* | Nothing (Day 1!) | All 6 members | `01_Shared_Foundation.../` + `D1/` |
| **Task K3** (`K3.1–K3.6`) | Module 1 (K3): $\ge 4$ evidence sources, $\ge 15$ ISO 14971 hazard chains, 5 P1/P2 estimates from D7/D8 (12,000 users), R0 matrix placement, 1 team cognitive trap | **3** | `R0`, `K1` (Mohamed) | **R1 (Mohamed)** | `D2/sections/03_K3...md` & `D5/csv_sources/M1_01,02*.csv` |
| **Task F3** (`F3.1–F3.4`) | Module 2 (F200): $\ge 18$ hazardous scenarios ($\ge 10$ use-related, $\ge 3$ no-fault), full 15-column Hazard Register w/ DOC/EXT/ASM tags, $\ge 8$ severity-based critical tasks, safety vs reliability & boundaries | **5** | `R0`, `F1`, `F2` | **R1 (Mohamed)** & **R2 (Rowida)** | `D4/sections/04_F3...md` & `D5/csv_sources/M2_02*.csv` |
| **Task F4a** (`F4a.1–F4a.3`) | Module 2 (F200): $\ge 18$ Process/Use-Related FMEA rows ($\ge 10$ use-related, $\ge 4$ tech/accessory), full fields, S$\ge$9 override, `PROJECTED` tags | **4** | `R0`, `F3` | **R1 (Mohamed)** & **R2 (Rowida)** | `D4/sections/05_F4a...md` & `D5/csv_sources/M2_03*.csv` |
| **Task PCA-3** (`PCA-3.1–PCA-3.4`) | Module 3 (PCA-500): Critique of Ward RCA (`X10`), reportability under Section 12 authority (SFDA/FDA), critique of Northgate response (`X11`), Nurse A discipline & Just Culture | **3** | `PCA-1` (Menna) | **R1 (Mohamed)** | `D3/sections/03_PCA3...md` |

---

## 2. Detailed Requirement Checklist (24 Lead Tracker Rows)

### Shared Foundation — `R0 v1.1` Completion (4 Marks, Sprint 0 — URGENT!)
- [ ] **R0.8 & R0.9 (Fixes Interim Issues `I02` & `I03`):** Circulate [`R0_Risk_Management_Plan_v1.1_FINAL.pdf`](file:///c:/Users/Lap%20Market/Desktop/human%20factor1/SafeDose_Final_Project/01_Shared_Foundation_R0_and_Search_Protocol/R0_Risk_Management_Plan_v1.1_FINAL.pdf) (verified **5 pages**), run the 10-min calibration test on R5's 3 scenarios with all 6 members, collect each member's personal confirmation date, and run `stamp_r0_signatures.py` to create the read-only signed PDF in `D1`. Post `"Scoring Open"` in Weekly Log #1!

### Module 1 — `K3`: Hazard Identification & Causal Chains (3 Marks, Sprint 1)
- [ ] **K3.1 (`>= 4` Sources):** Use $\ge 4$ evidence sources from Notes §1.4 (MUST include **Dossier D7**, **Document 2**, plus real published literature or real MAUDE/database records).
- [ ] **K3.2 (`>= 15` Chains):** Strict ISO 14971 syntax: `Initiating Event -> Hazard -> Hazardous Situation -> Harm`. Never conflate hazard with harm!
- [ ] **K3.3 (Exact Composition Minimums):** Verify counts explicitly:
  - $\ge 8$ use-related chains (use error as initiating event)
  - $\ge 3$ component-interface chains (across pump/set/sensor/app/OS/portal)
  - $\ge 2$ no-fault chains (Axiom 1: zero hardware/SW malfunction)
  - $\ge 1$ device-migration or off-label context chain (e.g., hospital admission `C-12` or child $<7$)
  - $\ge 1$ under-delivery chain leading to **diabetic ketoacidosis (DKA)**
- [ ] **K3.4 (`5` P1/P2 Quantitative Estimates):** Estimate `P1` and `P2` from **D7** (18,400 K2 users $\times$ 24 mo = **36,800 user-years**) and **D8** (12,000 K3 users yr 1), showing EVERY arithmetic step and assumption (plus justify K2 $\to$ K3 adjustments for features K2 lacked like remote bolus & Auto Mode!). Compute $P(\text{harm})/{\text{user-yr}} = P_1 \times P_2$ and expected harms/year across **12,000 users**.
- [ ] **K3.5 (Matrix Placement):** Plot all 15+ chains onto the **R0 v1.1** $5 \times 5$ matrix (using Appendix A `Per User-Year` thresholds!).
- [ ] **K3.6 (`1` Cognitive Trap):** Document 1 concrete cognitive trap from Notes §1.2 (*incredulity, super-focus, confirmation bias, anchoring, availability*) that tempted the team during K3 and state the countermeasure applied.

### Module 2 — `F3`: Hazard Analysis (5 Marks, Sprint 2)
- [ ] **F3.1 (`>= 18` Hazardous Scenarios):** $\ge 10$ use-related and $\ge 3$ without component fault. Cover ALL 10 listed topics: *programming, units, concentration, new-case prep, operating state, alarm response, power/transport, accessories, handover, maintenance*.
- [ ] **F3.2 (Complete 15-Column Register):** `H ID | Evidence IDs | Task | Initiating Event/Condition | Fault or Normal Pathway | Hazard | Hazardous Situation | Potential Harm | Severity | Probability Basis & Uncertainty | Current Controls | Acceptance Decision | Proposed Controls | Critical-Task ID | Owner`. **Tag every element** as `DOC`, `EXT`, or `ASM`.
- [ ] **F3.3 (`>= 8` Severity-Selected Critical Tasks):** Link $\ge 8$ critical tasks to `F3_Hazard_Register` based on **severity of potential harm** (NEVER drop a critical task just because O seems low!).
- [ ] **F3.4 (Foundations):** Explain *basic safety*, *assumed essential performance*, *safety vs. reliability*, and *integral vs. distributed boundaries* for F200, including **1 example of a 100% reliable component contributing to an unsafe workflow** (e.g., linear peristaltic motor accurately delivering a wrong rate or Demo UI cleanly mimicking Live!).

### Module 2 — `F4a`: Use-Related & Process FMEA (4 Marks, Sprint 2)
- [ ] **F4a.1 (`>= 18` Rows):** $\ge 10$ use-related failure modes + $\ge 4$ technical/accessory failure modes. **A failure mode is HOW the function/task step fails, NOT the injury!**
- [ ] **F4a.2 (All Required Columns):** `ID | Function/Step | Failure Mode | Causes | Local Effect | Patient Effect | Related Hazard (H-ID) | Existing Prevention & Detection | S | O (+tag) | D | Initial RPN | Actions | Control Category | Owner | Verification | S' | O' | D' | Residual RPN' | Acceptance Decision`.
- [ ] **F4a.3:** Apply `S >= 9` override explicitly; use RPN for prioritization only; keep unverified revised scores strictly tagged **`PROJECTED`** with verification requirement preserved.

### Module 3 — `PCA-3`: Critique of Ward RCA & Manufacturer Response (3 Marks, Sprint 2)
- [ ] **PCA-3.1 (`X10` Critique):** Expose user blame for predictable design-induced error, map all 4 ward actions onto the **8-step staircase** (mostly Steps 1–3!), and identify visible **cognitive traps** (Notes §1.2).
- [ ] **PCA-3.2 (Reportability Evaluation):** Evaluate *"No device involvement. Not reportable."* against real Section 12 authority criteria (e.g., **SFDA NCMDR** 10-day death/unanticipated serious injury rule — verify directly on `sfda.gov.sa`! — AND/OR **FDA 21 CFR 803** MDR user-facility & manufacturer rules). Argue both hospital and manufacturer duties!
- [ ] **PCA-3.3 (`X11` Critique):** Refute Northgate's claim under ISO 14971: who owns risk of a hazardous default configuration enabling **reasonably foreseeable misuse**? Explain why `Warning 14` (L3 info-for-safety) cannot absolve manufacturer responsibility for missing L1/L2 controls.
- [ ] **PCA-3.4 (Just Culture):** Analyse fairness and safety consequences of restricting Nurse A for 3 months using **Just Culture** principles (distinguish human error vs at-risk behaviour vs reckless behaviour; chilling effect on incident reporting).

---

## 3. Your Peer-Review, Verification & Challenge Role Duties

- **Official Peer Reviewer for 5 Tasks:** Write half-page reviews ($\ge 2$ substantive issues + resolutions) for:
  - **SP.1** (Mohamed & Nada), **K1** (Mohamed), **F2** (Mohamed), **F4b** (Rowida — verify tree gates, exact OR, teaching dataset calculations), **PCA-4** (Mohamed — verify `TE-PCA`, `1 - Prod` on PC, Ward vs Team controls).
- **Verification Check (b) Owner (All Modules):** Verify that EVERY requirement (`R01+`), control (`C-`), and FMEA row traces cleanly through FTA events back to a Hazard (`H-ID`) and Evidence (`E-ID`).
- **Challenge Role in `DR-M2-2`:** Act as the designated devil's advocate after the F7 change card!
- **Whole-Team Deliverables:** Weekly logs, 4 Design Reviews, `K7`, `F5` prototype, `F7`, `PCA-7`, `Integration Sec. 11`, **250–350 word reflection**, ~2.5 min presentation slice, Oral Defense prep.
