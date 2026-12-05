# Half-Page Peer Cross-Review: M2 Tasks F3 & F4a

- **Lead Author:** R3 Ziad Osama Ismail (`91240310`)
- **Assigned Peer Reviewer:** R1 Mohamed Badawy (`91240644`)
- **Review Date:** `2026-12-05` | **R0 Reference:** `v1.1 SIGNED` (`04_F3_Hazard_Analysis_R3_Ziad.md`, `05_F4a_Use_Related_and_Process_FMEA_R3_Ziad.md`, `M2_02_F3_Hazard_Register_R3_Ziad.csv`, `M2_03_F4a_FMEA_R3_Ziad.csv`)

## Substantive Technical Issues Found (Minimum 2 Required — Checks `P03–P05`)

1. **Issue 1 (`F3` vs. `F4a` Severity Scale Inconsistency on `H-F200-04` and `H-F200-20`, Bypassing `S >= 9` Override):**
   - *Location & Defect:* `04_F3` / `M2_02_F3_Hazard_Register_R3_Ziad.csv` vs. `05_F4a` / `M2_03_F4a_FMEA_R3_Ziad.csv`. In `F3`, both `H-F200-04` (adjacent `START/STOP` key slip causing sudden vasopressor halt/bolus) and `H-F200-20` (fluid ingress / overdue PM causing sudden failure mid-drip) are rated **`4 Critical`** on the 5-level `R0 v1.1` matrix. Under `R0 v1.1 §6`, `R0 Level 4 (Critical)` maps directly to **`S = 9`** (triggering the mandatory design-control override). Yet in `F4a`, their paired rows **`FMEA-F4a-04`** and **`FMEA-F4a-19`** are scored **`S = 8` (`Serious`)** and marked `No` for `S >= 9` override.
   - *Proposed / Verified Resolution:* Reconcile the two registers before final `Check (d)` sign-off: either elevate `FMEA-F4a-04` and `FMEA-F4a-19` to **`S = 9` (Override: YES)** (consistent with the Level 1 controls already proposed in `C-F200-05` and `C-F200-04/10`), or justify in `F3` why those specific endpoints remain `3 Serious` (`S = 8` ICU recovery without permanent impairment).

2. **Issue 2 (`R0 v1.1 §5` Residual-Decision Inconsistency Across `S = 10` Rows & `F7` Card `G1` Baseline Boundary):**
   - *Location & Defect:* `M2_03_F4a_FMEA_R3_Ziad.csv` (`Residual Decision` column across rows `FMEA-F4a-01, 05, 07, 09, 12, 17` vs. `FMEA-F4a-21`). Six `S = 10` (*Catastrophic*) rows state `"PROJECTED — Further Reduction / Benefit-Risk (pending F6)"`, whereas `FMEA-F4a-21` (`S = 10`, `RPN' = 60`) states `"PROJECTED — Unacceptable (S5 policy)"`. Under `R0 v1.1 §5`, **all `S5 Catastrophic` hazards remain `Unacceptable` regardless of probability** unless the redesign removes the catastrophic harm pathway (`S' < 10`), or are formally escalated in `F7` with an explicit residual risk/benefit-risk decision. Additionally, `H-F200-21` / `FMEA-F4a-21` (`F7` Card `G1`) should be explicitly badged `[Post-DR1 F7 Lifecycle Addition]` in `F3`/`F4a` totals (`20 baseline + 1 F7 update = 21`) so evaluators clearly distinguish baseline `F3`/`F4a` from post-`DR1` updates.
   - *Proposed / Verified Resolution:* Standardize all `S = 10` rows (`S' = 10`) in `M2_03` to cite **`PROJECTED — Unacceptable (`S5` policy) / Escalated to `F7` Benefit-Risk & Open Action`**, and tag `H-F200-21`/`FMEA-F4a-21` clearly as `[F7 Card G1 Addition]` (`20` baseline rows still exceed `>=18`). *(Verified compliant: zero failure modes written as injuries; every `O` carries `[T/R/SD/J]`; `S' = S`; all `S>=9` rows carry L1/L2 controls; `E01–E18` tags accurately referenced.)*

**Verification Sign-Off:** Reviewer `R1 Mohamed Badawy` — Status: **Approved Pending `H-F200-04/20` `S=8/9` Reconciliation & `S=10` Residual Label Alignment (`2026-12-05`)**
