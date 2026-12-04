## Task F6: Formative Evaluation and Revision (Lead: R5 Menna Atef | Partners: R4, R6)

- **Protocol & Task Cards:** `D6/F6_Formative_Evaluation/F6_Evaluation_Script_and_TaskCards_R5_Menna.md`
- **Raw Anonymized Log CSV:** `D5/csv_sources/M2_06_F6_Evaluation_Log_R5_Menna.csv`

> **Strict Integrity Rule:** Report ONLY genuine observed sessions (`P01–P06` voluntary surrogate users + excluded separate pilot + `>=2` retest participants). ZERO fabricated numbers!
>
> **Status (2026-12-04): design and tools complete; sessions NOT yet run.** Every result field below is marked `[PENDING REAL DATA]` and must be filled only from the raw log.

### F6.1–F6.5 Evaluation Design, Counterbalancing & Per-Task Summaries (`T1–T6`, `>=72` Attempts)

**Design (fixed in advance).**
- **Participants:** 6 voluntary non-designer **surrogate users** (`P01–P06`), plus `Pilot-01` excluded. Surrogates are not clinicians and know nothing about ward practice; they are suited to testing whether the interface is understandable without prior training, not to estimating clinical performance. `[PENDING: one-line anonymous backgrounds]`
- **Matched within-subject comparison:** each participant performs `T1–T6` in Baseline (v1, SW 1.4) and Redesign (v2.0). 6 × 6 × 2 = **72 scored trials**.
- **Counterbalancing:** `P01–P03` Baseline first, `P04–P06` Redesign first. Baseline variant A for `P01, P03, P05` and B for `P02, P04, P06`; Redesign uses the other variant.
- **Orientation and IFU:** identical 5 min; same IFU access rule; lookups logged; pilot run first and excluded.
- **Rules agreed before sessions:** desired outcomes, allowed help (none), observation rules, stopping criteria and scoring are in the protocol file; no coaching in scored attempts.
- **Pre-set acceptance criteria:** AC1–AC5 (see D4 §F5.7–F5.9).

**Per-task results (counts of 6 per condition).** `[PENDING REAL DATA — fill from the CSV only]`

| Task | Baseline: success / safety error / close call | Redesign: success / safety error / close call | Time, baseline (median, range s) | Time, redesign (median, range s) | Mean ease / confidence (B vs R) | IFU lookups (B vs R) |
|---|---|---|---|---|---|---|
| T1 | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] |
| T2 | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] |
| T3 | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] |
| T4 | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] |
| T5 | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] |
| T6 | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] | [PENDING] |

**Acceptance criteria outcome.** AC1 `[PENDING]` · AC2 `[PENDING]` · AC3 `[PENDING]` · AC4 `[PENDING]` · AC5 `[PENDING]`. Each is reported as met or not met against its pre-set threshold.

**Wrong-but-confident trials** (error or fail with confidence `>= 4`): `[PENDING: list trial IDs and what the participant believed]`.

**How to compute (so the section can be completed quickly).** Success counts = rows with Outcome "Success" per task and condition; safety errors = rows with Safety Error = Y; median time with the middle value of the six times (average of the middle two for an even count, which applies here); ratings as arithmetic means with n = 6.

### F6.6–F6.7 Critical-Task Error Reconstruction, Interface Revision & Retest

For **each** critical-task error found (T1 wrong unit/concentration start, T2 wrong or half-entered start, T3 wrong state, T4 no response/unchecked restart, T5 wrong state or concentration, T6 certain runtime), complete one block:

```
Error ID: ...   Trial: ...   Condition: ...
Action–feedback trace: action → screen/audio response → participant interpretation → next action
Design cause(s): ... (name the control or missing control, C1–C11)
Revision (v2.1): ...
Retest: participants ..., (fresh / returning), result ..., learning effect: ...
```
`[PENDING REAL DATA: no errors have been observed yet; if the redesign shows none, report that and still retest nothing — do not invent an error.]`

**Small-sample caveats to state in the final text.** n = 6 surrogate users, not clinicians; fixed task order; the redesign prototype clears the prior case by design, so T1 does not test noticing stale values; the baseline preset is staged by the evaluator; times from a mouse-driven simulation are not bedside times. Counts are descriptive only; **no statistical claim, no clinical-effectiveness claim and no adverse-event rate** is made.

### How this was derived
- Trial count: 6 participants × 6 tasks × 2 conditions = 72; variant rule gives 3 baseline-A and 3 baseline-B participants.
- All numerical fields are empty because no sessions have been run.

### Oral defense questions
1. Why is the pilot excluded, and why are no think-aloud prompts used?
2. Define "wrong-but-confident" and explain why it matters more than a plain failure.
3. Cross-task: which F6 task checks the same failure as PCA-1 stopping point 2, and what would count as a critical error there?
