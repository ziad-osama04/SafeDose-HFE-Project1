# Module 3 Report: Northgate PCA-500 Opioid Overdose Investigation (Westbrook University Hospital)

- **Course:** Human Factors Engineering in Medical Device Design (`HFE Team Project 1 v2.0`)
- **Team:** SafeDose (6 Members) | **Role:** Independent Joint Investigation Team for Westbrook Patient Safety Committee
- **Coordinator:** R6 — Nada Mostafa (`91240813`)
- **Suggested Page Limit:** 15 pages max excluding appendices (+ two <=2-page Memos in Task PCA-7)

## Executive Summary
**What happened.** A 74-year-old opioid-naive patient received **55.0 mg** of morphine while the pump displayed **11.0 mg** (a loading dose of 2 mg plus nine demands at 1 mg/mL). A 5 mg/mL syringe had been loaded while the pump was programmed for 1 mg/mL: 5 × 11 mg = 55 mg.

**No device malfunction (X8).** The pump delivered what it was programmed to deliver; the next-day accuracy test was +1.8% with no fault. This is why a settings-only check and a malfunction-only investigation both miss the cause.

**Design-induced use errors (X5, X7).** The concentration was accepted through a pre-highlighted 1 mg/mL default in 1.6 s; the syringe label was hidden behind a locked cover; the second check was a press of ENTER with no identity; the review screen and the limits are in mass, so nothing could show that 1 mg was not 1 mL. Barcode verification had been disabled since the 2024 label change, and 5 mg/mL was stocked beside 1 mg/mL because of a shortage (X3-d, X6).

**Risk reduction (TE-PCA, PCA-4).** Per initiation: baseline **7.99×10⁻⁵ (0.48 events a year)**; the ward's X10 actions **4.92×10⁻⁵ (0.29 a year, 38.5% lower in year 1 and expected to fade, because all four are Level 3 information for safety)**; the team's package **2.46×10⁻⁸ (0.00015 a year)**, projected. All projected values are teaching-data assumptions until verified.

**Post-market evidence (PCA-6).** openFDA for product code MEA in the SP1 window (2021-12-03 to 2026-12-03) returns 21,023 reports (Malfunction 20,953; Injury 44; Death 24; Other 1; not coded 1). Ten in-window MAUDE reports were read in full (E25–E34): one design-induced programming error after a scan failure, three undetermined (overridable soft limits, key access, workaround), and six device or mixed failures. Two Class 1 Alaris PCA Module recalls (E39, E40) were found. Counts cannot become PCA-4 probabilities because there is no denominator, reporting is passive, and causality is unverified.

**Recommendations (PCA-7).** To Westbrook: remove 5 mg/mL from Ward 7B's open drawer, remove the pre-selected default, restore a barcode hard stop, require an independent second entry of the concentration, fix packaging, add capnography with alarm volume of at least 6/10 and central notification, and replace the punitive response to Nurse A with a just-culture review. To Northgate: no pre-selected concentration for high-alert drugs, independent re-entry with the checker's identity, mL beside mg, a syringe label visible without unlocking the cover, mandatory barcode verification, a "patient only" handset, an optional SpO₂/EtCO₂ link, and an event log that cannot be cleared. The event meets the serious-injury threshold and should be reported to Northgate and the regulator. Repeated soft-limit overrides (E26) are now addressed by Memo 2 Item 9 (recorded reason + user ID + supervisor/pharmacy alert; kept uncredited in TE-PCA until Item 3 is implemented), and the draft regulator report is in PCA-6.
