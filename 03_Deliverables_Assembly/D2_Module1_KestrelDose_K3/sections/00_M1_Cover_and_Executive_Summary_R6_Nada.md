# Module 1 Report: KestrelDose K3 Automated Insulin Delivery System (Design & Defend)

- **Course:** Human Factors Engineering in Medical Device Design (`HFE Team Project 1 v2.0`)
- **Team:** SafeDose (6 Members) | **Role in Scenario:** Human-Factors & Risk Team at Talvera Biomedical (3 months before design freeze)
- **Coordinator:** R6 — Nada Mostafa (`91240813`)
- **Governing Plan:** `R0_Risk_Management_Plan_v1.1_SIGNED` (Approved personally by all 6 members; no printed dates — see `D1/R0_Risk_Management_Plan_v1.1_SIGNED.pdf`)
- **Suggested Page Limit:** 20 pages max excluding appendices (+ 2-page DRB Memo in Task K7)

## Executive Summary
The team reviewed the K3 design against the eight Chapter 0 principles (K2), identified 16 hazard chains (K3), built the top-event fault tree TE-K1 (K4) and the URRA with 23 rows, 12 of them with S ≥ 9 (K5), and then designed controls (K6).

**Baseline.** TE-K1, severe hypoglycaemia from device-related over-delivery, is **0.0164 per user-year, about 197 of 12,000 users a year**. Under R0 v1.1 this is Level 4 Probable; with severity Critical (S = 4) it is **Unacceptable**. The conclusion is the same under R0 v1.0, but K4 must cite v1.1. The severity of 4 is a team judgment (ASM) that the team has to confirm.

**Common-cause finding (CCF1).** The pump alert and the phone alert are meant to be two independent warnings, but one setting (Sync alert settings, with Quiet Hours and mute) can silence both. CCF1 is 0.03 in the baseline, so the two warnings are not truly redundant.

**Mandatory redesigns (K6).** All 12 S ≥ 9 URRA rows (including `U-D1` for clinic-portal unit mismatch `I4`) are covered by at least one Level 1 or Level 2 control. Applied alone to the baseline, the groups that matter most are bolus entry (K6-1, −52.6%), alerts (K6-6, −29.2%), remote bolus (K6-2, −28.3%) and Fill Tubing (K6-3, −25.8%). Together the controls give a **projected TE-K1 of 7.0×10⁻⁴ per user-year (about 8 users, −95.8%)**. This is still Further reduction required, and every reduction is an assumption until verified. If every control works only half as well, the figure is 5.7×10⁻³ (about 69 users).

**Catastrophic chains.** HC-03 (Fill Tubing), HC-05 (alerts silenced together) and HC-07 (pump over-delivery) carry severity 5. R0 allows no catastrophic risk to be accepted at any probability, so they remain Unacceptable by policy and cannot be closed by the benefit–risk statement.

**K7 recommendation to the Design Review Board.** Targeted redesign before design freeze. "Freeze with changes" is not enough because three S = 5 chains are open, the changes touch firmware, app, portal and a set-priming sensor, and no control has been tested with users. The gate for re-presenting the design requires the five priority changes to be implemented and verified by a non-author, the S = 5 severities to be re-reviewed, and TE-K1 to be re-estimated from verified values.

All post-control numbers are PROJECTED model outputs from teaching data (Brief §5.7, §6). They are not clinical or measured results.
