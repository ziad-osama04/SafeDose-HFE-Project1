# Half-Page Peer Cross-Review: M1 Task K5

- **Lead Author:** R5 Menna Atef
- **Assigned Peer Reviewer(s):** R4 Aya Emad Abdellatef
- **Review Date:** 2026-12-05 | **R0 Reference:** `v1.1 SIGNED`
- **Reviewed:** `05_K5_Use_Related_FMEA_URRA_R5_Menna.md` and `M1_04_K5_URRA_Critical_Tasks_R5_Menna.csv` (21 rows).

## Verification performed
HTA covers the three critical tasks for an adult and for the caregiver of a 9-year-old. The table has **21 rows** (requirement 18 or more). **11 rows have S ≥ 9**, and each names an L1/L2 control from the K6 redesigns, so the override is met and RPN is not used to accept any risk. RPN = S × O × D recomputed for all rows: no mismatch. O is explained as an ordinal rank and kept apart from the K4 probabilities. The K4 links I1, I2, I3, H3, H4 and CCF1 match my K4 tree.

## Substantive Technical Issues Found (Minimum 2 Required — Checks `P03–P05`)
1. **Issue 1 (K4 → K5 mapping is not complete: no row for `I4`, none for `H2`):** K5.4 admits that no row uses `I4` (wrong-unit portal upload) and asks me whether K4 needs one. **It does.** `I4` is a K4 basic event behind `G1 = 0.70`, and R3's K3 chain `HC-04` (S = 4) is a use error at the portal ("7 changes. Accept?"). The H2 event (pump alert missed) also has no row of its own. *Resolution:* add a fourth task or a step row for the clinic-portal upload (use error: accepts "7 changes. Accept?" with the wrong unit; link `I4`, `G1`; S = 9 as for the other `G1` rows, so L1/L2 control needed, for example a K6-4 unit-handling control), and add one row for the pump alert missed on the pump alone (link `H2`) or state in K5.4 why `H2` is covered by U-C2 (`CCF1`) and U-C3 (`H3`).
2. **Issue 2 (TE-K2 cause 4 "battery depletion" has no URRA row):** K5.4 says under-delivery rows map to TE-K2 causes 1 to 6, but no row maps to cause 4 (rows map to causes 1, 2, 3, 5 and 6). The K3 IFU has a charging step (§3, C-03), so a use error such as "does not charge before bed, ignores low-battery warning" is credible and ends in DKA. *Resolution:* add a row (adult and caregiver) with S = 7, O tag `[J]`, link TE-K2 cause 4, or write why battery depletion is excluded.
3. **Minor:** the 9-year-old branch is analysed for tasks (b) and (c) only. Task (a) says "the caregiver performs the same steps", so please state that no separate row is needed for the child's set change (U-A1 applies unchanged).

**Verification Sign-Off:** Reviewer `R4 Aya Emad Abdellatef` — Status: **VERIFIED & APPROVED (`2026-12-05`)** — Resolved in `05_K5` v2 & `M1_04` (`23` rows total, `12` with `S>=9`): added `U-D1` for `I4` clinic-portal mismatch (`HC-04`/`K6-4`), `U-C9` for `TE-K2` cause 4 battery depletion (`HC-10`), `H2` explanation across `U-C1/U-C2/U-C3`, and Task (a) caregiver applicability note; synced to `06_K6`, `M1_06`, and `00_M1`.
