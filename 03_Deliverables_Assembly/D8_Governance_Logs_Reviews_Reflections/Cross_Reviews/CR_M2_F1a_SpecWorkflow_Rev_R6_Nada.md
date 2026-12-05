# Half-Page Peer Cross-Review: M2 Task F1 (Use Spec, Workflow, Input)

- **Lead Author:** R4 Aya Emad Abdellatef
- **Assigned Peer Reviewer:** R6 Nada Mostafa (91240813)
- **Status:** VERIFIED & APPROVED (`2026-12-05`) — Issues 1–4 addressed in `01_F1a` v2/v2.1 (`51b4c87` + finalization sync); live revisit remains an open `F7` development gate.

## Substantive Technical Issues Found

**Reviewed:** M2_F1_Users_Workflow_R4.pdf (4 pages) and M2_F1_Appendix_Input_Notes.txt. **Not reviewed:** the redesign, since F1 precedes it.

**Verified (checked against the file):** use specification with intended users, environments, not-provided functions and assumed essential performance; 16 workflow steps with IFU references and feedback points; structured input for four roles (experienced nurse, new nurse, pharmacist, clinical engineer) labelled “simulated input, not representative clinical evidence”; IFU questions Q01 to Q10 recorded before testing; explanation of why rate accuracy is not enough.

**Issue 1: User needs have no IDs**

Findings sit in paragraphs and tables of answers, so requirements, hazards and the traceability matrix cannot point to a specific need.

**Proposed fix:** Number the needs (U01 onward) with the source role for each. R6 has proposed U01 to U11 in the Appendix D matrix (sheet User_Needs); R4 to confirm, change or reject each one.

**Issue 2: Assumed essential performance does not cover loss of the alarm signal**

The text says the pump must “signal these conditions”. IFU §8 lets a 3 s SILENCE hold select Audio off, which survives NEW CASE and power cycling, and the pump has no remote notification (§1). A signal can therefore exist and not be heard.

**Proposed fix:** State that signalling must stay effective (audible or visible and not latched off), record that the baseline does not meet this, and add the SYSTEM alarm, which stays audible.

**Issue 3: Cleaning or equipment-handling role has questions but no answers**

Brief §7.1 requires this role. The questions are listed (ready to clean, hard-to-clean areas, damage reported) but the answer table has only four roles. F1b and the matrix therefore cannot cite any cleaning input.

**Proposed fix:** Obtain the answers (labelled simulated or real) or record the gap as an open item with an owner before design review 1.

**Issue 4: Classroom observations are one-line and were written afterwards**

The five conditions (gloves, noise, interruption, reduced light, shift transition) have one-line outcomes, and the file says the scenario descriptions were written afterwards with AI assistance and must be confirmed. R6’s F1b uses them as evidence for R12 and R05.

**Proposed fix:** Confirm in writing that each line matches what was done, who took part and when, and keep the original notes in the appendix (Brief F1 part 3). Add which of the five conditions will be repeated after redesign.

| **Author response (R4)** | **How resolved, and date** |
|--------------------------|----------------------------|
| Issues 1–2 accepted | `01_F1a` v2 (`51b4c87`, `2026-12-05`) added user-need IDs `U01–U11` mapped to `R01–R12` (confirmed in `CR_M2_F1b`), expanded essential performance in §F1.1 item 3 to cover effective non-latched alarms + `SYSTEM` alarm behavior, and synced IFU §1 wording. |
| Issues 3–4 accepted | Cleaning-staff absence recorded explicitly as an open gap (`§F1.3`, `02_F1b §1`, `09_F7 §6`); unrecorded actor roles, session date, durations, and unarchived local `M2_F1_Appendix_Input_Notes.txt` disclosed plainly per `Brief §15`; revisit plan (`C1–C11`, interruption/shift-transition/reduced-light conditions) retained as open `F7` condition. |

**Verification Sign-Off:** Reviewer `R6 Nada Mostafa` — Status: **VERIFIED & APPROVED (`2026-12-05`)** — Issues 1–4 resolved in `01_F1a` v2.1 (`51b4c87` + finalization sync); post-redesign live revisit remains tracked in `09_F7 §6`.
