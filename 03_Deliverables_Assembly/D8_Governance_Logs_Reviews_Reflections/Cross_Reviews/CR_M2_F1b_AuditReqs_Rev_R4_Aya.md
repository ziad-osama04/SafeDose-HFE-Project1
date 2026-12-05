# Half-Page Peer Cross-Review: M2 Task F1 (8-Principle Audit & Reqs)

- **Lead Author:** R6 Nada Mostafa
- **Assigned Peer Reviewer:** R4 Aya Emad Abdellatef
- **Review Date:** 2026-12-05 | **R0 Reference:** v1.1 SIGNED
- **Reviewed:** `02_F1b_Eight_Principle_Audit_and_Requirements_R6_Nada.md` (8 audit rows, R01–R12, 2 trade-offs, open points).

## Verification performed
All 8 principles are audited with IFU section, evidence, consequence and requirement. R01–R12 have a principle, type, measure and test. The two trade-offs state options, decision and the new risk. The basis-of-evidence paragraph labels my role-play as simulated and says cleaning-staff questions were not answered, which matches my F1a. The F1a user-need IDs U01–U11 you proposed map correctly onto R01–R12 (I confirm the mapping in F1a, with the source of five needs still to be checked against my raw notes).

## Substantive Technical Issues Found (Minimum 2 Required — Checks P03–P05)
1. **Issue 1 (R04 asks for more than C7 delivers, so R04 cannot be verified):** R04 says "a new alarm shall sound even during a silence period". F5 control C7 (and the F6 acceptance criterion AC4) cover "SILENCE ≤ 2 min, then re-arm", but neither says that a new, different alarm sounds *during* the silence. Your open points mention this but the requirement is still ranked 4 with a pass test that does not test it. *Resolution:* add the clause to C7's specification in the F5 CSV and add an observation line to task T4 (a second alarm raised during silence), or reduce R04 to what C7 does.
2. **Issue 2 (R10, R11, R12 have no control, no owner and no date):** R11 (set recognition, free flow with door open) is ranked 10 with "severe harm possible", and FMEA-F4a-16/17 are rated S = 9 or 10, which need an L1/L2 control. Listing them as "open" is correct but not enough for a Check (b) trace. *Resolution:* name an owner and a closing action for each (F5 control, hardware note in the D7 "risks instructions cannot control alone" section, or a residual-risk entry for F7), and add R10 to the revisit plan, since the clinical-engineer role is the only source.
3. **Minor:** R06 says a soft limit needs a recorded reason, but F5 control C6 also requires a second ID. State which one is the requirement so that the test is not stricter than the text.

**Verification Sign-Off:** Reviewer `R4 Aya Emad Abdellatef` — Status: **VERIFIED & APPROVED (`2026-12-05`)** — Resolved in `0fc8295` + finalization sync: `R04` new-alarm-during-silence clause added across `07_F5` (`C7`/`S7`/`AC4`), `M2_05`, `M2_F5_StateTransition`, `D7 §02 B.3`, and `F6 T4`; `R10/R11/R12` owners & closing actions logged in `02_F1b §4` & `M2_08`; `R06` vs `C6` second-ID relation documented.
