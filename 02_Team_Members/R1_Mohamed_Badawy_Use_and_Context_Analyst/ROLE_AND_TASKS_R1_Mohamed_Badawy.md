# Role & Tasks Guide — R1: Mohamed Badawy (`91240644`)

**Role Title:** Use and Context Analyst  
**GitHub Workflow:** Direct-to-`main` (`git pull --rebase` before edit & push; see `GITHUB_WORKFLOW_GUIDE.md`)  
**Folder:** `02_Team_Members/R1_Mohamed_Badawy_Use_and_Context_Analyst/`  
**Marks Directly Led:** **14 Marks** (`K1` = 3, `F2` = 7, `PCA-4` = 4) + co-lead of `SP.1` (gate for F2 & PCA-6) + Whole-Team shares (`R0` 4, `K7`, `F5` prototype, `F7` 4, `PCA-7` 2, `INT` 4) + Individual (`Oral Defense` 4, `Reflection/Coop` 4).

---

## 0. Your Exact Owned Files Inside the 9 Deliverables (`D1`–`D9`)

> **GitHub Zero-Conflict Rule:** Write ALL outputs directly into the pre-created template files below and push straight to `main` (`git pull --rebase origin main`). NEVER stage/commit `.xlsx` or `*_COMPILED.md` manually—GitHub Actions rebuilds them automatically (run `python scripts/build_all_deliverables.py` locally only to preview/check `[TODO]` counts)!

| Deliverable | Exact File Path You Own & Edit (`03_Deliverables_Assembly/...`) | Contents / Purpose |
|---|---|---|
| **D1** | `D1_R0_and_Search_Protocol/D1_02_SP1_Shared_Search_Protocol_R1_Mohamed_R6_Nada.md` | Co-lead `SP.1` protocol (freeze w/ R6 before searching) |
| **D2 (M1)** | `D2_Module1_KestrelDose_K3/sections/01_K1_Use_Spec_and_User_Profiles_R1_Mohamed.md` | Complete `K1` report section (`K1.1–K1.5`) |
| **D3 (M3)** | `D3_Module3_Northgate_PCA500/sections/04_PCA4_Reconstructed_Fault_Tree_R1_Mohamed.md` | Complete `PCA-4` report section (`PCA-4.1–PCA-4.4`) |
| **D4 (M2)** | `D4_Module2_FormaFlow_F200_and_Integration/sections/03_F2_Real_Evidence_and_Synthesis_R1_Mohamed.md` | Complete `F2` real evidence & 600–900w synthesis (`F2.1–F2.8`) |
| **D5 (CSVs)** | `D5_Editable_Registers/csv_sources/Shared_01_Protocol_Summary_R1_Mohamed_R6_Nada.csv`<br>`D5_Editable_Registers/csv_sources/Shared_02_Search_Log_F2_R1_Mohamed.csv`<br>`D5_Editable_Registers/csv_sources/Shared_04_Evidence_Register_F2_R1_Mohamed.csv` *(Use IDs `E01–E20`!)*<br>`D5_Editable_Registers/csv_sources/M3_03_PCA4_FTA_TE_PCA_Calc_R1_Mohamed.csv` | Editable register rows compiled into D5 `.xlsx` workbooks |
| **D6 (Diagrams)** | `D6_Diagrams_Prototype_and_Evaluation/Workflow_and_Boundary_Diagrams/M1_K1_SystemBoundary_R1_Mohamed.mmd`<br>`D6_Diagrams_Prototype_and_Evaluation/Fault_Trees/M3_PCA4_TE_PCA_FaultTree_R1_Mohamed.mmd` | K3 5-part boundary diagram (`K1.3`) + `TE-PCA` fault tree (`PCA-4`) |
| **D8 (Reviews & Refl)** | `D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M1_K3_Hazards_Rev_R1_Mohamed.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M2_F3_F4a_HazardsFMEA_Rev_R1_Mohamed.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M3_PCA3_Critique_Rev_R1_Mohamed.md`<br>`D8_Governance_Logs_Reviews_Reflections/Design_Reviews/DR2_M2_PreEval_Challenger_R1_Mohamed.md`<br>`D8_Governance_Logs_Reviews_Reflections/Individual_Reflections/Reflection_R1_Mohamed_Badawy.md` | Your 3 half-page reviews of R3 Ziad, your DR-M2-1 Challenge Role record, & your 250–350w reflection |
| **D9 (Slides)** | `D9_Presentation_and_Oral_Defense/slides_sections/S02_R1_Mohamed_K1_F2_PCA4.md` | Your 2m 30s presentation slides & speaker notes |

---

## 1. Your Exact Responsibility Summary

| Task | Scope & Module | Marks | Depends On | Your Peer Reviewer(s) | Exact Target File(s) |
|---|---|---|---|---|---|
| **R0 (Sign-Off)** | Review `R0 v1.1`, score 3 calibration scenarios, sign personally | Shared (4) | Nothing (Day 1) | Whole team | `01_Shared_Foundation.../stamp_r0_signatures.py` |
| **SP.1** *(co-lead w/ R6)* | Shared Search Protocol, Search Log & Evidence Register (for F2 & PCA-6) | Gate (0) | `R0` scope | **R3 (Ziad)** & **R2 (Rowida)** | `D1/D1_02_SP1...md` & `D5/csv_sources/Shared_01..04*.csv` |
| **Task K1** (`K1.1–K1.5`) | Module 1 (K3): Use specification, $\ge 8$ user groups, $\ge 6$ environments, 5-part boundary diagram, FUS-K3-02 critique & replacement study | **3** | `R0` | **R3 (Ziad)** | `D2/sections/01_K1...md` & `D6/.../M1_K1_SystemBoundary_R1_Mohamed.mmd` |
| **Task F2** (`F2.1–F2.8`) | Module 2 (F200): Reproducible real search ($\ge 8$ MAUDE `FRN`, $\ge 2$ recalls, $\ge 2$ guidances + $\ge 1$ real IFU, 6-group extraction, translation, 1 challenging report, 600–900w synthesis) | **7** | `SP.1` frozen + `F1` | **R3 (Ziad)** & **R2 (Rowida)** | `D4/sections/03_F2...md` & `D5/csv_sources/Shared_02,04*.csv` |
| **Task PCA-4** (`PCA-4.1–4.4`) | Module 3 (PCA-500): Reconstructed `TE-PCA` fault tree, MCS, Ward actions recompute, Team `PCA-7` control-set recompute | **4** | `PCA-1` (Menna), `PCA-5` (Rowida) | **R3 (Ziad)** | `D3/sections/04_PCA4...md`, `D6/Fault_Trees/M3_PCA4...mmd`, `D5/csv_sources/M3_03...csv` |

---

## 2. Detailed Requirement Checklist (18 Lead Tracker Rows)

### `SP.1` — Shared Search Protocol (Freeze Before Searching!)
- [ ] **SP.1:** Complete protocol with R6 (Nada): scope (`FRN` vs `MEA`), databases (`MAUDE`, `openFDA`, `FDA Recalls`, `MHRA`, `S12`), exact search terms, 5-year window ending on search date, inclusion/exclusion rules, deduplication rule, and null-search logging rule. Freeze and date before any F2/PCA-6 searches run!

### Module 1 — `K1`: Use Specification & User Profiles (3 Marks, Sprint 1)
- [ ] **K1.1 (`>= 8` user groups):** Every lifecycle group interacting with K3 (e.g., adult T1D, adolescent, child 7–13, parents/caregivers, school staff, older adults, clinic portal clinicians, certified trainers, pharmacists/suppliers, technical support). State tasks, characteristics/limitations (Principle 3), and preferences (Principle 4) for each.
- [ ] **K1.2 (`>= 6` environments):** E.g., sleep at home, school, sport/swimming, driving, air travel across time zones, hospital admission/MRI. State exact device demands for each (Principle 6; cite K3 IFU §10).
- [ ] **K1.3 (`5` components diagram):** Draw readable system-boundary diagram showing all 5 components (`K3 pump`, `KestrelFlow set`, `KS10 CGM`, `KestrelDose app`, `Kestrel Clinic portal`), every physical/data interface (BLE, OS permissions, USB-C, portal sync, tubing), and every user **integration task** (pairing, Critical Alerts permission, battery-opt exclusion, accepting `"7 changes"`, Fill Tubing disconnect).
- [ ] **K1.4 (FUS-K3-02 critique):** Critique Dossier D5 against Principle 1 & Worked Example 0.1 (biased Kestrel Ambassador sample, no children 7–13/caregivers/older adults, quiet 500-lux lab, company phone w/ Critical Alerts pre-enabled, only 3 tasks excluding remote bolus/Auto Mode exit/units, dismissing 2/10 Fill Tubing close calls as "unfamiliarity").
- [ ] **K1.5 (Replacement study):** Specify representative user groups, sample sizes per group, realistic environments, all critical tasks, and strict handling of close calls (treat as design-defect flags, never dismiss!).

### Module 2 — `F2`: Real Evidence & Online Investigation (7 Marks — Highest Single Task Weight!, Sprints 1–2)
- [ ] **F2.1:** Search protocol applied; record every search including **0-hit (null)** queries in `Search_Log`. Confirm `FRN` in S14.
- [ ] **F2.2 (`>= 8` real MAUDE `FRN` reports):** Span $\ge 4$ mechanisms (programming/units; alarms/interruption; battery/power; setup/accessories); $>1$ manufacturer; NEVER rank manufacturer safety by counts. Open full Event & Manufacturer Narratives!
- [ ] **F2.3 (`>= 2` distinct FDA/MHRA recalls/FSNs):** Include $\ge 1$ involving software or UI behaviour; group related lot notices as ONE action.
- [ ] **F2.4 (`>= 3` open technical resources):** $\ge 1$ HF guidance (e.g., FDA HFE 2016), $\ge 1$ infusion-pump guidance/safety resource (e.g., FDA Infusion Pumps TPLC / Ivenix / BD Alaris), AND **$\ge 1$ real manufacturer volumetric pump IFU** (record exact model, SW applicability, revision, section numbers).
- [ ] **F2.5:** Complete 6-field-group schema in `Evidence_Register_Shared` (`E01+`) keeping **reported facts**, **manufacturer findings**, **your interpretation**, and **open questions** strictly separated.
- [ ] **F2.6 (`>= 14` translations):** Translate $\ge 6$ findings into `F3` hazards, $\ge 4$ into `F1/F5` requirements, $\ge 4$ into `F6`/F4b tasks/fault scenarios with F200 relevance.
- [ ] **F2.7 (`>= 1` challenging report):** Discuss 1 real report contradicting your preferred design or initial assumption, explicitly checking **confirmation bias, anchoring, availability, and over-focus**.
- [ ] **F2.8:** Write **600–900 word** evidence synthesis organized **by mechanism** (not manufacturer), explaining what evidence supports, what it cannot support, suggested controls, and limits of transfer to fictional F200. Save supporting excerpts/screenshots.

### Module 3 — `PCA-4`: Reconstructed Fault Tree (4 Marks, Sprint 2)
- [ ] **PCA-4.1:** Draw `TE-PCA` tree with standard symbols (`PA1–PA4` OR; `PB1–PB3` AND; `PC1–PC3` OR; `P2 = 0.25`; 6,000 initiations/yr). Compute baseline $P(\text{TE-PCA})$ per initiation and expected events/year. *(Remember: PC OR gate uses exact $1 - \prod(1 - p_i)$!)*
- [ ] **PCA-4.2:** List minimal cut sets and identify dominant contributors.
- [ ] **PCA-4.3:** Recompute with Ward X10 actions (`PA1 = 6.0e-4`, `PA2 = 7.0e-4`, `PB1 = 0.25`) and discuss fading benefit over time as staff rotate.
- [ ] **PCA-4.4:** Coordinate with Whole Team (`PCA-7`) to define your justified control set (e.g., single-conc ward stocking, no default conc., barcode enabled `PB2 = 0.05`, volume display, capnography), recompute `TE-PCA`, build one comparison table (Baseline vs Ward vs Team Controls), and discuss control hierarchy (Problem 1.11).

---

## 3. Your Peer-Review & Whole-Team Duties

You are the **official Peer Reviewer** for **Ziad Osama Ismail (R3)** across all 3 modules:
- [ ] **Review K3** (Ziad): Write half-page review ($\ge 2$ substantive issues + resolutions) checking 15+ chains, composition, D7/D8 P1/P2 math, cognitive trap.
- [ ] **Review F3 & F4a** (Ziad): Half-page review checking 18+ hazards, 18+ FMEA rows, DOC/EXT/ASM tags, S$\ge$9 override, and that injury is never listed as a failure mode.
- [ ] **Review PCA-3** (Ziad): Half-page review checking X10/X11 critiques, real regulator citation (SFDA/FDA), and just-culture balance.
- [ ] **Whole-Team Deliverables:** Sign Weekly Team Logs, participate in all 4 Design Reviews (you hold the **Rotating Challenge Role in DR-M2-1**, bringing your `F2.7` disconfirming MAUDE report!), contribute to `K7`, `F5` prototype, `F7`, `PCA-7`, `Integration Sec. 11`, write your **250–350 word Individual Reflection**, present your ~2.5 min slice in the 15-min presentation, and prep Oral Defense (especially on tasks you did *not* lead!).
