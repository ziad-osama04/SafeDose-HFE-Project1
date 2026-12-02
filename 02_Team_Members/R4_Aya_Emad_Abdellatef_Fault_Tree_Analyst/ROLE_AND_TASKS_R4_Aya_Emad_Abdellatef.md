# Role & Tasks Guide — R4: Aya Emad Abdellatef (`91240199`)

**Role Title:** Fault Tree Analyst  
**GitHub Workflow:** Direct-to-`main` (`git pull --rebase` before edit & push; see `GITHUB_WORKFLOW_GUIDE.md`)  
**Folder:** `02_Team_Members/R4_Aya_Emad_Abdellatef_Fault_Tree_Analyst/`  
**Marks Directly Led:** **~9.5–10 Marks** (`K4` = 4, `F1 Part 1` [Use spec, Workflow, Input] = share of 5, `PCA-2` = 3) + Whole-Team shares (`R0` 4, `K7`, `F5` prototype, `F7` 4, `PCA-7` 2, `INT` 4) + Individual (`Oral Defense` 4, `Reflection/Coop` 4).

---

## 0. Your Exact Owned Files Inside the 9 Deliverables (`D1`–`D9`)

> **GitHub Zero-Conflict Rule:** Write ALL outputs directly into the pre-created template files below and push straight to `main` (`git pull --rebase origin main`). NEVER stage/commit `.xlsx` or `*_COMPILED.md` manually—GitHub Actions rebuilds them automatically (run `python scripts/build_all_deliverables.py` locally only to preview/check `[TODO]` counts)!

| Deliverable | Exact File Path You Own & Edit (`03_Deliverables_Assembly/...`) | Contents / Purpose |
|---|---|---|
| **D2 (M1)** | `D2_Module1_KestrelDose_K3/sections/04_K4_Fault_Tree_Analysis_R4_Aya.md` | Complete `K4` section (`K4.1–K4.6`) |
| **D3 (M3)** | `D3_Module3_Northgate_PCA500/sections/02_PCA2_Design_Principle_Analysis_R4_Aya.md` | Complete `PCA-2` section (`PCA-2.1–PCA-2.3`) |
| **D4 (M2)** | `D4_Module2_FormaFlow_F200_and_Integration/sections/01_F1a_Use_Spec_Workflow_and_User_Input_R4_Aya.md` | Complete `F1 Part 1` section (`F1.1, F1.2, F1.3, F1.6`) |
| **D5 (CSVs)** | `D5_Editable_Registers/csv_sources/M1_03_K4_FTA_TE_K1_Calc_R4_Aya.csv`<br>`D5_Editable_Registers/csv_sources/M3_02_PCA2_Principle_Violations_R4_Aya.csv` | `K4` TE-K1 conversion & MCS rows + `PCA-2` 10+ violations |
| **D6 (Diagrams)** | `D6_Diagrams_Prototype_and_Evaluation/Fault_Trees/M1_K4_TE_K1_FaultTree_R4_Aya.mmd`<br>`D6_Diagrams_Prototype_and_Evaluation/Fault_Trees/M1_K4_TE_K2_DKA_FaultTree_R4_Aya.mmd`<br>`D6_Diagrams_Prototype_and_Evaluation/Workflow_and_Boundary_Diagrams/M2_F1_WorkflowMap_R4_Aya.mmd` | `TE-K1`, `TE-K2`, & F200 12+ step workflow diagram |
| **D8 (Reviews & Refl)** | `D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M1_K5_URRA_Rev_R4_Aya.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M2_F1b_AuditReqs_Rev_R4_Aya.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M2_F5_F6_PrototypeEval_Rev_R4_Aya.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M3_PCA1_CausalRecon_Rev_R4_Aya.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M3_PCA5_ProcessURRA_Rev_R4_Aya.md`<br>`D8_Governance_Logs_Reviews_Reflections/Design_Reviews/DR3_M3_ShortReview_Challenger_R4_Aya.md`<br>`D8_Governance_Logs_Reviews_Reflections/Individual_Reflections/Reflection_R4_Aya_Emad_Abdellatef.md` | Your 5 assigned peer reviews + Check (c) pre-evaluation sign-off, DR-M3 Challenge Role record, & your 250–350w reflection |
| **D9 (Slides)** | `D9_Presentation_and_Oral_Defense/slides_sections/S03_R4_Aya_K4_F1a_PCA2.md` | Your 2m 30s presentation slides & speaker notes |

---

## 1. Your Exact Responsibility Summary

| Task | Scope & Module | Marks | Depends On | Your Peer Reviewer(s) | Exact Target File(s) |
|---|---|---|---|---|---|
| **R0 (Sign-Off)** | Verify FTA/unknown-data rules in `R0 v1.1`, score calibration scenarios, sign personally | Shared (4) | Nothing (Day 1) | Whole team | `01_Shared_Foundation.../stamp_r0_signatures.py` |
| **Task K4** (`K4.1–K4.6`) | Module 1 (K3): `TE-K1` complete Fault Tree (`AND` H2/H3 + `CCF1`, per-I-group G branches, D8 conversions, exact OR, MCS, top 3 contributors, R0 check) + `TE-K2` qualitative DKA tree | **4** | `R0`, `K3` (Ziad), `K5` (Menna) | **R5 (Menna)** | `D2/sections/04_K4...md`, `D6/Fault_Trees/M1_K4*.mmd`, `D5/csv_sources/M1_03*.csv` |
| **Task F1 Part 1** (`F1.1`, `F1.2`, `F1.3`, `F1.6`) | Module 2 (F200): Use Specification (rate accuracy $\ne$ safe delivery), $\ge 12$-step workflow map w/ decisions & feedback, structured input from $\ge 3$ user roles (revisited post-redesign), raw notes appendix | Part of **5** *(w/ R6)* | `R0` | **R6 (Nada)** & **R5 (Menna)** | `D4/sections/01_F1a...md`, `D6/.../M2_F1_WorkflowMap*.mmd` |
| **Task PCA-2** (`PCA-2.1–PCA-2.3`) | Module 3 (PCA-500): $\ge 10$ violations across $\ge 6$ principles citing `X5`/`X7`/ward, `Perceive -> Process -> Execute` joint nurse defeat analysis, O₂ + SpO₂ no-fault hypoventilation delay | **3** | `PCA-1` (Menna) | **R5 (Menna)** | `D3/sections/02_PCA2...md`, `D5/csv_sources/M3_02*.csv` |

---

## 2. Detailed Requirement Checklist (13 Lead Tracker Rows)

### Module 1 — `K4`: Fault Tree Analysis `TE-K1` & `TE-K2` (4 Marks, Sprint 1)
- [ ] **K4.1 (`TE-K1` Tree Structure):** Draw complete tree using **standard symbols** (Top/Intermediate = rectangle, Basic = circle, Conditioning/External = house, AND/OR gates).
  - Model Pump (`H2`) and Phone (`H3`) alerts as redundant channels (`AND` gate).
  - Model `CCF1` (Sync alert settings with mute/Quiet Hours) explicitly as a **common-cause basic event feeding an OR gate above (`H2 AND H3`)**!
  - Apply `G` **per initiating-event group** (separate branches before combining—NOT one wrong global AND gate!):
    - Group A: `I1, I2, I4` $\to$ `G1 = 0.70` (25 U default doesn't block)
    - Group B: `I5` (CGM false-high) $\to$ `G2 = 0.20` (auto-correction cap fails)
    - Group C: `I6` (mechanical/firmware) $\to$ `G3 = 0.01` (dual-processor watchdog fails)
    - Group D: `I3` (Fill Tubing connected) $\to$ **no device-side safeguard (`1.0`)**!
- [ ] **K4.2 (D8 Conversions):** Convert ALL per-opportunity basic events to **per user-year** using Dossier D8 (`1,095` pump boluses/yr, `730` remote boluses/yr, `122` set changes/yr, `3` portal uploads/yr). Show exact formula ($1 - (1 - p)^n$ vs $np$) and working for every single event! (`I5` & `I6` are already per user-year—do NOT multiply them!).
- [ ] **K4.3 (Cut Sets & Exact OR Quantification):** List all **Minimal Cut Sets**; compute top event $P(\text{TE-K1})$ per user-year and expected severe hypoglycaemia events/year across **12,000 users** (with $P_2 = 0.30$). Use **exact OR formula** $P_{\text{OR}} = 1 - \prod(1 - p_i)$ for conditional probabilities $> 0.01$ (especially `H` gate!) and justify any rare-event approximation on `I`.
- [ ] **K4.4 (Top 3 Contributors & CCF1 Insight):** Identify the **3 largest MCS contributors**; explicitly compare **`CCF1` ($0.03$) vs. independent `H2 AND H3` ($0.12 \times 0.10 = 0.012$)** and explain what this proves about naive redundancy!
- [ ] **K4.5 (R0 Acceptability):** Compare `TE-K1` per user-year against your declared **R0 v1.1** Appendix A `Per User-Year` scale & $5 \times 5$ matrix (`Severity 4 Critical` or `5 Catastrophic`!).
- [ ] **K4.6 (`TE-K2` Qualitative Tree):** Draw qualitative tree for *Diabetic ketoacidosis caused by undetected interruption of insulin delivery*, explicitly covering all **6 required causes**: *(1) occlusion, (2) cannula dislodgement, (3) empty reservoir, (4) battery depletion, (5) Auto Mode exit to unsuitable Manual basal, (6) insulin degraded by heat*. List all Minimal Cut Sets (no quantification!).

### Module 2 — `F1 Part 1`: Use Spec, Workflow & User Input (Part of 5 Marks, Sprint 1)
- [ ] **F1.1 (Use Specification):** Intended purpose, users (experienced nurse, new/floating nurse, pharmacist, clinical engineer, cleaner; patient concerns without treating patient as programmer), environments (gloves, alarm noise, dim light, 30 s interruption, transport), accessories (`F200 SET 01`), workflow boundaries, assumed essential performance, AND explicit explanation of **why rate accuracy ($\pm 5\%$) alone does NOT guarantee safe delivery**.
- [ ] **F1.2 (`>= 12`-Step Workflow Map):** Map end-to-end workflow from reading order & pump selection through setup, loading, programming, double-check, start, 30 s interruption, alarm response, shift handover, and completion/cleaning—identifying **decision points** and **feedback cues** at every step.
- [ ] **F1.3 (`>= 3` User Roles Input):** Gather structured input from $\ge 3$ different user roles (e.g., experienced nurse, newer nurse, pharmacist/clinical engineer). Document questions asked, source, **`actual` or `simulated` status** (label simulated input explicitly as *"simulated classroom role-play, not representative clinical evidence"*—NEVER fabricate!), and how findings changed your understanding. **Revisit these roles AFTER F5 redesign!**
- [ ] **F1.6 (Appendix):** Preserve complete raw/original user-input notes in an appendix to the final report.

### Module 3 — `PCA-2`: Design-Principle Analysis of PCA-500 & Ward System (3 Marks, Sprint 2)
- [ ] **PCA-2.1 (`>= 10` Violations across $\ge 6$ Principles):** Analyse `PCA-500 UI` (`X5`), `Drug Library` (`X7`), and `Ward System` (`ADC drawer`, `look-alike labels`, `monitoring vol 3/10`, `visitor access`) against Chapter 0 principles. Cite exact exhibit numbers for every single violation!
- [ ] **PCA-2.2 (`Perceive -> Process -> Execute` Analysis):** Explain step-by-step how the **4 combined design flaws**—*(1) pre-highlighted `1 mg/mL` default, (2) shared `ENTER` key across screens, (3) mass-only review screen (no `mL`), and (4) opaque door + rear-facing syringe label*—defeated BOTH Nurse A and Nurse B across `Perceive`, `Process/Interpret`, and `Execute` stages (Notes §1.3).
- [ ] **PCA-2.3 (O₂ + SpO₂ Delay Without Device Fault):** Explain the physiology & human-factors loop of how **2 L/min supplemental oxygen + continuous pulse oximetry** delayed detection of opioid-induced hypercapnic hypoventilation, and why this constitutes a textbook **Axiom 1 hazardous situation without any device fault**.

---

## 3. Your Peer-Review, Verification & Challenge Role Duties

- **Official Peer Reviewer for 5 Tasks:** Write half-page reviews ($\ge 2$ substantive issues + resolutions) for:
  - **K5** (Menna — check HTA adult + 9yo, $\ge 18$ URRA rows, $S\ge 9$ override, and **1-to-1 mapping to your K4 basic events!**)
  - **F1 Part 2** (Nada — 8-principle audit & `R01+` reqs)
  - **F5 & F6** (Menna — verify prototype matches hazards, baseline lock, and evaluation script)
  - **PCA-1** (Menna — check morphine arithmetic, ISO chain, timeline, exhibits)
  - **PCA-5** (Rowida — check Process URRA $\ge 15$ rows & `PCA-4` mapping)
- **Verification Check (c) Owner:** Verify EVERY evaluation task (`F6` task cards `T1–T6`, plus M1/M3 verification plans) faithfully matches the intended user, real-world stressor condition, and pre-written acceptance criteria BEFORE testing starts!
- **Challenge Role in `DR-M3`:** Serve as the devil's advocate at the end of Module 3!
- **Whole-Team Deliverables:** Weekly logs, 4 Design Reviews, `K7`, `F5` prototype, `F7`, `PCA-7`, `Integration Sec. 11`, **250–350 word reflection**, ~2.5 min presentation slice, Oral Defense prep.
