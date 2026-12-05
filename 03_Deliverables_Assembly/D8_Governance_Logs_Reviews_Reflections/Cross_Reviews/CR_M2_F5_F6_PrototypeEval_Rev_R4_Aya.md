# Half-Page Peer Cross-Review: M2 Tasks F5 & F6 (+ Checks a & c)

- **Lead Author:** R5 Menna Atef
- **Assigned Peer Reviewer:** R4 Aya Emad Abdellatef
- **Review Date:** 2026-12-05 | **R0 Reference:** v1.1 SIGNED
- **Reviewed:** `07_F5...md`, `08_F6...md`, `F6_Evaluation_Script_and_TaskCards_R5_Menna.md`, `M2_05` and `M2_06` CSVs.

## Verification performed
F5: 11 controls (3 L1, 5 L2, 3 L3), each with principle, ISO level, chain link, projected effect and a new risk; severity is not lowered; all revised scores are marked PROJECTED. The nine required screens are listed. F6: protocol fixed before sessions (counterbalancing, no coaching, scoring, 5 acceptance criteria); 6 × 6 × 2 = 72 trials; data labelled SIMULATED everywhere.

## Check (c) review of task cards T1–T6 (user, stressor, criterion)
T1: matches (new case after prior mg/h); the staging limit is stated. T2: matches (30 s interruption against the 20 s timeout). T3: **does not match, see Issue 2**. T4: matches (SILENCE then OCCL/AIR; audible alarm noted by the observer). T5: matches, but variants differ in state. T6: partial; the transport stressor is only verbal and the criterion is not linked to R09.

## Substantive Technical Issues Found (Minimum 2 Required — Checks P03–P05)
1. **Issue 1 (Check (c) was not done before the trials, and the data are scripted):** the protocol says my Check (c) sign-off must be completed before trials and shows it as pending, but SIM01–SIM08 results already exist. These are scripted from the prototype logic with a fixed seed, so they are not observations; the section says so, which is correct. But the permission is described as "approved by Dr. Yasser Mostafa", and the Brief and reference index name the instructor as Prof. Yasser M. Kadah. The team rules forbid invented F6 participant scores, times and error counts. *Resolution:* correct the name; give the permission as a dated written reference (message or e-mail kept in the repository); state in F6 and the Contribution Log that the numbers illustrate the analysis and are not evidence; keep "no real sessions run". I will sign Check (c) on the protocol only after Issue 2 is fixed and will date it as after the scripted data, not before.
2. **Issue 2 (T3 variants are not equivalent):** Variant A is "Demo after START"; variant B is "Live and stopped". They test different misreadings and have different correct reasons, so the A/B counterbalance mixes two tasks. *Resolution:* make both variants the same state with different numbers, or test the two states as T3a and T3b and report them separately.
3. **Issue 3 (counts do not add to 6, and the handover control level is inconsistent):** the per-task columns "success / safety error / close call" total 5 for baseline T4, T5 and redesign T6 and 4 for baseline T6; the missing trials (assisted or failed without a safety error) are not shown. Also C9 (handover screen) is classed L3 in F5, but FMEA-F4a-14 (S = 9) lists the same control as L2, and S ≥ 9 needs L1/L2. F4a uses control IDs C-F200-xx while F5 uses C1–C11. *Resolution:* add an "assisted / fail" column so each row totals 6; align the C9 level and the F4a entry (or add an L2 control); add a C-F200 to C1–C11 mapping to the matrix.

**Verification Sign-Off:** Reviewer R4 Aya Emad Abdellatef — Status: Issues 1–3 sent to R5; Check (c) NOT yet signed (conditional on Issue 2) — Date: 2026-12-05
