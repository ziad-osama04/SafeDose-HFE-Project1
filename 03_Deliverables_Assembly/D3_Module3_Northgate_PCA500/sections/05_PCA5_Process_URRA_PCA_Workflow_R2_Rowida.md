## Task PCA-5: Process URRA of the PCA Workflow (Lead: R2 Rowida Mohamed Reda | Reviewer: R4 Aya)

> **Fictional Case & R0 v1.1 Scale Notice:** Westbrook University Hospital, the Northgate PCA-500 pump, and Incident `IR-2026-04417` (Exhibits `X1–X12`) are fictional teaching materials. Scoring uses the team's declared **R0 v1.1** 10-point S/O/D scales (`S`: 1–2 negligible, 3–4 minor, 5–8 serious, 9 critical, 10 catastrophic; **$S \ge 9$ mandates a design-level control regardless of RPN**). Ordinal Occurrence (`O`) is a relative rank—never a numerical FTA probability—and is never multiplied by `PCA-4` probabilities.

- **Diagram:** `D6/Workflow_and_Boundary_Diagrams/M3_PCA5_WorkflowMap_R2_Rowida.mmd`
- **Editable CSV Source:** `D5_Editable_Registers/csv_sources/M3_04_PCA5_Process_URRA_R2_Rowida.csv`

### PCA-5.1 Eleven-Stage Workflow Map (`Prescribe -> Discontinue & Review`)

The complete clinical PCA workflow at Westbrook (Ward 7B) is mapped across 11 operational stages (`W01–W11` in `M3_PCA5_WorkflowMap_R2_Rowida.mmd`):
1. **Prescribe (`PU-01`, `PU-02`):** Anesthesia/ward prescriber orders morphine PCA (`1 mg/mL` ward standard, `X1`) without visibility of the temporary `5 mg/mL` ward-stocking shortage (`X6`) and without documented STOP-BANG OSA screening despite snoring/BMI 31 (`X1`, `X9`).
2. **Dispense & Stock (`PU-03`, `PU-04`):** Pharmacy stocks `5 mg/mL` syringes in ADC pocket A4 directly adjacent to `1 mg/mL` in pocket A3 inside an open matrix drawer (`X3-d`, `X6`); both syringes share identical 30 mL size and white/blue-band look-alike labels (`X3-a`, `X6`).
3. **Retrieve (`PU-05`, `PU-06`):** Nurse A is interrupted by a call bell after opening ADC drawer 2 (`18:10–18:14`, `X2`, `X3-a`), returns to the open matrix drawer and takes the wrong syringe; hospital-wide PCA barcode scanning has been disabled since 2024 (`X3-d`, `X4`, `X7`).
4. **Program (`PU-07` to `PU-10`):** Nurse A loads the `5 mg/mL` syringe and accepts the pre-highlighted `1 mg/mL` library default in 1.6 s using the shared `ENTER` key (`X4`, `X5`, `X7`); the review screen displays mg only (no mL volume, `X5`).
5. **Verify (`PU-11`, `PU-12`):** Nurse B performs a settings-only check (`18:24`, `X3-b`, `X4`, `X5`) without seeing the syringe label (hidden behind locked opaque cover, facing rear) and confirms by pressing `ENTER` with no badge ID or independent re-entry (`X4`, `X5`).
6. **Start (`PU-13`):** Pump delivers loading dose and demands using mass-based limits calculated from the programmed `1 mg/mL` (`11.0 mg` shown vs. `55.0 mg` actual delivered, `X4`, `X7`).
7. **Monitor (`PU-14` to `PU-18`):** `2 L/min` supplemental $O_2$ masks hypoventilation (`SpO2` 94–97%, `X1`, `X2`, `X9`); bedside alarm volume is set to `3/10` with no central station (`X9`); `21:15`/`21:18` alarms are silenced as "artefact" (`X2`, `X3-e`); `22:30` hourly check is missed under 7-patient load (`X2`, `X3-a`); sedation score 2 triggers no action (`X2`, `X9`).
8. **Educate Visitors (`PU-19`):** Unlabelled grey handset on 1.5 m cord (`X5`); daughter presses PCA button 3 times (`21:05–21:50`) while patient sleeps (`X3-e`, `X4`).
9. **Respond to Alarms / Collapse (`PU-20`):** Rapid response at `23:10` (`RR 4`, `SpO2 82%`); syringe/pump mismatch not spotted until `23:40` (`X1`, `X2`, `X3-c`).
10. **Change Syringe (`PU-21`):** Evidence gap—exhibits do not specify whether changing a syringe forces concentration re-selection (`X5`). Scored conservatively as `O = 5 [J]` (*worst-case assumption*; open action: verify Northgate `IFU §7.3` / `X5`).
11. **Discontinue & Review (`PU-22`):** Clinical engineering tests volumetric accuracy only (`+1.8%`) and returns pump to service at `10:15` next day (`X8`); Ward RCA (`X10`) classifies event as "Human error. No device involvement. Not reportable."

### PCA-5.2 Process URRA (`22` Rows Across `11` Stages; Mandatory Shortage, Proxy & Alarm-Volume Rows)

All **22 rows** (`PU-01` to `PU-22`) are recorded in `M3_04_PCA5_Process_URRA_R2_Rowida.csv` using Appendix B columns. Key highlights:
- **Mandatory Brief Rows Included:** `PU-03` (*Shortage substitution*: 5 mg/mL stocked next to 1 mg/mL in open matrix drawer, `S=10, O=6, D=8, RPN=480`), `PU-19` (*Proxy PCA*: visitor pressing unlabelled grey handset, `S=10, O=6, D=8, RPN=480`), and `PU-15` (*Alarm-volume setting*: bedside monitor set to 3/10 with no central station, `S=10, O=7, D=8, RPN=560`).
- **Severity Rule (`S = 9` vs. `S = 10`) & Override:** Consistent with `R0 v1.1`, **`S = 10` (Catastrophic)** is assigned only where the credible unrescued endpoint of that failure path is fatal respiratory arrest/death (`PU-03..PU-08`, `PU-10..PU-19`, `PU-21`), whereas **`S = 9` (Critical)** applies to upstream prescribing/library/post-event steps (`PU-01`, `PU-02`, `PU-09`, `PU-22`) where multiple downstream barriers still stand between the step and death (and `PU-20` = `S = 8`). While `PCA-1` classifies Westbrook's observed outcome (48-h ICU naloxone rescue, `X1`) as `S = 9`, `PCA-5` scores the worst-case unrescued arrest endpoint (`S = 10`) so `S >= 9` triggers mandatory design-level controls across **21 of 22 rows** regardless of RPN. All `O` scores carry the valid `R0 v1.1` tag `[J]` (team judgment on documented exhibits).
- **Proposed Controls (`C-PCA-01` to `C-PCA-13`):** Incorporates R1's `PCA-4` controls (`C-PCA-01` to `C-PCA-06`: single-concentration ward stocking, remove default, distinct labels, mandatory barcode lock-out, front label window + mL/mg review + badge 2nd entry, capnography + vol $\ge 6$ + labelled handset) plus 7 additional R2 process/design controls (`C-PCA-07` to `C-PCA-13`: EHR order-set hard stops, volume-based plausibility limits, post-harm device-hold rule, forced re-selection at syringe swap, monitor silence reason/re-alarm, e-chart sedation escalation, rapid-response PCA check). Projected RPN drops from mean `472.3` to `106.5` *(projected until verified)*.

### PCA-5.3 Mapping to `PCA-4` Basic Events & FTA/FMEA Complementarity (Notes §1.7)

| `PCA-4` Event | Matching `PCA-5` URRA Row(s) | URRA Rows With NO `PCA-4` Counterpart | Why `PCA-4` Has No Counterpart |
|---|---|---|---|
| `PA1` (ADC wrong syringe) | `PU-01`, `PU-03`, `PU-04`, `PU-05`, `PU-21` | `PU-02` (No STOP-BANG / monitoring order) | Patient susceptibility folded into `P2 = 0.25` |
| `PA2` (Default `1 mg/mL` accepted) | `PU-07`, `PU-08`, `PU-09`, `PU-21` | `PU-19` (Proxy PCA by visitor) | Proxy effect folded into `P2 = 0.25`; tree cannot target it directly |
| `PA3` (Pharmacy dispense/label) | `PU-03`, `PU-04` | `PU-20` (30-min delay in rapid response) | Occurs *after* the `TE-PCA` top event (respiratory arrest) |
| `PA4` (Library conc wrong) | `PU-09` | `PU-22` (Pump returned to service; no hold) | Organizational learning/evidence handling sits outside the fault tree |
| `PB1` (2nd-nurse check fails) | `PU-10`, `PU-11`, `PU-12` | — | — |
| `PB2` (Barcode disabled/fails) | `PU-06` | — | — |
| `PB3` (Mass-based limits blind) | `PU-10`, `PU-13` | — | — |
| `PC1` ($O_2$ masks $SpO_2$) | `PU-02`, `PU-14` | — | — |
| `PC2` (Alarm missed/artefact) | `PU-15`, `PU-16` | — | — |
| `PC3` (RR/sedation missed) | `PU-17`, `PU-18` | — | — |
| `P2` (Arrest \| undetected OD) | `PU-02`, `PU-19` | — | — |

**Complementarity of FTA and FMEA (Notes §1.7):** `PCA-4` (FTA) is top-down and Boolean—it quantifies how specific barrier failures (`PA`, `PB`, `PC`) combine to cause one defined top event (`TE-PCA`). However, FTA folds patient susceptibility and proxy-PCA into a single multiplier (`P2 = 0.25`) and omits pre-prescription risk screening (`PU-02`), post-arrest rescue (`PU-20`), and post-event device-hold/reporting (`PU-22`). Process URRA (`PCA-5`) is bottom-up across every workflow step, capturing those upstream, downstream, and organizational gaps so `PCA-7` controls cover the entire system lifecycle.
