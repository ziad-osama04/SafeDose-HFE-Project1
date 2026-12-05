## Task F4a: Use-Related & Process FMEA (Lead: R3 Ziad Osama Ismail | Reviewers: R1 Mohamed, R2 Rowida)

- **Editable CSV Source:** [`M2_03_F4a_FMEA_R3_Ziad.csv`](../../D5_Editable_Registers/csv_sources/M2_03_F4a_FMEA_R3_Ziad.csv) (all 22 required fields populated across all `21` rows: `20` baseline + `1` `[Post-DR1 F7 Card G1 Addition]`; compiled into `SafeDose_Module2_F200_Registers_and_Traceability.xlsx`).
- **Brief Compliance Check:**
  - **Total FMEA Rows:** **`21`** (`20` baseline + `1` `[Post-DR1 F7 Card G1 Addition]`: `FMEA-F4a-01`–`FMEA-F4a-21`) — exceeds $\ge 18$.
  - **Use-Related / Process Failure Modes (`FMEA-F4a-01`–`14`, `21`):** **`15`** — exceeds $\ge 10$.
  - **Technical / Accessory Failure Modes (`FMEA-F4a-15`–`20`):** **`6`** — exceeds $\ge 4$.
  - **Method Discipline (`R0 v1.1 §6`):** Every *Failure Mode* describes **specifically how the task step or component fails** (NEVER the patient injury!), every `O` carries its `[T/R/SD/J]` evidence tag, `S'` equals `S` because severity cannot be reduced without changing the harm endpoint, and every post-control rating (`S'`, `O'`, `D'`, `RPN'`) stays strictly tagged **`PROJECTED`** until `F6` / verification testing completes!

---

### F4a.1–F4a.2 Complete FMEA Summary Table (Sorted by `S >= 9` Override & Initial RPN)

| `FMEA ID` | Type | Failure Mode *(How Step/HW Fails)* | `H-ID` | `S` | `O (+Tag)` | `D` | Init `RPN` | `S>=9` Override? | Linked Control (`Level` / `Step`) | `S'` | `O'` | `D'` | `RPN'` *(All `PROJECTED`)* |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `FMEA-F4a-09` | Use | `NEW CASE` clears volume only; retains rate, unit, conc, `Demo`, `Audio off` | `H-F200-09` | **10** | `7 [J]` | 8 | **560** | **YES (L1/L2)** | `C-F200-01` (`L1/S8`) | 10 | 2 | 2 | **40** `PROJECTED` |
| `FMEA-F4a-05` | Use | Prior `mg/h` retained across `NEW CASE` while new `mL/h` number entered | `H-F200-05` | **10** | `6 [R]` | 9 | **540** | **YES (L1/L2)** | `C-F200-01/02` (`L1+L2/S8`) | 10 | 2 | 2 | **40** `PROJECTED` |
| `FMEA-F4a-12` | Use | 3 s `SILENCE` latches `Audio off` across `OCCL`/`AIR`/`BAT END`/`NEW CASE` (`E05/E06/E12/E18/E19`) | `H-F200-12` | **10** | `6 [R]` | 9 | **540** | **YES (L1/L2)** | `C-F200-04` (`L1+L2/S8+6`) | 10 | 2 | 2 | **40** `PROJECTED` |
| `FMEA-F4a-07` | Use | Stale retained concentration divides new `mg/h` entry unseen on `REVIEW` | `H-F200-07` | **10** | `5 [R]` | 9 | **450** | **YES (L1/L2)** | `C-F200-01/02` (`L1+L2/S8+6`) | 10 | 2 | 2 | **40** `PROJECTED` |
| `FMEA-F4a-21` | Use/Proc | `[Post-DR1 F7 Card G1 Addition]` Library stale at `2 mg/mL` after `4 mg/mL` supply OR habitual `2.0 mg/mL` typed | `H-F200-21` | **10** | `5 [J]` | 9 | **450** | **YES (L1/L2)** | `C-F200-12` (`L2/S6+5`) | 10 | 2 | 3 | **60** `PROJECTED` |
| `FMEA-F4a-01` | Use | Decimal omitted/shifted (`10x`) & soft limit overridden via `CONTINUE` | `H-F200-01` | **10** | `5 [R]` | 8 | **400** | **YES (L1/L2)** | `C-F200-01/03` (`L1+L2/S8+6`) | 10 | 2 | 2 | **40** `PROJECTED` |
| `FMEA-F4a-17` | **Tech** | Worn/cracked door clamp seat fails to pinch line when door opens | `H-F200-17` | **10** | `3 [R]` | 9 | **270** | **YES (L1/L2 — low RPN!)** | `C-F200-09` (`L1+L2/S8+6`) | 10 | 2 | 3 | **60** `PROJECTED` |
| `FMEA-F4a-02` | Use | Unsaved draft rate silently discarded at 20 s timeout during 30 s interruption | `H-F200-02` | **9** | `6 [J]` | 8 | **432** | **YES (L1/L2)** | `C-F200-06` (`L1+L2/S6`) | 9 | 2 | 2 | **36** `PROJECTED` |
| `FMEA-F4a-11` | Use | `READY` header in Stopped or `1.0 mL/h` KVO state misread as infusing | `H-F200-11` | **9** | `6 [R]` | 8 | **432** | **YES (L1/L2)** | `C-F200-05` (`L1/S8+5`) | 9 | 2 | 2 | **36** `PROJECTED` |
| `FMEA-F4a-14` | Use | Handover omits buried unit, conc, mode, `Audio off`, or unlogged `SET` value | `H-F200-18` | **9** | `6 [J]` | 8 | **432** | **YES (L1/L2)** | `C-F200-08` (`L2/S5+4`) | 9 | 2 | 2 | **36** `PROJECTED` |
| `FMEA-F4a-15` | **Tech** | Aged/swollen battery collapses abruptly on AC disconnect despite 4 bars | `H-F200-14` | **9** | `5 [R]` | 9 | **405** | **YES (L1/L2)** | `C-F200-07` (`L2/S5+4`) | 9 | 2 | 2 | **36** `PROJECTED` |
| `FMEA-F4a-03` | Use | Operator switches `Library` profile to `Basic` to bypass soft prompts | `H-F200-03` | **9** | `6 [J]` | 7 | **378** | **YES (L1/L2)** | `C-F200-03` (`L2/S6`) | 9 | 3 | 3 | **81** `PROJECTED` |
| `FMEA-F4a-06` | Use | `RATE UNIT` toggled (`mL/h <-> mg/h`) without converting/clearing numeric rate | `H-F200-06` | **9** | `5 [R]` | 8 | **360** | **YES (L1/L2)** | `C-F200-01` (`L1/S8`) | 9 | 1 | 1 | **9** `PROJECTED` |
| `FMEA-F4a-08` | Use | Wrong bag concentration manually transcribed without barcode or calc `mL/h` check | `H-F200-08` | **9** | `5 [R]` | 8 | **360** | **YES (L1/L2)** | `C-F200-02/03` (`L2/S5`) | 9 | 3 | 3 | **81** `PROJECTED` |
| `FMEA-F4a-10` | Use | Pump started clinically while left in persistent `Demo` under green `READY` | `H-F200-10` | **9** | `4 [J]` | 9 | **324** | **YES (L1/L2)** | `C-F200-05` (`L1+L2/S8+5`) | 9 | 1 | 2 | **18** `PROJECTED` |
| `FMEA-F4a-18` | **Tech** | Cracked internal platen/bezel after drop passes startup boot check silently | `H-F200-19` | **9** | `4 [R]` | 9 | **324** | **YES (L1/L2)** | `C-F200-10` (`L2/S6+5`) | 9 | 2 | 4 | **72** `PROJECTED` |
| `FMEA-F4a-13` | Use | Repeated `START` or open-clamp unload during `OCCL` alarm releases bolus | `H-F200-13` | **9** | `5 [R]` | 7 | **315** | **YES (L1/L2)** | `C-F200-07/09` (`L2/S6`) | 9 | 2 | 3 | **54** `PROJECTED` |
| `FMEA-F4a-16` | **Tech** | Non-compatible look-alike trolley set seats and latches cleanly in door slot | `H-F200-16` | **9** | `4 [R]` | 8 | **288** | **YES (L1/L2)** | `C-F200-09` (`L1/S8`) | 9 | 2 | 2 | **36** `PROJECTED` |
| `FMEA-F4a-20` | **Tech** | Pump resumes apparent running UI after occlusion while upstream clamp closed | `H-F200-11/13` | **9** | `3 [R]` | 9 | **243** | **YES (L1/L2 — low RPN!)** | `C-F200-05/07` (`L2/S6`) | 9 | 1 | 2 | **18** `PROJECTED` |
| `FMEA-F4a-19` | **Tech** | Rear speaker blocked by bedrail or corroded by spray attenuates alarm sound | `H-F200-15/20` | 8 | `4 [SD]` | 8 | **256** | No (`S=8` L1/L2 still recommended) | `C-F200-04/10` (`L1/S8`) | 8 | 2 | 3 | **48** `PROJECTED` |
| `FMEA-F4a-04` | Use | Blind reach hits adjacent equal-size gray `STOP` instead of `START` (or reverse) | `H-F200-04` | 8 | `5 [J]` | 6 | **240** | No (`S=8` L1 still recommended) | `C-F200-05` (`L1/S8`) | 8 | 2 | 2 | **32** `PROJECTED` |

---

### F4a.3 Governance Rules: Severity Override ($S \ge 9$), RPN Limits, Detection vs. Harm & `PROJECTED` Discipline

1. **Mandatory $S \ge 9$ Severity Override (`19` Rows Flagged) & `R0 v1.1 §5` Residual-Decision Alignment:** Under `R0 v1.1 §6`, **every** row with $S \ge 9$ (`19` of `21` rows above) requires **at least one ISO 14971 Level 1 (Inherent Safety) or Level 2 (Protective Interlock/Measure) design control**, **regardless of Initial RPN**. Under `R0 v1.1 §5`, all **`7` `S = 10` (`S5 Catastrophic`) rows** (`FMEA-F4a-01`, `05`, `07`, `09`, `12`, `17`, `21`) stay tagged **`PROJECTED — Unacceptable (S5 policy) / Escalated to F7 Benefit-Risk & Open Action`** unless catastrophic harm is eliminated or formally justified in `F7`, while both **`S = 8` rows** (`FMEA-F4a-04` and `FMEA-F4a-19`) align 1-to-1 with `F3` `3 Serious` (`Further Reduction Required — Residual Review`).
   - *Concrete Anti-RPN Proof (`FMEA-F4a-17` & `FMEA-F4a-20`):* Notice that **`FMEA-F4a-17`** (broken anti-free-flow door clamp seat, Initial `RPN = 270`, rank 19/21) and **`FMEA-F4a-20`** (apparent active UI with unresolved upstream occlusion, `E14`, Initial `RPN = 243`, rank 21/21) sit *below* `FMEA-F4a-19` (`RPN = 256`) and only slightly above `FMEA-F4a-04` (`RPN = 240`) purely because `O = 3 [R]` is lower. Yet both cause **Critical or Catastrophic (`S = 9–10`) patient harm**! Using RPN as a threshold to dismiss them would violate `R0 v1.1`, Brief §8 (`F4a`), and `E16`. RPN is strictly a scheduling aid among already-mandated actions (`RPN 560 -> 540 -> 450` prioritized first in `F5`), NEVER an acceptance threshold.
2. **Detection (`D`) Does NOT Equal Harm Probability Reduction:** Improving visual detection (e.g., making `STATUS > DETAILS` marginally clearer, lowering `D` from `9` to `5`) leaves patients exposed whenever busy ward clinicians are interrupted (`H-F200-02`), alert-fatigued (`E04`), or distant (`H-F200-12`). Only architectural elimination (`NEW PATIENT FULL RESET`, `Hard Limits`, removing permanent `Audio off`, captive anti-free-flow clamps) reduces clinical harm probability.
3. **`PROJECTED` Status Until Verified:** Every `S'`, `O'`, `D'`, and `RPN'` value in `M2_03_F4a_FMEA_R3_Ziad.csv` remains explicitly tagged **`PROJECTED`** until `F5` prototype inspection, bench testing, and R5 Menna's `F6` formative evaluation (`>= 72` trials + error retest) confirm effectiveness via non-author Verification Check (a) (R4 Aya) and Check (d) (R2 Rowida + R3 Ziad).
4. **FMEA $\leftrightarrow$ Fault Tree (`F4b`) Cross-Links (`6` Explicit Links Provided, $\ge 4$ Required):**
   - `FMEA-F4a-01` $\leftrightarrow$ `F4b Tree 1`: Basic Event `A` (10× rate/decimal entry) + `B|A` (Start Review / soft-limit bypass).
   - `FMEA-F4a-05`, `06`, `07` $\leftrightarrow$ `F4b Tree 1`: Basic Event `C` (wrong unit/concentration context) + `D|C` (buried `DETAILS` check fails).
   - `FMEA-F4a-10`, `11` $\leftrightarrow$ `F4b Tree 2`: Undetected interruption $>5\text{ min}$ masked by persistent `READY` / `Demo` UI.
   - `FMEA-F4a-12` $\leftrightarrow$ `F4b Tree 2`: Safeguard failure in `Tree 2` caused by latched persistent `Audio off`.
   - `FMEA-F4a-15` $\leftrightarrow$ `F4b Tree 2`: Depleted-battery corridor transport shutdown (4-bar mask + `BAT END`).
   - `FMEA-F4a-20` $\leftrightarrow$ `F4b Tree 2`: Interacting UI/sensor cause where occlusion reset leaves zero upstream flow behind an apparently running display.
   - *FMEA-Unique Additional Modes (Beyond FTA Top Events):* Mechanical look-alike set inaccuracy (`FMEA-F4a-16`), broken door-clamp gravity free-flow (`FMEA-F4a-17`), and uncalibrated post-drop platen flow error (`FMEA-F4a-18`) — confirming FMEA & FTA are complementary, not redundant (`Notes §1.7`).
