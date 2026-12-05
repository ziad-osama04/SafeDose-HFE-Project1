# Half-Page Peer Cross-Review: M1 Task K2

- **Lead Author:** R2 Rowida Mohamed Reda
- **Assigned Peer Reviewer(s):** R6 Nada Mostafa
- **R0 Reference:** `v1.1 SIGNED`

## Substantive Technical Issues Found (Minimum 2 Required — Checks `P03–P05`)

1. **Issue 1 (the staircase percentage is wrong):** In section 3, the text says steps 5–8 hold "9 of 16" control families and gives 56.25%. The table has 7 families at steps 5–8: training (5), IFU procedural steps (6), IFU warnings (7), and four at step 8 (small mode icons and watermark, glucose and pump status checks, checking pump history before a retry, keeping phone settings suitable). That is 7 of 16, so 43.75%. The formula is also broken in the file (it shows as raw LaTeX). **Resolution:** correct the count to 7 of 16 and the percentage to 43.75%, rewrite the formula as plain text, and check that K6 and the Executive Summary use the same figure.

2. **Issue 2 (the eight-principle audit repeats violations):** Section 2 has two rows for each principle, but some are the same weakness listed twice. The dose-wheel acceleration (D3 item 1, IFU §6.3) appears under Principle 2 and again under Principle 7. The remote-bolus "Try again?" retry (D3 item 2, IFU §6.4) appears under Principle 2 and again under Principle 8. So Principles 7 and 8 each have only one distinct violation, and the dose wheel and retry rows are a weak fit for Principle 2 (Establish design priorities). **Resolution:** keep each of these two weaknesses under the one principle it fits best, and add a second, different violation (with its own D-reference and IFU section) for Principles 7 and 8, and for Principle 2 if its rows move.

3. **Issue 3 (the hospital ranking is not given):** Section 1 asks how the ranking changes for a hospital-only pump, but the answer only says some priorities become "more prominent" and gives no new order. The sentence is also garbled ("In a hospital The top priorities remain( patient safety..."). **Resolution:** add a revised seven-item ranking for the hospital case with one line on why each moved, and fix the sentence.

**Verified Resolution (`865029f`, `2026-12-05`):** R2 updated `02_K2`: (1) staircase count corrected to `7 of 16 = 43.75%` in plain text; (2) P2/P7/P8 deduplicated so every principle holds distinct D3/IFU items; (3) explicit 7-item hospital-only ranking added with rationale.

**Verification Sign-Off:** Reviewer `R6 Nada Mostafa` — Status: **VERIFIED & APPROVED (`2026-12-05`)** — Commit `865029f` fixes verified in `02_K2`.
