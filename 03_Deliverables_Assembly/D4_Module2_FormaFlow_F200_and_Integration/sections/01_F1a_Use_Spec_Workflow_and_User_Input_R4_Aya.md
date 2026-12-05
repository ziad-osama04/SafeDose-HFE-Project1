## Task F1 (Part 1): Use Specification, Workflow Map & User Input (Lead: R4 Aya | Partners: R6, R5)

- **Workflow Diagram:** `D6/Workflow_and_Boundary_Diagrams/M2_F1_WorkflowMap_R4_Aya.mmd`
- **Evidence basis:** F200 facts are `DOC` (F200 IFU EN 014 Rev A, SW 1.4, section numbers cited as §). The F200 is a fictional teaching device. User input is **simulated classroom role-play** (`ASM`), not representative clinical evidence.
- **Status:** v2.1 (2026-12-05), revised after R5's and R6's reviews of the first draft (step 14 split; essential performance now covers loss of alarm signal; user-need IDs added; IFU §1 wording aligned; honest provenance of the role-play stated).

### F1.1 Use Specification & Why Rate Accuracy != Safe Delivery

**Intended purpose (`DOC` IFU §1, p. 2).** The F200 is a single-channel volumetric linear peristaltic pump intended for controlled primary delivery of compatible intravenous fluids to adult inpatients on hospital wards and during supervised intrahospital transport under the supervision of trained healthcare professionals. Scope excludes neonatal/pediatric infusion, insulin therapy, PCA, blood products, enteral/epidural/intra-arterial delivery, secondary or bolus infusions, home use, and MRI environments. It has no barcode reader, network order import, or remote alarm notification (`IFU §1, p. 2`).

**Users.**

| User | Tasks with the F200 | What they need from it |
|---|---|---|
| Experienced ward nurse | Sets up, programs, starts, responds to alarms, hands over | Fast, reliable programming under interruption |
| New or floating nurse | Same tasks on an unfamiliar unit; relies on screen cues and the IFU | Cues that do not depend on memory of other pumps |
| Pharmacist | Defines concentrations and library limits; checks orders | Unit and concentration that cannot be confused (mg/h vs mL/h) |
| Clinical engineer | Inspects, tests, investigates events after an incident | A log that shows what was changed, by whom, from what value |
| Cleaner / equipment handler | Cleans and returns the pump between patients | Pump left in a safe default state; cleanable surfaces (**no input yet, see F1.3**) |
| Patient and visitors (not operators) | Present at the bedside; may touch or comment on the pump | Pump that tolerates being touched; concerns are relayed to staff and the patient is not treated as the programmer |

**Use environments.** Ward and transport conditions that the design must tolerate: clinical gloves; alarm noise and several alarms at once; dim light at night; interruption by colleagues, patients and call bells (the IFU entry timeout is 20 s, §7); shift handover (§9); transport between areas on battery (§9); cleaning between patients (§10).

**Accessories and boundaries.** Only **F200 SET 01** is specified. Other sets are outside the specification and the ±5% accuracy claim (IFU §2, §11). Outside the baseline: barcode or EHR integration, network connection, remote alarms. Library limits exist but are all soft and can be passed with CONTINUE with no reason code (IFU §6).

**Assumed essential performance (`ASM`, to be confirmed by R6/R3).**
1. Delivers the programmed rate within ±5% at 100 mL/h (IFU §11) with SET 01.
2. Detects and signals occlusion, air, door open, end of VTBI and low or end of battery.
3. Signals those conditions **in a way that stays effective**: audible, or visible, and not latched off by a user setting. *The baseline does not meet this:* a 3 s hold on SILENCE selects Audio off, which survives NEW CASE and power cycling (IFU §8), and the pump has no remote notification (IFU §1). The SYSTEM alarm stays audible and is the only fixed audible condition.
4. Shows the user what will be delivered (rate with unit, concentration) before and during delivery. *The baseline does not meet this* (IFU §3, §6).

**Why ±5% rate accuracy alone does not guarantee safe delivery.** The accuracy figure describes how closely the motor delivers the number that was programmed with the specified set. It says nothing about whether that number, unit, concentration and mode are the right ones. A pump that delivers exactly 100.0 mL/h when 10 mL/h was intended is 100% accurate and ten times wrong (safety is not reliability). In the baseline the following all leave the accuracy intact and the patient at risk:
- **Unit and concentration.** Changing RATE UNIT does not convert the number (IFU §5). NEW CASE keeps Rate, Unit, Concentration, Profile, Mode and Audio (IFU §5), so a previous patient's mg/h value can run as mL/h. The start REVIEW omits unit and concentration (IFU §6).
- **Demo mode.** Live and Demo use the same green READY layout; only a tiny `d` differs (IFU §3, §7). A Demo pump delivers nothing while looking ready.
- **Audio off.** A pump can be accurate and silent when an occlusion occurs (IFU §8).
- **Wrong set.** Accuracy is specified only for F200 SET 01. A look-alike set changes the delivered volume.
- **Silent loss of entry.** After 20 s without touch the draft is discarded with no message (IFU §7), so the user can believe a new rate was saved while the old one runs.
- **Soft limits.** Out-of-limit values can be started with one CONTINUE (IFU §6).

### F1.2 End-to-End Workflow Map (`>=12` Task Steps with Decisions & Feedback)

The map has **18 steps**, each with a decision point (the 12 places where the user must choose between paths are drawn as diamonds). It starts at reading the order and ends at cleaning and the hand-on to the next patient. Step 14 of the first draft ("monitor, transport, handover") is now three steps (14, 15, 16) because F4a treats handover as its own high-severity step.

| Step # | Task Step | User Action | Decision Point | Pump Feedback (`DOC` SW 1.4) | Vulnerability |
|---|---|---|---|---|---|
| `01` | Read order and label | Read drug, concentration, unit, rate, VTBI | [Decision] mg/h or mL/h? | none | Unit or concentration taken from memory |
| `02` | Select pump | Inspect enclosure, mount, Live/Demo icon | [Decision] pump fit for use? | Home screen, green READY | Demo or a dropped pump not recognised |
| `03` | Fit set and load | Fit F200 SET 01, prime, load, close door | [Decision] SET 01? air, door, occlusion ok? | Door and air checks (IFU §4) | Look-alike set; free flow with door open |
| `04` | Power on, self-test | Switch on, wait for self-test | [Decision] self-test passed? | Battery shown as 4 bars, no runtime (§9) | Battery state unclear for later transport |
| `05` | NEW CASE | MENU > PROGRAM > NEW CASE | [Decision] review the six retained items? | Infused and VTBI reset to 0.0; Rate, Unit, Conc, Profile, Mode, Audio retained (§5) | Previous patient's context carried over |
| `06` | Confirm context | Check Profile (Basic/Library) and Mode (Live/Demo) | [Decision] Library or Basic? Live or Demo? | Green READY in both; tiny `d` (§3, §7) | Demo or Basic taken for the normal state |
| `07` | Set unit and concentration | RATE UNIT, concentration | [Decision] correct unit and concentration? | Unit change does not convert the number (§5) | Wrong unit or stale concentration |
| `08` | Enter rate and VTBI | Keypad entry | [Decision] "Check value" shown: CONTINUE or correct? | Generic "Save value? OK?"; soft limits (§6) | Habitual OK; out-of-limit value passed without reason |
| `09` | Interruption | Pulled away for more than 20 s | [Decision] re-enter or resume? | **No message**; draft discarded, Home returns (§7) | User believes entry was saved |
| `10` | Start review and START | Open REVIEW, press START | [Decision] matches the order? start? | Review shows Rate and VTBI but no unit or concentration; START and STOP equal grey keys (§3, §6) | Unit error not visible; wrong key pressed |
| `11` | Confirm delivering | Look at status | [Decision] delivering, stopped or Demo? | Small triangle in status strip; Demo looks like Live (§3, §7) | False belief about delivery |
| `12` | Alarm response | Respond to OCCL, AIR, DOOR, BAT, SYSTEM | [Decision] silence, clear cause, restart? | Red header; SILENCE 120 s; 3 s hold sets Audio off; ACK alone does not resume (§8) | Later alarm silent; restart without checking values |
| `13` | VTBI END | Notice end of infusion | [Decision] KVO or stopped? end or reprogram? | Drops to 1.0 mL/h KVO (§8) | KVO read as stopped or as full therapy |
| `14` | Monitor during care | Routine checks | [Decision] any change since last check? | Status icons; no remote alarm (§1, §9) | Problem unseen when staff are away |
| `15` | Transport | Move patient with pump on battery | [Decision] power and runtime enough? line and door ok? | 4 bars, nominal 4 h new, no runtime (§9) | Pump stops during delayed transfer |
| `16` | Shift handover | Tell and show the next nurse | [Decision] state, mode, unit, concentration, audio all confirmed? | State split over Home, PROGRAM and STATUS; no handover screen (§9) | Receiving nurse misses mode or Audio off |
| `17` | Review HISTORY after an event | Open HISTORY | [Decision] can the change be reconstructed? | 20 rows; SET without old or new value or operator (§9) | Cause unknown; error recurs |
| `18` | Discontinue, clean, inspect | Stop, clean, annual inspection | [Decision] Audio off or Demo left active for the next patient? | Audio off and settings persist (§8, §10) | Next case starts in a hidden state |

**Workflow diagram** (`M2_F1_WorkflowMap_R4_Aya.mmd`; rounded boxes are pump feedback):

```mermaid
flowchart TD
    S01["01 Read order and label: drug, concentration, unit, rate, VTBI"] --> D01{"Decision: order in mg/h or mL/h?"}
    D01 --> S02["02 Select pump; inspect enclosure, mount, Live/Demo icon"]
    S02 --> S03["03 Fit F200 SET 01, prime, load channel, close door"]
    S03 --> D03{"Decision: is it F200 SET 01? air, door, occlusion checks ok?"}
    D03 --> S04["04 Power on and self-test"]
    S04 --> F04(["Feedback: battery 4 bars, no runtime shown"])
    F04 --> S05["05 Select NEW CASE"]
    S05 --> F05(["Feedback: Infused and VTBI reset to 0.0; Rate, Unit, Conc, Profile, Mode, Audio RETAINED"])
    F05 --> D05{"Decision: review all six retained items?"}
    D05 --> S06["06 Confirm context: Profile Basic or Library; Mode Live or Demo"]
    S06 --> F06(["Feedback: green READY in both Live and Demo; tiny d icon only"])
    F06 --> S07["07 Set RATE UNIT and concentration"]
    S07 --> F07(["Feedback: unit change does NOT convert the number"])
    F07 --> S08["08 Enter RATE and VTBI"]
    S08 --> F08(["Feedback: generic Save value? OK?; library limits soft"])
    F08 --> D08{"Decision: Check value shown - CONTINUE or correct?"}
    D08 -->|"CONTINUE, no reason code"| S10
    D08 -->|"correct"| S08
    S08 -. "20 s without touch" .-> S09["09 Interruption: draft discarded silently, Home screen returns"]
    S09 --> D09{"Decision: user knows draft was lost?"}
    D09 -->|"re-enter"| S08
    S10["10 Start REVIEW, then press START"] --> F10(["Feedback: review shows Rate and VTBI, omits unit and concentration; START and STOP equal grey keys"])
    F10 --> D10{"Decision: matches the order? press START?"}
    D10 --> S11["11 Running: confirm that fluid is delivering"]
    S11 --> F11(["Feedback: small triangle in status strip; Demo looks the same as Live"])
    F11 --> D11{"Decision: delivering, stopped or Demo?"}
    D11 --> S12["12 Alarm response: OCCL, AIR, DOOR, BAT, SYSTEM"]
    S12 --> F12(["Feedback: red header; SILENCE 120 s; 3 s hold = persistent Audio off; ACK alone does not resume"])
    F12 --> D12{"Decision: silence, clear cause, restart?"}
    D12 --> S13["13 VTBI END: pump drops to 1.0 mL/h KVO"]
    S13 --> D13{"Decision: KVO or stopped? end infusion or reprogram?"}
    D13 --> S14["14 Monitor during care"]
    S14 --> F14(["Feedback: 4-bar battery, status icons; no remote alarm"])
    F14 --> S15["15 Transport to another area"]
    S15 --> D15{"Decision: power and runtime enough? line and door checked?"}
    D15 --> S16["16 Shift handover"]
    S16 --> F16(["Feedback: state split over Home, PROGRAM and STATUS; no handover screen"])
    F16 --> D16{"Decision: state, mode, unit, concentration, audio all confirmed?"}
    D16 --> S17["17 Review HISTORY after an event"]
    S17 --> F17(["Feedback: 20 rows; SET shows no old or new value, field or operator"])
    F17 --> S18["18 Discontinue, clean, inspect"]
    S18 --> D18{"Decision: Audio off or Demo still active for next patient?"}
    D18 -.-> S05
```

### F1.3 Structured User Input (`>=3` Roles — Revisited After F5 Redesign!)
> **Integrity Rule:** Label clearly whether each role input is `Actual Voluntary Clinician` or `Simulated Classroom Role-Play (NOT representative clinical evidence)`. NEVER fabricate!

**Provenance of the input (stated plainly).** No clinician was interviewed. The input is a classroom role-play carried out by R4, R5 and R2 (Menna and Rowida), who acted the roles from the IFU and the Brief. IFU questions Q01–Q10 were written **before** the role-play. The five conditions (gloves, noise, interruption, reduced light, shift transition) were tried in class. The one-line descriptions of the conditions were written **afterwards, with AI assistance** (this is disclosed in the AI-use statement), and they have not yet been confirmed against what was actually done. Raw notes are in the appendix (F1.6). Limits: the actors are students; R5 (an actor) is also the reviewer of this section, so R6 checks it independently; who played which role and how long each condition lasted are not recorded in the notes.
*Record completeness (`Brief §15` integrity note):* Specific actor-to-role assignments, session date, and per-condition durations were not recorded in the shared repository notes and are deliberately left unstated rather than reconstructed from memory; all simulated role-play outputs below are treated strictly as preliminary classroom design prompts (`ASM`), not representative clinical evidence.

| Role Interviewed | Status (`Actual` / `Simulated`) | Key Questions Asked | Findings That Changed Team Understanding | Post-Redesign Revisit Findings |
|---|---|---|---|---|
| Experienced nurse | **Simulated** classroom role-play, not representative clinical evidence | IFU Q01–Q10 (set-up, programming, interruption, alarms, handover), see appendix | Interruption by colleagues, patients and alarms is routine, so a 20 s silent timeout and a split handover are normal-use hazards, not rare ones (interruption and shift-transition conditions) | Not yet done (see revisit plan below) |
| New or floating nurse | **Simulated** classroom role-play, not representative clinical evidence | Same question set | Looks for the unit beside the rate and reads green READY as ready to start | Not yet done |
| Pharmacist | **Simulated** classroom role-play, not representative clinical evidence | Same question set (concentration, units, library) | mg/h and mL/h can be confused; the review screen does not show them | Not yet done |
| Clinical engineer | **Simulated** classroom role-play, not representative clinical evidence | Same question set (testing, history, set recognition) | History is not enough without old value, new value, time and operator | Not yet done |
| Cleaner / equipment handler (Brief §7.1) | **No input obtained** | Questions listed (ready to clean, hard-to-clean areas, damage reported) | **None.** This is an open gap, not an answer | Not yet done |

*Findings are aligned with `02_F1b` and bounded to the repository-verified role-play summary.*

**Open items (owner R4, tracked as open development conditions in `09_F7 §6` and `M2_08`).** (1) Cleaning role: obtain answers (label them simulated or real) or keep the gap listed in `02_F1b` and `09_F7`. (2) Role revisit after `F5` (below).

**Revisit after redesign (required by Brief F1 part 3).** The same four roles (plus the cleaner if obtained) are asked the same questions about the v2.1 prototype and the revised IFU. Questions, **no results are recorded here until they are actually collected**:

| Role | Revisit question tied to a control | Control |
|---|---|---|
| Experienced nurse | After an interruption, what does the pump show? Can you tell the draft is not active? | C8 |
| Experienced nurse | At handover, can you state delivery state, mode, rate and unit from one screen? | C9, C11 |
| New nurse | Can you tell Demo from Live and stopped from delivering without help? | C3, C11 |
| New nurse | After NEW CASE, what does the pump still remember? | C1, C2 |
| Pharmacist | Can a mg/h value be started as mL/h? What does the review show? | C2, C4 |
| Clinical engineer | What can you reconstruct from the new history and which control would you add? | R10 (no control yet) |
| All | Which of the five conditions (gloves, noise, interruption, reduced light, shift transition) will be repeated? Proposed: interruption, shift transition, reduced light. | R05, R08, R12 |

**User needs (IDs proposed by R6 for the traceability matrix; each is tied to a role or condition).**

| ID | Need | Source in the input | Requirement |
|---|---|---|---|
| U01 | See unit and concentration with the rate; unit change must not leave a wrong number | New nurse, pharmacist | R02 |
| U02 | Know at once whether the pump is delivering, stopped or in Demo, and not press the wrong key | New nurse | R03, R07 |
| U03 | Not lose an entry after an interruption | Experienced nurse | R05 |
| U04 | Hear alarms in a noisy ward, with silence that cannot become permanent | Noise condition | R04 |
| U05 | Hand over the full state from one view | Experienced nurse (shift-transition condition) | R08 |
| U06 | Know the battery runtime before transport | Transport condition (Brief) | R09 |
| U07 | Reconstruct what was changed after an incident | Clinical engineer | R10 |
| U08 | Read state and enter values with gloves and in dim light | Gloves and reduced-light conditions | R12 |
| U09 | Be protected from a non-specified set | Brief observation (look-alike set) | R11 |
| U10 | Start each patient from a clean slate | Brief observation (NEW CASE keeps settings) | R01 |
| U11 | Be stopped by a hard limit on a large entry error | Pharmacist (library) | R06 |

*U-ID status: confirmed by R4 in `CR_M2_F1b` (`U01–U11` mapped cleanly to `R01–R12`). Source provenance for `U04` (noise condition), `U06` (transport condition / Brief), `U09` (Brief look-alike set observation), `U10` (Brief `NEW CASE` observation), and `U11` (pharmacist library prompt) is explicitly retained as condition/Brief-derived rather than extrapolated from unrecorded role transcripts.*

### F1.6 Original User-Input Notes (Preserved in Appendix)
- The local file `M2_F1_Appendix_Input_Notes.txt` (R4's unedited Arabic/English classroom notes) was not committed to the shared repository prior to freeze. Per `Brief §15` and `00_SHARED_AGENT_SYSTEM_RULES.md`, no raw transcript text was reconstructed or fabricated; only the verified themes already cross-referenced in `01_F1a` Table `F1.3`, `U01–U11`, and `02_F1b` are carried forward, and full live clinician/cleaning-staff input remains a formal open condition in `09_F7 §6`.

### How this was derived
- Workflow steps and feedback are taken in IFU order (§1–§11). Decision points are the places where the user must choose and the baseline gives weak or no feedback.
- The accuracy argument uses only IFU facts: §5 (no conversion, retained settings), §6 (review, soft limits), §7 (timeout, Demo), §8 (Audio off), §2/§11 (SET 01, ±5%).
- Role findings are limited to what the repository already records from the role-play; nothing was added.

### Oral defense questions
1. Why can a pump that meets ±5% accuracy still deliver a tenfold overdose? Name two IFU facts.
2. Which steps of your workflow are decision points with no or weak pump feedback, and which hazard (F3) belongs to each?
3. Cross-task: how is the 20 s silent discard (step 09) similar to the 60 s "Try again?" timeout in K5, and which design control addresses both?
