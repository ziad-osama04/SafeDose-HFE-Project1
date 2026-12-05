## Task K5: Use-Related FMEA / URRA of Critical Tasks (Lead: R5 Menna Atef | Reviewer: R4 Aya)

- **Editable CSV Source:** `D5_Editable_Registers/csv_sources/M1_04_K5_URRA_Critical_Tasks_R5_Menna.csv`
- **Scales:** R0 v1.1 10-point S, O (ordinal, evidence tag `[T/R/SD/J]`) and D. Stage: **P** = Perception, **Pr** = Processing/interpretation, **E** = Execution.
- **Evidence:** K3 IFU facts are `DOC` (Doc 2, Rev C: W-14–W-18, W-22–W-33, C-04–C-12); events and rates are those of Brief §5.8 D8 as quoted in the repository. `O` tags: `[R]` reported (D7), `[SD]` similar device (K2), `[J]` team judgment.
- **Status:** v2 (2026-12-05) — Finalized after R4 Aya's `CR_M1_K5` review (added `U-C9` for `TE-K2` cause 4 battery depletion, added `U-D1` for `I4` clinic-portal unit mismatch, explained `H2` coverage, and stated Task (a) caregiver applicability).

### K5.1 Hierarchical Task Analysis (3 Critical Tasks — Adult & 9-Year-Old Caregiver)

**Task (a) Infusion-set change** (adult user; the caregiver performs the same steps for the child)
```
0   Change infusion set
1.0 Prepare                     1.1 wash hands, gather set, insulin (check not heat-exposed/expired)   1.2 stop/suspend insulin delivery
2.0 Rewind                      2.1 rewind pump piston   2.2 remove old reservoir
3.0 Load reservoir              3.1 draw insulin, remove air   3.2 check volume vs expected use   3.3 load reservoir
4.0 Fill Tubing                 4.1 CONFIRM SET IS DISCONNECTED FROM BODY (W-16)   4.2 press Fill   4.3 watch drops at tip   4.4 stop when primed (max 30 U)
5.0 Insert set                  5.1 choose site   5.2 insert cannula   5.3 check seating
6.0 Fill Cannula                6.1 select amount (0.3 or 0.7 U per set type)   6.2 confirm
7.0 Resume and verify           7.1 resume delivery   7.2 check status screen
```
Critical steps: 3.2, 4.1–4.4 (U-A1, U-A5), 5.3, 6.1.
*Caregiver-of-9-year-old branch:* the caregiver performs the same physical set-change steps for the child; no separate set-change row is required because `U-A1`–`U-A6` apply unchanged.

**Task (b) Remote meal bolus sent from the app**
```
0   Give meal bolus remotely
1.0 Prepare               1.1 unlock phone   1.2 open control app (not Follow)
2.0 Determine dose        2.1 count carbs   2.2 apply ratio   2.3 consider insulin on board
3.0 Enter dose            3.1 key digits   3.2 read back dose with decimal point
4.0 Send                  4.1 confirm   4.2 wait up to 60 s   4.3 read result
5.0 Handle uncertainty    5.1 if timeout: check pump History BEFORE any Try again?
```
*Adult branch:* user is the patient, PIN usually off, 25 U default maximum. Steps 3.2, 4.3, 5.1 are the critical ones (U-B1–B3).
*Caregiver-of-9-year-old branch:* adds **1.3 hand phone back to adult after use (W-25)**, **1.2a choose control app vs Follow app (W-26)**, **2.2a apply child's settings, not the adult's**, **2.4 confirm child has eaten**. Critical steps: 1.3, 1.2a, 2.2a, 2.4 (U-B4–B7).

**Task (c) Recognising and responding to Auto Mode exit overnight**
```
0   Respond to Auto Mode exit
1.0 Be notified           1.1 pump: grey M + 1 beep   1.2 phone alert (Sync, Quiet Hours, Android background)   1.3 Follow alert (child)
2.0 Wake and perceive     2.1 hear/feel alert   2.2 open app/pump   2.3 read mode and glucose
3.0 Interpret             3.1 recognise Manual mode   3.2 know Safe Basal lasted 20 + 90 min   3.3 judge stale Manual basal
4.0 Act                   4.1 treat low or correct high   4.2 review basal   4.3 resume Auto Mode when conditions allow
5.0 Confirm               5.1 verify glucose trend   5.2 clear alert
```
*Adult branch:* the user is asleep and alone; steps 1.1–1.2, 2.1, 3.3 are critical (U-C1–C5).
*Caregiver branch:* alert arrives by Follow after cloud delay (W-33), caregiver is in another room, must act remotely or go to the child; steps 1.3, 2.1, 4.1 are critical (`U-C6–C8`). Including bedtime battery charging per IFU §3 C-03 gives `U-C9`.

**Task (d) Clinic-portal settings upload** (clinician/user reviewing transferred therapy settings)
```
0   Upload & accept clinic-portal changes
1.0 Upload from Portal 3.1        1.1 select profile, transmit settings without unit field (D3.4)
2.0 Review on pump                2.1 read generic "7 changes. Accept?" prompt (W-32 / C-10)
3.0 Confirm                       3.1 press Accept without verifying mg/dL vs mmol/L unit match
```
Critical step: 3.1 (`U-D1`).

### K5.2 URRA Table (23 rows: 6 for (a), 7 for (b), 9 for (c), 1 for (d); 12 rows with S ≥ 9)

| ID | Task / user | Step | Use error | Stage | S | O [tag] | D | RPN | S≥9 | K4 link |
|---|---|---|---|---|---|---|---|---|---|---|
| U-A1 | (a) Set change - adult | Fill Tubing | Presses Fill Tubing while set is still connected to the body | E | 9 | 6 [R] | 7 | 378 | **YES** | I3 |
| U-A2 | (a) Set change - adult | Load reservoir | Loads too little insulin or misses low reservoir level before bed | Pr | 7 | 5 [J] | 5 | 175 | no | TE-K2 cause 3 (empty reservoir) |
| U-A3 | (a) Set change - adult | Insert set | Inserts set with kinked or poorly seated cannula; does not notice | E | 7 | 5 [SD] | 6 | 210 | no | TE-K2 causes 1-2 (occlusion / cannula dislodgement) |
| U-A4 | (a) Set change - adult | Fill Cannula | Selects wrong fill amount (0.3 vs 0.7 U) | Pr | 3 | 4 [J] | 8 | 96 | no | None: 0.4 U is below any TE-K1/TE-K2 threshold |
| U-A5 | (a) Set change - adult | Fill Tubing | Stops tubing fill early, leaving air or incomplete prime | Pr | 5 | 5 [J] | 6 | 150 | no | TE-K2 cause 1 (delivery interrupted) |
| U-A6 | (a) Set change - adult | Load reservoir | Fills reservoir with heat-exposed or expired insulin | Pr | 7 | 4 [J] | 8 | 224 | no | TE-K2 cause 6 (heat-degraded insulin) |
| U-B1 | (b) Remote bolus - adult | Enter dose on app | Confirms 25.0 U when 2.5 U intended (decimal/digit slip) | E | 9 | 6 [SD] | 6 | 324 | **YES** | I2 (G1) |
| U-B2 | (b) Remote bolus - adult | 60-s timeout | Taps Try again? after timeout although first bolus was delivered | Pr | 9 | 5 [J] | 8 | 360 | **YES** | I2 (G1) |
| U-B3 | (b) Remote bolus - adult | Confirm result | Assumes remote bolus failed; doses again on the pump | Pr | 9 | 4 [J] | 7 | 252 | **YES** | I1 + I2 (G1) |
| U-B4 | (b) Remote bolus - caregiver of 9-yo | Phone handoff | Child sends bolus from unlocked phone | E | 9 | 5 [J] | 8 | 360 | **YES** | I2 (G1) |
| U-B5 | (b) Remote bolus - caregiver of 9-yo | Choose app | Uses Follow app expecting to bolus; Follow is restricted (W-26) | Pr | 5 | 6 [J] | 6 | 180 | no | None for TE-K1 (omission); TE-K2 context only |
| U-B6 | (b) Remote bolus - caregiver of 9-yo | Enter dose | Uses adult carb ratio or dose; 25 U cap passes it | Pr | 9 | 4 [J] | 7 | 252 | **YES** | I2 (G1) |
| U-B7 | (b) Remote bolus - caregiver of 9-yo | Confirm before meal | Boluses full meal before child has eaten; child eats less | Pr | 9 | 6 [J] | 8 | 432 | **YES** | None (dose as intended): covered by H1/H4 detection branch |
| U-C1 | (c) Auto Mode exit overnight - adult | Perceive exit | Sleeps through exit: grey M and one beep only | P | 7 | 6 [J] | 8 | 336 | no | TE-K2 cause 5 (Auto exit to unsuitable Manual basal) |
| U-C2 | (c) Auto Mode exit overnight - adult | Receive alert | Misses alert because Sync Quiet Hours / vibrate-only mutes pump and phone together | P | 9 | 6 [R] | 8 | 432 | **YES** | CCF1 |
| U-C3 | (c) Auto Mode exit overnight - adult | Receive alert | Android OS kills app; phone alert never sounds | P | 7 | 4 [J] | 8 | 224 | no | H3 |
| U-C4 | (c) Auto Mode exit overnight - adult | Respond | Hears alert but delays or skips treatment | Pr | 9 | 4 [J] | 6 | 216 | **YES** | H4 |
| U-C5 | (c) Auto Mode exit overnight - adult | Resume Auto | Resumes Auto without checking stale Manual basal | Pr | 7 | 4 [J] | 7 | 196 | no | TE-K2 cause 5 |
| U-C6 | (c) Auto Mode exit overnight - caregiver of 9-yo | Receive alert | Relies on Follow app alert delayed by internet lag (W-33) | P | 9 | 5 [J] | 7 | 315 | **YES** | H3 + H4 |
| U-C7 | (c) Auto Mode exit overnight - caregiver of 9-yo | Respond | Acknowledges Follow alert from another room, does not check child | Pr | 9 | 5 [J] | 7 | 315 | **YES** | H4 |
| U-C8 | (c) Auto Mode exit overnight - caregiver of 9-yo | Understand Safe Basal | Believes Safe Basal protects all night; it lasts 20 + 90 min then exits to Manual | Pr | 7 | 5 [J] | 8 | 280 | no | TE-K2 cause 5 |
| U-C9 | (c) Auto Mode exit overnight - adult / caregiver | Charge & battery check (C-03) | Fails to charge before bed or ignores low-battery warning until overnight shutdown | P | 7 | 5 [J] | 6 | 210 | no | TE-K2 cause 4 (battery depletion) |
| U-D1 | (d) Clinic-portal settings upload - clinician / user | Review & accept upload (W-32 / C-10) | Accepts "7 changes. Accept?" with mismatched mg/dL vs mmol/L ISF/carb-ratio units | Pr | 9 | 4 [J] | 8 | 288 | **YES** | I4 (G1) |

Full columns (cause, hazardous situation, harm, existing control, summative flag) are in the CSV. Highest RPN: U-B7 (RPN 432); U-C2 (RPN 432); U-A1 (RPN 378); U-B2 (RPN 360); U-B4 (RPN 360). **RPN ranks work only**: for example U-A6 (S = 7, RPN 224) ranks above U-C4 (S = 9, RPN 216), yet only U-C4 carries the override; any S = 9 row needs a design control even if its RPN is modest (K5.3).

### K5.3 Severity Override List (S ≥ 9)

Every row below needs **at least one L1 or L2 control regardless of RPN**; text, labels and training (L3) do not satisfy the override (R0 v1.1). The control numbers refer to the six mandatory K6 redesigns (K6-1 bolus entry and dose display; K6-2 remote-bolus confirmation; K6-3 Fill Tubing step; K6-4 unit handling; K6-5 mode-transition indication; K6-6 alert architecture including CCF1).

| ID | RPN | Required design-level control (K6 mandatory redesign) | Existing control (why it fails alone) |
|---|---|---|---|
| U-A1 | 378 | K6-3 Fill Tubing disconnect interlock / relocated button | W-16 text prompt (L3) |
| U-B1 | 324 | K6-1 bolus entry/dose display | 25 U default max (L2, weak) |
| U-B2 | 360 | K6-2 remote-bolus idempotency | W-24 text (L3) |
| U-B3 | 252 | K6-2 remote-bolus idempotency | None |
| U-B4 | 360 | K6-2 mandatory caregiver authorisation | W-25 text (L3) |
| U-B6 | 252 | K6-1 bolus entry/dose display | 25 U default max (L2, weak) |
| U-B7 | 432 | K6-6 alert architecture | None |
| U-C2 | 432 | K6-6 break CCF1; decouple Urgent Low from DND | Urgent Low fixed at 55 mg/dL (L2, partial) |
| U-C4 | 216 | K6-6 alert architecture | Repeat alerts (L3) |
| U-C6 | 315 | K6-6 alert architecture | W-33 text (L3) |
| U-C7 | 315 | K6-6 alert architecture | None |
| U-D1 | 288 | K6-4 unit selector / mismatch rejection / itemized acceptance | W-32 / C-10 text warnings (L3) |

### K5.4 Mapping to K4 Basic Events & O vs Probability

K4 events (from R4's tree): `I1` pump bolus entry, `I2` remote bolus, `I3` Fill Tubing while connected, `I4` wrong-unit portal upload, `I5` CGM false high, `I6` pump mechanical/firmware over-delivery; `G1` (0.70, applies to I1, I2, I4), `G2` (0.20, I5), `G3` (0.01, I6); `H1` no CGM low alert, `H2` pump alert missed, `H3` phone alert missed, `H4` alert perceived but untreated, `CCF1` Sync setting defeating both alert channels. Each row's "Linked K4 Event" is in the table above. `U-D1` maps `I4 (G1)` (`HC-04`), and `U-C9` maps `TE-K2` cause 4 (battery depletion, `HC-10`), so all six `TE-K2` causes (`1–6`) and every use-related `TE-K1` initiating event (`I1–I4`) have explicit URRA rows. `H2` (pump alert missed on the pump alone) is covered jointly across `U-C1` (low-salience single-beep exit alert), `U-C2` (`CCF1` synced mute silencing pump and phone together), and `U-C3` (Android app kill leaving the pump channel as the sole alert). Rows with no K4 event and the reason: `U-A4` (0.4 U cannot reach the TE-K1 severity), `U-B5` (omission, hyperglycaemia only), `U-B7` (dose was as intended; the hazard is in the detection branch H1/H4). `I5` (CGM sensor chemistry interference) and `I6` (pump motor/firmware single fault) are non-use-error technical events covered in `K3`/`K4`/`K6`.

**Why O is not a probability.** O is an **ordinal rank** (O = 5 is not 5 %) assigned from evidence quality and safeguard strength. K4 uses **probabilities with an exposure basis**, converted to the top-event basis (e.g. I2 = 3.0×10⁻⁴ per remote bolus × 730 per year gives P ≈ 0.197 per user-year; I3 = 1.0×10⁻³ per set change × 122 = 0.115). Ranks cannot be multiplied by G or H, added in OR gates, or converted back to a rate. Two rows with the same O can have very different K4 probabilities because K4 also counts opportunities per year. RPN = S × O × D is therefore never fed into the fault tree, and the fault tree never overrides the S ≥ 9 rule.

### K5.5 Critical Tasks for IEC 62366-1 Summative Validation

**Rule used:** a task is critical if a use error on it can plausibly lead to serious harm, here **S ≥ 7** (unplanned admission or worse), whatever the RPN. **20 of 23 rows** qualify; they collapse to **six task groups** for summative testing with representative users:

1. **Fill Tubing while connected** (U-A1) — highest-severity task in set change.
2. **Remote bolus entry and confirmation, including 60-s timeout and Try again?** (U-B1–B3).
3. **Caregiver handoff and child-specific dosing** (U-B4, U-B6, U-B7) — validate with caregivers of children, not adults only.
4. **Detecting and responding to Auto Mode exit overnight and bedtime charging** (U-C1, U-C5, U-C8, U-C9), including a sleeping participant condition.
5. **Receiving and acting on exit/low alerts through Sync, Quiet Hours and Follow** (U-C2–C4, U-C6, U-C7).
6. **Reviewing and accepting clinic-portal settings uploads with unit verification** (U-D1).

Not critical (S < 7, 3 rows): U-A4 (S = 3), U-A5 (S = 5) and U-B5 (S = 5), correctable by routine care.

### How this was derived
- HTA from the IFU task order; each use error is a perception, processing or execution failure at one HTA step.
- RPN = S × O × D, computed by script and checked against the CSV; override flag = S ≥ 9.
- K4 links use event definitions in R4's role guide; O/P distinction follows R0 v1.1.

### Oral defense questions
1. Why does U-B1 get the override even if its RPN were lower than U-A2?
2. Explain in numbers why I2 (3.0×10⁻⁴ per use) is not the same thing as O = 6.
3. Cross-task: how does the 1.6 s default acceptance in PCA-1 resemble U-B1, and which F5 control addresses both?
