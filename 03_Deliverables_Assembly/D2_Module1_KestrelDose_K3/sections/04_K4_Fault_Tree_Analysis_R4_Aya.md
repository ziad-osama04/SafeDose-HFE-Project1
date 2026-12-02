## Task K4: Fault Tree Analysis — `TE-K1` & `TE-K2` (Lead: R4 Aya Emad Abdellatef | Reviewer: R5 Menna)

- **Diagrams:** `D6/Fault_Trees/M1_K4_TE_K1_FaultTree_R4_Aya.mmd` & `M1_K4_TE_K2_DKA_FaultTree_R4_Aya.mmd`
- **CSV Calculator:** `D5_Editable_Registers/csv_sources/M1_03_K4_FTA_TE_K1_Calc_R4_Aya.csv`

### K4.1 Complete `TE-K1` Structure (Standard Symbols, `CCF1`, Per-Initiating-Event `G` Branches)
- [TODO: Insert exported `TE-K1` diagram & document gate logic: why `G1 (0.70)`, `G2 (0.20)`, `G3 (0.01)`, and `No safeguard (1.0)` require separate branches before combining; `H2 AND H3` bypassed by `CCF1` in OR gate above.]

### K4.2 Per-Opportunity to Per-User-Year Conversions (Dossier D8)
- [TODO: Show exact working for `I1` (1095/yr), `I2` (730/yr), `I3` (122/yr), `I4` (3/yr) using `1 - (1 - p)^n` vs `np`, noting `I5` & `I6` are already per user-year.]

### K4.3 Minimal Cut Sets, Exact OR Formula (`p > 0.01`), Top Event & 12,000-User Count
- [TODO: List all Minimal Cut Sets; show exact OR calculation on `H` gate (`1 - (1-0.06)(1-0.012)(1-0.03)(1-0.08)`), combine `P(I & G) * P(H) * 0.30` per user-year and across 12,000 users; justify any rare-event approximation.]

### K4.4 Top 3 Contributors & `CCF1` vs. Independent `H2 AND H3` Comparison
- [TODO: Rank top 3 contributors; explicitly compare `CCF1 = 0.03` vs `H2 * H3 = 0.012` (2.5x larger!) and discuss false redundancy.]

### K4.5 Comparison Against `R0 v1.1` Acceptability Criteria
- [TODO: Map `TE-K1` per user-year onto `R0 v1.1` Appendix A `Per User-Year` column & Severity 4/5.]

### K4.6 Qualitative Tree `TE-K2`: DKA from Undetected Interruption
- [TODO: Insert `TE-K2` diagram covering occlusion, cannula dislodgement, empty reservoir, battery depletion, Auto Mode exit to unsuitable Manual basal, and heat-degraded insulin + full list of Minimal Cut Sets (no quantification).]
