# Half-Page Peer Cross-Review: M2 Task F4b (`Two Fault Trees & Quantitative Teaching Dataset`)

- **Lead Author:** R2 Rowida Mohamed Reda (`91240303`)
- **Assigned Peer Reviewer & Verification Check (b) Owner:** R3 Ziad Osama Ismail (`91240310`)
- **Review Date:** `Pending R2 Rowida F4b Push (Pre-Review Verification Checklist Ready 2026-12-04)` | **R0 Reference:** `v1.1 FINAL / Annex B`

> **Academic Integrity Status Note:** Per Brief §15, R3 Ziad will NOT fabricate peer-review issues for an unwritten section. As of `2026-12-04`, `06_F4b_Fault_Trees_and_Quantitative_Logic_R2_Rowida.md` and `M2_04_F4b_FTA_Quant_Sensitivity_R2_Rowida.csv` await R2 Rowida's initial push to `main`. Upon commit, R3 Ziad will execute the exact checks below and replace this checklist with `>= 2` verified substantive issues and resolutions.

## Pre-Registered Verification Check (b) & Quantitative Audit Protocol for `F4b`
1. **Structural & Gate Rules (`R0 v1.1 §4` & Brief `F4b`):**
   - Verify **Tree 1** (*"Incorrect programmed delivery setting reaches simulated administration"*) and **Tree 2** (*"Therapy interruption not detected and recovered within 5 min"*) each contain $\ge 6$ distinct classified basic events, standard symbols, safeguard-failure branches, no always-required conditions inside OR gates, identical IDs for repeated common-cause events, and NO additive mixing of Tree 1 and Tree 2 probabilities (`Annex B2`).
2. **Independent Arithmetic Verification of Teaching Dataset (`F4b.1–F4b.6`, per `10,000` programming opps):**
   - **Baseline:** Check $U = A \cdot (B|A) = 0.020 \times 0.25 = \mathbf{0.0050}$, $V = C \cdot (D|C) = 0.010 \times 0.40 = \mathbf{0.0040}$, exact $T = U + V - UV = \mathbf{0.00898}$ (vs. rare-event sum $0.00900$, `+0.223%`), $P(\text{harm}) = T \times 0.10 = \mathbf{8.980 \times 10^{-4}}$ (**`8.98` harmed ops / `10,000`**).
   - **Projected (`F4b.2`):** Check $U' = 0.008 \times 0.10 = \mathbf{0.00080}$, $V' = 0.003 \times 0.15 = \mathbf{0.00045}$, exact $T' = \mathbf{1.24964 \times 10^{-3}}$, $P'(\text{harm}) = \mathbf{1.24964 \times 10^{-4}}$ (**`1.25` / `10,000`**, `-86.08%` relative reduction), labeled strictly **`PROJECTED`**.
   - **Relaxed Independence (`F4b.4`):** Check baseline bounds $[\max(U,V), \min(1, U+V)] = [0.0050, 0.0090]$ (harm $[5.0, 9.0]$ / 10k) and common-cause handover/workload critique.
   - **One-at-a-Time Halving Sensitivity (`F4b.5`):** Verify equal baseline leverage inside each multiplicative pair ($A \leftrightarrow B|A$ cuts `T` by $2.490\times 10^{-3}$; $C \leftrightarrow D|C$ cuts `T` by $1.990\times 10^{-3}$) and non-numeric selection criteria (severity, bypass, newly introduced risks).
   - **Classroom vs. Clinical Limit (`F4b.6`):** Verify explicit statement that surrogate student error rates (`F6`) cannot populate clinical `F4b` probabilities.
3. **Verification Check (b) Cross-Links to R3's `F4a` (`>= 4` Required):** Confirm explicit trace links between `F4b` events and R3's `FMEA-F4a-01` (`A`, `B|A`), `FMEA-F4a-05/06/07` (`C`, `D|C`), `FMEA-F4a-10/11` (Tree 2 `READY`/`Demo`), `FMEA-F4a-12` (Tree 2 persistent `Audio off`), `FMEA-F4a-15` (Tree 2 battery), and `FMEA-F4a-20` (Tree 2 unresolved occlusion).

**Verification Sign-Off (`Check (b)`):** Reviewer `R3 Ziad Osama Ismail` — Status: **Pending R2 Rowida's `F4b` Push**
