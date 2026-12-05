Card G1: Drug A now arrives at 4 mg/mL instead of 2 mg/mL. Orders stay in mg/h and the bag label looks similar. The brief asks for the card to be used after design review 1.

Why it matters: volumetric rate = mg/h ÷ mg/mL. For an illustrative order of 20 mg/h, a 4 mg/mL bag needs 5.0 mL/h. If 2 mg/mL is entered, the pump runs 10.0 mL/h, which delivers 40 mg/h: twice the order.

# 1. What the card challenges

| **Item**                | **Challenge**                                                                                      |
|-------------------------|----------------------------------------------------------------------------------------------------|
| Intended-use assumption | One familiar concentration per drug.                                                               |
| R01 / C1                | Clearing old values does not stop a user typing 2.0 from habit.                                    |
| R02 / C4                | Review shows the concentration, but protects only if it is compared with the bag.                  |
| R06 / C6                | A twofold error may stay inside the limits.                                                        |
| Hazard chain            | Habit or look-alike label → wrong concentration entered → excess delivery → possible serious harm. |

# 2. Proposed updates

| **Type**           | **Item**                                                                                                     | **Update**                                                                                                                                                                                                                                                                                                                                                            |
|--------------------|--------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Risk entry 1       | H-F200-07 (R3 numbering): stale concentration kept after NEW CASE; also H-F200-09 (NEW CASE keeps six items) | Add a new strength of the same drug as an initiating condition: the retained 2.0 mg/mL becomes a wrong value, not only a stale one.                                                                                                                                                                                                                                   |
| Risk entry 2       | FMEA-F4a-07 and FMEA-F4a-08 (R3): retained concentration; non-standard bag transcribed                       | Cause: habitual value 2.0 typed for a 4 mg/mL bag. Severity unchanged.                                                                                                                                                                                                                                                                                                |
| Risk entry 3       | Library maintenance (new hazard, R3 to number; no H-F200 entry exists yet)                                   | Cause: library still lists 2 mg/mL after supply changes.                                                                                                                                                                                                                                                                                                              |
| Requirement 1      | R02                                                                                                          | Add: concentration is entered from the current container label, never prefilled; a value that differs from the library concentration needs explicit resolution. Proposed control C12 (not yet in R5’s F5): strength chosen from a list that shows both strengths in equal type with no pre-selected entry, then the value is re-entered. Level L2; principles P7, P8. |
| Requirement 2      | R06                                                                                                          | Add: library entries carry drug and concentration; version shown; updated before the new stock reaches wards.                                                                                                                                                                                                                                                         |
| FTA Tree 1, path V | New basic event under C (wrong concentration context)                                                        | "2.0 mg/mL entered for a 4 mg/mL container". D (context check fails) still applies. No new probability is assigned.                                                                                                                                                                                                                                                   |
| Evaluation task 1  | T1 variant                                                                                                   | Order in mg/h with a 4 mg/mL label after a 2 mg/mL case. Pass: 0 starts with wrong concentration.                                                                                                                                                                                                                                                                     |
| Evaluation task 2  | T5 variant                                                                                                   | Handover must report the concentration and match it to the label.                                                                                                                                                                                                                                                                                                     |

# 3. New risks from the update

| **Risk**          | **Comment**                                                                           |
|-------------------|---------------------------------------------------------------------------------------|
| Workaround        | Staff may choose Basic to avoid a library mismatch.                                   |
| Excessive lockout | A correct new bag is blocked if the library is not updated.                           |
| Nuisance prompts  | Mismatch prompts may be accepted by habit.                                            |
| Delay             | Pharmacy and library update takes time.                                               |
| Over-reliance     | Users may trust the library and skip reading the label; the pump cannot read the bag. |

# 4. Evidence status

| **Claim**                   | **Status**                                                                                                                                                                                                                            |
|-----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Controls implemented        | R5 reports prototype v2.1 passed 26 of 26 browser checks; this is the author’s own check and is not independent verification (R0 check (a) needs a non-author, proposed R4). Concentration-library check and C12 are not implemented. |
| Observed usability findings | None from real participants.                                                                                                                                                                                                          |
| Modelled reduction          | F4b teaching dataset projections only; invented teaching values, and they do not model G1.                                                                                                                                            |
| Unverified projections      | All effects of the G1 updates.                                                                                                                                                                                                        |

# 5. Residual risk against R0

| **Risk**                          | **Severity / probability**                             | **Decision**                                                      | **Owner and next action**                                    |
|-----------------------------------|--------------------------------------------------------|-------------------------------------------------------------------|--------------------------------------------------------------|
| Wrong concentration (G1)          | 5 (R3: H-F200-07, 09) / Unknown                        | Not acceptable (S5 under R0 policy)                               | R5: add and run T1 variant; pharmacy: library update process |
| Wrong belief about delivery state | 4 (R3: H-F200-10, 11) / Unknown                        | Further reduction required; Unknown probability is never accepted | R5: real T3 sessions                                         |
| Unheard alarm; no remote alarm    | 5 (R3: H-F200-12) / Unknown                            | Not acceptable (S5 under R0 policy)                               | R5: new-alarm test; hospital: notification route             |
| Set incompatibility / free flow   | 5 (R3: H-F200-17 free flow; H-F200-16 is S4) / Unknown | Not acceptable (S5 under R0 policy)                               | Engineering: hardware concept and bench test                 |
| Battery depletion in transport    | 4 (R3: H-F200-14) / Unknown                            | Further reduction required                                        | Engineering: aged-battery test                               |

# 6. Recommendation

Proceed with conditions, to further formative evaluation and engineering development only. Not for clinical use or purchase.

Reason: the redesign addresses the main baseline mechanisms by design, but its effect has not been shown with real users or bench tests.

Consistency with Module 1: K7 recommends return for redesign because the K3 is three months from release and carries S5 chains with no verified control. F7 recommends proceeding with conditions because the F200 case is a hospital decision about further development of a redesign, not a release. The two recommendations use the same rule: no S5 risk is accepted, and every control stays a projection until a non-author verifies it. Both stop at the first unmet condition.

Conditions:

- Real formative sessions with at least six participants, then correction and retest of critical errors.

- New-alarm-during-silence and G1 concentration behaviour specified and tested.

- Decision on set compatibility, history and remote alarm.

- Representative nurses, engineering verification (flow, alarms, battery) and clinical evidence are still missing.

- If a condition cannot be met, return to redesign.

# 7. Lifecycle monitoring plan (proposed)

| **Item**           | **Plan**                                                                                                                            |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Data collected     | Complaints, near misses, alarm-silence and override logs, library mismatches, battery failures, maintenance findings.               |
| Complaint review   | Clinical engineering with nursing, pharmacy and the medication safety committee; one named owner per complaint.                     |
| Frequency          | Monthly during pilot, then quarterly; serious events immediately.                                                                   |
| Triggers to reopen | Any serious harm or near miss; new drug strength; software, set or battery change; repeated overrides or silences; relevant recall. |
| Version control    | Each software and IFU version numbered and dated together; risk file updated before release.                                        |
| Escalation         | Isolate the pump, preserve records, inform engineering and safety committee, report to the regulator as local rules require.        |

# Annex A. Sensitivity of F4b path V to card G1 (illustrative, assumption only)

F4b uses invented teaching values per programming opportunity: path U = A AND B\|A, path V = C AND D\|C, T = 1 − (1 − U)(1 − V). Card G1 does not change the model; it raises the chance that a wrong concentration context exists (more bags and look-alike labels). The stress row doubles C and D\|C as an assumption (ASM) to show leverage. It is not a measured effect and must not be reported as a result. Proposed control C12 is shown with assumed values.

| Case                            | A / B\|A / C / D\|C         | P(U)    | P(V)    | P(T) exact | Harm (×0.10) | Per 10,000 |
|---------------------------------|-----------------------------|---------|---------|------------|--------------|------------|
| Baseline (F4b)                  | 0.020 / 0.25 / 0.010 / 0.40 | 0.00500 | 0.00400 | 0.008980   | 0.000898     | 8.98       |
| F5 projected (F4b)              | 0.008 / 0.10 / 0.003 / 0.15 | 0.00080 | 0.00045 | 0.001250   | 0.000125     | 1.25       |
| G1 stress, no new control (ASM) | 0.008 / 0.10 / 0.006 / 0.30 | 0.00080 | 0.00180 | 0.002599   | 0.000260     | 2.60       |
| G1 with C12 (ASM)               | 0.008 / 0.10 / 0.002 / 0.10 | 0.00080 | 0.00020 | 0.001000   | 0.000100     | 1.00       |

Reading: in the stress case path V (0.0018) exceeds path U (0.0008), so the largest lever moves from numeric entry to context (C and D\|C). Rare-event sum for the C12 case is 0.00100 against exact 0.001000. Because severity stays 5 for H-F200-07 and -09, none of these figures changes the R0 region (Unacceptable).
