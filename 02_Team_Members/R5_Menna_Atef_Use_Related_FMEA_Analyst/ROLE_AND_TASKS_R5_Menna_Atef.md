# Role & Tasks Guide — R5: Menna Atef (`91240790`)

**Role Title:** Use-Related FMEA Analyst  
**GitHub Workflow:** Direct-to-`main` (`git pull --rebase` before edit & push; see `GITHUB_WORKFLOW_GUIDE.md`)  
**Folder:** `02_Team_Members/R5_Menna_Atef_Use_Related_FMEA_Analyst/`  
**Marks Directly Led:** **19 Marks** (`K5` = 4, `F5` = 6 [whole-team prototype coord.], `F6` = 6, `PCA-1` = 3) + Whole-Team shares (`R0` 4, `K7`, `F7` 4, `PCA-7` 2, `INT` 4) + Individual (`Oral Defense` 4, `Reflection/Coop` 4).

---

## 0. Your Exact Owned Files Inside the 9 Deliverables (`D1`–`D9`)

> **GitHub Zero-Conflict Rule:** Write ALL outputs directly into the pre-created template files below and push straight to `main` (`git pull --rebase origin main`). NEVER stage/commit `.xlsx` or `*_COMPILED.md` manually—GitHub Actions rebuilds them automatically (run `python scripts/build_all_deliverables.py` locally only to preview/check `[TODO]` counts)!

| Deliverable | Exact File Path You Own & Edit (`03_Deliverables_Assembly/...`) | Contents / Purpose |
|---|---|---|
| **D2 (M1)** | `D2_Module1_KestrelDose_K3/sections/05_K5_Use_Related_FMEA_URRA_R5_Menna.md` | Complete `K5` section (`K5.1–K5.5`) |
| **D3 (M3)** | `D3_Module3_Northgate_PCA500/sections/01_PCA1_Evidence_Review_and_Causal_Reconstruction_R5_Menna.md` | Complete `PCA-1` section (`PCA-1.1–PCA-1.5`) |
| **D4 (M2)** | `D4_Module2_FormaFlow_F200_and_Integration/sections/07_F5_Risk_Controls_and_Prototype_Redesign_R5_Menna.md`<br>`D4_Module2_FormaFlow_F200_and_Integration/sections/08_F6_Formative_Evaluation_and_Revision_R5_Menna.md` | Complete `F5` & `F6` sections |
| **D5 (CSVs)** | `D5_Editable_Registers/csv_sources/M1_04_K5_URRA_Critical_Tasks_R5_Menna.csv`<br>`D5_Editable_Registers/csv_sources/M2_05_F5_Controls_and_Alternatives_R5_Menna.csv`<br>`D5_Editable_Registers/csv_sources/M2_06_F6_Evaluation_Log_R5_Menna.csv`<br>`D5_Editable_Registers/csv_sources/M3_01_PCA1_Morphine_and_Chain_R5_Menna.csv` | K5 18+ URRA rows, F5 controls/alternatives, F6 >=72 real trial rows, PCA-1 morphine table |
| **D6 (Diagrams & Prototypes)** | `D6_Diagrams_Prototype_and_Evaluation/Workflow_and_Boundary_Diagrams/M2_F5_StateTransition_R5_Menna.mmd`<br>`D6_Diagrams_Prototype_and_Evaluation/Workflow_and_Boundary_Diagrams/M3_PCA1_AnnotatedTimeline_R5_Menna.mmd`<br>`D6_Diagrams_Prototype_and_Evaluation/F200_Prototype_v1_Baseline/index.html`<br>`D6_Diagrams_Prototype_and_Evaluation/F200_Prototype_v2_Redesigned/index.html`<br>`D6_Diagrams_Prototype_and_Evaluation/F6_Formative_Evaluation/F6_Evaluation_Script_and_TaskCards_R5_Menna.md` | State-transition diagram, PCA-1 timeline, both interactive HTML prototypes (`v1` & `v2`), & F6 script/task cards |
| **D7 (Revised IFU)** | `D7_Revised_F200_IFU_and_QuickRef/sections/01_F200_IFU_v2_Revised_Section_A_NewCase_Programming_R5_Menna.md`<br>`D7_Revised_F200_IFU_and_QuickRef/sections/02_F200_IFU_v2_Revised_Section_B_Alarms_Audio_Handover_R5_Menna.md`<br>`D7_Revised_F200_IFU_and_QuickRef/sections/03_F200_Quick_Reference_1Page_v2_R5_Menna.md`<br>`D7_Revised_F200_IFU_and_QuickRef/sections/04_Risks_Instructions_Cannot_Control_Alone_R5_Menna.md` | Two revised F200 IFU sections + 1-p quick ref + limits analysis |
| **D8 (Reviews & Refl)** | `D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M1_K4_FaultTrees_Rev_R5_Menna.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M2_F1a_SpecWorkflow_Rev_R5_Menna.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M2_F4b_FTAQuant_Rev_R5_Menna.md`<br>`D8_Governance_Logs_Reviews_Reflections/Cross_Reviews/CR_M3_PCA2_Principles_Rev_R5_Menna.md`<br>`D8_Governance_Logs_Reviews_Reflections/Individual_Reflections/Reflection_R5_Menna_Atef.md` | Your 4 assigned peer reviews + your 250–350w reflection |
| **D9 (Slides)** | `D9_Presentation_and_Oral_Defense/slides_sections/S04_R5_Menna_K5_F5F6_PCA1.md` | Your 2m 30s presentation slides & speaker notes |

---

## 1. Your Exact Responsibility Summary

| Task | Scope & Module | Marks | Depends On | Your Peer Reviewer(s) | Exact Target File(s) |
|---|---|---|---|---|---|
| **R0 (Sign-Off)** | Verify 10-pt S/O/D scales in `R0 v1.1`, run team 3-scenario calibration test, sign personally | Shared (4) | Nothing (Day 1) | Whole team | `01_Shared_Foundation.../stamp_r0_signatures.py` |
| **Task PCA-1** (`PCA-1.1–1.5`) | Module 3 (PCA-500): **START IMMEDIATELY!** Morphine arithmetic, ISO 14971 chain (Axioms 1 & 3), annotated timeline figure, $\ge 4$ exhibit inconsistencies, `X8` evidence-loss critique | **3** | Exhibits `X1–X12` (Ready Now!) | **R4 (Aya)** | `D3/sections/01_PCA1...md`, `D6/.../M3_PCA1*.mmd`, `D5/csv_sources/M3_01*.csv` |
| **Task K5** (`K5.1–K5.5`) | Module 1 (K3): HTA of 3 critical tasks (tasks b & c for **adult + 9yo caregiver**), $\ge 18$ URRA rows ($\ge 5$/task), S$\ge$9 list, K4 basic-event map, IEC 62366-1 summative tasks | **4** | `R0`, `K1` (Mohamed), `K3` (Ziad) | **R4 (Aya)** | `D2/sections/05_K5...md`, `D5/csv_sources/M1_04*.csv` |
| **Task F5** (`F5.1–F5.9`) | Module 2 (F200 — Whole-Team Prototype Coord.): 2 alternatives/top-3 risk, $\ge 8$ controls ($\ge 3$ L1 / $\ge 3$ L2 / $\ge 2$ L3), $\ge 8$ screens, physical controls + state-transition diagram, 5 defined behaviors, **2 revised IFU sections + 1-p quick ref**, $\ge 4$ pre-set acceptance criteria, baseline+redesign prototype | **6** | `F1–F4b` + **DR1** | **R4 (Aya)** & **R6 (Nada)** | `D4/sections/07_F5...md`, `D6` (`v1`/`v2` + state diagram), `D7/sections/*.md`, `D5/csv_sources/M2_05*.csv` |
| **Task F6** (`F6.1–F6.7`) | Module 2 (F200): Formative eval ($\ge 6$ non-designer surrogates, 6 matched tasks $\times$ 2 conditions = $\ge 72$ attempts counterbalanced, excluded pilot, full logs, critical-error revision + retest $\ge 2$ participants) | **6** | `F5` + Check (c) | **R4 (Aya)** & **R6 (Nada)** | `D4/sections/08_F6...md`, `D6/F6_Formative_Evaluation/...md`, `D5/csv_sources/M2_06*.csv` |

---

## 2. Detailed Requirement Checklist (26 Lead Tracker Rows)

### Module 3 — `PCA-1`: Evidence Review & Causal Reconstruction (3 Marks, Sprint 1 — Start Day 1!)
- [ ] **PCA-1.1 (Morphine Arithmetic):** Calculate exact morphine **actually delivered** vs **pump calculated** vs **prescription**:
  - Loading dose: `2.00 mL` $\times$ `5 mg/mL` = **`10.0 mg` actual** (pump logged `2.0 mg`; Rx `2 mg`).
  - Demands (`18:25–21:00` = `6` patient demands; `21:05–21:50` = `3` daughter proxy demands; total `9` delivered of `31` attempted): each `1.00 mL` delivered **`5.0 mg` actual** (`45.0 mg` total demands; pump logged `9.0 mg`).
  - Total delivered (`11.00 mL` total): **`55.0 mg` actual morphine** vs **`11.0 mg` pump-calculated** vs `20 mg` 4-hr Rx limit (`15.0 mg` from daughter's 3 proxy presses alone!). Show ALL arithmetic explicitly!
- [ ] **PCA-1.2 (ISO 14971 Chain & Axioms 1 & 3):** Write full causal chain and explicitly classify every element as **device fault**, **use error**, or **neither** (highlight zero mechanical fault per `X8`, design-induced use error per Axiom 1, and systemic barriers).
- [ ] **PCA-1.3 (Annotated Timeline Figure):** Build a visual figure from `16:40` Rx through `Next day 10:15`, marking **every potential stopping point** (`18:10` ADC, `18:21` concentration screen, `18:24` 2nd check, `21:05` proxy button, `21:15–21:20` SpO₂ alarms, `22:30` missed check) and the exact **failed barrier** at each point.
- [ ] **PCA-1.4 (`>= 4` Exhibit Inconsistencies):** Identify $\ge 4$ contradictions across `X1–X12` (e.g., `X10` *"No device involvement"* vs `X5/X7/X4`; `X9` *"independent double-check"* vs `X3-b/X4/X5` single ENTER key w/ hidden label; `X3-a` *"I always check order against pump"* vs `1.6 s` concentration acceptance in `X4`; `X3-c` *"tell families not to press"* vs `X3-e` *"nobody told me"* + `X5` no label; `X1` *"2 L/min O₂ + SpO₂ continuous"* masking hypoventilation vs `X9` *"capnography in PACU only"*). State which version you accept and why!
- [ ] **PCA-1.5 (`X8` Evidence Handling):** Explain what physical/forensic evidence was destroyed when clinical engineering tested and returned pump `PCA5-018834` to service within 45 min (`09:30–10:15`) — e.g., syringe/label orientation inside locked compartment, battery/alarm settings, full waveform/alarm log, pairing with `X12` Report `F-4` — and list exact preservation protocol required.

### Module 1 — `K5`: Use-Related FMEA / URRA of Critical Tasks (4 Marks, Sprint 1)
- [ ] **K5.1 (HTA of 3 Critical Tasks):**
  - `(a)` Infusion-set change (Rewind, Load reservoir, Fill Tubing, Insert set, Fill Cannula)
  - `(b)` Meal bolus sent remotely from app (**BOTH adult user AND caregiver of 9-year-old!**)
  - `(c)` Recognizing & responding to Auto Mode exit overnight (**BOTH adult user AND caregiver of 9-year-old!**)
- [ ] **K5.2 (`>= 18` URRA Rows, $\ge 5$ per task):** Exact columns from Brief App. B / R0 (`Task step | Use error | Stage [P/Pr/E] | Design-linked cause | Hazardous situation | Harm | S | O [+tag] | D | RPN | Existing control`).
- [ ] **K5.3 (`S >= 9` Override):** List every URRA row with $S \ge 9$ requiring mandatory L1/L2 design control regardless of RPN.
- [ ] **K5.4 (`K4` Mapping & O-vs-P):** Map EVERY URRA row to Aya's `K4` basic event ID (or explain why none exists, e.g., under-delivery/DKA rows map to `TE-K2`) and state explicitly how ordinal `O` scores differ from `K4` probabilities.
- [ ] **K5.5 (IEC 62366-1 Critical Tasks):** Identify & justify which URRA rows constitute **critical tasks** for summative validation.

### Module 2 — `F5`: Risk Controls & Prototype Redesign (6 Marks, Sprint 3 — Whole-Team Coord.)
- [ ] **F5.1 (`>= 6` Alternatives):** Generate $\ge 2$ plausible alternatives for each of the **3 highest-priority risks**, comparing *safety, workload, compatibility, implementation assumptions, and potential workarounds* before choosing.
- [ ] **F5.2 (`>= 8` Linked Controls):** Propose $\ge 8$ controls ($\ge 3$ L1 Inherent Design, $\ge 3$ L2 Protective Measures, $\ge 2$ L3 Info-for-Safety) with justified hierarchy classification (do NOT pad weak warnings just for count!).
- [ ] **F5.3:** For every control specify: hazard-chain link altered, effect on $P_1$/$P_2$/$S$, and **at least 1 newly introduced risk**!
- [ ] **F5.4 (`>= 8` Connected Screens/States):** Cover all 8 mandatory screens/states in BOTH **Baseline (`SW 1.4` true to Doc 3!)** and **Redesigned (`v2.0`)** prototypes (HTML interactive mockups or clickable slides): *New Case, Mode/Context Selection, Numeric Entry, Final Review, Running Status, Interruption Recovery, Alarm Response, Shift Handover*.
- [ ] **F5.5 (Physical Controls + State-Transition Diagram):** Diagram critical physical keys (`START`, `STOP`, `SILENCE`, `POWER`, door latch) vs screen states, showing allowed actions, blocked actions, feedback, saved vs draft values, and safe recovery.
- [ ] **F5.6 (`5` Defined Behaviors):** Define exact device behavior during *(1) power loss, (2) alarm silence, (3) occlusion, (4) stopped state, (5) Demo mode*; justify any auto-recovery/restart against unintended delivery.
- [ ] **F5.7 (`3` IFU Deliverables):** Revise **2 F200 IFU sections** (versioned & dated) + **1-page Quick Reference** matching redesign; explicitly state which risks instructions alone cannot control.
- [ ] **F5.8 (`>= 4` Pre-Evaluation Criteria):** Prototype demonstrates BOTH successful operation AND unsafe attempted action; define $\ge 4$ measurable acceptance criteria + exact observation methods **BEFORE evaluation**.
- [ ] **F5.9 (Shared Traceability Matrix):** Co-maintain with Nada (R6) versioned Baseline vs Redesign links across Appendix D.

### Module 2 — `F6`: Formative Evaluation & Revision (6 Marks, Sprint 3)
- [ ] **F6.1 (`>= 6` Surrogates):** Voluntary non-designer participants (e.g., classmates from another team), labeled strictly as **surrogate users** with limitations explained. *(NEVER fabricate data!)*
- [ ] **F6.2 (`>= 72` Attempts):** `6 participants` $\times$ `6 matched tasks (T1–T6)` $\times$ `2 conditions (Baseline & Redesign)` = **72 scored trials**, counterbalanced (`3 baseline-first`, `3 redesign-first`) with equivalent variants!
- [ ] **F6.3:** Identical orientation time & IFU access; **separate pilot excluded** from main dataset; log assistance & IFU lookups.
- [ ] **F6.4:** Desired outcomes, allowed help, observation rules & stopping criteria agreed BEFORE sessions; **no coaching** during scored attempts.
- [ ] **F6.5:** Anonymized raw logs (`P01–P06`): success, safety error, close call, recovery, time, assistance, IFU lookup, ease/confidence rating; specifically examine **wrong-but-confident** outcomes!
- [ ] **F6.6 (Critical Error Cycle):** For EVERY critical-task error: reconstruct action-feedback trace, identify design causes, revise interface, and **retest with $\ge 2$ fresh or clearly identified returning participants** (report learning effects!).
- [ ] **F6.7:** Per-task counts & time summaries with small-sample caveats; NO statistical clinical-effectiveness or adverse-event-rate claims!

---

## 3. Your Peer-Review & Whole-Team Duties

- **Official Peer Reviewer for 4 Tasks:** Write half-page reviews ($\ge 2$ issues + resolutions) for **K4** (Aya), **F1 Part 1** (Aya), **F4b** (Rowida), **PCA-2** (Aya).
- **Whole-Team Deliverables:** Lead R0 FMEA scoring calibration test; sign Weekly logs; participate in 4 Design Reviews (`F5/F6` presenter in DR1 & DR2); contribute to `K7`, `F7`, `PCA-7`, `Integration Sec. 11`; write **250–350 word reflection**; ~2.5 min presentation slice; Oral Defense prep.
