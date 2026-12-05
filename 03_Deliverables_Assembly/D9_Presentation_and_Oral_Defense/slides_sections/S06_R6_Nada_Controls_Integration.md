## Slides Section: R6 — Nada Mostafa (12:15–15:00) — K6/K7 Decision, F7 Change Card, PCA-6/7 Memos & Section 11 Integration

### Slide A — Title & Key Visual
- **Bullet Points (Max 4, concise):**
  - K3: TE-K1 0.0164 per user-year (about 197 of 12,000 users): Unacceptable. Six controls project 7.0×10⁻⁴ (−95.8%), still Further reduction.
  - K7: targeted redesign before freeze; HC-03, HC-05 and HC-07 are S5, so no acceptance.
  - F200 (F7): proceed with conditions to development only; no real-participant evidence yet.
  - Same rule in both: no S5 risk accepted, every control stays a projection until a non-author verifies it.
- **Visual / Table / Chart to Embed:** `K6 table "Control group alone" (K6-1 −52.6%, K6-6 −29.2%, K6-2 −28.3%, K6-3 −25.8%) beside the baseline vs controlled TE-K1 row`
- **Speaker Notes (~90 sec):** Start with the K3 result: 0.0164 per user-year is about 197 users of 12,000, Probable times Critical, so Unacceptable under R0 v1.1. Four control groups carry almost all of the effect, and together they project 7.0×10⁻⁴, but that is an assumption, and if every control works half as well it is 5.7×10⁻³, about 69 users. Three chains have severity 5, and R0 allows no catastrophic risk to be accepted, so K7 says redesign before freeze. For the F200 the answer is proceed with conditions, because it is a development gate, not a release; the rule is the same, and it stops at the first unmet condition.

### Slide B — Quantitative / Engineering Evidence & Takeaway
- **Bullet Points (Max 4, concise):**
  - PCA-6: 21,023 MEA reports in the SP1 window; ten MAUDE reports read; counts are not probabilities.
  - PCA-500 case: pump showed 11 mg, patient got 55 mg; no malfunction (X8).
  - TE-PCA per initiation: 7.99×10⁻⁵ baseline, 4.92×10⁻⁵ ward actions, 2.46×10⁻⁸ team package (PROJECTED).
  - Section 11: six lessons across the cases, for example the E26 soft-limit override gap now added to K6-1c.
- **Visual / Table / Chart to Embed:** `Fig. 2 pca6_event_type_chart.png and the TE-PCA three-row table`
- **Speaker Notes (~60 sec):** The database study gives context, not numbers: 21,023 reports in our window, almost all malfunction-coded, and no denominator, so we do not turn them into a probability. In our PCA case the pump did exactly what it was told: 11 mg displayed, 55 mg given. The ward's four actions are all Level 3 and fade; our package removes the default, the look-alike stock and the settings-only check. The integration section shows each case changing the others' risk files, including E26 repeated soft-limit overrides, now added as Memo 2 Item 9 (uncredited in TE-PCA) and K6-1c.
