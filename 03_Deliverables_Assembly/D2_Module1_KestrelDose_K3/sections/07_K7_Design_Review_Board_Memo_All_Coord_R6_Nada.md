**Module 1 · Task K7**

**Design Review Board Memo**

**The Design Review Board recommends targeted redesign before the K3 system proceeds to design freeze.**

The use-related risk is not controlled by "comprehensive training and labelling" (D4). The baseline top event, severe hypoglycaemia from device-related over-delivery, is **0.0164 per user-year (about 197 of 12,000 users per year)**: Level 4 Probable × Critical = **Unacceptable** under our R0. The six mandatory redesigns cut this to a **projected** **7.0×10⁻⁴ (about 8 users; −95.8%)**, which is still Further reduction required, and every reduction is an assumption until verified. If every control works only half as well, the figure is 5.7×10⁻³ (about 69 users).

"Freeze with changes" is not enough because (1) three chains (HC-03 Fill Tubing, HC-05 alerts silenced together, HC-07 pump over-delivery) carry severity 5, and R0 allows no catastrophic risk to be accepted at any probability; (2) the changes touch firmware, app, portal and a set-priming sensor, so a freeze would have to be reopened; (3) no control has been tested with users, and the study that found "no changes required" (FUS-K3-02) used 10 experienced users in a quiet laboratory and counted two connected-priming attempts as close calls.

**Consistency with Module 2.** For the F200 the team recommends “proceed with conditions” although some F200 chains are also S = 5. The two answer different questions: Module 2 decides whether a concept goes on to development, with every S = 5 chain owned and open; this memo decides whether a design is frozen for release, where a catastrophic chain cannot stay open. The S = 5 scores of HC-03, HC-05 and HC-07 are team judgments and are on the gate list below.

## Five highest-priority changes (ranked by effect on TE-K1 and by severity)

| **\#** | **Change (control)**                                                                                                              | **Chain / URRA rows**    | **TE-K1 alone (baseline 0.0164)** |
|--------|-----------------------------------------------------------------------------------------------------------------------------------|--------------------------|-----------------------------------|
| 1      | K6-1 Bolus entry: remove hold-to-accelerate, fixed-format dose with read-back, clinician-set maximum bolus (no 25 U default)      | HC-01 · U-B1, U-B6       | 0.0078 (−52.6%)                   |
| 2      | K6-6 Alerts: Sync OFF by default, Urgent Low and mode exit never muted, no Vibrate-only for Urgent Low, app heartbeat, escalation | HC-05 · U-C2, C4, C6, C7 | 0.0116 (−29.2%)                   |
| 3      | K6-2 Remote bolus: idempotent ID, no "Try again?", pump-state check, caregiver credential under 14                                | HC-02 · U-B2, B3, B4     | 0.0118 (−28.3%)                   |
| 4      | K6-3 Fill Tubing: auto-stop at tubing volume, relocated Fill, pressure-signature check                                            | HC-03 (S5) · U-A1        | 0.0122 (−25.8%)                   |
| 5      | K6-5 Mode exit: full-screen Manual takeover, repeating alert, countdown, exempt from Quiet Hours                                  | HC-09 · U-C1, C5, C8     | not in TE-K1 (acts on TE-K2)      |

Also mandatory but lower in TE-K1: K6-4 unit and settings acceptance (HC-04, I4 contributes 0.7%), K6-7 child lock default ON, K6-8 Training Mode banner.

## Conditions for re-presenting the design (gate)

- Each of changes 1 to 5 is implemented in a build and verified (engineering tests and a formative study with adults, caregivers of 7 to 13 year-olds and night-time scenarios); verification by a non-author.

- Severity of HC-03, HC-05 and HC-07 re-reviewed with documented evidence, or the Board records an explicit decision on any residual catastrophic risk.

- H1 (no CGM alert) and the sensor-signal-loss single fault (K6.4) addressed or explicitly accepted with benefit–risk.

- TE-K1 re-estimated from verified values, not assumptions; unknown chains (HC-11 to HC-15) assigned owners and post-market data triggers.

## What this memo does not claim

All post-control numbers are PROJECTED model outputs using teaching data (Brief §5.7, §6) and team assumptions. They are not clinical or measured results. The team judgment that TE-K1 is Critical (S = 4) is an assumption (ASM) that the team has to confirm; at S = 3 the baseline would be Further reduction, not Unacceptable, but the recommendation is unchanged because of the S = 5 chains.
