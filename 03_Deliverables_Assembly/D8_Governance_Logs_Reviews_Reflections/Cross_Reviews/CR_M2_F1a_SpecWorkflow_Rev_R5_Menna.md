# Half-Page Peer Cross-Review: M2 Task F1 (Use Spec, Workflow, Input)

- **Lead Author:** R4 Aya Emad Abdellatef
- **Assigned Peer Reviewer:** R5 Menna Atef
- **Review Date:** 2026-12-04 | **R0 Reference:** 1.1
- **Status:** VERIFIED & APPROVED (`2026-12-05`) — Resolved in `01_F1a` v2/v2.1 (`51b4c87` + finalization sync).
- **Reviewed file:** `M2_F1_Users_Workflow_R4.pdf` and `M2_F1_Appendix_Input_Notes.txt`. The repository section `01_F1a_Use_Spec_Workflow_and_User_Input_R4_Aya.md` is still a template, so this review covers the draft PDF.
- **Independence note:** the draft says the role-play was acted by R4, Menna and Rowida. I am therefore both a participant in the input and its reviewer; R6 should also check Section 3.

## Verification performed
The use specification states why +/-5% accuracy does not guarantee safe delivery (wrong unit, wrong concentration, Demo mode). The workflow has 16 steps with two decision points (steps 8 and 12) and feedback tags. The input is labelled "simulated, not representative clinical evidence" with four roles and no invented quotes. IFU questions Q01–Q10 were recorded before testing.

## Substantive Technical Issues Found (Minimum 2 Required — Checks P03–P05)
1. **Issue 1 (workflow step 14 merges three different activities):** "Monitor; transport; shift handover" is one step, but F4a treats handover as its own high-severity step (FMEA-F4a-14, S = 9) and F5 gives it a dedicated screen. Resolution: split step 14 into monitor, transport and handover, and tag the handover feedback (what the user sees and what is not shown).
2. **Issue 2 (provenance of the simulated input is incomplete):** The role allocation is "not recorded", the condition scenarios were "written afterwards with AI assistance", and the "What was observed" column gives one line per condition with no who, when or duration. The Arabic originals are said to be "to be attached", although the notes file exists. Resolution: reference the appendix file in Section 3, record who played which role (or state that it cannot be recovered), confirm that each scenario matches what was actually done, and keep the "simulated" label.

**Verification Sign-Off:** Reviewer `R5 Menna Atef` — Status: **VERIFIED & APPROVED (`2026-12-05`)** — Resolved in `51b4c87` & `01_F1a` v2.1: workflow step 14 split into `14`–`16` (`18` total steps), IFU §1 wording aligned, and simulated classroom provenance + unarchived `M2_F1_Appendix_Input_Notes.txt` status stated transparently per `Brief §15`.
