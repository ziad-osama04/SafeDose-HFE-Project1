# Integrated Final Report: Module 2 (FormaFlow F200) & Cross-Module Integration

- **Course:** Human Factors Engineering in Medical Device Design (`HFE Team Project 1 v2.0`)
- **Team:** SafeDose (6 Members) | **Role:** Engineering Team Advising Al Noor Teaching Hospital
- **Coordinator:** R6 — Nada Mostafa (`91240813`)
- **Suggested Page Limit:** 20–30 pages excluding appendices (incl. 3-page Section 11)

## Executive Recommendation (`F7` Preview)
**Decision: Proceed with conditions, to further formative evaluation and engineering development only. Not for clinical use or purchase.**

**Baseline findings (F1).** The eight-principle audit of the F200 found baseline features that depend on user memory or attention: NEW CASE clears volume only, so six items stay (R01); rates are shown without a unit (R02); READY looks the same stopped and running, and Demo looks like delivery (R03); holding SILENCE for 3 s turns audio off for later alarms (R04); and a draft is discarded after 20 s without a message (R05). The audit produced 12 ranked requirements, each with a pass level.

**Evidence (F2) and hazards (F3, F4a).** Real MAUDE and recall records (E01 onward) were used only to identify hazards, not to estimate probabilities. Several F200 chains have severity 5.

**Quantitative projection (F4b).** In the teaching-data model, the baseline path to a wrong-concentration or wrong-state delivery is **8.98 per 10,000**; with the F5 redesign it is projected at **1.25 per 10,000**. These are invented teaching values, not measured results.

**Evaluation (F6).** R5's prototype v2.1 passed 26 of 26 browser checks, but this is the author's own check, not independent verification, and **no real participant sessions have been run**.

**Change Card G1 (F7).** The card challenges the assumption of one familiar concentration per drug: a habitual 2.0 mg/mL can be typed for a 4 mg/mL container. The updates add a wrong-value case to the hazard and FMEA rows, require concentration to be entered from the current container label, add library versioning, add a new event to F4b path V, and add two evaluation tasks. In an illustrative sensitivity run (assumption only) the G1 stress case without a new control is 2.60 per 10,000, and with the new control it is 1.00 per 10,000.

**Why not "proceed" and why not "redesign".** The redesign addresses the main baseline mechanisms by design, but its effect has not been shown with real users or bench tests. No S5 risk is accepted: wrong concentration, unheard alarm and set incompatibility stay not acceptable until verified. Conditions: real formative sessions with at least six participants, then correction and retest of critical errors; new-alarm-during-silence and G1 behaviour specified and tested; a decision on set compatibility, history and remote alarm; and independent engineering verification of flow, alarms and battery. If a condition cannot be met, return to redesign.

**Consistency with Module 1.** K7 recommends return for redesign because the K3 is three months from release. F7 recommends proceeding with conditions because the F200 case is a decision about further development, not a release. Both follow the same rule and stop at the first unmet condition.
