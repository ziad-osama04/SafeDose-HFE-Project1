# Half-Page Peer Cross-Review: M2 Task F4b (`Two Fault Trees & Quantitative Teaching Dataset`) & Verification Check (b)

- **Lead Author:** R2 Rowida Mohamed Reda (`91240303`)
- **Assigned Peer Reviewer & Verification Check (b) Owner:** R3 Ziad Osama Ismail (`91240310`)
- **Review Date:** `2026-12-05` | **R0 Reference:** `v1.1 SIGNED / Annex B` (`06_F4b...md` + `M2_04...csv` + `M2_F4b_Tree1...mmd` + `M2_F4b_Tree2...mmd`)

## Independent Arithmetic & Cut-Set Verification (Performed by R3, `2026-12-05`)
Recomputed all 6 quantitative calculations and minimal cut sets directly from Brief §8 parameters and Rowida's Boolean expressions:
- **Baseline:** $U = 0.020 \times 0.25 = 0.00500$, $V = 0.010 \times 0.40 = 0.00400$, $P(T)_{\text{indep}} = 1 - (1-0.005)(1-0.004) = \mathbf{0.00898000}$ (rare-event sum $0.00900000$, error $+2.00\times 10^{-5}$ / $+0.223\%$), $P(\text{Harm}) = 0.00898 \times 0.10 = \mathbf{8.980\times 10^{-4}}$ (**`8.98`** harmed / `10,000` opps). **PASS.**
- **Projected (`MODEL PROJECTION`):** $U' = 0.008 \times 0.10 = 0.00080$ (`-84.00%`), $V' = 0.003 \times 0.15 = 0.00045$ (`-88.75%`), $P'(T)_{\text{indep}} = \mathbf{0.00124964}$ (`-86.08%`; rare-event sum $0.00125000$, error $+3.60\times 10^{-7}$ / $+0.029\%$), $P'(\text{Harm}) = \mathbf{1.24964\times 10^{-4}}$ (**`1.25`** / `10,000`). **PASS.**
- **Relaxed Independence & Sensitivity:** Bounds $[0.00500, 0.00900]$ (base) and $[0.00080, 0.00125]$ (proj.); halving $A$ or $B|A \to 0.00649000$ (`-27.73%`, Rank #1 tied); halving $C$ or $D|C \to 0.00699000$ (`-22.16%`, Rank #3 tied). **PASS.**
- **Minimal Cut Sets:** Tree 1 = `21` (`6` 3rd-order on Path $V$ + `15` 4th-order on Path $U$ after Boolean absorption $EX_1 \land (B_{1a} \lor EX_1) = EX_1$, conditional on `HE1`); Tree 2 = `13` (`7` 2nd-order + `6` 5th-order, conditional on `HE2`). **PASS.**

## Substantive Technical Issues Found (Minimum 2 Required — Checks `P03–P05` & `Check (b)`)

1. **Issue 1 (`FTA Symbol Defect on EX1 & Unqualified "Exact Union" Label Under Common-Cause Coupling`):**
   - *Location & Defect:* `M2_F4b_Tree1_IncorrectSetting_R2_Rowida.mmd` (line 22) and `M2_F4b_Tree2_UndetectedInterruption_R2_Rowida.mmd` (line 25) draw stochastic external condition `EX1 [EC]` using the **house/trapezoid symbol `[/"..."/]`** (identical to exposure conditions `HE1`/`HE2`) inside `OR` gates (`OR_B1`, `OR_D2`, `OR_N4`), violating standard FTA notation (a deterministic house event in an `OR` gate forces the gate to `1.0`). Furthermore, because `EX1` couples Path $U$ (`AND_A2`, `OR_B1`) and Path $V$ (`OR_D2`), labeling `0.00898000` and `0.00124964` as unqualified `"Exact Union"` in `06_F4b` (line 45) and `M2_04` conflicts with Calc 4's non-independence critique.
   - *Verified Resolution:* Change `EX1` to a circle basic-event node `(("EX1 [EC]: Workload, interruption, or handover"))` in both `.mmd` files (reserving `[/"..."/]` strictly for `HE1`/`HE2`), explicitly note that MCS counts (`21`/`13`) are conditional on `HE1`/`HE2`, and relabel Calc 1–2 as `"Exact Union (assuming U, V independence)"` paired with the Calc 4 bounds (`[0.00500, 0.00900]` base; `[0.00080, 0.00125]` proj.).

2. **Issue 2 (`Verification Check (b) Traceability Gaps: Missing H-F200-xx / C-F200-xx IDs, Omitted F4a Links & FMEA-F4a-14 Contradiction`):**
   - *Location & Defect:* `06_F4b` §F4b.1(5) (lines 26–36) links `L1–L8` only to `FMEA-F4a` and `E-IDs` without citing `H-F200-xx` Hazard IDs or `C-F200-xx` Control IDs required by `R0 v1.1 §8` Check (b) and `Annex B3`. It also omits explicit `F4a` links for existing FTA basic events: `A3`/`C3`/`D1` $\to$ `FMEA-F4a-08` (`H-F200-08`), `N7` $\to$ `FMEA-F4a-19` (`H-F200-15/20`), `N16` $\to$ `FMEA-F4a-16/17` (`H-F200-16/17`), and tucks cross-tree shared event `DC1` $\to$ `FMEA-F4a-02` (`H-F200-02`) parenthetically under `L8`. Finally, line 36 cites `FMEA-F4a-14` (handover) as an extra mode outside the FTA, contradicting `EX1` (*"workload, interruption, or handover"*) inside both trees.
   - *Verified Check (b) Canonical Resolution Table (Add `H-F200-xx` & `C-F200-xx` to `06_F4b` §F4b.1(5)):*
     - `L1` (`A1`, `A3`) $\to$ `H-F200-01`, `H-F200-08` | `FMEA-F4a-01`, `FMEA-F4a-08` | `C-F200-01/02/03`
     - `L2` (`C1–C3`) $\to$ `H-F200-05..09` | `FMEA-F4a-05..09` | `C-F200-01/02/03`
     - `L3` (`D1`, `B1a`) $\to$ `H-F200-05`, `07`, `08` | `FMEA-F4a-05`, `07`, `08` | `C-F200-01/02/03`
     - `L4` (`B3a–B3c`) $\to$ `H-F200-01`, `03` | `FMEA-F4a-01`, `03` | `C-F200-03`
     - `L5` (`N5`, `N6`) $\to$ `H-F200-12` | `FMEA-F4a-12` | `C-F200-04`
     - `L6` (`N1`, `N2`, `N9`, `N10`) $\to$ `H-F200-10`, `11` | `FMEA-F4a-10`, `11` | `C-F200-05`
     - `L7` (`N11`, `N12`, `N17`) $\to$ `H-F200-11`, `13` | `FMEA-F4a-13`, `20` | `C-F200-05/07/09`
     - `L8` (`N14`, `N15`) $\to$ `H-F200-14` | `FMEA-F4a-15` | `C-F200-07`
     - `L9` (`DC1`, shared) $\to$ `H-F200-02` | `FMEA-F4a-02` | `C-F200-06`
     - `L10` (`N7`, alarm audibility) $\to$ `H-F200-15`, `20` | `FMEA-F4a-19` | `C-F200-04/10`
     - `L11` (`N16`, set/clamp failure) $\to$ `H-F200-16`, `17` | `FMEA-F4a-16`, `17` | `C-F200-09`
     - *Complementarity Rewording:* Reword `06_F4b` line 36 so `FMEA-F4a-14` is described as detailed step-level elaboration of `EX1`, while citing truly FTA-excluded FMEA modes (`FMEA-F4a-18` post-drop platen crack, `FMEA-F4a-17` worn door-clamp gravity free-flow, `FMEA-F4a-04` adjacent `START`/`STOP` key slip).

3. **Issue 3 (`Missing R0 v1.1 §3/§5 Per-Opportunity Risk Classification & CSV PROJECTED/H|T Discipline`):**
   - *Location & Defect:* `06_F4b` (lines 41–49) and `M2_04` report `P(Harm)` (`8.98e-4` baseline $\to$ `1.25e-4` projected, `-86.08%`) without classifying either value on `R0 v1.1 §3` (Per Named Opportunity) and `§5` (5×5 Matrix). Under `R0 v1.1 §3` (`Level 4 Probable`: $10^{-4} \le p < 10^{-3}$), **both** baseline (`8.98e-4`) and projected (`1.25e-4`) remain in **`Level 4 Probable × S4/S5 = Unacceptable`**! In addition, `M2_04` row 3 leaves projected numeric cells untagged (`[PROJECTED]`) and omits the explicit `H|T = 0.10` assumption.
   - *Verified Resolution:* Add an explicit `R0 v1.1 §3/§5` classification note below the `06_F4b` table explaining why `-86.08%` relative reduction still sits inside `Level 4 Probable` (reinforcing Check (d)'s requirement for hard architectural controls and formal residual-risk review rather than claiming acceptability from `-86.08%` alone), and add `[PROJECTED]` tags plus `H|T = 0.10` to `M2_04` row 3.

## Post-Revision Verification (`2026-12-05`, Commit `00d7bf2`)
All three issues above were independently re-verified across `06_F4b_Fault_Trees_and_Quantitative_Sensitivity_R2_Rowida.md`, `M2_04_F4b_FTA_Quant_Sensitivity_R2_Rowida.csv`, `M2_F4b_Tree1_IncorrectSetting_R2_Rowida.mmd`, and `M2_F4b_Tree2_UndetectedInterruption_R2_Rowida.mmd`:
1. **Issue 1 Resolved:** `EX1 [EC]` converted from `[/"..."/]` to circle basic-event node `(("..."))` in both Mermaid trees; `21` and `13` MCS counts explicitly conditioned on `HE1`/`HE2`; `P(T)` labeled *"Exact Union (assuming U, V independence)"* alongside Calc 4 Fréchet bounds.
2. **Issue 2 Resolved (Check (b)):** Complete 11-row `L1–L11` traceability table added to `06_F4b §F4b.1(5)` mapping all `F4b` basic events to `H-F200-01..20`, `FMEA-F4a-01..20`, `C-F200-01..10`, and `E-IDs`, with `FMEA-F4a-14` vs `EX1` complementarity reworded cleanly.
3. **Issue 3 Resolved:** Explicit `R0 v1.1 §3/§5` Level 4 Probable (`Unacceptable` for `S4/S5`) note added below the `06_F4b` table and in `M2_04` rows 2–3 alongside `[PROJECTED]` tags and `H|T = 0.10`.

**Verification Sign-Off (`Check (b)`):** Reviewer `R3 Ziad Osama Ismail` — Status: **VERIFIED & APPROVED — All 3 Issues Resolved & Check (b) Passed** (`2026-12-05`)
