# Basis and limits of evidence

- Baseline facts come from IFU F200 EN 014 Rev A. The device is fictional.

- User input comes from R4's role-play (4 roles). It is simulated input, not representative clinical evidence. Cleaning-staff questions were not answered. Roles have not yet been revisited after redesign.

- E IDs refer to the team evidence register (R1). They show that a mechanism has been reported in real infusion pumps. They do not show how often it happens or that it happens on the F200.

- Pass levels in the requirements are design targets proposed by the team, not published standards.

# 1. Eight-principle audit

## P1 Seek user input

*Question: Whose tasks are missing from the design assumptions?*

| **Baseline feature / workflow**                                                                                                                                  | **IFU** | **Evidence**                                                                                          | **Consequence**                                                                                                                                        | **Requirement(s)**                                                                   |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|-------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| HISTORY keeps 20 events labelled START, STOP, SET, ALARM, ACK. SET shows no old or new value, field or operator; no export. Cleaning role has no recorded input. | §9, §10 | Clinical engineer (simulated): History is not enough without old value, new value, time and operator. | After an incident, the engineer cannot reconstruct what was changed. The cause stays unknown and the same error can recur. Cleaning needs are unknown. | R10. Also: collect cleaning-staff input before the next design review (open action). |

## P2 Establish design priorities

*Question: What happens when speed, safety and convenience conflict?*

| **Baseline feature / workflow**                                                                                                                                                 | **IFU** | **Evidence**                                                     | **Consequence**                                                                                                                                                                           | **Requirement(s)** |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| Holding SILENCE for 3 s selects Audio off for later patient-condition alarms; it survives NEW CASE and power cycling. Library "Check value" is passed with CONTINUE, no reason. | §8, §6  | E06; E04; classroom noise condition (alarm heard only close by). | Convenience wins over safety: a later occlusion or air alarm can be silent, and an out-of-limit value can be started with one touch. Therapy interruption or wrong dose can go unnoticed. | R04, R06           |

## P3 Accommodate capabilities and limitations

*Question: Does the design assume perfect memory, vision or mastery?*

| **Baseline feature / workflow**                                                                                                                         | **IFU** | **Evidence**                                                                                                                            | **Consequence**                                                                                                                                     | **Requirement(s)** |
|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------|-----------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| Rate is shown and edited without its unit. The start review shows Rate and VTBI but no unit or concentration. State and audio are shown by small icons. | §3, §6  | New nurse (simulated) looks for the unit beside the rate; pharmacist: mg/h and mL/h can be confused; E02, E03; reduced-light condition. | The user must remember the unit and concentration. A mg/h value can be run as mL/h or with the wrong concentration, giving over- or under-infusion. | R02, R12           |

## P4 Accommodate needs and preferences

*Question: Can different users work consistently without losing control?*

| **Baseline feature / workflow**                                                                                                     | **IFU** | **Evidence**                                                                                                | **Consequence**                                                                                                                                            | **Requirement(s)** |
|-------------------------------------------------------------------------------------------------------------------------------------|---------|-------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| Compact text is the factory display; density and brightness are user-changeable with a generic OK. Entry uses a 4-inch touchscreen. | §7, §11 | Classroom conditions: entry with gloves was difficult; unit, mode and audio could not be read in dim light. | Gloved or night-shift users may mis-enter a digit or misread a setting. Different display settings can make the same pump look different to the next user. | R12                |

## P5 Set realistic expectations

*Question: Which safeguards depend on vigilance, training or IFU recall?*

| **Baseline feature / workflow**                                                                                             | **IFU** | **Evidence**                                                              | **Consequence**                                                                                                                                                 | **Requirement(s)** |
|-----------------------------------------------------------------------------------------------------------------------------|---------|---------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| NEW CASE clears volume only. Rate, unit, concentration, profile, mode and audio stay. The IFU asks the user to review them. | §5      | Brief case: user expects a new case to clear previous settings; E02, E03. | Safety depends on checking six retained items under interruption. One missed item can apply the previous case's unit, concentration or Demo mode to a new case. | R01                |

## P6 Design for real-world demands

*Question: What happens during interruption, handover and transport?*

| **Baseline feature / workflow**                                                                                                                                                           | **IFU** | **Evidence**                                                                                                                             | **Consequence**                                                                                                                                                 | **Requirement(s)** |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| After 20 s without touch, the pump returns Home and discards the draft without a message. Handover items are split over Home, PROGRAM and STATUS. Battery shows four bars and no runtime. | §7, §9  | Experienced nurse (simulated): interrupted by colleagues, patients, alarms; interruption and shift-transition conditions; E07, E08, E12. | The user may believe a new rate was saved while the old one remains. Receiving staff may miss mode or audio state. The pump may stop during a delayed transfer. | R05, R08, R09      |

## P7 Develop compatible designs

*Question: Which familiar controls or terms could cause negative transfer?*

| **Baseline feature / workflow**                                                                                                                                                | **IFU**    | **Evidence**                                                                                         | **Consequence**                                                                                                                                         | **Requirement(s)** |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| Green READY header in both stopped and running states. Demo uses the same screen and colours. START and STOP are adjacent, equal grey keys. Other sets look similar to SET 01. | §3, §7, §2 | New nurse reads READY as ready to start; E05, E14; E10, E11; brief case: similar set on the trolley. | Habits from other devices (green means running) lead to a wrong belief about delivery. The wrong key can be pressed. A non-specified set can be loaded. | R03, R07, R11      |

## P8 Optimize interactions

*Question: Are state changes, critical controls and recovery paths clear?*

| **Baseline feature / workflow**                                                                                                                                                         | **IFU** | **Evidence**                              | **Consequence**                                                                                                                  | **Requirement(s)** |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|-------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|--------------------|
| Running is a small triangle and stopped is two bars in a status strip. The same generic OK? confirms saving, brightness and clearing volume. After an alarm, ACK alone does not resume. | §3, §8  | E05, E14; F4b Tree 2 events N2, N11, N17. | Stopped delivery can be missed. Habitual OK presses weaken confirmation. A user who only acknowledges may think therapy resumed. | R03, R02           |

# 2. Prioritized requirements

Ranking rule, applied in this order: (1) worst credible harm; (2) the baseline safeguard depends only on memory or vigilance; (3) number of workflow steps and hazards affected; (4) a design-level solution is possible. Probability is not used because it is unknown. This is an engineering judgement for the team to confirm.

| **Rank** | **R ID** | **Requirement**                                                                                                                                                                                   | **Principle** | **Type**                                           | **Measure and pass level**                                                                                     | **Test**                        | **Why this rank**                                                             |
|----------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|----------------------------------------------------|----------------------------------------------------------------------------------------------------------------|---------------------------------|-------------------------------------------------------------------------------|
| 1        | R01      | At NEW CASE the pump shall make no previous rate, unit, concentration, mode or profile active, and shall block START until each needed item is entered.                                           | P5, P3        | Safety need                                        | Inspection of all fields: none retained. Formative test: 0 of 6 starts with a previous value.                  | T1                              | Carries a whole wrong prescription context; relies only on the user checking. |
| 2        | R02      | The pump shall show every rate with its unit, clear the rate when the unit changes, and show rate + unit, concentration, calculated mL/h, VTBI, mode and audio on one review screen before START. | P3, P8        | Safety need (human memory limit)                   | Inspection: all items on one screen. T1: 0 of 6 starts with wrong unit or concentration.                       | T1                              | A unit or concentration error multiplies the dose.                            |
| 3        | R03      | Every screen shall state DELIVERING, NOT DELIVERING or DEMO in words as well as colour. Demo shall be unable to be taken for delivery.                                                            | P7, P8        | Safety need                                        | 6 of 6 name the state correctly within 10 s.                                                                   | T3                              | Therapy may be absent while everyone believes it is running.                  |
| 4        | R04      | No user action shall suppress alarm sound for more than 120 s. A new alarm shall sound even during a silence period.                                                                              | P2, P5        | Safety need (conflicts with quiet-ward preference) | Bench test of each alarm during and after silence: sound returns in all cases.                                 | T4                              | An interrupted infusion can go unheard.                                       |
| 5        | R05      | Unconfirmed entry shall not be discarded silently. The pump shall warn before timeout, keep the draft, mark it as not active and require confirmation.                                            | P6, P3        | Safety need (interruption)                         | T2: 0 silent losses; at least 5 of 6 resume with correct values.                                               | T2                              | Interruptions are normal; the old value stays active unnoticed.               |
| 6        | R06      | Library drugs shall have non-overridable hard limits. Passing a soft limit shall need a recorded reason.                                                                                          | P2, P5        | Safety need                                        | Boundary test just inside and outside each limit: 100% behave as specified.                                    | T1 variant / prototype check U4 | Catches large entry errors, but only inside a correctly chosen library entry. |
| 7        | R07      | START and STOP shall differ in shape, size and position. START shall need a deliberate action from review; STOP shall work with one press at any time.                                            | P7            | Safety need                                        | 0 unintended starts or wrong-key presses in observed tasks; STOP works in all states.                          | T1 to T6 log                    | Slip can start or fail to stop delivery.                                      |
| 8        | R08      | One handover view shall show state, mode, rate + unit, concentration, VTBI and infused, audio, power and unresolved alarms.                                                                       | P6, P8        | Safety need + user preference for one view         | At least 5 of 6 reports contain at least 7 of 8 items.                                                         | T5                              | Missed information carries errors into the next shift.                        |
| 9        | R09      | On battery the pump shall show estimated remaining time and its uncertainty, and warn early enough to act before delivery stops.                                                                  | P6, P5        | Safety need                                        | Bench test with new and aged battery: warning at least 30 min before stop. T6: runtime range stated correctly. | T6                              | Affects transport; BAT LOW gives only partial protection now.                 |
| 10       | R11      | The system shall prevent or clearly flag use of a set other than F200 SET 01, and prevent free flow when the door is opened.                                                                      | P7            | Safety need                                        | Look-alike set is rejected or flagged in every bench trial; no flow with door open.                            | New bench test                  | Severe harm possible; needs hardware work outside the software prototype.     |
| 11       | R12      | State, unit, concentration and audio status shall be readable at 1 m in reduced light, and entry shall be usable with clinical gloves.                                                            | P3, P4        | Human limitation                                   | 6 of 6 read all four correctly within 5 s in dim light; no gloved entry error left uncorrected.                | Add to T1 and T3                | Raises error chance across many tasks.                                        |
| 12       | R10      | History shall record time, changed field, old and new value, and case, and be exportable by engineering.                                                                                          | P1            | Stakeholder need (investigation)                   | Inspection: 100% of scripted changes recorded correctly.                                                       | New bench test                  | Does not stop an event directly; supports learning after it.                  |

## Preferences, limitations and safety needs

- User preference: what users like, for example keeping the last settings or a longer silence. Preferences are considered but do not override a safety need.

- Human limitation: what users cannot reliably do, for example remember a hidden unit through an interruption or read a small icon in dim light.

- Safety need: what the system must do to control a hazard, whatever users prefer.

# 3. Two trade-offs

## Trade-off 1: speed versus confirmation of critical values (R01, R02, R07)

| **Item**                | **Content**                                                                                                             |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------|
| Conflict                | Clearing the case, full review and a held START add steps. Urgent restarts become slower.                               |
| Options                 | \(a\) Keep settings and highlight them. (b) Clear all and use a full review. (c) Confirm every single field.            |
| Decision                | (b). Option (a) still relies on attention. Option (c) adds repeated prompts that users learn to accept without reading. |
| What is lost / new risk | Re-entry can introduce a typing or transcription error; more time per case.                                             |
| Check                   | T1 errors and completion time, baseline against redesign. STOP stays a single press.                                    |

## Trade-off 2: alarm audibility versus noise and alarm fatigue (R04)

| **Item**                | **Content**                                                                                       |
|-------------------------|---------------------------------------------------------------------------------------------------|
| Conflict                | Staff want quiet; patients need interruptions to be noticed.                                      |
| Options                 | \(a\) Keep Audio off with a warning. (b) Longer silence. (c) 120 s limit, new alarms still sound. |
| Decision                | (c). A warning still allows a silent pump for hours.                                              |
| What is lost / new risk | More repeated sound; staff may cover the speaker or ignore alarms.                                |
| Check                   | T4; ask participants about workarounds; review complaints about nuisance alarms.                  |

# 4. Open points

- R04 (`H-F200-12` / `FMEA-F4a-12`): requires both a 120 s cap AND that a new alarm sounds even during silence. *Resolution (`CR_M2_F1b` / `CR_M2_F5_F6`):* the immediate new-alarm-during-silence clause is now specified across `07_F5` (`C7`, `S7`), `M2_05` (`C7`), `M2_F5_StateTransition_R5_Menna.mmd`, `D7 §02` (`B.3`), and `F6` protocol (`T4` / `AC4`); remaining open development gate is live prototype v2.2 implementation plus bench and real-user `T4` verification (`M2_08` row 7).

- R06 vs. `F5 C6` (`CR_M2_F1b`): R06 sets the minimum requirement (non-overridable hard limits + recorded reason for soft-limit overrides); `F5 C6` adds a stricter second-clinician ID check, tracked as a tighter design implementation to verify in `T1`/`U4`.

- R10, R11, R12 (`Check b` / `CR_M2_F1b` owners & closing actions): **R10** (`H-F200-18` / `FMEA-F4a-14`, owner: `R6` + clinical engineering) added to post-redesign revisit plan & bench export check; **R11** (`H-F200-16, 17` / `FMEA-F4a-16, 17` at `S>=9`, owner: `R5`/`R6` + hardware engineering) tracked via `D7 §04` ("risks instructions cannot control alone") and `F7` open hardware/anti-free-flow residual risk; **R12** (owner: `R5`) dim-light & clinical-glove acceptance criteria added to `T1`/`T3`.

- No remote alarm exists (IFU §2; `H-F200-12`/`15`). It sits outside the F200 SW 1.4 redesign boundary and stays an unresolved hospital/system residual risk (`M2_08` row 16).

- User roles must be revisited after redesign (brief F1 part 3), including cleaning-staff input and `R10` (`H-F200-18`) clinical-engineering history export review.

- R1's F2 draft initially used R01 to R07 with differing meanings (`F2 R01/R02 = R01/R02`; `F2 R03 = R06`; `F2 R04 = R04`; `F2 R05 = R03`; `F2 R06 = R09`; `F2 R07 = R11`, plus `C-F200-10` drop impact outside R01–R12 SW scope); R1 synchronized `03_F2 §F2.6` and `Shared_04` to canonical `R01–R12` and `H-F200-01..20` in commit `5a43da0`.
