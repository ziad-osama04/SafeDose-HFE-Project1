**Module 1 · Task K6**

**Risk Control, Residual Risk and Benefit–Risk (KestrelDose K3)**

# K6.0 Inputs, and three consistency points to settle before submission

K6 acts on every further-reduction or unacceptable item from K3 (HC-01…HC-16), K4 (TE-K1 baseline) and K5 (23 URRA rows, 12 with S ≥ 9). Baseline TE-K1 is taken unchanged from R4: **0.0164 per user-year (about 197 users per 12,000)**, which I re-derived (§K6.4) and reproduced.

- **R0 version.** R4 classified 0.0164 as Level 5 Frequent under R0 v1.0. Under R0 v1.1 (Brief Appendix A, per user-year) 0.0164 lies in 10⁻² ≤ p \< 10⁻¹, i.e. Level 4 Probable. With severity 4 (Critical) the cell is Unacceptable under both versions, so the conclusion stands, but K4 must cite v1.1. Under the signed R0 v1.0 the controlled value (7.0×10⁻⁴) would be Level 3 Occasional (10⁻⁴ to 10⁻³ per user-year); the region, Further reduction required, is the same under both versions.

- **Severity of TE-K1.** The Brief names the top event "severe (level 3) hypoglycaemia". R4 scored it Critical (4) from IFU W-03 (seizure, loss of consciousness, death). Under R0 v1.1, Serious (3) × Probable (4) is Further reduction required, not Unacceptable. The team must confirm S = 4 as a documented judgment (ASM); this document keeps S = 4 because the same event can reach life-threatening harm.

- **Catastrophic chains.** R3 scored HC-03, HC-05 and HC-07 as S = 5. R0 policy rule 1 says no catastrophic risk is ever acceptable, so after controls these remain **Unacceptable by policy** and cannot be closed by the benefit–risk statement (K6.7 applies only to the further-reduction region). This drives the K7 recommendation. Module 2 reaches “proceed with conditions” for the F200 although some F200 chains are also S = 5; K7 explains why: a development-gate decision differs from a release freeze.

- **G1 definition.** The Brief defined G1 as the share of users keeping the 25 U default (0.70). With the default removed (K6-1c), G1 is redefined as the probability that the clinician-set limit does not block the erroneous dose. 0.15 is an assumption and the weakest in this file. A maximum bolus cannot block a normal-sized duplicate (I2) unless the repeat itself exceeds the limit, so the benefit credited to K6-1c on I2 must be tested, not assumed (sensitivity: G1 = 0.30 gives 9.9×10⁻⁴).

- **K5 mapping resolved.** `05_K5` v2 adds `U-D1` (`I4`, `S=9`, `RPN=288`) for `HC-04` (`K6-4`) and `U-C9` (`TE-K2` cause 4, `S=7`, `RPN=210`) for `HC-10` (`K6-10c`), closing the former `I4` URRA gap.

# K6.1 Control register (K6.1–K6.3)

Hierarchy: L1 inherent safety by design · L2 protective measure built into the device/software · L3 information for safety (ISO 14971 §7.1, Notes §1.7). Staircase: 8 eliminate … 1 written warning (Notes §0.6). Principles P1–P8 = Chapter 0. Effect: P1 = probability the hazardous situation occurs; P2 = conditional probability of harm; S = severity (S is never reduced by a probability or detection control, R0 rule 5). Six mandatory redesigns are K6-1 … K6-6.

| **ID / targets** | **Control specification** | **Level · step · principle** | **Effect** | **Verification** | **New risk (Notes §1.7)** |
|---|---|---|---|---|---|
| **K6-1** bolus entry and dose display<br> Targets: HC-01; I1, G1; U-B1, U-B6 | **1a** Remove hold-to-accelerate; fixed 0.05 U steps, 0.5 U only by an explicit "coarse" key, never 5 U by holding; numeric keypad alternative.<br> **1b** Fixed-format dose (always two decimals, e.g. 02.50 U / 25.00 U) shown in large type with a read-back screen; dose above twice the user's recent largest bolus needs the digits typed again.<br> **1c** No factory 25 U default: maximum bolus is set by the clinician at onboarding (hard limit). | 1a L1 (step 8→7) · 1b L2 (step 6, forced function) · 1c L2 (step 5)<br> P8, P3, P7, P5 | P1↓ (I1), P2 via G1↓. S unchanged. | Usability test with gloves, low light and interruption; keypad/limit software verification; criterion written before testing (R0 §8.2c). | Slower urgent correction; confirmation fatigue (habituation); limit set too low causes hyperglycaemia. |
| **K6-2** remote-bolus confirmation<br> Targets: HC-02; I2, G1; U-B2, B3, B4, B6, B7 | **2a** Each remote bolus carries a unique ID; pump executes an ID at most once. "Try again?" is removed.<br> **2b** After 60 s the app shows "Check pump" and queries pump state (Delivered / Not delivered / Unknown); on Unknown, remote bolus is locked for 5 min.<br> **2c** Pump vibrates and shows "Remote bolus 4.65 U started"; Manual bolus screen shows any bolus in the last 30 min.<br> **2d** Users under 14: remote bolus needs a caregiver credential.<br> **2e** Meal bolus for ages 7–13 can be split (part now, rest after eating is confirmed). | 2a L1 · 2b L2 · 2c L2 · 2d L2 · 2e L2<br> P8, P6, P3, P5 | P1↓ (I2). Also I1 + I2 double-dose (U-B3). | Fault injection of BLE ack loss (engineering test, 1000 simulated retries: no duplicate delivery); formative test with caregivers of 7–13 users. | Legitimate retry blocked → delayed meal bolus; lock-out in emergency; BLE state ambiguity; caregiver burden. |
| **K6-3** Fill Tubing step<br> Targets: HC-03; I3; U-A1, U-A5 | **3a** Fill stops automatically at the tubing volume for the selected tubing length (60/110 cm), not at 30 U.<br> **3b** Fill is moved away from the Next position; needs a full-screen pictogram "tube removed from body" and a swipe to confirm.<br> **3c** Pressure-signature check in the first 3 s: a connected (subcutaneous back-pressure) line stops the fill and alarms. | 3a L2 (step 7; limits the dose a mistaken fill can deliver but does not remove the hazard) · 3b L2 · 3c L2 (step 6). No L1 element exists; a true L1 would make filling impossible while the set is connected (for example a separate priming connector), offered as an option for the Board.<br> P8, P3, P6, P7 | P1↓ (I3 ×0.3); adds a safeguard where D3 had none (G = 1.0 → 0.20). S not reduced (conservative). | Engineering bench test of pressure signature (open air vs cannula in tissue phantom, cold/warm, 60/110 cm); formative test of the set change by adults and caregivers. | False stops waste insulin and sets; sensor limits; user bypass habit; late-night frustration. |
| **K6-4** units and settings<br> Targets: HC-04; I4, G1; U-D1; D3.4 | **4a** Portal ISF/carbohydrate-ratio fields have a mandatory unit selector; upload is rejected if it differs from the pump unit; range plausibility check.<br> **4b** Pump acceptance screen lists each changed value with unit and old→new, large changes highlighted, accepted per group (replaces "7 changes. Accept?").<br> **4c** Unit change in the app needs confirmation and shows which stored values are affected. | 4a L2 · 4b L2 · 4c L2 (step 5–6)<br> P8, P3, P7 | P1↓ (I4 ×0.1). Also lowers G1 effect for I4. | Portal software verification (unit mismatch cases); formative test with clinicians and users on acceptance screen. | Click-through on a longer screen; portal rejects valid settings; clinician workload. |
| **K6-5** mode transition<br> Targets: HC-09; TE-K2 cause 5; U-C1, U-C5, U-C8 | **5a** Auto Mode exit shows a full-screen amber "MANUAL MODE" takeover with repeating tone and vibration until acknowledged.<br> **5b** Safe Basal shows a visible countdown to exit.<br> **5c** Mode-exit notification is exempt from Quiet Hours and from Sync mute.<br> **5d** Resuming Auto asks the user to review the Manual basal. | 5a L2 · 5b L3 · 5c L2 · 5d L2<br> P8, P6, P3 | P2↓ (detection); acts on TE-K2 branches N1–N3. TE-K1 not credited. | Overnight scenario test with sleeping surrogate users and alarm noise; software verification of exemption. | Alarm fatigue and sleep disruption → users disable alerts; false confidence in Safe Basal. |
| **K6-6** alert architecture, CCF1<br> Targets: HC-05; CCF1, H2, H3, H4; U-B7, C2, C4, C6, C7 | **6a** Sync alert settings default OFF; mute and Quiet Hours never apply to Urgent Low, Pump error, Occlusion, Battery empty or Auto Mode exit.<br> **6b** Onboarding cannot finish until Critical Alerts is explicitly allowed or refused; if refused, a persistent pump-side banner states "phone may not alert".<br> **6c** Vibrate-only is not allowed for Urgent Low (audible minimum level 3 with escalation).<br> **6d** Pump raises an alert if the app heartbeat is lost for 15 min (Android background kill).<br> **6e** Unacknowledged Urgent Low repeats and escalates to Follow after 5 min; Follow shows "last update" and raises "Follow link lost". | 6a L1 (removes CCF1 path) · 6b L2 · 6c L2 · 6d L2 · 6e L2<br> P8, P6, P5, P3 | CCF1 ×0.1; H2, H3, H4 lowered. P2 via detection. S unchanged. | Alert-delivery engineering test across 6 phone models/OS settings; night-time formative test; software verification that Urgent Low ignores Sync and DND. | Nuisance alarms, alarm fatigue; heartbeat battery drain; false escalations to caregivers; privacy. |
| **K6-7** child access<br> Targets: HC-11; U-B4 | Pump lock ON by default for users under 14, PIN set at onboarding, auto-lock after 30 s; bolus above a set size needs the caregiver PIN. | L2 · P4, P6, P8 | P1↓. Probability remains Unknown until child data exist. | Formative test with children 7–13 and caregivers; school-staff scenario. | PIN forgotten or shared; school staff cannot dose in an emergency → workaround. |
| **K6-8** Training Mode<br> Targets: HC-12 | Full-width amber "TRAINING – NOT YOUR GLUCOSE" banner with a different colour theme; auto-exit after 30 min; calculators and remote bolus disabled while on. | L2 (software: no command path, auto-exit) plus an L3 banner · P7, P8. The IFU already states that no commands are sent in Training Mode; the hazard is user confusion, so the banner is information for safety. | P1↓; probability Unknown stays flagged. | Software verification (no command path); formative test of mode recognition. | Less realistic practice; trainers need a workaround. |
| **K6-9** CGM false-high<br> Targets: HC-06; I5, G2 | Auto corrections are suppressed when the rate of change is implausible or a fingerstick disagrees; correction cap becomes IOB-aware; interferent prompt (vitamin C, hydroxyurea) at sensor start. | L2 · L3 (prompt) · P3, P8 | G2 0.20→0.10 (ASM). | Algorithm test with injected false-high traces; clinical review. | Under-correction and hyperglycaemia; more prompts. |
| **K6-10** silent under-delivery and DKA<br> Targets: HC-08, HC-10, HC-15; U-A2, U-A3, U-A6, U-C9; TE-K2 | **10a** Occlusion threshold tightened from 3.5 U to 1.0 U missed (engineering test).<br> **10b** Active alert (not text) at 90 min after a set change to check delivery response, and after 2 h above 250 mg/dL a ketone and "change set and insulin" prompt.<br> **10c** Battery alerts escalate at 20%, 10%, 5% and cannot be vibrate-only at 5%.<br> **10d** Heat: app flags "insulin may be degraded" when corrections fail to move glucose. | 10a L2 · 10b L3+L2 detection · 10c L2 · 10d L3<br> P8, P6, P5 | P2↓ (detection). TE-K2 not quantified. | Occlusion bench test; battery-depletion test; alert text tests. | More occlusion alarms and wasted sets; alert fatigue. |
| **K6-11** time zone<br> Targets: HC-14 | Pump proposes clock change from the phone on zone change; user confirms; basal schedule shown against new local time. | L2 · P8, P6 | P1↓; Unknown stays flagged. | Travel scenario formative test. | Wrong change at daylight-saving time; no phone link. |
| **K6-12** hospital admission, MRI<br> Targets: HC-13 | Persistent "MR UNSAFE: remove before scanner room" on Menu; printable hospital card produced by the app; settings export for staff. | L3 (L2 not available to manufacturer) · P5, P6 | Unknown; shifts to hospital stakeholder. | Review with hospital staff (simulated). | Card not carried; staff untrained. |
| **K6-13** wet or gloved hands<br> Targets: HC-16 | Long-press (3 s) on the physical Wake/Home button opens "Suspend delivery" with confirmation. | L2 · P6, P8 | P2↓ (urgent suspend path). | Wet/glove formative test. | Accidental suspend → under-delivery; mitigated by confirmation and reminder at 15 min. |
| **K6-14** pump fault<br> Targets: HC-07; I6, G3 | Hardware-enforced cumulative delivery cap per 30 min independent of the main processor; fault-injection tests of the watchdog. | L2 (step 6) · P5 | G3 0.01→0.001 (ASM, not credited in §K6.4). | Fault-injection engineering test (IEC 60601-2-24 method named in IFU §12.2). | Cap blocks legitimate large bolus; false trips. |

## K6.2 Mandatory redesign check and S ≥ 9 override

All six mandatory redesigns are present (K6-1…K6-6). The R0 override requires an L1 or L2 control for every row with S ≥ 9 regardless of RPN. K5 lists 12 such rows:

| **URRA row** | **RPN** | **Design-level control (L1/L2)** | **Existing control and why it fails alone**  |
|--------------|---------|----------------------------------|----------------------------------------------|
| U-A1         | 378     | K6-3a L2, 3b L2, 3c L2           | W-16 text prompt (L3)                        |
| U-B1         | 324     | K6-1a L1, 1b L2, 1c L2           | 25 U default maximum (weak L2)               |
| U-B2         | 360     | K6-2a L1, 2b L2                  | W-24 text (L3)                               |
| U-B3         | 252     | K6-2a L1, 2c L2                  | None                                         |
| U-B4         | 360     | K6-2d L2, K6-7 L2                | W-25 text (L3)                               |
| U-B6         | 252     | K6-1c L2, 1b L2                  | 25 U default passes an adult dose to a child |
| U-B7         | 432     | K6-2e L2 and K6-6 (detection) L2 | None                                         |
| U-C2         | 432     | K6-6a L1, 6c L2                  | Urgent Low fixed at 55 mg/dL (partial)       |
| U-C4         | 216     | K6-6e L2                         | Repeat alerts (L3)                           |
| U-C6         | 315     | K6-6e L2                         | W-33 text (L3)                               |
| U-C7         | 315     | K6-6e L2                         | None                                         |
| U-D1         | 288     | K6-4a L2, 4b L2, 4c L2           | W-32 / C-10 text warnings (L3)               |

**Result: 12 of 12 rows covered by at least one L1 or L2 control.** Of the 14 control groups, 13 contain an L1 or L2 element; K6-12 is L3 because the manufacturer cannot control the hospital context (the residual stays Unknown/flagged). Proportion of existing (pre-K6) controls at staircase steps 5–8 is K2 task, not repeated here.

# K6.3 TE-K1 re-estimation (K6.4): baseline vs controlled (PROJECTED)

Method: R4's tree unchanged. Per-event conversion p_year = 1 − (1 − p)ⁿ with n = 1095 pump boluses, 730 remote boluses, 122 set changes, 3 uploads per user-year (D8). Exact OR used throughout because several terms exceed 0.01. Bolus path = \[1 − (1−I1)(1−I2)(1−I4)\] × G1; fill path = I3 × G(I3); CGM path = I5 × G2; pump path = I6 × G3. O = OR of the four paths. N = 1 − (1 − H2·H3)(1 − CCF1). H = 1 − (1−H1)(1−N)(1−H4). TE-K1 = O × H × P2.

| **Parameter**                            | **Baseline (R4)** | **Controlled (PROJECTED)** | **Control** | **Basis**                                                                       |
|------------------------------------------|-------------------|----------------------------|-------------|---------------------------------------------------------------------------------|
| I1 wrong pump bolus (per bolus)          | 1.5×10⁻⁴          | 3.0×10⁻⁵                   | K6-1a,b     | ASM: acceleration and trailing-zero mechanisms removed; ×0.2                    |
| I2 duplicate remote bolus (per bolus)    | 3.0×10⁻⁴          | 3.0×10⁻⁵                   | K6-2a,b     | ASM: ×0.1; retry cannot deliver twice                                           |
| I3 fill while connected (per set change) | 1.0×10⁻³          | 3.0×10⁻⁴                   | K6-3a,b     | ASM: ×0.3 (relocated, pictogram, swipe)                                         |
| I4 wrong-unit upload (per upload)        | 2.0×10⁻³          | 2.0×10⁻⁴                   | K6-4a,b     | ASM: ×0.1; unit mandatory, mismatch rejected                                    |
| G1 limit does not block (I1,I2,I4)       | 0.70              | 0.15                       | K6-1c       | ASM: limit set by clinician; 15% still too high or wrong. Redefined (see K6.0). |
| G(I3) safeguard fails                    | 1.0               | 0.20                       | K6-3c       | ASM: pressure signature; depends on bench test                                  |
| G2 correction cap fails (I5)             | 0.20              | 0.10                       | K6-9        | ASM                                                                             |
| H2 pump alert not perceived              | 0.12              | 0.06                       | K6-6c,e     | ASM                                                                             |
| H3 phone alert not perceived             | 0.10              | 0.04                       | K6-6b,d     | ASM                                                                             |
| H4 not treated in time                   | 0.08              | 0.06                       | K6-6e       | ASM: escalation                                                                 |
| CCF1 both silenced                       | 0.03              | 0.003                      | K6-6a       | ASM: ×0.1; Sync default OFF, no mute of Urgent Low                              |
| I5, I6, G3, H1, P2                       | unchanged         | unchanged                  | —           | H1 (no CGM alert) and P2 not changed; G3 not credited                           |

| **Quantity**                                                   | **Baseline**                      | **Controlled (PROJECTED)**                |
|----------------------------------------------------------------|-----------------------------------|-------------------------------------------|
| I1 / I2 / I3 / I4 per user-year                                | 0.1515 / 0.1967 / 0.1149 / 0.0060 | 0.0323 / 0.0217 / 0.0359 / 0.00060        |
| Bolus path (with G1)                                           | 0.2257                            | 0.0081                                    |
| Fill path (with safeguard) / CGM path                          | 0.1149 / 0.0080                   | 0.0072 / 0.0040                           |
| O (over-delivery occurs)                                       | 0.3202                            | 0.0191                                    |
| N (both alerts fail incl. CCF1) / H (not detected)             | 0.0416 / 0.1712                   | 0.0054 / 0.1212                           |
| **TE-K1 per user-year**                                        | **0.0164**                        | **0.00070**                               |
| **Expected affected users per year (12,000 users)**            | **197**                           | **8.4**                                   |
| R0 v1.1 level (per user-year), S = 4 (v1.0: Level 5 → Level 3) | 4 Probable → **Unacceptable**     | 2 Remote → **Further reduction required** |
| Relative reduction                                             | —                                 | 95.8% (PROJECTED)                         |

### Which controls matter (each applied alone to the baseline)

| **Control group alone**        | **TE-K1 per user-year** | **Reduction** |
|--------------------------------|-------------------------|---------------|
| K6-1 (I1, G1)                  | 0.0078                  | 52.6%         |
| K6-6 alerts (H2, H3, H4, CCF1) | 0.0116                  | 29.2%         |
| K6-2 (I2)                      | 0.0118                  | 28.3%         |
| K6-3 (I3, safeguard)           | 0.0122                  | 25.8%         |
| K6-9 (G2)                      | 0.0163                  | 0.9%          |
| K6-4 (I4)                      | 0.0163                  | 0.7%          |
| All together                   | 0.00070                 | 95.8%         |

Reductions are not additive. K6-1 acts twice (I1 and the shared G1 that also gates I2 and I4), which is why it dominates. The result confirms R4's ranking of I2, I3 and I1.

### Robustness and what remains

- **Half-effective controls.** If every control achieves only half the assumed improvement (parameters halfway between baseline and controlled), TE-K1 = 0.0057 per user-year (about 69 users), Level 3 Occasional → still Further reduction, no longer Unacceptable. The conclusion "controls help but do not close the risk" holds.

- **Largest residual contributors** (change one value of the controlled case): H1 = 0.06 (no CGM alert) was not addressed and now dominates detection; G1 = 0.15 and the safeguard 0.20 for I3 are the weakest assumptions. Setting G1 = 0.30 gives 9.9×10⁻⁴; G(I3) = 0.5 gives 1.08×10⁻³; reverting CCF1 to 0.03 gives 8.3×10⁻⁴; reverting H4 gives 8.0×10⁻⁴; lowering H1 to 0.03 would give 5.3×10⁻⁴.

- **Severity and P2 unchanged.** P2 = 0.30 and S = 4 are not reduced by any control (R0 rule 5). A control that lowers probability keeps the original severity.

- **Limits of the model (inherited from K4).** Independence between events is assumed except CCF1; G1 is a user property applied per demand; one H value is used for all paths; the I5 path would have a larger H (K4 sensitivity 0.0184 baseline). All G, I and H parameter changes are ASM and must be verified by the tests in K6.1 before any claim of reduction.

# K6.4 Single-fault safety (K6.5)

Concept: after any one fault, basic safety (no unacceptable harm) and essential performance (here: insulin basal delivery and the Urgent Low alarm, taken as assumed essential performance, ASM) must be maintained (Notes §1.9).

| **Single fault**                | **What happens (DOC: IFU §2.2, §7.4, §8)**                                                                                                                                   | **Basic safety**                                                                                                                  | **Essential performance**                                                                | **Verdict and action**                                                                                                                                                   |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Wake/Home button stuck pressed  | Screen stays awake, Home reached repeatedly. A bolus still needs touch, Deliver and (after K6-1b) read-back. K6-13 long-press suspend must not trigger from a stuck contact. | Maintained: no delivery is started by the button alone.                                                                           | Basal delivery and alarms continue.                                                      | Pass, with a requirement: long-press suspend needs a second confirmation on screen (K6-13). Battery drain from a permanently awake screen to be tested.                  |
| Loss of Bluetooth (sensor↔pump) | No sensor values: after 20 min Safe Basal, after 90 min more Manual Mode (IFU §7.4). The pump-side Urgent Low alarm needs sensor data.                                       | Maintained for over-delivery (fixed basal), but sustained exit to a stale Manual basal can cause hypo- or hyperglycaemia (HC-09). | **Not maintained:** the hypoglycaemia alarm is unavailable (H1).                         | Fails single-fault test in baseline. K6-5 (takeover, countdown) and an escalating "sensor signal lost" alert reduce but do not remove the loss; residual flagged for K7. |
| Loss of Bluetooth (phone↔pump)  | Remote bolus and phone alerts unavailable; pump still delivers and alarms on the pump.                                                                                       | Maintained (K6-2b: lock, no duplicate).                                                                                           | Pump-side alarms maintained; the phone channel lost (this is what H3 and K6-6d address). | Pass for delivery; detection relies on one channel until K6-6d heartbeat is verified.                                                                                    |

# K6.5 Safety versus reliability (K6.6)

- **Reliable but unsafe:** the bolus engine delivers within ±5% of the commanded dose (IFU §12.2) and delivers it every time, including a 25.0 U dose read as 2.5 U, and a second Try-again bolus. Accuracy is high; the workflow is unsafe (Axiom 1: no fault).

- **Safe but unreliable:** the dual-processor watchdog (D6 R-02) stops delivery on any mismatch, so a false trip interrupts therapy and costs availability, but the stopped state is the safe state and the Pump error alarm tells the user to use backup insulin (IFU §8.1).

# K6.6 Residual risk by hazard chain (projected)

Projected chain-level probabilities scale R3's K4 branch values by the controlled parameters (branch = event per year × G × H' × P2; H' = 0.1212). They are PROJECTED. Unknown stays Unknown; no Unknown is accepted (R0 rule 3).

| **HC**        | **S (R3)** | **Baseline level**    | **Projected level (per user-year)** | **R0 v1.1 region after controls**        | **Owner / next action**                    |
|---------------|------------|-----------------------|-------------------------------------|------------------------------------------|--------------------------------------------|
| HC-01         | 4          | Occ. (5.45×10⁻³)      | Remote (1.8×10⁻⁴)                   | Further reduction                        | R6/R5: verify K6-1 in formative test       |
| HC-02         | 4          | Occ. (7.07×10⁻³)      | Remote (1.2×10⁻⁴)                   | Further reduction                        | R6/R4: BLE fault-injection test            |
| HC-03         | 5          | Occ. (5.90×10⁻³)      | Remote (2.6×10⁻⁴)                   | **Unacceptable (S5, policy rule 1)**     | DRB decision; pressure signature test      |
| HC-04         | 4          | Remote (2.15×10⁻⁴)    | Improbable (3×10⁻⁶)                 | Further reduction (Critical never below) | R3: portal unit tests                      |
| HC-05         | 5          | Remote (6.2×10⁻⁴)     | Improbable (8×10⁻⁵)                 | **Unacceptable (S5, policy rule 1)**     | DRB decision; alert delivery test          |
| HC-06         | 4          | Remote (4.1×10⁻⁴)     | Remote (1.5×10⁻⁴)                   | Further reduction                        | R6: algorithm test                         |
| HC-07         | 5          | Improbable (2.6×10⁻⁸) | Improbable (1.8×10⁻⁸)               | **Unacceptable (S5, policy rule 1)**     | Fault-injection test; G3 evidence          |
| HC-08, 09, 10 | 3–4        | Remote (D7 adj)       | Lower, not quantified               | Further reduction                        | R3: quantify TE-K2 or keep flagged         |
| HC-11…HC-15   | 3–4        | Unknown               | Unknown                             | Further reduction (Unknown flagged)      | R1/R3: obtain child, travel, hospital data |
| HC-16         | 2          | Remote                | Remote                              | Acceptable (monitor escalation to S3)    | R6: monitor complaints                     |

# K6.7 Benefit–risk statement (one page)

**Scope.** Residual risks in the further-reduction region after K6 (HC-01, 02, 04, 06, 08–15), judged as a whole. HC-03, HC-05 and HC-07 stay Unacceptable under R0 and are not accepted here; they need a DRB decision or redesign.

**Benefit.** The K3 offers automated basal adjustment and correction, remote bolus convenience, a Follow function for caregivers and sensor-based alerts, which the intended users (type 1 diabetes, age 7 and over) use daily. The benefit of automated delivery over manual injections is supported by a six-month randomised trial of a commercial closed-loop system in 168 people aged 14 to 71, in which time in the 70–180 mg/dL range rose from 61% to 71% while the control group stayed at 59%; no serious hypoglycaemic events occurred and one episode of diabetic ketoacidosis occurred in the closed-loop group (Brown et al., N Engl J Med 2019;381:1707–17; E39). That is a different device and no children under 14, so it supports the kind of benefit, not the K3 itself; evidence for ages 7 to 13 must come from a separate verified source.

**Risk after controls (PROJECTED).** TE-K1 falls from about 197 to about 8 affected users per 12,000 per year (central case), and to about 69 if controls are half as effective. Most of the remaining probability sits in no-CGM-alert (H1), a limit that still does not block (G1) and the fill safeguard, all assumptions.

**Why further reduction is not possible now.** The remaining single-fault gap (sensor signal loss) and the child and travel chains lack data; further hardware changes (e.g. a connection sensor on the set) are beyond the freeze window.

**Balance and conditions.** The benefit–risk balance is favourable only if (1) K6-1, K6-2, K6-3, K6-6 are implemented and verified (not just proposed), (2) unknown-probability chains (HC-11 to HC-15) are investigated with real data after release (PMS), and (3) the three S = 5 chains are closed by redesign or an explicit DRB decision. Lacking (1) to (3), the balance is not demonstrated.

**Evidence status.** Demonstrated: baseline TE-K1 arithmetic. Modelled: all reductions. Unverified: all control effects. No claim of clinical safety is made.
