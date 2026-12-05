## Slides Section: R5 — Menna Atef (7:15–9:45) — M3 Arithmetic (PCA-1) + M1 URRA (K5) + M2 Redesign Demo & F6 Evaluation

### Slide A — Title & Key Visual
- **Bullet Points (Max 4, concise):**
  - PCA-1: pump showed **11.0 mg**; patient received **55.0 mg** (5 mg/mL syringe, 1 mg/mL programmed) = **2.75×** the 4-h limit
  - No device fault (accuracy +1.8 %): seven barriers failed, all design or system
  - K5: 23 URRA rows, **12 with S ≥ 9** → design control required whatever the RPN
  - O is an ordinal rank, not the probability used in K4
- **Visual / Table / Chart to Embed:** morphine table (10.0 + 30.0 + 15.0 = 55.0 mg vs 2.0 + 6.0 + 3.0 = 11.0 mg) next to the vertical annotated timeline `M3_PCA1_AnnotatedTimeline_R5_Menna.mmd`
  - **Ready image:** `S04_assets/PCA1_timeline.png` (rendered from the .mmd)
- **Speaker Notes (~90 sec):** "I did the arithmetic for the overdose. The prescription was 1 mg per mL, but the syringe was 5 mg per mL. The pump multiplies volume by the concentration it was told, so it logged 11 milligrams. The patient got 11 mL of 5 mg/mL, which is 55 milligrams: 10 from the load, 30 from the patient's demands and 15 from the daughter's presses. Everything was inside one four-hour window, so the pump's check against the 20 mg limit passed. Clinical engineering found no fault. So the harm came from the design: look-alike packaging, barcode off, a default accepted in 1.6 seconds and a label hidden behind a door. In Module 1, I used the same thinking for the insulin pump: 23 use-error rows. Twelve have severity 9, and each needs a design control, not a warning. And note that my occurrence scores are ranks, not the probabilities in Aya's fault tree."

### Slide B — Quantitative / Engineering Evidence & Takeaway
- **Bullet Points (Max 4, concise):**
  - F5: 11 controls (`3 L1, 6 L2, 2 L3`, incl. `C9` L2 handover gate) from 3 top risks, 2+ alternatives each
  - Two clickable prototypes: baseline SW 1.4 with its flaws, redesign v2.1 that blocks unsafe actions (`C7` new alarm overrides silence)
  - F6: 72-trial matched design (`v1.1` splits `T3a`/`T3b`), pre-set `AC1–AC8` + critical-error retest rule. **Data are SIMULATED (instructor-permitted), not real users**
  - Scripted `SIM01–SIM08`: T3 baseline `2/6` vs redesign `6/6`; critical-error rule flags `T5` `SIM05-RE-T5B` → v2.1 large state line (`SIM07–08` 2/2)
- **Visual / Table / Chart to Embed:** screenshot of v2 banner states + table of per-task counts **(SIMULATED — Success / Safety Error / Assisted+Fail = 6)**:

| Task | Baseline S / SE / AF (6) | Redesign S / SE / AF (6) |
|---|---|---|
| T1 | 4 / 2 / 0 | 6 / 0 / 0 |
| T2 | 4 / 2 / 0 | 5 / 0 / 1 |
| T3 *(v1.0)* | 2 / 4 / 0 | 6 / 0 / 0 |
| T4 | 3 / 2 / 1 | 6 / 0 / 0 |
| T5 | 3 / 2 / 1 | 5 / 1 / 0 |
| T6 | 4 / 0 / 2 | 5 / 0 / 1 |

  - **Ready images (real screenshots of the prototypes):** `S04_assets/v1_baseline_home_READY.png` (green READY), `v2_redesign_newcase.png`, `v2_redesign_demo_amber.png`, `v2_redesign_U1_start_in_demo_blocked.png`, `v2_redesign_running_banner.png`, and `F5_state_transition.png`. The per-task table comes from `f6_summarize.py` run on `M2_06_F6_Evaluation_Log_R5_Menna.csv` (SIMULATED only; label it SIMULATED on the slide).
- **Speaker Notes (~60 sec):** "For the infusion pump I built two prototypes. The baseline reproduces the manual faithfully, flaws included: the green READY screen even when stopped, values kept at New Case, silence that stays on. The redesign clears the case, locks the unit, shows a full review, needs a one-second hold to start, lets any new alarm override silence, and never lets audio be switched off. In the demo I try to start in Demo mode and it is blocked. We set eight acceptance criteria AC1 to AC8 before testing, with T3 split into T3a and T3b for live runs. Our F6 data are simulated, with Prof. Yasser M. Kadah's permission, so they only show how the analysis works, not real user performance. In the simulation, baseline T3 has 2 of 6 succeeding, while redesign reaches 6 of 6, and every row sums to 6 once assisted trials are shown. One simulated critical error on T5 handover triggered our critical-error retest rule and led to version 2.1 with a large DELIVERING or NOT DELIVERING line. Real non-designer participant testing remains an open condition."
