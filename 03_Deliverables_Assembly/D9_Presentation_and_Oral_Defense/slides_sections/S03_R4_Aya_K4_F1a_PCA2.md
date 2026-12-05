## Slides Section: R4 — Aya Emad Abdellatef (4:45–7:15) — M1 TE-K1/K2 (K4) + M2 Workflow/Input (F1a) + M3 Principles (PCA-2)

### Slide A — Title & Key Visual: K4 Fault Tree, TE-K1 (Module 1)
- **Bullet Points (Max 4, concise):**
  - TE-K1 (severe hypoglycaemia) = **0.01645 per user-year**, about **197 cases/yr** among 12,000 users (R0 v1.1 **Level 4 Probable**, Critical: Unacceptable)
  - `G` applied **per initiating-event group** (0.70 / 0.20 / 0.01 / none for Fill Tubing); a single global `G` understates by 7%
  - Per-use rates converted with 1 − (1 − p)^n (np is 0.16–0.22, not tiny); exact OR on both gates (O = 0.320, H = 0.171)
  - Top contributors: remote bolus `I2`, Fill Tubing `I3`, alert untreated `H4`
- **Visual / Table / Chart to Embed:** `D6/Fault_Trees/M1_K4_TE_K1_FaultTree_R4_Aya.mmd` rendered as the tree figure (gate values shown), with the 4-row `G` branch table beside it.
- **Speaker Notes (~90 sec):** "K4 asks how likely severe hypoglycaemia is when we account for every safeguard. I built the tree with one branch for each kind of initiating event, because the safeguards differ: the 25 unit cap, the CGM cap, the watchdog, and nothing at all for Fill Tubing. I converted each per-use rate to a per-year probability with one minus one minus p to the n, because the expected counts are 0.16 to 0.22, which is not small. The exact OR gives an over-delivery probability of 0.32 and a detection failure of 0.17. With P2 of 0.30 the top event is 0.0164 per user-year, about 197 events a year across 12,000 users. That is Level 4 Probable under R0 version 1.1, and with Critical or Catastrophic severity it is Unacceptable. TE-K2, the DKA tree, has six causes and 12 minimal cut sets and is qualitative only."

### Slide B — Quantitative / Engineering Evidence & Takeaway: CCF1, F200 workflow and PCA-500 principles
- **Bullet Points (Max 4, concise):**
  - **K4:** `CCF1` = 0.03 is **2.5 x** the independent alert pair `H2 AND H3` = 0.012; the second alert channel is false redundancy (removing CCF1 cuts TE-K1 by 15%)
  - **F1a (F200):** 18-step workflow, each step with a decision point; **±5% accuracy does not mean safe delivery** (unit not converted, NEW CASE keeps settings, Demo looks like Live); input is **simulated role-play, not clinical evidence**
  - **PCA-2 (PCA-500):** **15 violations across all 8 principles**; the 4 combined flaws defeated both nurses at Perceive, Process and Execute; 55 mg delivered vs 11 mg shown
  - Oxygen at 2 L/min kept SpO₂ at 94–97% while breathing fell: a hazardous situation with **no device fault**
- **Speaker Notes (~60 sec):** "Three lessons. In K4 the shared setting CCF1 is two and a half times bigger than the independent alert pair, so adding a phone alert gives paper redundancy. In F200, the pump can be accurate to five percent and still be tenfold wrong, because the unit, the concentration or Demo mode can be wrong; our user input is classroom role-play, labelled as such. In PCA-500 we found 15 design violations across all eight principles. The pre-highlighted default, the shared ENTER, the mass-only review and the hidden label removed both nurses' chance to notice, and oxygen masked the oximeter. In all three cases the failure is in the design and the system, not in a broken part."
