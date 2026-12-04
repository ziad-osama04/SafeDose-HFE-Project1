# Half-Page Peer Cross-Review: M1 Task K4

- **Lead Author:** R4 Aya Emad Abdellatef
- **Assigned Peer Reviewer(s):** R5 Menna Atef
- **Review Date:** `[PENDING: date of review of Aya's finished K4]` | **R0 Reference:** `v1.1 SIGNED`
- **Status:** **PRE-REVIEW CHECKLIST ONLY.** On 2026-12-04 `04_K4_Fault_Tree_Analysis_R4_Aya.md` is still an unfilled template (6 `[TODO]`), so no defect in her work can be reported yet. Do not submit this file until the two issues below are replaced with real findings from her draft.

## Substantive Technical Issues Found (Minimum 2 Required — Checks `P03–P05`)
1. **Issue 1 (`[PENDING: from Aya's draft]`):** [Check: each basic event converted to the top-event basis with `1-(1-p)^n`. Reference values recomputed by the reviewer: I1 = 0.15148 (`np` = 0.16425), I2 = 0.19670 (`np` = 0.219), I3 = 0.11491 (`np` = 0.122), I4 = 0.005988 (`np` = 0.006). **Note:** R4's role guide states I1 ≈ 0.15145; the exact value is 0.15148. If the draft copies 0.15145 it should be corrected.]
2. **Issue 2 (`[PENDING: from Aya's draft]`):** [Check: gate structure. G1 (0.70) applies only to I1, I2, I4; G2 (0.20) only to I5; G3 (0.01) only to I6; I3 has no device limit. CCF1 (0.03) must enter an OR gate above `H2 AND H3` (0.012) and not be multiplied as independent. Exact OR for H: 1 − 0.94 × 0.988 × 0.97 × 0.92 = 0.17121 (naive sum 0.182).]

**Other items to verify:** top-event P × 12,000 users uses P₂ = 0.30; minimal cut sets listed; TE-K2 covers all six causes; comparison with the R0 per-user-year scale and Severity Critical/Catastrophic.

**Verification Sign-Off:** Reviewer `R5 Menna Atef` — Status: `Pending` (waiting for K4 draft)
