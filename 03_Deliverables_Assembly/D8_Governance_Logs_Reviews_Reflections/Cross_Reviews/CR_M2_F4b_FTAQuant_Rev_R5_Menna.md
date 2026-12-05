# Half-Page Peer Cross-Review: M2 Task F4b

- **Lead Author:** R2 Rowida Mohamed Reda
- **Assigned Peer Reviewer:** R5 Menna Atef
- **Review Date:** 2026-12-04 | **R0 Reference:** 1.1
- **Status:** VERIFIED & APPROVED (`2026-12-05`) — Resolved in `06_F4b` (`00d7bf2`).

## Verification performed
I independently recomputed every number in `06_F4b_Fault_Trees_and_Quantitative_Sensitivity_R2_Rowida.md`: P(U)=0.005 and P(V)=0.004 (baseline), 0.0008 and 0.00045 (projected); exact union 0.00898 and 0.00124964; P(Harm) 0.000898 and 0.000125; rare-event-sum error +0.223% and +0.029%; halving sensitivities 0.00649 (-27.73%) and 0.00699 (-22.16%); minimal cut sets 21 (Tree 1) and 13 (Tree 2). All match.

## Substantive Technical Issues Found (Minimum 2 Required — Checks P03–P05)
1. **Issue 1 (Exact Union assumes independence that the text denies):** In F4b.6–F4b.11 (Calc 1 & 2), `P(T) = 1 − (1−U)(1−V)` is exact only if Paths U and V are independent. The same section says `EX1` (workload/handover) is shared and couples `B|A` and `D|C` (Calc 4). Resolution: label 0.00898 as "exact under independence", report the Calc 4 bounds [0.00500, 0.00900] next to it, and state that the true value depends on the EX1 correlation.
2. **Issue 2 (Incomplete F4a cross-links and one contradiction):** (a) `N7` (blocked speaker) is not linked to `FMEA-F4a-19`; (b) `A3` and `D1` (manual transcription / Start review) are not linked to `FMEA-F4a-08`; (c) the text lists `FMEA-F4a-14` (handover omission) as a mode revealed by FMEA only, but handover is already in the FTA as `EX1`. Resolution: add the missing links and reword (c) so FMEA-F4a-14 is shown as detailed step-level support for `EX1`, not as a mode absent from the FTA.

**Verification Sign-Off:** Reviewer `R5 Menna Atef` — Status: **VERIFIED & APPROVED (`2026-12-05`)** — Resolved in `00d7bf2`: Calc 1 & 2 labelled `assuming U, V independence` alongside Calc 4 bounds `[0.00500, 0.00900]`, `N7 -> FMEA-F4a-19` & `A3/D1 -> FMEA-F4a-08` links added, and `FMEA-F4a-14` reworded as step-level support for `EX1`.
