# Design Review Record: DR-M2-2 (Module 2 Post-F7 Change Card — Card `G1`)

- **Date Executed:** `2026-12-05` | **Facilitator:** `R6 Nada Mostafa` | **R0 Reference:** `v1.1 SIGNED / Annex B`
- **Designated Rotating Challenge Role:** **R3 — Ziad Osama Ismail (`91240310`)**
- **Change Card Evaluated:** **`Card G1`** (*Drug A now arrives at `4 mg/mL` instead of `2 mg/mL`; orders stay in `mg/h`; look-alike bag label*, per `09_F7` §1)
- **Status:** **R3 Challenger Review Executed & Assumption Revisions Applied (`2026-12-05`); Teammate Co-Signatures Open**

## 1. Evidence Scope Reviewed
- `M2` Redesign & Controls (`07_F5`, `M2_05` CSV `C1–C11`, `D6` v2.1 prototype, `D7` Revised IFU `01–04`);
- Formative Evaluation Outcomes (`08_F6`, `M2_06` CSV — `SIM01–SIM08` simulated dataset + v2.1 handover retest);
- Fault Tree Verification (`06_F4b`, `M2_04` CSV, `M2_F4b_Tree1/Tree2` — verified in `CR_M2_F4b` post commit `00d7bf2`);
- Change Card `G1` & Master Traceability (`09_F7`, `M2_08` CSV `15` rows, `M2_07` CSV `0` rows);
- Updated Hazard & FMEA Risk File (`04_F3` / `M2_02` CSV `H-F200-01..21` and `05_F4a` / `M2_03` CSV `FMEA-F4a-01..21`).

## 2. Three Disconfirming Devil's-Advocate Challenges Executed by R3 — Ziad Osama Ismail

1. **Challenge 1 (`Card G1` Library Drift, `Basic` Workaround & `R0 §3/§5` Level-4 Floor):**
   - *Disconfirming Finding:* Because barcode/EHR integration is **Outside** baseline SW 1.4 (`R0 v1.1 Annex B1`), an unsynchronized pharmacy stock change (`4 mg/mL` look-alike bag vs. stale `2 mg/mL` library entry) introduces a failure mode (`H-F200-21` / `FMEA-F4a-21`, `S=10`) that `R01`/`C1` (`NEW CASE` clear) and `C4` (Review display) cannot prevent alone when clinicians type habitual `2.0 mg/mL`. Conversely, strict mismatch lockouts without rapid pharmacy library updates induce `Basic`-mode workarounds (`H-F200-03`). Moreover, `09_F7` Annex A's illustrative `C12` model projection ($P(\text{Harm}) = 1.00 \times 10^{-4}$ per programming opportunity = `1.00 / 10,000`) sits directly on the conservative lower-inclusive boundary of **`R0 v1.1 §3` Level 4 Probable (`10^-4 <= p < 10^-3`) $\implies$ `Unacceptable` for `S5`**, proving numerical modeling cannot close `H-F200-21`.
   - *Required Control Action:* Enforce `C-F200-12` (`R02` equal-type unprefilled strength list + mandatory re-entry from bag label) paired with `R06` versioned library release control before ward stocking (`V-12`: Card `G1` `T1/T5` usability variants + pharmacy release gate).

2. **Challenge 2 (`Verification Check (b)` Traceability Audit of `M2_08_M2_Master_Traceability_Matrix_R6_Nada.csv`):**
   - *Disconfirming Finding:* Inspecting all `15` rows of `M2_08` reveals four concrete Check (b) gaps requiring R6/R1 cleanup before final risk-file sign-off:
     1. Dual conflicting `R1/R2` vs `R3` hazard numbering remains in column 4 (`H-F200-01..07` vs `01..20`) pending R1's canonical `03_F2 §F2.6` sync;
     2. Row 13 (`U07`, `R10` History) shows `R3: —` and `FMEA Row: —`, overlooking that `H-F200-18` and `FMEA-F4a-14` explicitly cover the opaque 20-event `HISTORY` log (`SET` without values/operator ID);
     3. Row 14 (`U09`, `R11` set/hardware) populates `H-F200-16, 17, 19, 20` yet leaves `FMEA Row: —`, omitting `FMEA-F4a-16, 17, 18, 19, 20`;
     4. `M2_08` lacks a dedicated traceability row for `Card G1` (`H-F200-21` / `FMEA-F4a-21` / `C-F200-12`), and `M2_07_F7_Change_Card_Updates_R6_Nada.csv` remains unpopulated (`0` rows).

3. **Challenge 3 (`Verification Check (d)` Residual-Risk & Simulated `F6` Guardrail):**
   - *Disconfirming Finding:* `09_F7 §4–§6` correctly refuses to claim clinical or usability proof from `F6`: `SIM01–SIM08` outcomes are scripted simulations, `v2.1`'s `26/26` browser checks were self-verified by author R5 rather than non-author Check (a) (`R4`), and unmitigated/unverified `S5` hazards (`H-F200-01, 05, 07, 09, 12, 17, 21`) stay **`OPEN / Unacceptable`** (`Unknown` clinical probability). Under `R0 v1.1 §5` and `Check (d)`, zero `S5` risks may be accepted.

## 3. Mandatory Recorded Assumption Revision (Brief §3.3)
- **Before `DR4`:** Baseline `F3` (`20` scenarios) and `F4a` (`20` rows) assumed one familiar concentration (`2.0 mg/mL`) per drug inside a static library, and `F5` (`C1–C11`) relied on `NEW CASE` clearing (`R01`/`C1`) plus Review display (`C4`) to prevent concentration errors.
- **After `DR4` (Applied in `M2_02`, `M2_03`, `04_F3`, `05_F4a` on `2026-12-05`):**
  - Appended **`H-F200-21`** (`S=5` Catastrophic, `CT-04`) to `04_F3` / `M2_02` and **`FMEA-F4a-21`** (`S=10, O=5 [J], D=9, RPN=450`, `S>=9` Override, `RPN'=60 PROJECTED`) to `05_F4a` / `M2_03` capturing `Card G1` library concentration drift and habitual `2.0 mg/mL` entry;
  - Annotated `H-F200-07`, `H-F200-09`, `FMEA-F4a-07`, `FMEA-F4a-08` with `Card G1` dual-strength conditions and linked `H-F200-18` explicitly to `R10`/`U07`;
  - Tagged `FMEA-F4a-04` and `FMEA-F4a-19` (`S=8`) explicitly as `Further Reduction Required — Residual Review` per `CR_M2_F3_F4a`;
  - Logged exact Check (b) reconciliation items for R6 (`M2_07` population + `M2_08` rows 13–14 & `C12`).

## 4. Gate Decision & Sign-Off
- **Gate Decision:** **Proceed with conditions to engineering development, bench verification, and real formative evaluation ONLY — NOT approved for clinical use or hospital procurement** (aligned with `09_F7 §6` and `R0 v1.1 §5`).
- **Sign-Offs:** `R3 Ziad Osama Ismail (Challenger): Confirmed / 2026-12-05` | `R1 [Awaiting teammate sign-off] | R2 [Awaiting teammate sign-off] | R4 [Awaiting teammate sign-off] | R5 [Awaiting teammate sign-off] | R6 [Awaiting teammate sign-off]`

## 5. Verification Check `(b)` Follow-Up (`2026-12-05`, Post-R6 Commits `57d8781` & `05da39d`)
- **`M2_07` & `M2_08` Status (`M2` Check `(b)`):** R6 populated `M2_07_F7_Change_Card_Updates_R6_Nada.csv` (`8` rows, `G1-01`–`G1-08`), while `G1-01..03` still state *"R3 to number; no H-F200 entry exists yet"*. R3 confirms **`H-F200-21`** and **`FMEA-F4a-21`** `[Post-DR1 F7 Card G1 Addition]` are already finalized on `main` (`9d0854d` / `2ed7f8c`), so R6 only needs to sync `M2_07` (`G1-01..03`) and `M2_08` (Challenge 2 items 1–4 above + `E19` split from `E12` on `R04`) for final `M2` Check `(b)` closure.
- **`M1_06` & `M3_06` Check `(b)` Recorded (`2026-12-05`):** R3 audited and signed column 10 across `M1_06_M1_Traceability_Matrix_R6_Nada.csv` (`16/16` `HC-01..16` verified, flagging 3 minor conditional links: `K6-14` on `HC-07`, `U-A2`/`U-A3` on `HC-08`, and `U-A6` on `HC-15`) and `M3_06_M3_Traceability_Matrix_R6_Nada.csv` (`22/22` `PU-01..22` verified against `PCA-4`/`PCA-7`; Row 14 `E26` updated to note R6's added Memo 2 Item 9 in `08_PCA7_Memo2`).
- **Appendix E Item 3 Confirmation (R3):** Confirmed that all `16` causal chains in `M1_01` (`HC-01`–`HC-16`) and all `21` scenarios in `M2_02` (`H-F200-01`–`H-F200-21`) strictly separate Initiating Event $\to$ Hazard $\to$ Hazardous Situation $\to$ Harm (`R0 v1.1`).
