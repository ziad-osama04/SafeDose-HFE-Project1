# Half-Page Peer Cross-Review: M1 Task K4

- **Lead Author:** R4 Aya Emad Abdellatef
- **Assigned Peer Reviewer:** R5 Menna Atef
- **Review Date:** 2026-12-04 | **R0 Reference:** 1.1
- **Status:** VERIFIED & APPROVED (`2026-12-05`) — Revisions verified in `04_K4` v2 (`51b4c87`).
- **Reviewed file:** `M1_K4_FaultTree_R4.pdf` / `.tex` (TE-K1 quantified, TE-K2 qualitative). The repository section `04_K4_Fault_Tree_Analysis_R4_Aya.md` is still a template, so this review covers the PDF draft.

## Verification performed
I recomputed the TE-K1 chain from the input record: I1 0.1515, I2 0.1967, I3 0.1149, I4 0.0060 (exact conversion); bolus-path 0.3225 x 0.70 = 0.2257; O = 0.3202; N = 0.0416; H = 0.1712; P(TE-K1) = O x H x 0.30 = 0.0164 per user-year. The rare-event comparison (O 0.349, H 0.182), the 197 users (12,000 x 0.0164), the contribution ranking (I2 31.8%, I3 27.6%, I1 23.2%, H4 42.1%, H1 30.9%, CCF1 15.0%, H2 5.9%) and the I5 sensitivity (0.0184) all match. Cut-set counts (6 x 4 = 24 for TE-K1, 6 x 2 = 12 for TE-K2) are correct.

## Substantive Technical Issues Found (Minimum 2 Required — Checks P03–P05)
1. **Issue 1 (Section 7 uses the superseded R0 v1.0 scale):** The report states "R0 version used: v1.0" and classifies 0.0164 per user-year as "Level 5, Frequent (>= 10^-2)". R0 v1.1 corrected Appendix A: the per-user-year bands are Probable 10^-2 <= p < 10^-1 and Frequent >= 10^-1, so 0.0164 is **Level 4, Probable**. Critical x Probable is still **Unacceptable**, so the decision is unchanged, but the level, the version and the section reference are wrong. Resolution: cite R0 v1.1, change to Level 4 Probable, and re-check the "decision does not change" sentence against the v1.1 matrix.
2. **Issue 2 (the TE-K1 figure cannot be reconciled with its top value):** The top AND gate shows inputs 0.320 and 0.171, whose product is 0.0548, but the top event is labelled 0.0164. The difference is P2 = 0.30, which is not drawn as a node. A reader checking the figure arithmetic will see a mismatch. Resolution: show the gate output as 0.0548 (occurrence) and add P2 = 0.30 as a labelled conditional step to 0.0164 (harm), or add P2 as a third input.

**Verification Sign-Off:** Reviewer `R5 Menna Atef` — Status: **VERIFIED & APPROVED (`2026-12-05`)** — Resolved in `51b4c87`: `04_K4` v2 cites `R0 v1.1` Level 4 Probable (`0.01645/user-yr`) and draws `P2 = 0.30` as an explicit node (`0.05482 × 0.30 = 0.01645`).
