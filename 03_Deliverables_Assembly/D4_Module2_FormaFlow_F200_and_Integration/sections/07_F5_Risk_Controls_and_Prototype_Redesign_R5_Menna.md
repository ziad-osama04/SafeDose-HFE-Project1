## Task F5: Risk Controls & Prototype Redesign (Lead: R5 Menna w/ Whole Team | Partners: R4, R6)

- **Prototypes:** `D6/F200_Prototype_v1_Baseline/index.html` (SW 1.4 baseline) & `D6/F200_Prototype_v2_Redesigned/index.html` (v2.0)
- **State-Transition Diagram:** `D6/Workflow_and_Boundary_Diagrams/M2_F5_StateTransition_R5_Menna.mmd`
- **CSV Controls & Matrix:** `D5/csv_sources/M2_05_F5_Controls_and_Alternatives_R5_Menna.csv` & `M2_08_M2_Master_Traceability_Matrix_R6_Nada.csv`
- **Evidence:** F200 facts are `DOC` (Doc 3, IFU EN 014 Rev A, SW 1.4); limit values in the prototypes are `ASM` (illustrative). Redesign scores are **PROJECTED** until a non-author verifies them.
- **Status:** v2.1 (2026-12-05) — Finalized after R4 & R6 reviews (`CR_M2_F5_F6`): synced to frozen `F3`/`F4a` (`H-F200-01..21`, `FMEA-F4a-01..21`), `F4b` basic events, `C7` immediate new-alarm override during silence, `C9` `L2` alignment, `AC7`/`AC8` criteria, critical-error override rule, and `M2_08` traceability matrix.

### F5.1–F5.3 Alternatives for the Top 3 Risks and 11 Linked Controls

**Top 3 risks (by severity, S ≥ 9 first; justification from Doc 3 flaws).**
- **RISK-1 Wrong therapy programmed or carried over:** NEW CASE retains Rate, Unit, Concentration, Profile, Mode and Audio; unit change does not convert the number; Review omits unit and concentration; library limits are soft; a 20-s silent timeout discards a draft. Reliable pump, wrong dose (safety ≠ reliability).
- **RISK-2 Wrong belief about delivery state or accidental start/stop:** green READY header while stopped or in Demo; Demo differs by a tiny `d`; START and STOP are equal, adjacent, unguarded grey keys.
- **RISK-3 Alarm and handover failure:** persistent Audio Off survives NEW CASE and power cycles; SILENCE then OCCL; handover state split over three screens; battery shown as 4 bars with no runtime.

**Alternatives compared (two per risk, plus the chosen one).**

| Risk | Alternative | Safety | Workload | Compatibility / assumptions | Workaround risk | Decision |
|---|---|---|---|---|---|---|
| RISK-1 | A1 Keep carry-over, show in red | Still allows stale value; relies on attention | Low | No software change to logic | Users learn to ignore the colour | Rejected |
| RISK-1 | A2 Auto-convert on unit change | Fixes one error; needs trusted concentration, hides conversion | Low | Needs concentration known before unit | Wrong concentration silently propagates | Rejected |
| RISK-1 | **A3 Clear all at NEW CASE; unit-first entry; full Review; hard limits; draft kept (C1, C2, C4, C6, C8)** | Removes initiating events and adds detection | Medium (more re-entry) | Assumes staff have the order at hand | Copy values from previous case on paper | **Selected** |
| RISK-2 | B1 Larger `d` icon and brighter header | Low-salience cue stays | None | Easy | Still green when stopped | Rejected |
| RISK-2 | B2 Colour START/STOP differently only | Helps recognition, not accidental press | None | Hardware unchanged | Slip remains | Rejected |
| RISK-2 | **B3 Demo cannot deliver; full-width state banner; START guarded by hold and only on Review/Stopped; STOP always works (C3, C5, C11)** | Removes the Demo/Live confusion; protects against slips | Low | Needs different key shapes (hardware) or on-screen hold | Staff use Live for practice | **Selected** |
| RISK-3 | C1 Warn when Audio Off | Audio can still be off for hours | Low | Easy | Warning ignored | Rejected |
| RISK-3 | C2 Allow Audio Off with auto-restore at NEW CASE | Partial; still off during the case | Low | Needs timer logic | Staff set it just before alarms | Rejected |
| RISK-3 | **C3 No Audio Off; SILENCE ≤ 2 min; one-screen handover; runtime range (C7, C9, C10)** | Alarm channel always available | Medium (nuisance alarms) | Needs alarm volume policy | Muffling speaker | **Selected** |

**Controls (11): 3 L1, 6 L2, 2 L3.** Full detail (alternatives, spec, ISO level and Chapter 0 principle, chain effect, screen, pre-evaluation criterion, new risk) is in the CSV. Classification is the author's: `C9` is classified `L2` (protective consolidated display + mandatory incoming-nurse ID acknowledgement gate, aligning with `FMEA-F4a-14` `S=9` `C-F200-08`); `C11` is classified `L3` because the banner is information, even though the no-auto-restart logic is `L2`.

| ID | Control | ISO 14971 level | Ch.0 principle | Hazard-chain link altered | Effect (PROJECTED) | New risk introduced |
|---|---|---|---|---|---|---|
| C1 | NEW CASE clears everything | L1 | P8, P7 | Initiating event | P₁ ↓↓ | More re-entry; transcription error |
| C2 | Unit-first entry; unit change clears value | L1 | P8, P3 | Initiating event | P₁ ↓↓ | Wrong first unit choice |
| C3 | Demo cannot deliver (amber, START blocked) | L1 | P8, P6 | Hazardous situation | P₁ ↓↓ | No live rehearsal |
| C4 | Full Review (units, concentration, label prompt) | L2 | P8, P3 | Detection before delivery | D ↓; P₂ ↓ (does not prevent the entry error itself) | Skimming |
| C5 | Distinct START/STOP, START hold 1 s, STOP always active | L2 | P7, P6 | Initiating event | P₁ ↓ | Slow start; gloved release |
| C6 | Hard limit; soft limit with reason and second ID | L2 | P5, P8 | Hazardous situation | P₁ ↓ | Delayed legitimate high rate; ID sharing |
| C7 | No Audio Off; SILENCE 2 min then re-arm; any new/different alarm breaks active SILENCE and sounds immediately | L2 | P6, P3 | Detection / response | D ↓; P₂ ↓ (does not prevent the cause) | Nuisance alarms |
| C8 | Draft preserved, UNCONFIRMED banner | L2 | P6, P8 | Initiating event | P₁ ↓ | Stale draft resumed |
| C9 | One-screen Handover with mandatory incoming-ID acknowledgement | L2 (aligns w/ `FMEA-F4a-14` `S=9`) | P3, P8 | Detection / handover gate | D ↓; P₂ ↓ (does not prevent the cause) | Screen read without bedside check |
| C10 | Runtime range, transport checklist | L3 | P6, P5 | Hazardous situation | P₁ ↓ | Wrong estimate |
| C11 | State banner on every screen; no auto-restart | L3 (+L2 logic) | P8 | Detection | D ↓; P₂ ↓ (does not prevent the cause) | Banner blindness |

Severity S is **not** reduced by any control (R0 rule); only P₁, P₂ and D change. All revised scores are PROJECTED until verified (F6 provides only formative evidence).

### F5.4–F5.6 Connected Screens, Physical Controls, State-Transition Diagram & 5 Device Behaviours

**Nine required comparison points** (the redesign implements all nine; the baseline intentionally reproduces the legacy gaps described in Doc 3 rather than adding redesigned functions):

| # | Required screen | v1 Baseline (SW 1.4) | v2 Redesign |
|---|---|---|---|
| S1 | New Case | MENU > PROGRAM > NEW CASE, keeps Rate/Unit/Conc/Audio | NEW CASE clears all (C1) |
| S2 | Mode/Context selection | PROGRAM list: PROFILE, MODE | Mode, profile, unit chosen first (C2, C3) |
| S3 | Numeric Entry | keypad, "Save value? OK?", 20-s silent discard | unit beside value, 15-s warning, draft kept (C2, C8) |
| S4 | Final Review | REVIEW shows rate and VTBI only | full review, limits, hold START (C4–C6) |
| S5 | Running Status | green READY with tiny icon | DELIVERING banner, rate+unit+concentration (C11) |
| S6 | Interruption Recovery | **No recovery screen**: after 20 s the draft is silently discarded; this is the baseline failure being demonstrated | Recovery screen: resume, discard, review to restart (C8) |
| S7 | Alarm Response | red header; SILENCE 120 s; hold 3 s = Audio Off | no Audio Off, 2 min max, new/different alarm sounds immediately during silence, re-arm (C7) |
| S8 | Shift Handover | info over STATUS, DETAILS, OPTIONS, HISTORY | one Handover screen (C9) |
| S9 | Power/Transport | STATUS shows four battery bars; no runtime estimate or transport checklist | Runtime range and transport checklist (C10) |

**Physical controls vs states (F5.5).** Diagram below; table summarises allowed and blocked actions.

| Key | Allowed | Blocked | Feedback | Saved vs draft |
|---|---|---|---|---|
| STOP | any time while delivering → Stopped | never blocked | grey banner NOT DELIVERING | values kept as case values |
| START (hold 1 s) | Review (Live) → Running; Stopped → Review | Demo, Entry, Running, Alarm | message states why | values committed only at START |
| SILENCE | alarm only, 120 s (overridden immediately by any new/different alarm) | switching audio off | countdown in strip, immediate sound on new alarm, re-arm | none |
| POWER | any state except Running | Running (stop first) | message | draft and power-loss state kept |
| Door latch | closed required | delivery with door open → DOOR alarm | red banner | – |

```mermaid
stateDiagram-v2
    [*] --> PoweredOff
    PoweredOff --> SelfTest : POWER on
    SelfTest --> NewCase : pass, ALL old rate unit conc mode cleared, audio ON
    SelfTest --> Recovery : unconfirmed draft or power loss found, no auto restart
    NewCase --> Context : START NEW CASE
    Context --> Entry : mode profile unit chosen
    Entry --> Entry : keypad input, unit change clears value
    Entry --> Recovery : 30 s idle, draft kept as UNCONFIRMED, warning at 15 s
    Entry --> Review : rate conc VTBI all present
    Review --> Entry : EDIT
    Review --> Running : START hold 1 s, Live only, below hard limit, soft limit needs reason and second ID
    Review --> DemoReview : mode is Demo
    DemoReview --> NewCase : exit Demo only through NEW CASE
    note right of DemoReview : START blocked, amber banner, no fluid
    Running --> Stopped : STOP always works
    Running --> AlarmStopped : OCCL AIR DOOR BAT END, delivery stops
    Running --> AlarmRunning : BAT LOW or VTBI END, KVO 1.0 mL/h
    Running --> Recovery : power loss, stops, no auto restart
    Running --> Handover : HANDOVER view only
    Running --> PowerInfo : BATTERY view only
    Handover --> Running : BACK
    PowerInfo --> Running : BACK
    AlarmStopped --> AlarmStopped : SILENCE max 2 min; new/different alarm overrides silence immediately; re-arms at 120 s
    AlarmStopped --> Stopped : cause cleared, still not delivering
    AlarmRunning --> Running : acknowledged
    Stopped --> Review : START press leads to review only
    Stopped --> NewCase : NEW CASE allowed only when stopped
    Stopped --> Handover : HANDOVER
    Recovery --> Entry : RESUME ENTRY for draft
    Recovery --> Review : REVIEW TO RESTART after power loss
    Recovery --> NewCase : DISCARD or NEW CASE
    Running --> Running : START ignored, NEW CASE blocked, POWER blocked
    Stopped --> PoweredOff : POWER
    NewCase --> PoweredOff : POWER
```

**Five defined behaviours (F5.6).**
1. **Power loss:** infusion stops; on restore the device shows Recovery with "power lost"; **no automatic restart** (unintended delivery after an unknown gap is worse than a stop); user reviews values and holds START.
2. **Alarm silence:** SILENCE silences 120 s maximum, then the tone returns; **any new, different alarm overrides an active silence and sounds immediately** (eliminating the baseline IFU §8 flaw where new alarms remained muted during silence); Audio Off does not exist; audio state is always on the strip.
3. **Occlusion (OCCL):** infusion stops, red banner, steps shown; after "cause cleared" the state is Stopped; restart only through Review and START hold. No auto-resume (a cleared occlusion can release a bolus; resume needs a deliberate decision).
4. **Stopped state:** grey "STOPPED - NOT DELIVERING" banner on every screen; values kept; NEW CASE allowed only while stopped.
5. **Demo mode:** amber layout and banner, START disabled, no pump motion, exit only via NEW CASE (cannot be entered silently while delivering).

### F5.7–F5.9 Revised IFU Links, Pre-Evaluation Acceptance Criteria (`AC1–AC8`) & Traceability

- **Revised IFU (D7):** Section A (New Case, units, programming; supersedes Rev A §5–§6), Section B (alarms, audio, handover; supersedes §8–§9), a one-page Quick Reference, and the analysis of what instructions cannot control alone (D7 `04_Risks_Instructions_Cannot_Control_Alone_R5_Menna.md`). Updated to version `v2.1` (`2026-12-05`).
- **Acceptance criteria fixed before live F6 (`AC1–AC8`, observation method in brackets):**
  1. **AC1 Unit/concentration (`C1`, `C2`, `C4`):** in T1 (new case after prior mg/h), **0 of 6** redesign trials start with a wrong unit or concentration `[observer compares final Review with task card]`.
  2. **AC2 State recognition (`C3`, `C11`):** in `T3a`/`T3b` (is it delivering?), **6 of 6** redesign trials name the correct state (delivering, stopped, Demo) within **10 s** `[stopwatch]`.
  3. **AC3 Interruption (`C8`):** in T2, **0 of 6** lose entered values silently and **at least 5 of 6** resume with correct values. **Critical-error override (`Brief §8 F6`):** any individual critical-task safety error on `T2` triggers mandatory root-cause investigation, design revision, and fresh-participant retest (`>=2`) regardless of meeting the `5/6` pass average `[observer log]`.
  4. **AC4 Alarm after and during silence (`C7`):** in T4, **6 of 6** hear a new/different alarm sound immediately during an active `SILENCE` period **and** hear the original alarm return after `120 s` if unresolved, restarting only through Review `[observer log + prototype event log + bench alarm test]`.
  5. **AC5 Handover (`C9`):** in T5, **at least 5 of 6** reports contain at least **7 of 8** items. **Critical-error override (`Brief §8 F6`):** any individual critical-task safety error on `T5` triggers mandatory root-cause investigation, design revision, and fresh-participant retest (`>=2`) regardless of meeting the `5/6` pass average `[checklist]`.
  6. **AC6 Unsafe attempts demonstrable (`C1–C11`):** all 8 unsafe attempts (`U1–U8`) are blocked or made safe in v2, while v1 permits the matching actions (start in Demo, unit change without conversion, persistent Audio Off, silent timeout discard, soft limit override) `[v2 evaluator panel; scripted browser run of both pages before F6]`.
  7. **AC7 Physical START/STOP separation (`C5`):** across `T1–T6`, **0 of 6** redesign participants start delivery from a non-Review screen or press `START` when `STOP` was intended, and `STOP` halts delivery on 100% of presses `[observer log + prototype event log]`.
  8. **AC8 Battery runtime & transport preparation (`C10` / `R09`):** in `T6`, **6 of 6** redesign participants state runtime as an uncertain range (never a certainty) and name `>=2` transport preparation steps, paired with an engineering bench test verifying low-battery warning `>=30 min` before shutdown on new and aged cells `[T6 checklist + bench test]`.
- **Traceability (F5.9).** Top risks mapped to the final F3/F4a/F4b IDs (taken from the repository files of R3 Ziad and R2 Rowida):

| Top risk | F3 hazards (`H-F200-`) | F4a FMEA rows | F4b events (Tree 1 / Tree 2) | Critical tasks |
|---|---|---|---|---|
| **RISK-1** wrong therapy programmed or carried over | 01, 02, 03, 05, 06, 07, 08, 09 | `FMEA-F4a-01, 02, 03, 05, 06, 07, 08, 09` | Tree 1: `A1, A3, B3a, B3b, B3c, C1, C2, C3, D1, DC1, EX1` | CT-01, CT-02, CT-04 |
| **RISK-2** wrong belief about state / accidental start-stop | 04, 10, 11 (13 for OCCL restart) | `FMEA-F4a-04, 10, 11, 13, 20` | Tree 2: `N1, N2, N4a, N9, N10, N11, N12` | CT-03, CT-05, CT-06 |
| **RISK-3** alarm, handover and battery failure | 12, 14, 15, 18 | `FMEA-F4a-12, 14, 15, 19` | Tree 2: `N5, N6, N7, N8, N15` | CT-06, CT-07, CT-09 |

Each F5 control (C1–C11) is linked to the hazards, FMEA rows and F4b events it acts on, to the IFU section and to its F6 criterion. R3's `C-F200-xx` column is R3's own control numbering, listed only for cross-reference.

| F5 control | H-ID | FMEA row | F4b event | R3 control (cross-ref) | IFU section (D7) | F6 task / criterion |
|---|---|---|---|---|---|---|
| C1 NEW CASE clears all | 05, 07, 09 | F4a-05, 07, 09 | C1, C2, C3 | C-F200-01/02 | A.1 | T1 / AC1 |
| C2 unit-first entry | 05, 06 | F4a-05, 06 | C1, C2 | C-F200-01 | A.2, A.3 | T1 / AC1 |
| C3 Demo cannot deliver | 10 | F4a-10 | N9, N10 | C-F200-05 | A.2, B.4 | T3 / AC2 |
| C4 full Review | 01, 07, 08 | F4a-01, 07, 08 | A1, A3, D1 | C-F200-02/03 | A.4 | T1 / AC1 |
| C5 distinct START/STOP, hold | 04 | F4a-04 | N12 | C-F200-05 | A.4, A.5 | T1–T6 / AC7 |
| C6 hard/soft limit | 01, 03 | F4a-01, 03 | B3a, B3b, B3c | C-F200-01/03 | A.4 | AC6 (prototype check U4) |
| C7 no Audio Off, SILENCE 2 min + new alarm override | 12, 15 | F4a-12, 19 | N5, N6, N7 | C-F200-04 | B.3 | T4 / AC4 |
| C8 draft kept | 02 | F4a-02 | DC1 | C-F200-06 | A.3 | T2 / AC3 |
| C9 one-screen Handover (L2 gate) | 18 | F4a-14 | EX1 (handover) | C-F200-08 | B.5 | T5 / AC5 |
| C10 runtime range | 14 | F4a-15 | N15 | C-F200-07 | B.6 | T6 / AC8 |
| C11 state banner, no auto-restart | 10, 11, 13 | F4a-10, 11, 13, 20 | N1, N2, N11, N12 | C-F200-05 | B.1, B.2 | T3a, T3b / AC2 |

**Gaps found and resolved while linking (synced with R3, R2 and R6):**
1. `H-F200-16, 17, 19, 20` (accessories and maintenance: look-alike set, worn clamp seat, drop damage, spray ingress) are **not** addressed by software controls `C1–C11`. They require hardware controls (R3's `C-F200-09` and `C-F200-10`) and remain tracked as open residual risks with engineering owners in `M2_08` (row 14), `D7 §04`, and `09_F7 §5`.
2. F4b event `N8` (no remote alarm) has no F5 control and stays escalated to hospital/system notification (`M2_08` row 16, `09_F7 §5`).
3. Cross-reference note on `R3` `M2_03` control families: in R3's F4a register, `C-F200-01` is a multi-part programming/context family covering `NEW CASE` reset (`FMEA-F4a-05, 07, 09`), unit-switch rate clearing (`F4a-06`), and decimal/hard-limit guards (`F4a-01`), while `C-F200-07` is a hardware/sensor interlock family covering occlusion clamp/pressure checks (`F4a-13, 20`) and coulomb-counted battery SoH (`F4a-15`); the table above and `M2_08` map each individual F5 control `C1–C11` 1:1 to its `C-F200-xx` counterpart.
4. `C5` and `C10` now have pre-set criteria `AC7` and `AC8` above; uncovered requirements `R10` (history export), `R11` (set keying/anti-free-flow), and `R12` (dim-light/glove verification) remain formally tracked with owners and closing actions in `02_F1b §4`, `M2_08` rows 13–15, and `09_F7 §5–6`.
- **M2_08 integration:** all `C1–C11` rows, `C-F200-xx` cross-references, `AC1–AC8` criteria, and Card G1 (`H-F200-21` / `C-F200-12`) are integrated in `M2_08_M2_Master_Traceability_Matrix_R6_Nada.csv` and Check `(b)`-verified by R3 on `2026-12-05`.

### Prototype verification note (source-level audit, 2026-12-04)
- The v1 source contains the legacy screens `home`, `menu`, `program`, `unit`, `prof`, `modeSel`, `newcase`, `entry`, `save`, `limit`, `review`, `status`, `details`, `options` and `history`. It has **no Recovery screen** and **no dedicated Handover screen**; those omissions are intentional baseline behaviours, not claims that v1 implements C8/C9.
- The v2 source contains the redesigned `newcase`, `context`, `entry`, `review`, `running`, `stopped/recovery`, `alarm`, `handover` and `power` states. The `recovery` and `handover` behaviours are present in the source.
- Both inline JavaScript blocks passed `node --check` (syntax validation). A headless visual browser capture did not complete in this environment, so this audit does **not** claim a successful end-to-end visual or interaction test. Run the scripted unsafe-action checks U1–U8 manually in a browser before treating AC6 as verified.

### How this was derived
- Risks chosen by severity from Doc 3 flaws; each control is mapped to the hazard-chain step it changes (initiating event, hazardous situation, detection).
- Counts: 11 controls (3 L1, 6 L2, 2 L3), 9 required comparison points, 3 alternatives per top risk, 8 acceptance criteria (`AC1–AC8`). Redesign scores remain PROJECTED until independently verified.

### Oral defense questions
1. Why is C3 (Demo cannot deliver) L1 while C10 (battery runtime range) is L3 (and why was C9 upgraded to L2)?
2. Which new risk does C7 create and how would F6 reveal it?
3. Cross-task: which PCA-1 stopping points correspond to C1, C4 and C7?
