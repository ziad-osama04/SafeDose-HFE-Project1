## Task PCA-2: Design-Principle Analysis (Lead: R4 Aya Emad Abdellatef | Reviewer: R5 Menna)

- **Editable CSV Source:** `D5_Editable_Registers/csv_sources/M3_02_PCA2_Principle_Violations_R4_Aya.csv`
- **Note:** Converted word for word from Aya's `M3_PCA2_Principle_Analysis_R4.tex`. **Aya must read it and confirm it before pushing (single-owner file).**

Westbrook University Hospital case (fictitious). Every statement cites the exhibit it comes from (X1–X12). The causal chain is the one in PCA-1 (R5); numbers below must match PCA-1.

### PCA-2.0 Reference calculation (for consistency with PCA-1)

The log (X4) shows 2.00 mL loading volume and 11.00 mL total volume (loading + 9 delivered demands, 1 mL each). X1 states the syringe was 5 mg/mL, so the actual mass was five times the mass the pump calculated.

| Item | Prescribed / pump-calculated (1 mg/mL) | Actually delivered (5 mg/mL) | Source |
|---|---|---|---|
| Loading dose | 2 mg | 2.00 × 5 = 10 mg | X1, X4 |
| 9 demands | 9 × 1 = 9 mg | 9 × 5 = 45 mg | X4 |
| Total | 11 mg | 55 mg | X4, X1 |

Actual dose is 5 times the intended dose. The pump compared 11 mg with its 20 mg limit (X4, 22:25:10) and gave no alert, because all limits are in mass and use the programmed concentration (X7).

### PCA-2.1 Chapter 0 Violations (15 violations across all 8 principles; minimum 10 across 6)

| ID | Principle | Violation | Exhibit | Mechanism and consequence |
|---|---|---|---|---|
| V01 | 1 Seek user input | Barcode scanners were switched off hospital-wide in 2024 because they could not read the new supplier's labels. The fix removed the safeguard instead of solving the users' problem. | X3-d, X7 | Workaround after a failed design. No check of syringe against programmed drug and concentration (PB2 = 1.0). |
| V02 | 1 Seek user input | Visitors and families were not considered. The patient handset has no label or warning, and no sign is on the pump. | X5, X3-c, X3-e | Foreseeable proxy use. Daughter pressed the button 3 times (21:05–21:50). |
| V03 | 1 Seek user input | Alarm volume was reduced to level 3 of 10 after night-noise complaints, without checking the effect on alarm detection. | X9 | Complaint answered by lowering a safety signal. Less chance to hear the SpO₂ alarms (PC2). |
| V04 | 2 Design priorities | Anti-tamper door (opaque, locked) was prioritised over checking the syringe label. The label faces the rear. | X5, X3-b | Security over verifiability. No one opens the cover for the check, so the check has no access to the real concentration (PB1). |
| V05 | 2 Design priorities | The library default concentration is pre-highlighted and accepted with the same ENTER key. Speed and convenience were put above error prevention. | X5, X7, X4 | Default effect. The default (1 mg/mL) was accepted in 2 s on a screen shown 1.6 s (PA2). |
| V06 | 3 Capabilities | Both concentrations appear in identical 14-point text; the two syringes are the same size, same white label, blue band. Concentration is printed in 10-point (1 mg/mL) and 12-point (5 mg/mL). | X5, X6, X3-a | Perception limit: "the 1 and the 5 look the same". Selection and recognition errors (PA1). |
| V07 | 3 Capabilities | The design assumes undivided attention. Nurse A had 7 patients and was interrupted at the cabinet. The matrix drawer opens every pocket. | X3-a, X3-d, X2 (18:10–18:14) | Interruption: slip in retrieval. Took the front syringe from the open drawer (PA1). |
| V08 | 4 Needs and preferences | The preference for quiet nights (X9) and for fast programming (same ENTER everywhere) was met. The need of the opioid-naive 74-year-old patient (loud snoring, no OSA screen, no capnography) was not. | X1, X9 | Preference overrides a safety need. Higher P2. |
| V09 | 5 Realistic expectations | Controls depend on vigilance: IFU Warning 14, pharmacy memo ("check carefully"), ward visitor education, and the new yellow label. | X5, X6, X9, X10 | Information-for-safety only. Warnings are habituated and invisible at the moment of choice (PB1, PA1). |
| V10 | 5 Realistic expectations | "Independent double-check" is expected to catch the error, but the pump needs only ENTER, with no identity or re-entry. Nurse B read the same settings as Nurse A. | X9 (item 5), X5, X4 (18:24:03), X3-b | Check is not independent. Nurse B confirms the screen, not the syringe (PB1 = 0.30). |
| V11 | 6 Real-world demands | Both concentrations stocked side by side (A3, A4) during the shortage, with only a memo as control. | X6, X3-d | Look-alike storage under shortage. Mix-up probability rises (PA1). |
| V12 | 6 Real-world demands | Night ward with no central monitor and a low alarm volume; SpO₂ alarms (21:15, 21:18) cleared in 15 s and were classed as artefact. | X9, X2, X3-e | Alarm dismissed as artefact. Missed trend (PC2). |
| V13 | 7 Compatible designs | ENTER advances on every screen and also accepts the highlighted line. Habit from the other screens carries over to the concentration screen. | X5, X4 | Negative transfer / habituation. The highlighted value is taken as correct (PA2). |
| V14 | 8 Optimise interactions | Review screen shows mass only, never mL. At 5 mg/mL the 1 mg dose is 0.2 mL, not 1 mL; the nurse cannot see the volume. | X5, X7, X4 | No feedback that exposes the mismatch. Check matches the order (settings), not reality (PB1, PB3). |
| V15 | 8 Optimise interactions | Concentration confirmation is not forced: the screen was shown 1.6 s, and drug limits (3 mg / 40 mg) are in mass from the programmed concentration. Handset has no feedback label. | X4 (18:21:14–16), X7, X5 | Limits cannot detect a concentration error (PB3 = 1.0). |

### PCA-2.2 How the 4 Combined Flaws Defeated Both Nurses (Perceive → Process → Execute)

| Feature | Perceive | Process | Execute |
|---|---|---|---|
| Pre-highlighted default (X5, X7) | 1 mg/mL is already in reverse video; the eye goes to it first. | "It matches the order" (X3-a): a match with the order, not with the syringe. | ENTER accepted it at 18:21:16 (X4). |
| Shared ENTER key (X5) | Same key and feedback on every screen. | Habit: ENTER means "continue". | One key for advance, accept and verify (X4: 18:21:16, 18:22:41, 18:24:03). |
| Mass-only review screen (X5) | Drug, mg, minutes: no mL. | Mass matches the order, so the check seems complete (X3-b). | Confirmed without any chance to see the five-fold volume. |
| Hidden syringe label (X5) | Label faces the rear, behind a locked door. | No cue to question the concentration. Opening needs a key. | Second check done at the screen only (X3-b). |

**Nurse A (programmer).** Interrupted retrieval (V07) put the wrong syringe in the pump (PA1). The pump then offered the default she expected (V05, V13). Her statement "I didn't think the pump would let me give five times the dose" (X3-a) shows trust in the device's limits (V15).

**Nurse B (verifier).** She could perceive only the review screen (V14) and the label was hidden (V04). Her check matched the order, so she pressed ENTER (X3-b). It was a check of settings, not a check of the drug. Together the four features removed both independent chances to notice the mismatch: the two nurses were not independent barriers, they shared the same missing information. This is why PB1 should not be treated as independent of PA1/PA2.

### PCA-2.3 Oxygen + Pulse Oximetry Hypoventilation Delay (No Device Fault)

1. **Physiology.** Opioid overdose causes hypoventilation (low respiratory rate, rising CO₂). With oxygen at 2 L/min (X1), the patient's arterial oxygen stays high for a long time while ventilation falls. SpO₂ is a late signal: it measures oxygenation, not breathing (PC1 = 0.35).
2. **Observed.** SpO₂ was 97% at 19:30, 96% at 20:30 and 94% at 21:30 (X2), while sedation rose to 2 and the respiratory rate fell from 16 to 12/min. The two brief alarms at 88% (X2) fitted an "artefact" explanation; nobody saw the trend. The 22:30 observation was missed (X2).
3. **Capnography.** Recommended but only two monitors, both in the post-anaesthesia unit (X9). The ward had no monitor that detects hypoventilation directly.
4. **No fault.** The pump delivered +1.8% from the programmed volume (X8) and the monitor reported correctly. Oximeter, oxygen and pump each worked as designed, yet together they masked the sign. This is a hazardous situation that arises in normal use (Axiom 1, Notes 1.2). The error is in the design of the monitoring system (a late indicator, low alarm volume, no central station) and not in a failed component.
5. **Link to the fault tree.** PC1 (oxygen masks SpO₂), PC2 (alarm not heard or dismissed) and PC3 (observations missed). The OR gate of PC is the same event set as V03, V12 and the oximetry argument.

### PCA-2.4 Link to PCA-4 and PCA-7

| PCA-4 event | Violations | Control direction (to PCA-7) |
|---|---|---|
| PA1 | V06, V07, V11 | Single-concentration stocking; separate drawers or lidded pockets (inherent / protective). |
| PA2 | V05, V13 | No pre-selected concentration; forced choice (inherent). |
| PB1 | V04, V09, V10, V14 | Independent re-entry; volume shown beside mass; label visible through the door (protective). |
| PB2 | V01 | Barcode verification for high-alert drugs (protective). |
| PB3 | V14, V15 | Limits in volume or concentration-aware limits (inherent). |
| PC1–PC3 | V03, V08, V12 | Capnography for high-risk patients; alarm volume policy; central monitoring (protective). |
