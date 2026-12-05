## Task K4: Fault Tree Analysis — `TE-K1` & `TE-K2` (Lead: R4 Aya Emad Abdellatef | Reviewer: R5 Menna)

- **Diagrams:** `D6/Fault_Trees/M1_K4_TE_K1_FaultTree_R4_Aya.mmd` & `M1_K4_TE_K2_DKA_FaultTree_R4_Aya.mmd`
- **CSV Calculator:** `D5_Editable_Registers/csv_sources/M1_03_K4_FTA_TE_K1_Calc_R4_Aya.csv`
- **Evidence basis:** all input values are `DOC` (Brief §5.8 dossier D8 and §6 K4 basic-event table, pp. 10–13; K3 IFU Rev C). `G` and `H` values are the Brief's given conditional probabilities, not team estimates. Annual exposure counts are the D8 values. Scale: `R0 v1.1` Appendix A (per user-year column).
- **Status:** v2 (2026-12-05). Revised after R5's review of the first draft (R0 version and level corrected to v1.1 Level 4; P2 now drawn as its own node). Every number below was recomputed by script and by hand.

### K4.1 Complete `TE-K1` Structure (Standard Symbols, `CCF1`, Per-Initiating-Event `G` Branches)

**Top event.** `TE-K1` = severe (Level 3) hypoglycaemia in a K3 user in one year. It is the AND of three things: an unprevented insulin over-delivery (`O`), failure to detect and treat the resulting hypoglycaemia (`H`), and the conditional probability that this hazardous situation becomes harm (`P2 = 0.30`). `P2` is a conditional factor, so it is drawn as a separate node under the top gate and the gate outputs reconcile: 0.3202 × 0.1712 = 0.05482, then × 0.30 = 0.01645.

**Gate logic and why `G` is applied per initiating-event group.** `G` is the probability that the device safeguard fails *for that initiating event*. Different initiating events meet different safeguards, so each `I` is paired with its own `G` before the branches are combined:

| Branch | Initiating event(s) | Safeguard and `G` (`DOC`) | Branch logic |
|---|---|---|---|
| A | `I1`, `I2`, `I4` (pump bolus, remote bolus, wrong-unit upload) | 25 U default maximum bolus does not block: `G1 = 0.70` | OR of `I1`, `I2`, `I4`, then AND `G1` |
| B | `I3` (Fill Tubing pressed while connected) | No device-side safeguard: `G = 1.0` | `I3` passes straight to the OR gate |
| C | `I5` (CGM false-high, auto-correction) | Auto-correction cap fails: `G2 = 0.20` | `I5` AND `G2` |
| D | `I6` (pump mechanical/firmware fault) | Dual-processor watchdog fails: `G3 = 0.01` | `I6` AND `G3` |

A single global gate "OR of all `I`, then AND one `G`" is wrong. It would apply the 25 U cap to `I3` (which the cap cannot stop), to `I5` (which has its own cap) and to `I6` (which has the watchdog). With `G = 0.70` for everything the top event would be 0.01526 instead of 0.01645, an understatement of about 7%, and the error would hide that `I3` has no barrier at all.

**Detection side `H`.** `H1` (no CGM low alert, 0.06), `H4` (alert perceived but not treated, 0.08), the redundant pair `H2 AND H3` (pump alert missed 0.12 and phone alert missed 0.10, independent: 0.012) and `CCF1`. `CCF1` is the common-cause event "Sync alert settings with mute / Quiet Hours defeat both pump and phone at once" (0.03, from the Brief). Because it removes both channels with one cause it keeps the **same single basic-event ID** and feeds the **OR gate above** the `H2 AND H3` gate. It is never multiplied into the AND.

**Figure.** Source: `M1_K4_TE_K1_FaultTree_R4_Aya.mmd` (reproduced below). Gate values on the figure are the outputs computed in K4.2–K4.3. For submission the figure is re-drawn with standard FTA symbols (rectangle = intermediate, circle = basic, house = conditioning or external event, AND/OR gates).

```mermaid
flowchart TD
    TE["TE-K1: Severe Level 3 hypoglycaemia = 0.01645 per user-yr (197 users/yr of 12,000)"] --> AND_P2{{"AND (conditional step)"}}
    AND_P2 --> HS["Hazardous situation: unprevented over-delivery AND not detected/treated = 0.05482"]
    AND_P2 --> P2(["P2 = 0.30 (hazardous situation -> harm)"])
    HS --> AND_TOP{{"AND"}}
    AND_TOP --> OR_IG["OR: Unprevented over-delivery O = 0.3202 (exact union of 4 branches)"]
    AND_TOP --> OR_H["OR: Hypoglycaemia not detected and treated H = 0.1712 (exact OR)"]

    OR_IG --> AND_B1{{"AND: Bolus/upload branch = 0.2257"}}
    AND_B1 --> OR_I124{{"OR: I1, I2, I4 = 0.3225"}}
    OR_I124 --> I1(("I1: Pump bolus entry error 0.1515"))
    OR_I124 --> I2(("I2: Duplicate/wrong remote bolus 0.1967"))
    OR_I124 --> I4(("I4: Wrong-unit portal upload 0.00599"))
    AND_B1 --> G1(("G1: 25 U default cap does not block 0.70"))

    OR_IG --> I3(("I3: Fill Tubing while connected 0.1149 - no device safeguard, G = 1.0"))

    OR_IG --> AND_B3{{"AND: CGM branch = 0.0080"}}
    AND_B3 --> I5(("I5: CGM false-high over 30 min 0.04 per user-yr"))
    AND_B3 --> G2(("G2: Auto-correction cap fails 0.20"))

    OR_IG --> AND_B4{{"AND: Mechanical/firmware branch = 5.0e-7"}}
    AND_B4 --> I6(("I6: Pump mech/FW over-delivery 5.0e-5 per user-yr"))
    AND_B4 --> G3(("G3: Dual-processor watchdog fails 0.01"))

    OR_H --> H1(("H1: No CGM low alert 0.06"))
    OR_H --> CCF1(("CCF1: Sync alert mute / Quiet Hours defeats pump AND phone 0.03"))
    OR_H --> AND_AL{{"AND: both alert channels missed = 0.012"}}
    AND_AL --> H2(("H2: Pump alert missed 0.12"))
    AND_AL --> H3(("H3: Phone alert missed 0.10"))
    OR_H --> H4(("H4: Alert perceived, not treated 0.08"))
```

### K4.2 Per-Opportunity to Per-User-Year Conversions (Dossier D8)

Every basic event is first put on the top-event basis (per user-year). For an event with per-opportunity probability `p` and `n` opportunities per year, `P_year = 1 − (1 − p)^n` is the probability of at least one occurrence. `n·p` is an expected count, not a probability. It is used only where `np ≪ 1`. Here `np` is between 0.006 and 0.22, so the exact form is used for all four per-opportunity events.

| Event | `p` per opportunity | `n` per year (D8) | `n·p` (expected count) | `1 − (1 − p)^n` (used) | `n·p` overstates by |
|---|---|---|---|---|---|
| `I1` Pump bolus entry error | 1.5×10⁻⁴ per pump bolus | 3 × 365 = **1,095** | 0.16425 | **0.15148** | 8.4% |
| `I2` Duplicate / wrong remote bolus | 3.0×10⁻⁴ per remote bolus | 2 × 365 = **730** | 0.21900 | **0.19670** | 11.3% |
| `I3` Fill Tubing while connected | 1.0×10⁻³ per set change | **122** | 0.12200 | **0.11491** | 6.2% |
| `I4` Wrong-unit portal upload | 2.0×10⁻³ per upload | **3** | 0.00600 | **0.005988** | 0.2% |
| `I5` CGM false-high over 30 min | 4.0×10⁻² **per user-year** | already annual | — | **0.04** | not converted |
| `I6` Pump mechanical / firmware over-delivery | 5.0×10⁻⁵ **per user-year** | already annual | — | **5.0×10⁻⁵** | not converted |

Worked example (`I1`): (1 − 1.5×10⁻⁴)^1095 = e^(1095 × ln 0.99985) = e^(−0.16426) = 0.84852, so `I1` = 1 − 0.84852 = 0.15148. `I5` and `I6` are quoted per user-year in the Brief and are **not** multiplied by any `n`.

**Branch values with `G` applied (per user-year):**

| Branch | Working | Value |
|---|---|---|
| A (bolus/upload) | OR of `I1`, `I2`, `I4`: 1 − (1 − 0.15148)(1 − 0.19670)(1 − 0.005988) = 0.32247; × `G1` 0.70 | **0.22573** |
| B (`I3`) | 0.11491 × 1.0 | **0.11491** |
| C (`I5`) | 0.04 × `G2` 0.20 | **0.00800** |
| D (`I6`) | 5.0×10⁻⁵ × `G3` 0.01 | **5.0×10⁻⁷** |

### K4.3 Minimal Cut Sets, Exact OR Formula (`p > 0.01`), Top Event & 12,000-User Count

**Minimal cut sets.** Over-delivery side (6): `{I1, G1}`, `{I2, G1}`, `{I4, G1}`, `{I3}`, `{I5, G2}`, `{I6, G3}`. Detection side (4): `{H1}`, `{CCF1}`, `{H2, H3}`, `{H4}`. Each over-delivery cut set combines with each detection cut set, so `TE-K1` has **6 × 4 = 24 minimal cut sets** (each also carries the conditional factor `P2`). The only second-order detection cut set is `{H2, H3}`; `CCF1` is first-order, which is the point of K4.4.

**Over-delivery gate `O` (exact union of the four branches).** Several branch values are above 0.01, so the exact OR is used, not the sum:

`O = 1 − (1 − 0.22573)(1 − 0.11491)(1 − 0.00800)(1 − 5.0×10⁻⁷) = 1 − 0.77427 × 0.88509 × 0.99200 × 0.9999995 = `**`0.32018`**

The rare-event sum of the four branches is 0.34863. It overstates `O` by 8.9%, so it is not used.

**Detection gate `H` (exact OR).** `H1`, `CCF1`, `H4` and the `H2 AND H3` output (0.012) are all above 0.01:

`H = 1 − (1 − 0.06)(1 − 0.012)(1 − 0.03)(1 − 0.08) = 1 − 0.94 × 0.988 × 0.97 × 0.92 = 1 − 0.82879 = `**`0.17121`**

The simple sum is 0.182 (6.3% higher).

**Top event and expected cases.**

- `P(hazardous situation) = O × H = 0.32018 × 0.17121 = 0.05482` per user-year.
- **`P(TE-K1) = O × H × P2 = 0.05482 × 0.30 = 0.01645` per user-year** (about 1 in 61).
- **Expected severe hypoglycaemia events = 0.01645 × 12,000 users = 197 per year** (this is an expected count, not a probability).
- Approximation check: the rare-event version (sum of branches × 0.182 × 0.30) gives 0.01904 (+16%), so exact OR is justified on both gates. Rare-event sums are used only to rank cut sets in K4.4, never for the top value.

**Model limits (declared).** `H` is a probability per hazardous situation. `O` is the probability of at least one unprevented over-delivery in the year (0.32, not small), and the expected number of such events can exceed one per year. The model therefore treats the user-year as one hazardous situation, which slightly understates the expected cases for users with several events. The inputs are teaching values from the Brief, so the result shows structure and ranking; it is not a field rate.

**Sensitivity (recomputed).** If the 25 U cap were removed from branch A (`G1 = 1.0`) `TE-K1` rises to 0.02081 (+27%). If the `I5` auto-correction cap did not exist (`G2 = 1.0`) it rises to 0.01757 (+7%). If `CCF1` were removed (for example, by decoupling Urgent Low from Quiet Hours) `H` falls to 0.14558 and `TE-K1` to 0.01398 (−15%).

### K4.4 Top 3 Contributors & `CCF1` vs. Independent `H2 AND H3` Comparison

**Largest cut sets** (cut-set probability = `O`-cut × `H`-cut × `P2`; share of the rare-event sum 0.02025, used for ranking only):

| Rank | Cut set | Probability per user-year | Share |
|---|---|---|---|
| 1 | `{I2, G1}` AND `{H4}` (remote bolus passes the cap, alert seen but not treated) | 3.30×10⁻³ | 16.3% |
| 2 | `{I3}` AND `{H4}` (Fill Tubing while connected, alert not treated) | 2.76×10⁻³ | 13.6% |
| 3 | `{I1, G1}` AND `{H4}` (pump bolus passes the cap, alert not treated) | 2.54×10⁻³ | 12.6% |

**Importance by event (Fussell–Vesely: share of the gate probability removed if the event were impossible).** Over-delivery gate: `I2` 31.8%, `I3` 27.6%, `I1` 23.2%, `I4` 0.8%, `I5` 1.7%, `I6` ≈ 0%. Detection gate: `H4` 42.1%, `H1` 30.9%, `CCF1` 15.0%, `H2 AND H3` 5.9%. The three largest contributors are `I2`, `I3` and `H4` (with `I1` close behind). `H4` appears in all top three cut sets, so "alert perceived but not treated" is the largest single detection weakness.

**`CCF1` versus the redundant pair.** The independent product `H2 × H3 = 0.12 × 0.10 = 0.012`. `CCF1 = 0.03` is **2.5 times larger** than the whole redundant branch. With `CCF1` in the tree the redundant branch accounts for 5.9% of `H` while `CCF1` alone accounts for 15.0%. This shows the design adds a second alert channel (phone) and then lets one default-ON setting (Sync with Quiet Hours / vibrate-only) switch off both channels together. The second channel is therefore "false redundancy": it gives the tree an AND gate on paper but the shared cause bypasses it. Treating `H2` and `H3` as independent without `CCF1` would give `H = 0.14558` and understate `TE-K1` by about 15% (0.01398 against 0.01645). Fixing the shared cause (K6-6: decouple Urgent Low from Do-Not-Disturb) is worth more than improving either alert channel alone.

### K4.5 Comparison Against `R0 v1.1` Acceptability Criteria

- **Probability level.** `P(TE-K1) = 0.01645` per user-year lies in `10⁻² ≤ p < 10⁻¹`, the **Level 4 Probable** band of the `R0 v1.1` Appendix A per-user-year column (Level 5 Frequent starts at 0.1). The first draft used the superseded v1.0 band; this version uses v1.1.
- **Severity.** The K3 hazard chains (R3, `M1_01` CSV) classify the chains that feed `TE-K1` as **Severity 4 Critical** (`HC-01` bolus entry, `HC-02` remote bolus, `HC-04` portal upload, `HC-06` CGM false-high) and two as **Severity 5 Catastrophic** (`HC-03` Fill Tubing while connected = `I3`; `HC-05` = `CCF1` alert failure).
- **Matrix cell.** Critical × Probable is **Unacceptable**. For the two Catastrophic chains the cell is Unacceptable at any probability. The decision is therefore Unacceptable whichever severity is used for the top event.
- **Aggregation insight.** Each over-delivery chain taken alone gives a per-user-year value in Level 3 (`I2` 7.07×10⁻³, `I3` 5.90×10⁻³, `I1` 5.45×10⁻³, the same figures as R3's K3 table, because each equals `G × I × H × P2`). The tree shows that the OR of all branches reaches **Level 4 (0.01645)**. A reader who only looked at the individual chains would place the risk one level too low.
- **Consequence.** Lowering probability or improving detection does not change severity (`R0` immutable policy). The risk must be reduced by design-level controls (K6), not accepted. The three largest contributors (`I2`, `I3`, `H4`) and `CCF1` are the first K6 targets.
- **Conversion caution.** The per-user-year level applies to `TE-K1`. The basic events were put on the same basis before combining, so no mixed per-use and per-year values enter the comparison.

### K4.6 Qualitative Tree `TE-K2`: DKA from Undetected Interruption

`TE-K2` is the AND of two OR groups: (a) loss or inadequacy of insulin delivery for hours, from any of the six required causes, and (b) failure to detect and correct it before ketosis. The tree is **not quantified**.

| ID | Cause of interruption (OR) | Related K5 row |
|---|---|---|
| `C1` | Occlusion | U-A3, U-A5 |
| `C2` | Cannula dislodgement / poorly seated cannula | U-A3 |
| `C3` | Empty reservoir | U-A2 |
| `C4` | Battery depletion | none yet (see R4's review of K5) |
| `C5` | Auto Mode exit to unsuitable Manual basal (Safe Basal 20 + 90 min, then Manual) | U-C1, U-C5, U-C8 |
| `C6` | Heat-degraded insulin (reduced potency, silent) | U-A6 |

Detection and response failures (OR): `DA` no effective alert (not generated for this cause, muted or suppressed including `CCF1`, or missed) and `DB` alert or high glucose seen but no ketone check or correction. Both are undeveloped events in this task.

**Minimal cut sets (12 = 6 causes × 2 detection failures):** `{C1, DA}`, `{C1, DB}`, `{C2, DA}`, `{C2, DB}`, `{C3, DA}`, `{C3, DB}`, `{C4, DA}`, `{C4, DB}`, `{C5, DA}`, `{C5, DB}`, `{C6, DA}`, `{C6, DB}`. Every cut set has order 2, so any single cause plus one detection failure is enough; there is no redundancy inside the tree. `C5` and `C6` need special attention because the pump may give no alarm for them, which makes `DA` more likely (heat damage and stale basal are silent). Diagram: `M1_K4_TE_K2_DKA_FaultTree_R4_Aya.mmd`.

### How this was derived
- Conversions: `1 − (1 − p)^n` from D8 counts; `n·p` shown to prove it is not tiny. `I5`, `I6` not converted.
- Gates: branch `G` values per group, exact union for `O` and `H`; `P2` applied once at the top; ×12,000 gives an expected count.
- Importance: Fussell–Vesely, i.e. (gate − gate with event removed) / gate, recomputed in a script and checked against hand arithmetic.
- Scale: `R0 v1.1` Appendix A per user-year; Critical × Probable from the declared matrix.

### Oral defense questions
1. Why is the global "OR all `I`, then AND one `G`" structure wrong, and by how much does it change `TE-K1`?
2. Show `1 − (1 − p)^n` for `I2`, and explain why `n·p = 0.219` is not a probability and why the exact form is needed here.
3. Cross-task: PCA-4 multiplies `PB1` (second-nurse check) as if independent of `PA1`/`PA2`. How is that the same mistake as treating `H2 AND H3` without `CCF1`, and which control addresses it?
