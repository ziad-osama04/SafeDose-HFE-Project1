# Half-Page Peer Cross-Review: M3 Task PCA-4 (`TE-PCA Fault Tree`) & Verification Check (b)

- **Lead Author:** R1 Mohamed Badawy (`91240644`)
- **Assigned Peer Reviewer & Verification Check (b) Owner:** R3 Ziad Osama Ismail (`91240310`)
- **Review Date:** `2026-12-04` *(Check (b) updated `2026-12-05`)* | **R0 Reference:** `v1.1 SIGNED / Annex C` (`04_PCA4...md` + `M3_PCA4...mmd` + `M3_03...csv`)

## Independent Arithmetic Verification (Performed by R3, `2026-12-04`)
Verified all equations directly from Brief §10 parameters:
- **Baseline:** `P(PA) = 1.90900e-3` | `P(PB) = 0.3000` | `P(PC)_exact = 0.55800` (naive sum `0.70` overstates by `25.45%`) | `P(TE-PCA) = 7.989e-5/init` (`0.4794 arrests/yr` across `6,000/yr`; `P(>=1/yr) = 38.08%`). **PASS.**
- **Ward `X10`:** `P(PA) = 1.40944e-3` | `P(PB) = 0.2500` | `P(TE-PCA) = 4.915e-5/init` (`0.2949/yr`, `-38.47%` Year-1 fade risk). **PASS.**
- **Team `PCA-7` (`PROJECTED`):** `P(PA) = 2.09986e-4` | `P(PB) = 0.00250` | `P(PC) = 0.18775` | `P(TE-PCA) = 2.464e-8/init` (`0.00015/yr`, `-99.97%`). **PASS.**

## Substantive Technical Issues Found (Minimum 2 Required — Checks `P03–P05` & `Check (b)`)

1. **Issue 1 (`R0 v1.1 §5 Matrix Acceptability Overstatement for S5/S4 Residual Risk`):**
   - *Location & Defect:* `04_PCA4_Reconstructed_Fault_Tree_R1_Mohamed.md` (§PCA-4.4 Table row 3 line 103 & summary line 105; `M3_03` row 4) classifies Team `PCA-7`'s projected `2.464e-8/init` as *"R0 Improbable (L1)"* and *"into the R0 Improbable region"* without stating its paired **Severity** region on the locked **`R0 v1.1 §5` Matrix**. On Team SafeDose's `R0 v1.1`, **`S5 Catastrophic × L1 Improbable` remains `Unacceptable`**, and **`S4 Critical × L1 Improbable` sits in `Further Reduction Required`** (mandating formal benefit–risk and signed residual-risk justification—NEVER automatic acceptance!).
   - *Verified Resolution:* Update `04_PCA4` lines 103–105 and `M3_03` row 4 to read: *"Prob Level: L1 Improbable (`2.46e-8/init`) $\times$ S4/S5 $\implies$ **Further Reduction / Formal Benefit-Risk & Residual Sign-Off Required in `PCA-7`** (cannot claim unqualified acceptability unless monitoring reduces worst-case endpoint)."*

2. **Issue 2 (`Unmodeled Common-Cause Vulnerability Between PB1' & PB2' During Operational Shortcuts`):**
   - *Location & Defect:* `04_PCA4` lines 93–94 multiplies `PB1' (0.05) × PB2' (0.05) = 0.0025` inside an AND gate assuming statistical independence. Yet Exhibit `X3-d` proves the exact hospital condition that disabled barcoding in 2024 (*shortage replacement labels + high evening ward load*) also induces rushed/rubber-stamped second-nurse checks (`PB1` & `PB2` share common organizational pressure!).
   - *Verified Resolution:* Add a brief sensitivity/CCF note under `§PCA-4.4` stating that `P(PB') = 0.0025` holds strictly **only if `C-PCA-04` enforces a hard barcode scan interlock** (blocking override during label mismatches); if supervisory barcode-bypass workarounds (`CCF_scan`) re-emerge at even `1%`, `P(PB')` rises `5x` to `~0.0125`, reinforcing why Level 1 single-concentration ward stocking (`PA1'`) and `EtCO2` (`PC1'`) are indispensable.

3. **Issue 3 (`PCA-4.2 MCS Table Reconciliation Footnote + Check (b) Links to PCA-5/PCA-6`):**
   - *Location & Defect:* `04_PCA4` §PCA-4.2 table (line 54) lists `Rare-Event Sum = 1.0028e-4` (`0.6017 events/yr`), whereas §PCA-4.1 reports exact `7.989e-5` (`0.4794/yr`) without an adjacent reconciliation note explaining the `25.5%` cut-set sum inflation from overlapping `PC1–PC3`. In addition, Check (b) initially awaited `PCA-5` and `PCA-6` commits on `main`; downstream Check (b) links to R2's `PCA-5` (`PU-01..PU-22` in `M3_04`, commit `53b31f0`) and R6's `PCA-6` (`E21–E40` in `06_PCA6` & `M3_05`, commit `2e9ab18`) are now verified on `main`, while R1's `PCA-4` file still needs the `§PCA-4.2` MCS footnote plus direct citations to `PU-01..PU-22` and `E21–E40`.
   - *Verified Resolution:* Add a 1-line footnote below the `§PCA-4.2` table explicitly reconciling `0.6017` (MCS rare-event sum) vs. `0.4794` (exact `1 - \prod(1-PC_k)` top event) alongside the `PCA-5` (`PU-01..PU-22`) and `PCA-6` (`E21–E40`) cross-references.

**Verification Sign-Off (`Check (b)`):** Reviewer `R3 Ziad Osama Ismail` — Status: **Quantitative Math Verified & `PCA-5`/`PCA-6` Downstream Check (b) Verified; Final Closure Pending R1's `R0 §5` S4/S5 Tag & CCF/MCS Notes** (`2026-12-05`)
