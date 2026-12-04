## Task F6: Formative Evaluation and Revision (Lead: R5 Menna Atef | Partners: R4, R6)

- **Protocol & Task Cards:** `D6/F6_Formative_Evaluation/F6_Evaluation_Script_and_TaskCards_R5_Menna.md`
- **Log CSV:** `D5/csv_sources/M2_06_F6_Evaluation_Log_R5_Menna.csv`

> **DATA STATUS: SIMULATED.** The numbers in this section were generated for the course with the instructor's permission (approval reference: `[R5: add date + how it was given, e.g. email/message]`). They are **not** observations of real participants. Codes `SIM01–SIM06` replace `P01–P06`. They show how the evaluation would be analysed and must not be read as evidence that the redesign works. All outcomes were scripted from the specified behaviour of the two prototypes (baseline flaws vs redesign controls C1–C11), with a fixed random seed for times and ratings.

### F6.1–F6.5 Design, Counterbalancing & Per-Task Summaries (`T1–T6`, 72 attempts)
Design as in the protocol: 6 simulated surrogate users, 6 tasks x 2 conditions = 72 scored trials; `SIM01–SIM03` Baseline first, `SIM04–SIM06` Redesign first; matched variants A/B; identical 5 min orientation and IFU access; separate simulated pilot excluded; no coaching.

**Per-task counts (of 6 per condition; success / safety error / close call).**

| Task | Baseline | Redesign | Time baseline (median, range s) | Time redesign (median, range s) | Mean ease / confidence (B vs R) | IFU lookups (B vs R) |
|---|---|---|---|---|---|---|
| T1 | 4 / 2 / 0 | 6 / 0 / 1 | 66 (46-79) | 69 (56-101) | 3.5 / 3.8 vs 4.5 / 4.8 | 4 vs 8 |
| T2 | 4 / 2 / 0 | 5 / 0 / 1 | 85 (57-99) | 95 (60-114) | 3.7 / 3.7 vs 3.8 / 4.5 | 4 vs 9 |
| T3 | 2 / 4 / 0 | 6 / 0 / 0 | 26 (17-32) | 7 (4-8) | 4.0 / 4.0 vs 4.2 / 5.0 | 2 vs 3 |
| T4 | 3 / 2 / 0 | 6 / 0 / 0 | 71 (53-89) | 60 (47-72) | 3.3 / 3.8 vs 4.2 / 4.5 | 2 vs 4 |
| T5 | 3 / 2 / 0 | 5 / 1 / 0 | 70 (58-75) | 72 (49-94) | 3.3 / 3.8 vs 4.7 / 4.8 | 3 vs 6 |
| T6 | 4 / 0 / 0 | 5 / 0 / 0 | 39 (29-51) | 46 (38-58) | 3.0 / 3.3 vs 3.8 / 4.3 | 2 vs 6 |

**Acceptance criteria (SIMULATED outcome vs pre-set threshold).**
- AC1 (T1 redesign, 0 of 6 wrong unit/concentration): **met** (0 of 6).
- AC2 (T3 redesign, 6 of 6 name state within 10 s): **met** (6 of 6, slowest 8 s).
- AC3 (T2 redesign, no silent loss, >=5 of 6 resume correctly): **met, borderline** (5 of 6; one assisted).
- AC4 (T4 redesign, 6 of 6 hear alarm return and restart via Review): **met** (6 of 6).
- AC5 (T5 redesign, >=5 of 6 reports with >=7 of 8 items): **met, borderline** (5 of 6; one safety error).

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
72 = 6 x 6 x 2. Counts computed by `f6_summarize.py` from the simulated CSV. Raw simulated log: `SIMULATED_M2_06_F6_Evaluation_Log.csv`.

### Oral defense questions
1. Your F6 data are simulated: what do they show and what can they not show?
2. Define "wrong-but-confident" and explain why it matters more than a plain failure.
3. Which F6 task checks the same failure as PCA-1 stopping point 2, and what would count as a critical error there?
