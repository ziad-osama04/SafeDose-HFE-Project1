## Slides Section: R5 — Menna Atef (7:15–9:45) — M3 Arithmetic (PCA-1) + M1 URRA (K5) + M2 Redesign Demo & F6 Evaluation

### Slide A — Title & Key Visual
- **Bullet Points (Max 4, concise):**
  - PCA-1: pump showed **11.0 mg**; patient received **55.0 mg** (5 mg/mL syringe, 1 mg/mL programmed) = **2.75×** the 4-h limit
  - No device fault (accuracy +1.8 %): seven barriers failed, all design or system
  - K5: 21 URRA rows, **11 with S ≥ 9** → design control required whatever the RPN
  - O is an ordinal rank, not the probability used in K4
- **Visual / Table / Chart to Embed:** morphine table (10.0 + 30.0 + 15.0 = 55.0 mg vs 2.0 + 6.0 + 3.0 = 11.0 mg) next to the vertical annotated timeline `M3_PCA1_AnnotatedTimeline_R5_Menna.mmd`
  - **Ready image:** `S04_assets/PCA1_timeline.png` (rendered from the .mmd)
- **Speaker Notes (~90 sec):** "I did the arithmetic for the overdose. The prescription was 1 mg per mL, but the syringe was 5 mg per mL. The pump multiplies volume by the concentration it was told, so it logged 11 milligrams. The patient got 11 mL of 5 mg/mL, which is 55 milligrams: 10 from the load, 30 from the patient's demands and 15 from the daughter's presses. Everything was inside one four-hour window, so the pump's check against the 20 mg limit passed. Clinical engineering found no fault. So the harm came from the design: look-alike packaging, barcode off, a default accepted in 1.6 seconds and a label hidden behind a door. In Module 1, I used the same thinking for the insulin pump: 21 use-error rows. Eleven have severity 9, and each needs a design control, not a warning. And note that my occurrence scores are ranks, not the probabilities in Aya's fault tree."

### Slide B — Quantitative / Engineering Evidence & Takeaway
- **Bullet Points (Max 4, concise):**
  - F5: 11 controls (3 L1, 5 L2, 3 L3) from 3 top risks, 2+ alternatives each
  - Two clickable prototypes: baseline SW 1.4 with its flaws, redesign v2.0 that blocks unsafe actions (live demo)
  - F6: 72-trial matched design, surrogate users, pre-set criteria AC1–AC5
  - `[FILL AFTER SESSIONS: real counts per task; wrong-but-confident cases; retest]`
- **Visual / Table / Chart to Embed:** screenshot of v2 banner states + table of per-task counts `[PENDING REAL DATA]`
  - **Ready images (real screenshots of the prototypes):** `S04_assets/v1_baseline_home_READY.png` (green READY), `v2_redesign_newcase.png`, `v2_redesign_demo_amber.png`, `v2_redesign_U1_start_in_demo_blocked.png`, `v2_redesign_running_banner.png`, and `F5_state_transition.png`. The per-task table must still come from `f6_summarize.py` after the real sessions.
- **Speaker Notes (~60 sec):** "For the infusion pump I built two prototypes. The baseline reproduces the manual faithfully, flaws included: the green READY screen even when stopped, values kept at New Case, silence that stays on. The redesign clears the case, locks the unit, shows a full review, needs a one-second hold to start and never lets audio be switched off. In the demo I try to start in Demo mode and it is blocked. We set our success criteria before testing: for example zero wrong-unit starts in six trials. `[Say the real results here. If not yet collected, say so; do not estimate.]` With six students, this is formative evidence, not clinical proof."
