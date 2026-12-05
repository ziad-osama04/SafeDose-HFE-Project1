# Half-Page Peer Cross-Review: M3 Task PCA-1

- **Lead Author:** R5 Menna Atef
- **Assigned Peer Reviewer(s):** R4 Aya Emad Abdellatef
- **Review Date:** 2026-12-05 | **R0 Reference:** `v1.1 SIGNED`
- **Reviewed:** `01_PCA1_...md` and `M3_01_PCA1_Morphine_and_Chain_R5_Menna.csv`.

## Verification performed
Morphine arithmetic recomputed two ways: by event 10.0 + 30.0 + 15.0 = 55.0 mg; by volume 11.00 mL × 5 mg/mL = 55.0 mg; pump showed 11.0 mg; ratio 5.0 equals 5/1. Against limits: 55.0/20 = 2.75 and 55.0/40 = 1.375. Counterfactual 8.00 mL = 40.0 mg is correct. The chain separates latent conditions, initiating events, hazard, hazardous situations and harm; device faults = 0 (X8). Timeline has seven stopping points. This matches my PCA-2.0 totals; PCA-2 now states how the two groupings relate.

## Substantive Technical Issues Found (Minimum 2 Required — Checks `P03–P05`)
1. **Issue 1 (chain events I-1/I-2 and PCA-4 events PA1/PA2 are used inconsistently):** PCA-1 treats the wrong syringe (I-1) and the accepted default (I-2) as two events that both occurred, in series. PCA-4 treats PA1 and PA2 as alternative initiating events in an OR gate and says the primary path of this incident is PA2 · PB1 · PB2 · PB3 · PC1, with no PA1. A reader will ask whether the incident is PA1, PA2 or both. *Resolution:* add one sentence to PCA-1.2 mapping I-1 → PA1 and I-2 → PA2 and say that this incident realised both, and ask R1 to state in PCA-4 how an event with both is counted.
2. **Issue 2 ("two independent design weaknesses" contradicts PCA-2.2):** the P₁/P₂ note calls I-1 and I-2 "independent". They share causes (interruption, trust in the default, no scan) and the second check shares the missing information (my PCA-2.2). *Resolution:* write "two design weaknesses that act in series and share causes", and make the same point for I-3.
3. **Issue 3 (authorised-dose cell):** in the table the "Prescribed / authorised" total shows "11.0 mg intended volumes (8.0 mg if proxy excluded)". Authorised is 2.0 + 6.0 = 8.0 mg; the 11.0 mg is what the pump calculated, including the proxy presses. *Resolution:* show 8.0 mg as authorised and 11.0 mg only in the pump column. **Minor:** the Axiom 3 wording placeholder is still open; fill it from the Course Notes.

**Verification Sign-Off:** Reviewer `R4 Aya Emad Abdellatef` — Status: **VERIFIED & APPROVED (`2026-12-05`)** — Resolved in `01_PCA1` v2 & `M3_01`: authorised total corrected to `8.0 mg` (`11.0 mg` pump-only), `I-1`/`I-2` mapped to `PA1`/`PA2` (synced in `04_PCA4`), shared-cause dependence wording aligned with `PCA-2.2`, `Axioms 1 & 3` framed strictly from Brief §2/§10 without guessing, and all `PCA-1.4` / `X12 F-4` quotes verified verbatim against Brief §9 pp. 23–27.
