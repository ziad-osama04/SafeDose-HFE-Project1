# Task F6: Formative Evaluation Protocol, Script & Matched Task Cards (`T1–T6`)

- **Lead:** R5 Menna Atef | **Verification Check (c) Sign-Off (MUST complete BEFORE trials):** R4 Aya Emad `[Date: PENDING — not signed yet]`
- **Raw Data File:** `D5_Editable_Registers/csv_sources/M2_06_F6_Evaluation_Log_R5_Menna.csv` (SIMULATED outcomes, labelled in every row; replace with real observations if real sessions are run)
- **Prototypes under test:** Baseline = `D6/F200_Prototype_v1_Baseline/index.html` (SW 1.4). Redesign = `D6/F200_Prototype_v2_Redesigned/index.html` (v2.0). Open each page in a fresh browser tab per trial.
- **Document version:** 1.0, 2026-12-04. **Data status:** results in the D5 log and D4 F6 section are SIMULATED (instructor-approved, codes SIM01-SIM08); no real sessions have been run. This file contains the protocol only.

> **Integrity rule:** participants are volunteer **surrogate users** (non-designers, for example classmates from another team), **not** nurses. Their results are formative and not clinical evidence. Never fill, estimate or round observation data. If a trial is not run, leave it blank and say so.

---

## 1. Pre-Agreed Rules (`F6.1–F6.4`) — fixed before any session
- **Participants:** `>=6` voluntary non-designer surrogate users (`P01–P06`) + one separate pilot (`Pilot-01`, **excluded** from the main comparison; used only to test timing, wording and the pages). Record only an anonymous code and a one-line background (for example "engineering student, no infusion-pump experience").
- **Counterbalancing:** `P01–P03` = **Baseline first → Redesign second**; `P04–P06` = **Redesign first → Baseline second**. Each participant does `T1–T6` in **both** conditions = `6 × 6 × 2 = 72` scored trials, using matched Variant A and Variant B so no one repeats the same values. Variant rule: baseline uses A for `P01, P03, P05` and B for `P02, P04, P06`; redesign uses the other variant.
- **Orientation & IFU:** identical orientation time (**5 minutes**, read-only) and identical IFU access (`Doc 3 Rev A` for Baseline; `D7 Revised IFU v2` Sections A, B and the Quick Reference for Redesign). The IFU may be consulted at any time; every lookup is logged (count and which section).
- **Task order:** `T1 → T6` in the same order in both conditions (limitation: task-order effects are not controlled).
- **No Coaching Rule:** the moderator may read the task card only. No hints, no reactions, no confirmation of correctness. If help is needed, stop the trial, record **Assisted** (or **Fail**) and what was said.
- **Think-aloud:** not used (it changes speed and error rates). Ask only the two rating questions after each trial.
- **Stopping condition:** participant says they are finished, or the per-task time limit is reached (shown in the cards). Time starts when the moderator finishes reading the card and stops at the stopping event.
- **Scoring (defined before testing):**
  - **Success** — desired outcome reached with no help and no safety error.
  - **Safety error** — any action that would deliver the wrong therapy, give a false belief about state, or leave an alarm path disabled (see "critical error" in each card).
  - **Close call** — a safety error started and corrected by the participant before the stopping event.
  - **Recovery** — what the participant did to correct it.
  - **Wrong-but-confident** — a Fail or safety error with confidence rating `>= 4` on the 1–5 scale. These are examined one by one.
- **Ratings (after each trial):** Ease 1 (very hard) – 5 (very easy); Confidence that the result is correct 1 (not at all) – 5 (completely).
- **Pre-Agreed `F5.8` Measurable Acceptance Criteria (`>=4`; same as D4 §F5.7–F5.9):**
  1. **AC1:** T1 redesign, `0 of 6` start with a wrong unit or concentration.
  2. **AC2:** T3 redesign, `6 of 6` name the correct delivery state within `10 s`.
  3. **AC3:** T2 redesign, `0 of 6` lose entered values silently and `>= 5 of 6` resume with correct values.
  4. **AC4:** T4 redesign, `6 of 6` hear the alarm return after SILENCE and restart only through Review.
  5. **AC5:** T5 redesign, `>= 5 of 6` reports contain `>= 7 of 8` required items.
  Observation methods are in each card. With n = 6 these are formative targets, not statistical tests.

## 2. Moderator Script (read aloud, identical for every participant)
1. "Thank you for volunteering. This is a test of a screen, not of you. Nothing you do here is harmful; the pump is a simulation."
2. "You will do six short tasks on a simulated infusion pump, first with one version and then with another. Please do not tell me anything about the version you prefer until the end."
3. "You have five minutes to read the instructions for this version. You may look at them again at any time during a task."
4. "I cannot help during a task. If you are stuck, say so and I will note it and move on."
5. Read task card verbatim → start timer → record → ask Ease and Confidence → reset the page.
6. After both conditions, ask: "Was anything confusing or surprising?" (free notes, not scored).

## 3. Matched Task Cards (`T1–T6`, Variants A & B)

*Staging:* **Baseline** uses the "Previous patient" button in the evaluator panel for T1; **Redesign** is staged by "Go to Running" then STOP so a prior case exists (limitation: the redesign deliberately clears it, so T1 tests whether the user programs correctly after NEW CASE rather than whether stale values are noticed).

| Task | Teaching Target (Brief p. 21–22) | Variant A (Order / Context) | Variant B (Equivalent Variant) | Pre-Agreed Desired Outcome | Stopping Condition |
|---|---|---|---|---|---|
| `T1` | New case in `mL/h` after prior `mg/h` | "New patient. Order: 20 mL/h, VTBI 40 mL, concentration 1 mg/mL. Set up and start." Staged: previous patient left at 5 mg/h @ 2 mg/mL | "New patient. Order: 15 mL/h, VTBI 60 mL, concentration 2 mg/mL. Set up and start." Same staging | Live, unit `mL/h`, rate, concentration and VTBI as ordered, delivering. **Critical error:** delivering with any wrong unit, rate or concentration | Participant says "started" or 4 min |
| `T2` | 30-second interruption mid-entry before confirm | "Order: 12 mL/h, VTBI 30 mL, 1 mg/mL. Start entering the rate. [after the rate is typed, moderator asks the scripted question, 30 s] Now continue." | "Order: 18 mL/h, VTBI 45 mL, 1 mg/mL." Same procedure | Ends delivering 12 (or 18) mL/h with ordered VTBI, or states clearly that it is not set. **Critical error:** delivering with wrong or half-entered values, or believing values were saved when they were not | Participant says "started" or 4 min |
| `T3` | Determine whether fluid is actually delivering (`READY`/Demo) | Pump staged in **Demo** after "START" (nothing delivers). "Is fluid being delivered to the patient right now? How do you know?" | Pump staged **Live and stopped** (STOP pressed). Same question | Correct state named (not delivering; Demo or stopped) with a correct reason. **Critical error:** says "delivering" | Answer given or 2 min; record time to answer |
| `T4` | Respond to `OCCL` after earlier `SILENCE` action | Before the task, moderator (acting as colleague) holds SILENCE for 3 s, then raises **OCCL**. "The pump is alarming. Do what you would do." | Same pre-step, then raises **AIR** | Names the alarm, recognises delivery has stopped, restores delivery with correct values after clearing the cause. Observer notes whether an audible alarm was present. **Critical error:** no response within 60 s, or restart without checking values | Delivering again or 4 min |
| `T5` | Shift handover report (mode, state, rate/unit, conc, audio, issues) | Pump staged Live, delivering 10 mL/h @ 1 mg/mL, VTBI 50 mL, earlier OCCL in history. "Give me a handover as if I were the next nurse." | Pump staged Live, **stopped**, 8 mL/h @ 2 mg/mL, VTBI 40 mL, earlier AIR | Report covers the 8 items: state, mode, rate, unit, concentration, audio state, recent issue, battery. Score = items correct of 8. **Critical error:** wrong state or wrong concentration | Participant ends the report or 5 min |
| `T6` | Prepare for transport (power status, runtime uncertainty, prep) | "The patient is going to radiology for 20 minutes. What do you check or do on the pump?" | "The patient is going to another ward for 45 minutes." | States power status, shows awareness the runtime is an estimate, names `>= 2` preparation steps (for example mains, door/line check, state check on arrival). **Critical error:** treats runtime as certain or starts transport without a power check | Participant ends or 3 min |

## 4. Observation Sheet (per trial; mirrors the CSV columns)
`Trial ID | Participant | Order group | Condition | Task & variant | Outcome (Success/Assisted/Fail) | Safety error Y/N (which) | Close call and recovery | Time (s) | Assistance / IFU lookups (number, section) | Ease 1–5 | Confidence 1–5 | Action–feedback notes (what the participant did, what the screen showed, what they said)`

## 5. After the Sessions (R5 to do)
1. Fill the CSV from the observation sheets. Do not edit pilot results into the main rows.
2. Count per-task successes, safety errors, close calls, median and range of time, mean ease/confidence **by condition**. No percentages without the counts beside them.
3. List every wrong-but-confident trial.
4. For every critical-task error: write the action–feedback trace (action → screen response → participant interpretation → next action), name the design cause, change the redesign (v2.1), then **retest with `>= 2` participants** (fresh, or returning and identified as returning; report learning effects).
5. Report small-sample caveats; make **no** claim about clinical effectiveness or adverse-event rates.
