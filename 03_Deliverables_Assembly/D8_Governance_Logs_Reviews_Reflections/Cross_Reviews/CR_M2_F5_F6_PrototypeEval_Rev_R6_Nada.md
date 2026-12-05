# Half-Page Peer Cross-Review: M2 Tasks F5 and F6 (Prototype and Evaluation)

- **Lead Author:** R5 Menna Atef
- **Assigned Peer Reviewer:** R6 Nada Mostafa (91240813)
- **Status:** VERIFIED & APPROVED (`2026-12-05`) — Issues 1–4 addressed across `07_F5` v2.1, `08_F6`, `F6_Evaluation_Script` v1.1, `M2_05`, `M2_F5_StateTransition`, `D7 §02`, `M2_08`, and `09_F7`; live non-designer `F6` evaluation & `v2.2` prototype verification remain open `F7` conditions.

## Substantive Technical Issues Found

**Reviewed:** F5 report and controls CSV (C1 to C11), state-transition diagram, revised IFU sections A and B, quick reference, F6 report, F6 approval and deviation log, status note. The two prototypes were read as source and descriptions and were not tested by hand.

**Verified (checked against the file):** two or more alternatives for each of the three highest-priority risks; eleven controls with ISO 14971 level, principle and new risk; nine screens (S1 to S9); state-transition diagram; five acceptance criteria AC1 to AC5 written with observation rules; F6 labelled “SIMULATED” in every table; the single critical error (T5) and the v2.1 change are documented.

**Issue 1: F6 data are scripted, not observed**

The F6 report says the outcomes were scripted from the specified behaviour of the prototypes with a fixed random seed, and the 72 attempts use codes SIM01 to SIM08. The brief (F6) asks for at least six voluntary participants who did not design the interface, and §15 forbids fabricated participant data. The approval log names the instructor but has no date, and no written approval is attached. AC1 to AC5 therefore cannot be reported as met, and the T5 critical error and retest are not findings.

**Proposed fix:** Run real sessions (the prep pack in F6_Session_Prep_Pack_NOT_RESULTS is ready), even with six classmates labelled surrogate users. If the instructor has allowed simulation, attach the dated written approval and keep every figure labelled simulated. Remove any statement elsewhere (F1b, F7, K7, slides) that treats these numbers as evidence.

**Issue 2: A new, different alarm during silence is not specified**

C7 limits SILENCE to 120 s and removes Audio off, but neither C7, screen S7, IFU B.3 nor AC4 says that a new alarm sounds while a silence is active. AC4 tests only that sound returns after the silence ends. The baseline (IFU §8) is explicit that a new alarm does not override silence, so this is the exact baseline flaw.

**Proposed fix:** Specify that a new alarm sounds immediately during silence; add it to the state diagram, IFU B.3 and as a pass condition in AC4 (T4 variant: occlusion during a silence).

**Issue 3: Two controls have no pre-set criterion, and some needs have no control**

R5’s own note says C5 (START/STOP) and C10 (battery) have no acceptance criterion. Set compatibility (R3 hazards H-F200-16, 17), history, impact and cleaning damage (H-F200-19, 20) and legibility have no control in F5.

**Proposed fix:** Add dated criteria for C5 and C10 before any scored session. List the uncovered hazards as open residual risks with an owner, or add a control or a reasoned exclusion. R6’s matrix v1.1 rows TM-09 to TM-14 track these.

**Issue 4: Pass levels allow a critical-task failure**

AC3 accepts 5 of 6 correct resumes and AC5 accepts 5 of 6 handover reports, so one wrong-but-confident outcome on a critical task would still count as a pass. The brief says a high average does not erase a serious individual critical-task error.

**Proposed fix:** Keep the counts, but add: any critical error on T2, T3, T4 or T5 is investigated and the task is retested with fresh participants whatever the average.

| **Author response (R5)** | **How resolved, and date** |
|--------------------------|----------------------------|
| Issue 1 accepted (`2026-12-05`) | `08_F6` & `F6_Evaluation_Script` v1.1 explicitly state `SIM01–SIM08` are illustrative scripted outcomes permitted by Prof. Yasser M. Kadah (`Week02 DEC-W2-02`) with no real sessions run; `AC1–AC8` are downgraded from "met" to illustrative pending real evaluation, and `09_F7` / `00_M2` / `S04` keep live `F6` open. |
| Issues 2–4 accepted (`2026-12-05`) | Added immediate new-alarm override during active 120-s `SILENCE` across `07_F5` (`C7`, `S7`, `AC4`), `M2_05` (`C7`), `M2_F5_StateTransition`, `D7 §02 B.3`, and `F6 T4`; added pre-set criteria `AC7` (`C5` START/STOP) & `AC8` (`C10` battery/transport `R09`); tracked uncovered hazards in `M2_08` rows 13–16 & `09_F7 §5–6`; added mandatory critical-error investigation & fresh-participant retest (`>=2`) rule to `AC3` & `AC5` (under which `SIM05-RE-T5B` blocks passing `AC5` on average). |

**Verification Sign-Off:** Reviewer `R6 Nada Mostafa` — Status: **VERIFIED & APPROVED (`2026-12-05`)** — Issues 1–4 resolved in `07_F5`/`08_F6`/`F6`/`D7`/`M2_05`/`M2_08` (live `F6` participant sessions & `v2.2` new-alarm prototype implementation remain explicitly open in `09_F7 §6` and `Appendix_E` Item 12).
