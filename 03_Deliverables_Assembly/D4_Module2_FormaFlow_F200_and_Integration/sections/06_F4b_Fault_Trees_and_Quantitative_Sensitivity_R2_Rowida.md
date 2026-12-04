## Task F4b: Complementary Fault Trees & Quantitative Sensitivity Analysis (Lead: R2 Rowida | Partners: R3, R5)

> **Fictional Teaching Material & Data Integrity Notice:** The FormaFlow F200 (Software 1.4, Document `F200 IFU EN 014 Rev A`) and Al Noor Teaching Hospital are fictional. All quantitative inputs in `F4b.6–F4b.10` come strictly from the invented teaching dataset in Brief Section 8 (not from MAUDE, clinical literature, or classmate trials). Projected post-control values are **model projections**, not measured clinical improvements.

- **Diagrams:** `D6/Fault_Trees/M2_F4b_Tree1_IncorrectSetting_R2_Rowida.mmd` & `M2_F4b_Tree2_UndetectedInterruption_R2_Rowida.mmd`
- **CSV Calculator:** `D5/csv_sources/M2_04_F4b_FTA_Quant_Sensitivity_R2_Rowida.csv`

### F4b.1–F4b.5 Tree Structures, Basic-Event Classifications, Minimal Cut Sets & `F4a` Cross-Links

1. **Tree 1 (`TOP-1` — Incorrect Programmed Delivery Setting Reaches Simulated Administration):**
   - **Exposure basis:** Per programming opportunity. The always-required exposure condition `HE1` (*Live mode, set loaded, START confirmed*) is placed in an `AND` gate above $T = U \lor V$ (never inside an `OR` branch).
   - **Structure:** Path $U = A \land (B \mid A)$ models a wrong numeric rate reaching START ($A = A_1 \lor A_3 \lor (DC_1 \land EX_1)$; $B \mid A = (B_{1a} \lor EX_1) \land B_2 \land (B_{3a} \lor B_{3b} \lor B_{3c})$). Path $V = C \land (D \mid C)$ models a wrong unit or concentration context reaching START ($C = C_1 \lor C_2 \lor C_3$; $D \mid C = D_1 \land (D_{2a} \lor EX_1)$).
2. **Tree 2 (`TOP-2` — Therapy Interruption Not Detected and Recovered Within 5 Minutes):**
   - **Exposure basis:** Per active-case interruption event. The **5-minute** limit applies solely to this teaching case (not a universal clinical threshold). `HE2` (*therapy stopped or not delivering during an active case*) sits in an `AND` gate above $X = ND \lor NR$.
   - **Structure:** Detection failure $ND = ND\text{-}S \lor ND\text{-}D$, where $ND\text{-}S = N_1 \land N_2 \land (N_{4a} \lor EX_1) \land (N_5 \lor N_6 \lor N_7) \land N_8$ and $ND\text{-}D = N_9 \land N_{10}$. Recovery failure $NR = (DC_1 \lor N_{11} \lor N_{12} \lor N_{14} \lor N_{15} \lor N_{16}) \land N_{17}$.
3. **Basic-Event Classifications (Same ID = Same Event Wherever It Appears):**
   - **Use actions (`6`):** `A1` (digit/decimal slip, IFU §6), `A3` (transcription error, Brief §7), `B3b` (`CONTINUE` on advisory limit, IFU §6), `N6` (120 s silence active at new alarm, IFU §8), `N11` (`ACK` pressed believing it restarts, IFU §8), `N12` (`START` pressed against unresolved `OCCL`, IFU §2/§8).
   - **Use omissions (`5`):** `B1a` (generic `OK?` without order check, IFU §3/§6), `D2a` (`STATUS > DETAILS` not opened, IFU §6), `N4a` (state symbol not checked, IFU §6/§8), `N10` (small `d` marker missed, IFU §3/§7), `N17` (no post-restart flow check, IFU §6/§8).
   - **Design conditions (`12`):** `DC1` (20 s timeout silently discards digits, IFU §7), `B3a` (`Basic` profile has no limits, IFU §6), `B3c` (wrong value inside advisory range, IFU §6), `C1` (prior unit kept after `NEW CASE`, IFU §5), `C2` (unit switch does not convert rate, IFU §5), `C3` (old concentration retained, IFU §5), `D1` (Start review omits unit/conc, IFU §6), `N1` (`READY` header shown while stopped, IFU §3), `N2` (stopped shown only by 2-bar icon, IFU §3), `N5` (`Audio off` persists after 3 s hold, IFU §8), `N8` (no remote alarm, IFU §2), `N9` (`Demo` persists through `NEW CASE`/power cycle, IFU §7).
   - **Technical failure (`1`):** `N15` (aged battery ends again after restart; 4 bars do not show runtime, IFU §9).
   - **External conditions (`5`):** `EX1` (workload, interruption, or handover, Brief §7), `B2` (second check missing/not independent), `N7` (noise, distance, or blocked speaker), `N14` (no external power on `BAT END`), `N16` (look-alike set/clamp fault requires new set).
4. **Minimal Cut Sets, Shared Events & Common-Cause Dependence:**
   - **Tree 1 (`21` minimal cut sets):** 6 third-order sets on Path $V$ (`{C1,C2,C3} × D1 × {D2a,EX1}`) and 15 fourth-order sets on Path $U$ (`{A1,A3} × {B1a,EX1} × B2 × {B3a,B3b,B3c}` = 12 sets, plus `DC1 × EX1 × B2 × {B3a,B3b,B3c}` = 3 sets after Boolean absorption because $EX_1 \land (B_{1a} \lor EX_1) = EX_1$).
   - **Tree 2 (`13` minimal cut sets):** 7 second-order sets (`{DC1,N11,N12,N14,N15,N16} × N17`, plus `N9 × N10`) and 6 fifth-order sets (`N1 × N2 × {N4a,EX1} × {N5,N6,N7} × N8`).
   - **Dependence:** `DC1` and `EX1` are shared across both trees. In Tree 1, `EX1` acts as a common-cause event that both triggers the 20 s timeout (`DC1`) and defeats the nurse's review (`B1`, `D2`).
5. **Cross-Links to R3's `F4a` FMEA (`8` Links) & Complementarity:**
   - `L1` → `FMEA-F4a-01` (`A1`, `A`): Numeric/decimal slip + advisory `CONTINUE` override (`E04`, `E02`).
   - `L2` → `FMEA-F4a-05`, `FMEA-F4a-06`, `FMEA-F4a-07`, `FMEA-F4a-09` (`C1`, `C2`, `C3`): `NEW CASE` and unit-switch retention (`E02`, `E03`).
   - `L3` → `FMEA-F4a-05`, `FMEA-F4a-07` (`D1`, `B1a`): Start review omits unit/conc (`E18`, `E04`).
   - `L4` → `FMEA-F4a-01`, `FMEA-F4a-03` (`B3a`, `B3b`, `B3c`): `Basic` bypass and soft-limit override (`E04`, `E18`).
   - `L5` → `FMEA-F4a-12` (`N5`, `N6`): Persistent `Audio off` from 3 s `SILENCE` hold (`E06`, `E12`).
   - `L6` → `FMEA-F4a-10`, `FMEA-F4a-11` (`N1`, `N2`, `N9`, `N10`): `READY` header in Stopped/KVO/Demo (`E05`, `E14`).
   - `L7` → `FMEA-F4a-13`, `FMEA-F4a-20` (`N11`, `N12`, `N17`): Occlusion restart without line clearance (`E10`, `E14`).
   - `L8` → `FMEA-F4a-15` (`N14`, `N15`): 4-bar battery collapse during transport (`E07`, `E08`, `E12`). *(Plus `DC1` ↔ `FMEA-F4a-02`.)*
   - **One interacting cause revealed by FTA:** In `ND-S`, silent non-delivery > 5 min requires five simultaneous conditions (`N1 ∧ N2 ∧ (N4a ∨ EX1) ∧ (N5 ∨ N6 ∨ N7) ∧ N8`); FMEA evaluates each UI flaw in isolation, whereas FTA reveals their multiplicative coupling.
   - **One extra failure mode revealed by FMEA:** FMEA captures step-level/maintenance/accessory modes outside the binary top events, such as `FMEA-F4a-18` (post-drop internal platen crack passing startup self-test, `E13`) and `FMEA-F4a-14` (shift-handover state fragmentation).
6. **Separation of Occurrence vs. Harm & Non-Additivity:** Occurrence $P(T)$ is kept strictly separate from conditional harm $P(H \mid T) = 0.10$. Probabilities from Tree 1 (per programming opportunity) and Tree 2 (per interruption event) have different exposure denominators and **must never be added**.

### F4b.6–F4b.11 All Six Quantitative Calculations (Teaching Dataset ONLY!)

| Calculation | Baseline | Projected *(Model Projection)* | Absolute / Relative Change |
|---|---:|---:|---|
| **Calc 1 & 2:** $P(U) = A \times (B \mid A)$ | $0.020 \times 0.25 = 0.00500$ | $0.008 \times 0.10 = 0.00080$ | $-0.00420$ ($-84.00\%$) |
| **Calc 1 & 2:** $P(V) = C \times (D \mid C)$ | $0.010 \times 0.40 = 0.00400$ | $0.003 \times 0.15 = 0.00045$ | $-0.00355$ ($-88.75\%$) |
| **Calc 1 & 2:** Exact Union $P(T) = 1 - (1-U)(1-V)$ | $0.00898000$ | $0.00124964$ | $-0.00773036$ ($-86.08\%$) |
| **Calc 1 & 2:** $P(\text{Harm}) = P(T) \times P(H \mid T)$ ($H \mid T = 0.10$) | $0.00089800$ | $0.00012496$ | $-0.00077304$ ($-86.08\%$) |
| **Calc 1 & 2:** Expected harmed / $10{,}000$ opps | $8.98$ (unsafe: $89.80$) | $1.25$ (unsafe: $12.50$) | $-7.73$ harmed / $10{,}000$ |
| **Calc 3:** Rare-event sum $P(U) + P(V)$ | $0.00900000$ | $0.00125000$ | Error: $+2.00 \times 10^{-5}$ ($+0.223\%$) base; $+3.60 \times 10^{-7}$ ($+0.029\%$) proj. |
| **Calc 4:** Relaxed independence $[\max(U,V), \min(1, U+V)]$ | $[0.00500, 0.00900]$ | $[0.00080, 0.00125]$ | Workload/handover (`EX1`) couples `B|A` and `D|C`, breaking independence |

- **Calc 5 (One-at-a-Time Halving Sensitivity):**
  - Halving `A` ($0.020 \to 0.010$) or halving `B|A` ($0.25 \to 0.125$) both reduce $P(T)$ from $0.00898$ to $0.00649$ ($-0.00249$ abs, **$-27.73\%$** rel, **$6.49$ harmed / $10{,}000$**; **Rank #1 tied**).
  - Halving `C` ($0.010 \to 0.005$) or halving `D|C` ($0.40 \to 0.20$) both reduce $P(T)$ from $0.00898$ to $0.00699$ ($-0.00199$ abs, **$-22.16\%$** rel, **$6.99$ harmed / $10{,}000$**; **Rank #3 tied**).
  - **Why numerical leverage alone is insufficient:** Although `A` and `B|A` have identical algebraic leverage, halving `B|A` via another advisory prompt is easily bypassed by confirmation fatigue/habituation (`E04`), whereas Level 1–2 redesigns of `A` (3/4-height decimals, hard limits) and `C` (clearing unit/conc on `NEW CASE`) provide durable protection without introducing alert fatigue.
- **Calc 6 (Why `F6` Classmate Proportions Cannot Replace Clinical Probabilities):** Classroom `F6` testing uses small-sample surrogate users ($n \ge 6$) in a low-stakes simulation without real ward interruptions, clinical workload, or patient acuity. A real clinical probability study requires an explicit denominator of total programming opportunities across representative wards, drug/concentration and Basic/Library mix, direct capture of near-misses/intercepted errors, and stratification by shift and nurse experience.
