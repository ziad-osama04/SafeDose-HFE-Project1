# Deliverable 9: 15-Minute Presentation & Oral Defense Guide (`P27` & Brief §14.1 — 4 Individual Marks)

**Core Brief Rules:**
- **Presentation Length:** **15 minutes strictly**; **EVERY single member speaks** (~2.5 minutes each).
- **Oral Defense Rule (Brief §14.1, p. 36):**
  > *"In the oral defence, each student will be asked at least one question about a task they did **not** lead, and every member must be able to defend a risk decision beyond their own lead tasks."*
- **Academic Integrity Check (Brief §15):** You may be asked to **re-derive any calculation or justify any score on the spot**. Inability to explain your own submitted work is treated as evidence it is not your own!

---

## 1. Recommended 15-Minute Presentation Script & Speaker Split (12–14 Slides Max)

| Time | Duration | Speaker | Topic Covered | Key Visual / Quantitative Anchor |
|---|---|---|---|---|
| **0:00–2:15** | 2m 15s | **R3 — Ziad Osama Ismail** | **Shared `R0` + M1 Hazards (`K3`) + M3 Critique (`PCA-3`)** | R0 `v1.1` Matrix & $S\ge 9$ override; K3 15 chains & D7/D8 P1/P2; X10 blame & SFDA/FDA reportability |
| **2:15–4:45** | 2m 30s | **R1 — Mohamed Badawy** | **M1 Use Spec (`K1`) + M2 Real Evidence (`F2`) + M3 `TE-PCA` (`PCA-4`)** | K3 5-part boundary; real `FRN` MAUDE mechanisms & F2.7 bias check; `TE-PCA` Baseline vs Ward vs Team |
| **4:45–7:15** | 2m 30s | **R4 — Aya Emad Abdellatef** | **M1 `TE-K1`/`TE-K2` (`K4`) + M2 Workflow/Input (`F1a`) + M3 Principles (`PCA-2`)** | `CCF1` ($0.03$) defeating `H2&H3` ($0.012$); F200 12-step map; `P->Pr->E` + O₂/SpO₂ masking |
| **7:15–9:45** | 2m 30s | **R5 — Menna Atef** | **M1 URRA (`K5`) + M2 Redesign & Evaluation (`F5`/`F6`) + M3 Math (`PCA-1`)** | 55.0 mg vs 11.0 mg morphine proof; F200 live demo (`READY`, `Audio Off`, `NEW CASE` fix) + 72-trial findings & retest |
| **9:45–12:15** | 2m 30s | **R2 — Rowida Mohamed Reda** | **M1 Staircase/D6 (`K2`) + M2 `F4b` Sensitivity + M3 Process URRA (`PCA-5`)** | % of K3 47 IFU warnings at Steps 1–4; F4b 8.98 $\to$ 1.25/10,000 & sensitivity rank; shortage/proxy/vol URRA |
| **12:15–15:00** | 2m 45s | **R6 — Nada Mostafa** | **Controls (`K6`/`K7`, `F7`, `PCA-6`/`PCA-7`) + Section 11 Integration** | K3 Freeze w/ Mandatory Changes decision; F7 Change Card; `MEA` openFDA chart & dual memos; *"What each case teaches the others"* |

---

## 2. Mandatory Cross-Task Oral Defense Drills (Know Tasks You Did NOT Lead!)

Every member MUST be able to answer ALL 8 cross-module questions cold without notes:

1. **Re-Derive `K4` `CCF1` vs `H2 AND H3` (Non-R4 members must know this!):**  
   *Why is `CCF1` ($0.03$) worse than independent `H2 AND H3` ($0.12 \times 0.10 = 0.012$), and why do we use $1 - \prod(1 - p_i)$ on Gate `H`?*  
   $\to$ Because `Sync alert settings` (default ON for 88% of users) is a single action that silences BOTH pump and phone simultaneously, entering an OR gate *above* the AND gate ($2.5\times$ larger than independent dual-channel failure). Gate `H` conditional terms (`0.06, 0.012, 0.03, 0.08`) exceed `0.01`, so rare-event addition ($0.182$) overcounts joint failure compared to exact $1 - (0.94)(0.988)(0.97)(0.92) = 0.17121$.
2. **Re-Derive `F4b` Teaching Dataset & Sensitivity (Non-R2 members must know this!):**  
   *Calculate baseline $P(\text{Harm})$ per 10,000 programming opportunities on the spot, and explain why $A$ vs $B|A$ have equal math leverage yet different engineering value.*  
   $\to$ $P(U) = 0.020 \times 0.25 = 0.005$; $P(V) = 0.010 \times 0.40 = 0.004$; $P(T) = 1 - (0.995)(0.996) = 0.00898$; $P(\text{Harm}) = 0.00898 \times 0.10 = 0.000898 \implies \mathbf{8.98/10,000}$. Halving $A$ or $B|A$ cuts $P(U)$ in half ($0.0025$), outranking $C$ or $D|C$ ($0.0020$), but inherent numeric entry improvement ($A$) cannot be bypassed by confirmation fatigue unlike a review prompt ($B|A$).
3. **Re-Derive `PCA-1` Morphine Dose & `PCA-4` Exact OR (Non-R5/R1 members must know this!):**  
   *How much morphine did the patient actually receive vs what the pump calculated, and why did the 20 mg 4-hour limit stay silent?*  
   $\to$ $2.00\text{ mL}$ loading + $9 \times 1.00\text{ mL}$ demands ($6$ patient + $3$ daughter) $= 11.00\text{ mL}$. Pump multiplied by programmed `1 mg/mL` ($11.0\text{ mg} < 20\text{ mg}$ limit), while the `5 mg/mL` syringe delivered **`55.0 mg`** ($10\text{ mg}$ load + $30\text{ mg}$ patient + $15\text{ mg}$ daughter proxy)!
   And on `PCA-4` Gate `PC`: $P(\text{PC}) = 1 - (1-0.35)(1-0.20)(1-0.15) = 1 - 0.442 = \mathbf{0.558}$ (vs wrong naive sum $0.70$).
4. **Distinguish FMEA `O` vs FTA `P1` & `S >= 9` Override:**  
   *If an FMEA row has $S=10, O=1, D=2$ ($\text{RPN}=20$), can we accept it?*  
   $\to$ **NO.** RPN is strictly for prioritization; R0's $S \ge 9$ severity override mandates an ISO 14971 Level 1 or Level 2 design-level control. And `O` is a dimensionless ordinal rank (`1–10`), NOT a probability ($O=5 \ne 5\%$).
5. **Explain Safety vs Reliability Across All 3 Devices:**  
   - **K3:** Pump motor + CGM (`9.0%` MARD) + Sync Alert feature all operate reliably *as engineered*, yet `Sync ON` defeats low-glucose alerts and `W-21` vitamin C drives automatic over-corrections.
   - **F200:** Pump delivers `±5%` flow accuracy reliably *as coded*, even after `RATE UNIT` switch fails to convert `mg/h` to `mL/h` or while stuck in `Demo` mode.
   - **PCA-500:** Pump delivered within `+1.8%` volumetric spec (`X8`), yet killed respiratory drive because mass-based limits trusted the pre-highlighted `1 mg/mL` default.
6. **Explain `O2 + SpO2` Physiological Masking (`PCA-2.3`):**  
   *Why did `SpO2` stay `94–97%` until sudden arrest despite RR dropping `16 -> 14 -> 12`?*  
   $\to$ Supplemental O₂ elevates alveolar $P_A\text{O}_2$, holding hemoglobin saturation high on the flat upper plateau of the oxyhemoglobin dissociation curve even while progressive opioid hypoventilation drives severe hypercapnia ($P_a\text{CO}_2$ retention) and somnolence—masking respiratory failure until late collapse.
7. **Explain Database Limits (`F2` & `PCA-6`):**  
   *Why can't we use our 8 real MAUDE `MEA` reports to calculate `PA1` or prove Pump Brand X is safer than Brand Y?*  
   $\to$ MAUDE is passive surveillance with severe under-reporting, zero usage denominator (sales/infusions unknown), duplicate follow-ups, unverified causation, and bias toward blaming "no device problem / user error."
8. **Defend One Risk Decision Outside Your Own Lead Tasks:**  
   Practice each member defending: (a) K3 `K7` freeze-with-mandatory-changes vote; (b) F200 `F7` Change Card impact; (c) PCA-500 `PCA-7` hospital vs manufacturer split under ISO 14971.
