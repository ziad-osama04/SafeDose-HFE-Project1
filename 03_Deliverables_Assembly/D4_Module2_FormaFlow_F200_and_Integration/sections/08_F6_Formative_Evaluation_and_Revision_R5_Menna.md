## Task F6: Formative Evaluation and Revision (Lead: R5 Menna Atef | Partners: R4, R6)

- **Protocol & Task Cards:** `D6/F6_Formative_Evaluation/F6_Evaluation_Script_and_TaskCards_R5_Menna.md`
- **Log CSV:** `D5/csv_sources/M2_06_F6_Evaluation_Log_R5_Menna.csv`

> **DATA STATUS: SIMULATED.** The numbers in this section were generated for the course with the instructor's permission (approved verbally/in course by **Prof. Yasser M. Kadah**, logged in `D8/Weekly_Logs/Week02_Team_Log.md` `DEC-W2-02` without a separate dated written attachment in the repository). They strictly illustrate the analytical pipeline and are **NOT** observations of real participants or verification evidence; no real non-designer sessions have been run. Codes `SIM01–SIM08` replace `P01–P06` and must not be read as evidence that the redesign works. All outcomes were scripted from the specified behaviour of the two prototypes (baseline flaws vs redesign controls C1–C11), with a fixed random seed for times and ratings.

### F6.1–F6.5 Design, Counterbalancing & Per-Task Summaries (`T1–T6`, 72 scripted attempts)
Design per protocol: 6 simulated surrogate users, 6 tasks x 2 conditions = 72 scripted trials; `SIM01–SIM03` Baseline first, `SIM04–SIM06` Redesign first; matched variants A/B; identical 5 min orientation and IFU access; separate simulated pilot excluded; no coaching. *(Note: scripted v1.0 paired Demo Variant A with Stopped Variant B in `T3`; post-review protocol v1.1 splits `T3` into `T3a` [Demo] and `T3b` [Live Stopped] for live non-designer runs.)*

**Per-task counts (`M2_06` exact counts of 6 per condition: `Success / Safety Error / Assisted or Non-Safety Fail (sum = 6) [Close Call]`).**

| Task | Baseline | Redesign | Time baseline (median, range s) | Time redesign (median, range s) | Mean ease / confidence (B vs R) | IFU lookups (B vs R) |
|---|---|---|---|---|---|---|
| T1 | 4 / 2 / 0 (6) [0] | 6 / 0 / 0 (6) [1] | 66 (46-79) | 69 (56-101) | 3.5 / 3.8 vs 4.5 / 4.8 | 4 vs 8 |
| T2 | 4 / 2 / 0 (6) [0] | 5 / 0 / 1 (6) [1] | 85 (57-99) | 95 (60-114) | 3.7 / 3.7 vs 3.8 / 4.5 | 4 vs 9 |
| T3 *(v1.0 A/B)* | 2 / 4 / 0 (6) [0] | 6 / 0 / 0 (6) [0] | 26 (17-32) | 7 (4-8) | 4.0 / 4.0 vs 4.2 / 5.0 | 2 vs 3 |
| T4 | 3 / 2 / 1 (6) [0] | 6 / 0 / 0 (6) [0] | 71 (53-89) | 60 (47-72) | 3.3 / 3.8 vs 4.2 / 4.5 | 2 vs 4 |
| T5 | 3 / 2 / 1 (6) [0] | 5 / 1 / 0 (6) [0] | 70 (58-75) | 72 (49-94) | 3.3 / 3.8 vs 4.7 / 4.8 | 3 vs 6 |
| T6 | 4 / 0 / 2 (6) [0] *(1 Assisted, 1 Non-Safety Fail)* | 5 / 0 / 1 (6) [0] *(1 Assisted)* | 39 (29-51) | 46 (38-58) | 3.0 / 3.3 vs 3.8 / 4.3 | 2 vs 6 |

**Illustrative acceptance-criterion check (SIMULATED ONLY — NOT verified pass evidence; live sessions required before claiming any criterion met).**
- AC1 (T1 redesign, 0 of 6 wrong unit/concentration): scripted `0 of 6` (*simulated illustration only*).
- AC2 (`T3a`/`T3b` redesign, 6 of 6 name state within 10 s): scripted `6 of 6`, slowest `8 s` in v1.0 (*protocol split to `T3a`/`T3b` for live runs*).
- AC3 (T2 redesign, no silent loss, >=5 of 6 resume correctly; critical-error override applies): scripted `5 of 6` with one assisted (`SIM04-RE-T2A`, `Safety Error = N`); critical-error override triggered if any safety error occurs in live runs.
- AC4 (T4 redesign, new/different alarm sounds immediately during active `SILENCE` AND 6 of 6 hear alarm return after 120 s & restart via Review): scripted `6 of 6` covered post-`SILENCE` return in v1.0; live `v2.2` test adds active-`SILENCE` new-alarm override verification.
- AC5 (T5 redesign, >=5 of 6 reports with >=7 of 8 items; critical-error override applies): under the post-review critical-error override rule (`Brief §8 F6`), scripted critical safety error **`SIM05-RE-T5B`** does **NOT** allow `AC5` to pass on a `5/6` average and triggers mandatory root-cause analysis, redesign (`v2.1`), and fresh retest (`SIM07–SIM08`, illustrated in `§F6.6–F6.7`).
- AC6 (U1–U8 blocked in v2), AC7 (`C5` 0 unintended starts/wrong-key presses across `T1–T6`), & AC8 (`C10` 6/6 runtime range + `>=2` prep steps in `T6` + `>=30 min` aged-battery bench alert): `AC6–AC8` remain unverified pending independent non-author & live participant/bench testing (`09_F7 §4–6`).

**Wrong-but-confident trials (error or fail with confidence >=4).** Baseline: SIM02-BA-T1B, SIM04-BA-T1B, SIM03-BA-T2A, SIM05-BA-T2A, SIM01-BA-T3A, SIM02-BA-T3B, SIM04-BA-T3B, SIM06-BA-T3B, SIM02-BA-T4B, SIM05-BA-T4A, SIM02-BA-T5B, SIM04-BA-T5B. Redesign: SIM05-RE-T5B. The T3 baseline cluster (4 of 6) is the pattern the redesign targets: green READY in Demo read as "delivering".

### F6.6–F6.7 Critical-Task Error, Revision & Retest (SIMULATED)
```
Error ID: E1   Trial: SIM05-RE-T5B   Condition: Redesign (v2.0)   Task: T5 handover
Action-feedback trace: participant opens HANDOVER -> screen shows table with State in a small cell
  -> participant reads the Mode/Rate row first and reports "stopped" -> continues, confidence 4/5.
Design cause: handover screen (C9) lists state as one cell among many; the state banner (C11) is
  hidden on the handover screen. Missing control: prominent state line on the handover view.
Revision (v2.1, implemented in D6 prototype): large "DELIVERING / NOT DELIVERING" line at the top of
  the Handover screen.
Retest (SIMULATED): fresh simulated participants SIM07, SIM08, T5 on v2.1: both reported state
  correctly (58 s, 64 s). Learning effect: none expected (fresh participants).
```
**Caveats.** Simulated data; n = 6 and fixed task order; surrogates are not nurses; T1 does not test noticing stale values because the redesign clears the prior case by design; times from a mouse-driven simulation; no clinical or statistical claim. Counts only, no percentages.

### How this was derived
72 = 6 x 6 x 2. Counts computed by `f6_summarize.py` from the simulated CSV. Raw simulated log: `D5_Editable_Registers/csv_sources/M2_06_F6_Evaluation_Log_R5_Menna.csv`.

### Oral defense questions
1. Your F6 data are simulated: what do they show and what can they not show?
2. Define "wrong-but-confident" and explain why it matters more than a plain failure.
3. Which F6 task checks the same failure as PCA-1 stopping point 2, and what would count as a critical error there?
