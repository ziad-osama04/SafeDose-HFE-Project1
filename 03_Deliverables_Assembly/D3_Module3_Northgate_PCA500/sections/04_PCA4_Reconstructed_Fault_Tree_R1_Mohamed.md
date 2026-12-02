## Task PCA-4: Reconstructed Fault Tree `TE-PCA` (Lead: R1 Mohamed Badawy | Reviewer: R3 Ziad)

- **Diagram:** `D6/Fault_Trees/M3_PCA4_TE_PCA_FaultTree_R1_Mohamed.mmd`
- **CSV Calculator:** `D5_Editable_Registers/csv_sources/M3_03_PCA4_FTA_TE_PCA_Calc_R1_Mohamed.csv`

### PCA-4.1 Baseline `TE-PCA` Tree & Quantification (6,000 Initiations/Year)
- [TODO: Draw tree; compute `P(PA)`, `P(PB)`, exact `P(PC) = 1 - (1-0.35)(1-0.20)(1-0.15) = 0.558`, `P(TE-PCA)` per initiation, and expected events/year at Westbrook.]

### PCA-4.2 Minimal Cut Sets & Dominant Contributors
- [TODO: List all MCS (`PA_i * PB1 * PB2 * PB3 * PC_k`) and rank dominant contributors (`PA2` + `PC1`).]

### PCA-4.3 Ward X10 Re-Computation (`PA1=6.0e-4, PA2=7.0e-4, PB1=0.25`) & Fading Benefit
- [TODO: Recompute and explain why Level 3 retraining/labels fade as staff rotate.]

### PCA-4.4 Team `PCA-7` Control Set Re-Computation & Three-Way Comparison Table
| Scenario | `P(PA)` | `P(PB)` | `P(PC)` (Exact OR) | `P2` | `P(TE-PCA)` / Init | Expected Events / Yr (6,000) | Hierarchy Basis (Problem 1.11) |
|---|---|---|---|---|---|---|---|
| Baseline (`X1–X9`) | [TODO] | [TODO] | `0.558` | `0.25` | [TODO] | [TODO] | None / Disabled |
| Ward `X10` (Year 1) | [TODO] | [TODO] | `0.558` | `0.25` | [TODO] | [TODO] | Steps 1–3 (Fading) |
| Team `PCA-7` Controls | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | Steps 5–8 (L1/L2) |
