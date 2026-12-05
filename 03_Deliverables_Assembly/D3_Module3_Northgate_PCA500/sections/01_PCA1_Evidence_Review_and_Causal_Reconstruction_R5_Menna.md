## Task PCA-1: Evidence Review and Causal Reconstruction (Lead: R5 Menna Atef | Reviewer: R4 Aya)

- **Editable CSV Source:** `D5_Editable_Registers/csv_sources/M3_01_PCA1_Morphine_and_Chain_R5_Menna.csv`
- **Timeline Diagram:** `D6/Workflow_and_Boundary_Diagrams/M3_PCA1_AnnotatedTimeline_R5_Menna.mmd`
- **Evidence basis:** all exhibit numbers below are `DOC` (fictional teaching material, Brief §9, X1–X12). No external (`EXT`) data is used in this task.
- **Status:** v2 (2026-12-05) — Finalized after R4 Aya's `CR_M3_PCA1` review and full figure/quote verification against Brief §9 (`HFE_Team_Project_1_v2.pdf`, pp. 23–27).

### PCA-1.1 Morphine Delivery Arithmetic (`X1`, `X2`, `X4`, `X6`)

**Inputs (`DOC`).** Prescription (X1): morphine **1 mg/mL**, loading **2 mg**, demand **1 mg**, lockout **8 min**, 4-hour limit **20 mg**. Installed syringe (X1, X6): **5 mg/mL**, 30 mL. Pump log (X4): total delivered **11.00 mL** = 2.00 mL load + **9 of 31** demands at 1.00 mL each (22 demands locked out). The log note splits the 9 demands into **6** by or for the patient (18:25–21:00) and **3** pressed by the daughter (21:05–21:50). The pump computes mass as volume × **programmed** concentration (1 mg/mL); the patient receives volume × **real** concentration (5 mg/mL).

| Window | Volume (mL) | Prescribed / authorised | Pump-calculated (×1 mg/mL) | Actual delivered (×5 mg/mL) | Excess |
|---|---|---|---|---|---|
| Loading dose 18:25:10 | 2.00 | 2.0 mg | 2.00 × 1 = **2.0 mg** | 2.00 × 5 = **10.0 mg** | +8.0 mg |
| Patient demands 18:25–21:00 (6) | 6.00 | 6 × 1 = 6.0 mg | 6 × 1.00 × 1 = **6.0 mg** | 6 × 1.00 × 5 = **30.0 mg** | +24.0 mg |
| Daughter's proxy demands 21:05–21:50 (3) | 3.00 | 0 mg (proxy use not authorised) | 3 × 1.00 × 1 = **3.0 mg** | 3 × 1.00 × 5 = **15.0 mg** | +15.0 mg |
| **Total** | **11.00** | **8.0 mg** (2.0 mg load + 6 × 1.0 mg patient demands; proxy = 0 mg) | **11.0 mg** | **55.0 mg** | **+44.0 mg** |

**Cross-check (two independent routes).** Route 1 by event: 10.0 + 30.0 + 15.0 = 55.0 mg. Route 2 by volume: 11.00 mL × 5 mg/mL = 55.0 mg. The routes agree. Pump figure: 11.00 × 1 = 11.0 mg. Ratio actual : pump = 55.0 / 11.0 = **5.0×**, which equals the concentration ratio 5 / 1, as it must.

**Comparison with limits (`X1`, `X7`).**
- 4-hour Rx limit 20 mg: all 55.0 mg were delivered between 18:25 and 21:50 (3 h 25 min), i.e. inside one 4-hour window. 55.0 / 20 = **2.75×** the limit. The pump showed 11.0 mg = **55 %** of the limit, so the 4-hour check (X4: "read 11.0 mg < 20 mg") passed and **no alert fired**.
- Library hard maximum 40 mg per 4 h (X7): 55.0 / 40 = **1.375×**. The hard maximum never engaged because it also works on the pump-calculated mass.
- Counterfactual without the daughter's presses: load + 6 demands = 2.00 + 6.00 = 8.00 mL → **40.0 mg actual** (pump shows 8.0 mg). That is still 2× the Rx limit and equal to the library hard maximum. The proxy presses therefore **aggravated** an overdose that had already started at 18:25:10; they did not create it. The 10.0 mg load alone was 5× the intended 2 mg.
- Patient context (X1): 74 years, 61 kg, opioid-naive, right total hip arthroplasty, snoring. Even the *intended* 2 mg load plus 1 mg demands is a conservative PCA regimen; 10 mg + 5 mg demands is a different dose class for this patient.

**Reliability vs safety.** The pump delivered exactly the volume programmed (each demand 1.00 mL; X8 accuracy +1.8 %). It was reliable and unsafe at the same time.

### PCA-1.2 ISO 14971 Causal Chain & Axioms 1 and 3 Classification

**Classification key:** **DF** = device fault; **UE-D** = use error, design-induced (the interface made the error likely or the check ineffective); **N** = neither (system/organisational/clinical condition).

| # | Chain step (ISO 14971 format) | Element | Class | Evidence |
|---|---|---|---|---|
| L1 | Latent condition | National 1 mg/mL shortage; pharmacy stocks 5 mg/mL in pocket A4 next to 1 mg/mL in A3; same supplier white label + blue band; 10-pt vs 12-pt font | **N** (supply/organisational), look-alike packaging is **UE-D** enabler | X3-d, X6 |
| L2 | Latent condition | Barcode scanning disabled since 2024; library default 1 mg/mL; both concentrations configured | **N** (hospital configuration of an available barrier) | X3-d, X4, X7 |
| L3 | Latent condition | Weak "independent double-check" definition; oximetry-only monitoring; capnography PACU only; alarm volume 3/10; no central station | **N** (policy) | X9 |
| I-1 | **Initiating event 1** | Nurse A (7 patients, interrupted 18:10–18:14) takes the 5 mg/mL syringe believing it is 1 mg/mL | **UE-D** (selection slip; look-alike label + adjacent pockets + no scan) | X2, X3-a, X6 |
| I-2 | **Initiating event 2** | 1 mg/mL accepted on the concentration screen in 1.6 s with the default highlighted | **UE-D** (confirmation of a default; identical 14-pt lines; no unit/concentration challenge) | X4, X5 |
| I-3 | Barrier failure | 18:24 second check does not detect: syringe label is on the rear behind an opaque locked door; review shows mass only; one shared ENTER with no user ID | **UE-D** | X3-b, X4, X5, X9 |
| H | **Hazard** (potential source of harm) | A 5 mg/mL opioid delivered while the pump computes with 1 mg/mL: **delivered mass is 5× the displayed mass** | system state (no part failed) | X4 |
| HS1 | **Hazardous situation 1** (P₁ realised 18:25:10) | Patient exposed to 10.0 mg load, then 5 mg per demand | consequence of I-1…I-3 | X4 |
| I-4 | Aggravating event | Daughter presses the handset 21:05–21:50 (3 × 5 mg = 15.0 mg); unlabelled grey handset, family not told | **UE-D** (by a non-user; handset not marked) | X3-c, X3-e, X5 |
| I-5 | Detection failure | SpO₂ 88 % alarms at 21:15/21:18/21:20 silenced as artefact; O₂ 2 L/min supports SpO₂; 22:30 observation missed | **UE-D** (alarm design/volume) + **N** (workload, policy) | X1, X2, X9 |
| HS2 | Hazardous situation 2 | Cumulative **55.0 mg** within 3 h 25 min in an opioid-naive 74-year-old with suspected sleep-disordered breathing | | X1, X4 |
| **Harm** | **Harm** | Respiratory depression: 23:10 RR 4, SpO₂ 82 %, pinpoint pupils; naloxone 0.4 mg ×2, 36-h ICU infusion, +4 days stay | R0 severity: **Critical (S = 4)**, 10-point **S = 9** (life-threatening; recovered, no permanent injury documented) | X1 |
| **Device faults found** | — | **None.** Clinical engineering: accuracy +1.8 %, no malfunction | **DF = 0** | X8 |

**Axiom 1 (hazardous situations arise without any device fault).** Fully satisfied: the sequence I-1 → harm contains zero device faults (X8). Every step is either a use error whose likelihood the design raised, or a system condition.

**Axioms 1 and 3 (Brief §2 p. 2; §10 p. 27, citing Course Notes §1.2).** Brief §10 Task `PCA-1` operationalizes Axioms 1 and 3 by classifying each chain step into **device fault (`DF`)**, **design-induced use error (`UE-D`)**, or **neither / system-organisational condition (`N`)**, recognizing that hazardous situations routinely arise without device fault (`DF = 0`, Exhibit `X8`) and that foreseeable use errors are shaped by interface and system design rather than isolated "human error." In the table above, every step a designer could influence is classed `UE-D`, while supply/policy conditions are classed `N` (verbatim Course Notes §1.2 sentence is not archived in the repository and is not guessed).

**P₁ / P₂ note.** P₁ (hazardous situation occurs) was driven by two design weaknesses acting in series that share common causes — ward interruption, reliance on pre-selected defaults, and disabled barcode verification (`I-1` maps to `PCA-4` event `PA1`, and `I-2` maps to `PA2`; in incident `IR-2026-04417` both occurred in series, whereas `PCA-4` models `PA1` and `PA2` in an OR gate because either alone creates a concentration mismatch) — followed by a second-check barrier (`I-3`) that shares the same missing syringe-label cues (consistent with `PCA-2.2` and `PCA-4` `PB1|PA` dependence sensitivity). P₂ (situation → harm) was raised by patient susceptibility and by the failed detection layer (`I-5`), not by any device behaviour.

### PCA-1.3 Annotated Timeline Figure (Stopping Points & Failed Barriers)

Seven stopping points are marked (the six required plus the post-event evidence point). Source file: `M3_PCA1_AnnotatedTimeline_R5_Menna.mmd`.

```mermaid
flowchart TB
    E0["16:40 Rx written (X1)<br/>Morphine 1 mg/mL, load 2 mg, demand 1 mg,<br/>lockout 8 min, 4-hr limit 20 mg, O2 2 L/min"]
    E1["17:05 Arrival Ward 7B (X2)"]
    S1{{"STOP 1 - 18:10-18:14 ADC pick (X2,X3-a,X6)<br/>FAILED BARRIER: 5 mg/mL pocket A4 next to 1 mg/mL A3,<br/>same white label + blue band; barcode scan OFF since 2024;<br/>nurse interrupted, 7 patients"}}
    S2{{"STOP 2 - 18:21-18:22 concentration screen (X4,X5,X7)<br/>FAILED BARRIER: identical 14-pt text, 1 mg/mL pre-highlighted,<br/>screen accepted in 1.6 s, no unit/concentration challenge"}}
    S3{{"STOP 3 - 18:24 2nd check (X3-b,X4,X5,X9)<br/>FAILED BARRIER: label on rear of syringe behind opaque locked door;<br/>review shows mass only; single shared ENTER, no user ID;<br/>X9 'independent' not enforced"}}
    E4["18:25:10 LOAD 2.00 mL delivered = 10.0 mg actual<br/>(pump logs 2.0 mg) - POINT OF NO RETURN<br/>18:25-21:00: 6 demands = 30.0 mg actual (pump 6.0)"]
    S4{{"STOP 4 - 21:05-21:50 proxy presses (X3-c,X3-e,X4,X5)<br/>FAILED BARRIER: unlabelled grey handset on 1.5 m cord,<br/>no 'patient only' marking, family never told;<br/>3 demands = 15.0 mg actual (pump 3.0)"}}
    S5{{"STOP 5 - 21:15 / 21:18 / 21:20 SpO2 88% alarms (X2,X9,X1)<br/>FAILED BARRIER: silenced as 'artefact'; bedside volume 3/10,<br/>no central station; O2 2 L/min keeps SpO2 up while ventilation falls;<br/>capnography PACU only"}}
    S6{{"STOP 6 - 22:30 obs missed (X2,X9)<br/>FAILED BARRIER: workload, no escalation trigger,<br/>no automatic reminder; cumulative actual dose already 55.0 mg"}}
    E7["23:10 RR 4, SpO2 82%, pinpoint pupils (X1)<br/>naloxone 0.4 mg x2 + 36-hr ICU infusion; +4 days stay"]
    E8["23:40 concentration mismatch found (X2)"]
    S7{{"STOP 7 - 09:30-10:15 next day (X8)<br/>FAILED BARRIER (learning): pump tested and returned to service in 45 min;<br/>log preserved in extract only; syringe/label/door state not secured"}}
    E0 --> E1 --> S1 --> S2 --> S3 --> E4 --> S4 --> S5 --> S6 --> E7 --> E8 --> S7
    classDef stop fill:#fee2e2,stroke:#b91c1c,stroke-width:2px,color:#111;
    classDef ev fill:#e5e7eb,stroke:#475569,color:#111;
    classDef harm fill:#fecaca,stroke:#7f1d1d,stroke-width:3px,color:#111;
    class S1,S2,S3,S4,S5,S6,S7 stop;
    class E0,E1,E4,E8 ev;
    class E7 harm;
```

| Stop | Time | What would have stopped the event | Barrier that failed | Class |
|---|---|---|---|---|
| 1 | 18:10–18:14 | Right syringe taken; barcode scan | Look-alike packaging, adjacent pockets, scan OFF, interruption | UE-D / N |
| 2 | 18:21–18:22 | Concentration seen and challenged | Default pre-highlighted, 14-pt identical lines, 1.6 s acceptance | UE-D |
| 3 | 18:24 | Independent read of syringe label vs screen | Label hidden, mass-only review, single ENTER, no user ID | UE-D / N |
| 4 | 21:05–21:50 | Family not pressing, or handset blocked | Unlabelled handset, no instruction | UE-D |
| 5 | 21:15–21:20 | Alarms acted on, ventilation assessed | Silenced as artefact, volume 3/10, O₂ masking, no capnography | UE-D / N |
| 6 | 22:30 | Observation round catches sedation | Missed check; no automatic prompt | N |
| 7 | next day 09:30–10:15 | Evidence secured for learning | Returned to service within 45 min | N |

### PCA-1.4 Exhibit Inconsistencies & Questionable Statements (`>=4` Required — 6 listed)

> All quotations below are verified verbatim against Brief §9 (`HFE_Team_Project_1_v2.pdf`, pp. 23–26).

| Conflict ID | Conflicting Exhibits | Statement A | Statement B | Accepted Version & Forensic Reason |
|---|---|---|---|---|
| `CONF-01` | X10 vs X4, X5, X7, X6 | X10 (p. 26): *"Classification: Human error. No device involvement. Not reportable to the regulator."* | X4 (p. 24): *"Barcode: DISABLED"*, *"1 mg/mL (screen displayed for 1.6 s)"*, *"ENTER pressed (no identity captured)"*; X5 (p. 25): *"identical 14-point text"*, *"pre-highlighted in reverse video"*; X7 (p. 25): Morphine *"1 mg/mL; 5 mg/mL"*, Default *"1 mg/mL"* | **B.** X10 is a conclusion written after blaming two nurses; X4/X5/X7 are objective records. "No device *fault*" (true, X8) is not "no device *involvement*": the interface shaped the error. |
| `CONF-02` | X9 vs X3-b, X4, X5 | X9 (p. 26, item 5): *"An independent double-check is required for all high-alert infusions. Definition: a second registered nurse verifies the pump settings against the prescription."* | X3-b (p. 24): *"I read the review screen... The syringe is behind the locked cover, and the label faces the back of the pump. We never open the cover for the check. Nobody does; it takes a key."* + X4 (p. 24): *"ENTER pressed (no identity captured)"* + X5 (p. 25): *"Volumes in mL are not shown anywhere during programming."* | **B.** The check existed on paper only. Nothing recorded a second person or a label read; the screen cannot show the physical concentration. |
| `CONF-03` | X3-a vs X4 | X3-a (p. 24): *"I always check the order against the pump."* | X4 (p. 24): *"18:21:16 Concentration accepted — 1 mg/mL (screen displayed for 1.6 s)."* | **B for the concentration, A plausible for dose.** 1.6 s is too short to read and compare a concentration line. The nurse probably compared drug/dose, not concentration. The log is objective; the interview is recall after an adverse event (hindsight bias). |
| `CONF-04` | X3-c / X9 vs X3-e, X5 | X3-c (p. 24): *"We tell them not to, but there's no sign on the pump."* & X9 (p. 26, item 6): *"Staff should educate visitors accordingly."* | X3-e (p. 24): *"Nobody told me I shouldn't."* + X5 (p. 25): *"A grey button on a 1.5 m cord, with no label or warning against use by others."* | **X3-e + X5.** A practice with no label and no record of telling is not a barrier. Accepting X3-c would blame the family for a design gap. |
| `CONF-05` | X1 / X9 vs X2 | X1 (p. 23) & X9 (p. 26, items 1–3): *"All patients receiving opioid PCA must have continuous pulse oximetry... Supplemental oxygen is given as prescribed."* | X2 (p. 23): *"21:15, 21:18 Bedside SpO₂ alarms at 88%; each resolves within 15 s... 21:20 Nurse A silences the monitor, repositions the probe, and records 'artefact'"* + X9 (p. 26): *"alarm volume on Ward 7B is set at level 3 of 10... no central monitoring station... two capnography monitors, both in the post-anesthesia care unit."* | **B.** SpO₂ on supplemental O₂ lags hypoventilation, so oximetry alone was a weak detector. Policy compliance (A) does not show detection capability. |
| `CONF-06` | X11 vs X5, X8 | X11 (p. 26): *"Programming the concentration that matches the installed syringe is the responsibility of the clinician, as stated in IFU Section 7.3, Warning 14. The default-concentration feature is configured by the hospital's drug-library administrator. No product issue has been identified."* | X5 (p. 25): Warning 14 sits in IFU §7.3 while the syringe label is concealed behind an opaque locked door; X8 (p. 26): *"Volumetric delivery accuracy: +1.8% (specification ±5%)... No device malfunction."* | **Partly both.** The pump met its accuracy specification (X8) but a Level 3 warning cannot substitute for Level 1/2 design when foreseeable misuse (default acceptance during interruption) is known. Detailed in PCA-3. |

### PCA-1.5 Evidence Handling Commentary (`X8` Return to Service)

**Facts (`DOC`, X8, Brief §9 p. 26).** Clinical engineering received pump `PCA5-018834` at 09:30 the next day and recorded *"Returned to service 10:15"* (**45 min**). Accuracy was *"+1.8% (specification ±5%)"* and occlusion/alarm tests passed; only an event-log extract (`X4`) was downloaded (*"Event log downloaded (Exhibit X4)"*).

**What was lost or put at risk (verified against Exhibit X8, Brief §9 p. 26: X8 reports only `'+1.8% (specification ±5%)'`, passed occlusion/alarm tests, downloaded log extract `X4`, and `'Returned to service 10:15'`).**
1. **Physical state of the syringe and door:** which syringe was installed, its orientation and whether the label faced the rear (the heart of X3-b) — a test run normally opens the compartment and replaces the syringe.
2. **Full native log:** an *extract* may omit key-press sequence, per-screen dwell time (the 1.6 s figure came from the log), alarm acknowledgement events and configuration changes. Testing and power cycling can overwrite volatile state.
3. **Configuration at the time of the event:** library version (Adult Ward v2023-11), software 4.2.1, barcode setting, alarm volume, battery state.
4. **Alarm-handler evidence:** who silenced the 21:15/21:18/21:20 alarms and from where.
5. **Independent testing:** the manufacturer did not examine the device; clinical engineering tested a unit that is also part of the hospital's own incident. Conflict of interest weakens the "no device fault" finding.

**Comparison with X12 F-4 (`DOC`, Brief §9 p. 27 — fictitious teaching narrative, strictly excluded from `PCA-6` real MAUDE counts).** Report F-4 (*"PCA delivered more medication than expected. Device was returned to service before evaluation; log not retained"*) illustrates the extreme end of the same premature return-to-service failure seen in `X8` — whereas Westbrook retained at least an event-log extract (`X4`), returning a pump to service before forensic inspection completely destroys both volatile electronic logs and physical state, making it impossible to distinguish device malfunction from design-induced use error.

**Required preservation protocol (what should have happened).**
1. Tag the pump out of service and quarantine immediately after the event (23:40 mismatch found).
2. Photograph the compartment, syringe, label orientation, handset and screen before touching anything.
3. Retain the syringe and spare syringes from pocket A4 sealed, with chain-of-custody form.
4. Export the **complete native log** and configuration, hash the files, store read-only.
5. Record settings: alarm volume, library version, barcode flag, battery state.
6. Independent test with the manufacturer present; return to service only after the investigation closes.
7. Report to the manufacturer and regulator under the applicable rules (see PCA-3).

### How this was derived
- Arithmetic: mass = volume × concentration; pump uses programmed concentration (1 mg/mL), patient receives real (5 mg/mL); totals checked by two routes; ratio 5 = 5/1.
- Limits compared on the same 4-hour window (all doses inside 3 h 25 min).
- Chain classification uses the ISO 14971 four-step format and the R0 v1.1 severity scale.

### Oral defense questions
1. Re-derive the 55.0 mg figure and explain why the pump's 4-hour check did not alarm.
2. Why does the absence of any device fault (X8) not support X10's "no device involvement"? (Link to Axiom 1 and to safety vs reliability.)
3. Cross-task: which F200 design weaknesses in Module 2 resemble the PCA-500 default-acceptance and hidden-label problems, and which F5 controls address the same pattern?
