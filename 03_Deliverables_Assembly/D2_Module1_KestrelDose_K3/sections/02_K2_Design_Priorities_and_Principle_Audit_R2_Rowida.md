## Task K2: Design Priorities & Eight-Principle Audit (Lead: R2 Rowida Mohamed Reda | Reviewer: R6 Nada)

### K2.1 Home-Use Design Priority Ranking (Principle 2) vs. Hospital-Only Insulin Pump

| Rank | Design Priority | Why It Matters for K3 Home Use |
|---|---|---|
| 1 | **Patient safety** | Incorrect insulin delivery can cause severe hypoglycaemia or hyperglycaemia. |
| 2 | **Use-error prevention** | The user may be tired, distracted, alone, or unfamiliar with a situation. The design should prevent or intercept foreseeable mistakes rather than blame the user. |
| 3 | **Usability under stress** | Users may need to respond while anxious, unwell, or interrupted. Critical information and actions must remain easy to find. |
| 4 | **Reliability and robustness** | The pump, sensor, app, and portal must work together. A reliable component does not guarantee that the whole system is safe. |
| 5 | **Maintainability** | Users need clear, safe ways to charge, replace consumables, update settings, and recover from problems. |
| 6 | **Cost** | Cost matters, but must not remove necessary safeguards or accessibility. |
| 7 | **Aesthetics and branding** | Appearance is secondary to safe, understandable operation. |

- **Revised 7-Item Ranking for a Hospital-Only Insulin Pump:**
  1. **Patient safety** *(unchanged #1)* — High-alert IV/subcutaneous insulin errors across acute inpatients remain life-threatening.
  2. **Use-error prevention** *(unchanged #2)* — Must prevent wrong-patient/wrong-order programming across rotating shifts and shared ward pumps.
  3. **Reliability and robustness** *(moves up #4 → #3)* — Continuous 24/7 multi-patient ward operation, central alarm integration, and frequent transport demand zero silent dropouts.
  4. **Usability under stress** *(shifts #3 → #4)* — High cognitive load during emergencies, shift handovers, and competing ward alarms requires rapid one-screen state recognition.
  5. **Maintainability** *(unchanged #5, intensified)* — Intensive fleet turnover requires rapid disinfection, drop-impact inspection, and clinical-engineering log export.
  6. **Cost** *(unchanged #6)* — Fleet procurement cost never justifies removing safety interlocks.
  7. **Aesthetics and branding** *(unchanged #7)* — Clinical legibility overrides consumer styling.

---

### K2.2 Eight-Principle Audit (16 Distinct Violations — 2 per Principle, Zero Duplicates)

| ID | Principle | K3 Evidence (Dossier Item / IFU Section) | Use-Error Mechanism Invited | Likely Clinical Consequence |
|---|---|---|---|---|
| `V-K2-01` | P1 Seek user input | `D5`: 8 adults with pump experience averaging 11 years, plus 2 educators; no novice or child-caregiver participants. | **Expert-user bias:** problems that novices or caregivers would encounter remain undiscovered. | Critical errors may occur after release, especially during setup or unexpected events. |
| `V-K2-02` | P1 Seek user input | `D5`: quiet, 500-lux lab; company-supplied phone; Critical Alerts enabled. | **Context mismatch:** test conditions hide real phone-setting, alert, and environmental problems. | Users may miss alerts or misunderstand system status at home, during sleep, or with their own phone. |
| `V-K2-03` | P2 Design priorities | `D3` item 5; `IFU §8.2`: `Sync alert settings` is ON by default, allowing app Quiet Hours / convenience muting to silence pump alerts. | **Convenience-over-safety trade-off:** user mutes non-urgent phone noise and unknowingly suppresses pump alerts. | Missed Low or Auto Mode exited alert during sleep, delaying treatment. |
| `V-K2-04` | P2 Design priorities | `D1`, `D3` item 7; `IFU §3.5`: factory `25 U` maximum-bolus default (`70%` keep it, `D8`) and `Pump lock` OFF by default prioritize quick onboarding over protection. | **Unsafe default convenience:** adult-sized max bolus and unlocked screen remain active for children and novices. | Excessive bolus or accidental pocket/child button presses causing severe hypoglycaemia. |
| `V-K2-05` | P3 Accommodate capabilities | `D1` mode transitions; `IFU §§2.4, 7.4`: Auto Mode exit shown mainly by a small status-bar icon (blue `A` → grey `M`) and one medium-priority tone. | **Mode confusion / attentional failure:** user does not notice Auto Mode has exited. | User assumes automated control continues while the pump delivers the Manual basal profile. |
| `V-K2-06` | P3 Accommodate capabilities | `D3` item 8; `IFU §9.3`: app's Training Mode is identified only by a small grey `TRAINING` watermark in the upper corner. | **Mode error / visual miss:** user overlooks the label and mistakes simulated data for live data. | User makes decisions from non-live glucose data or misunderstands whether commands reach the pump. |
| `V-K2-07` | P4 Needs & preferences | `D3` item 4; `IFU §§3.3, 9.1`: display units set in app (`mg/dL` vs `mmol/L`), while clinic portal accepts ISF values without a unit field. | **Context mismatch / negative transfer:** user or clinician assumes units match across components. | Incorrect ISF settings or glucose interpretation leading to wrong insulin delivery. |
| `V-K2-08` | P4 Needs & preferences | `IFU §3.2, §9.2`: caregivers cannot give remote boluses via `Follow` (`W-26`), while child users (`7–13`) rely on caregiver-assisted dosing (`D2`). | **Role-preference mismatch:** workflow forces caregivers to use the child's own phone or pump directly. | Delayed meal boluses or unsafe PIN sharing at home and school. |
| `V-K2-09` | P5 Realistic expectations | `IFU W-28, §7.4`; `D1` mode transitions: relies on users to check the mode icon regularly after signal loss or sensor changes. | **Vigilance and memory dependence:** user must remember to inspect a status indicator. | Auto Mode exit goes unnoticed, delaying needed response. |
| `V-K2-10` | P5 Realistic expectations | `D4`; `IFU W-24, §6.4`: IFU warnings and training relied upon to prevent repeating an unconfirmed remote bolus. | **Manual / label dependence:** safety depends on recalling instructions during a stressful, ambiguous event. | Duplicate delivery and severe hypoglycaemia. |
| `V-K2-11` | P6 Real-world demands | `D3` item 6; `IFU §3.2, W-12`: phone app may be closed by Android battery/background settings; warning appears only when next opened. | **Delayed feedback / hidden failure:** user believes the app is monitoring when it is not. | Phone alerts or glucose values unavailable when needed. |
| `V-K2-12` | P6 Real-world demands | `D3` item 5; `IFU §§8.1, W-31`: Urgent Low and high-priority alarms can be vibration-only in `Vibrate only` mode. | **Signal miss / environmental masking:** vibration or low volume is not perceived during sleep or activity. | Critical alert fails to prompt timely treatment. |
| `V-K2-13` | P7 Compatible designs | `D3` item 1; `IFU §6.3`: dose wheel accelerates from `0.05 U` to `0.5 U` (2 s) and `5 U` (4 s) on press-and-hold, with trailing `.0` above `10 U`. | **Negative transfer:** user expects holding to repeat small increments steadily, and trailing zero invites 10× misreading. | Dose overshoot or tenfold bolus error causing severe hypoglycaemia. |
| `V-K2-14` | P7 Compatible designs | `D3` item 4; `IFU §9.1`: clinic settings update summarized as `"7 changes. Accept?"` without listing actual values. | **Expectation mismatch / inadequate feedback:** user cannot compare new values with expected plan before accepting. | Incorrect or unexpected clinic settings accepted and used. |
| `V-K2-15` | P8 Optimize interactions | `D3` item 3; `IFU §4.3`: `Fill Tubing` button occupies the exact screen position where `Next` appeared on preceding screens, with small 10-pt disconnect text. | **Habit slip / location-based action:** user taps familiar button location without processing the changed action. | Tubing filled while connected to the body, causing severe hypoglycaemia. |
| `V-K2-16` | P8 Optimize interactions | `D3` item 2; `IFU §6.4, W-24`: after remote-bolus timeout, `"Try again?"` is offered even though bolus may already have started. | **Poor recovery / ambiguous system state:** interface offers an unsafe retry before establishing delivery status. | Duplicate bolus and severe hypoglycaemia. |

*Key audit finding:* The design repeatedly depends on users noticing small indicators, remembering instructions, or interpreting ambiguous feedback—weak safeguards for a high-alert medication system.

---

### K2.3 Eight-Step Safety-Control Staircase Classification (All Dossier & IFU Controls)

The Chapter 0 staircase ranks controls from strongest (Step 1: Design out / prevent; Step 2: Physical/SW constraints; Step 3: Automation/detection; Step 4: Just-in-time guidance) to weakest (Step 5: Training; Step 6: User manual; Step 7: Warnings; Step 8: User memory/vigilance). *(Note: the table below groups controls by control mechanism into 16 control families—including all 47 IFU warnings/cautions `W-01..W-35` & `C-01..C-12`—counting repeated warnings once per mechanism.)*

| Control / Warning Family | Description (`DOC`) | Staircase Step (1–8) | Weak End (Steps 5–8)? |
|---|---|---|---|
| Urgent Low unmutable on pump | Pump prevents Urgent Low from being muted (`D3.5`, `IFU §8.1`) | Step 2 — Constraint | No |
| High-priority alarms unmuted on pump | Interface blocks muting high-priority pump alarms (`IFU §8.1–8.2`) | Step 2 — Constraint | No |
| Pump lock / 4-digit PIN | Restricts accidental button presses (OFF by default, `D3.7`, `IFU §3.5`) | Step 2 — Constraint | No |
| Remote-bolus delivery confirmation & history | Pump confirms delivery and logs bolus in history (`IFU §6.4`) | Step 3 — Automation & detection | No |
| Occlusion detection & delivery-stopped alarm | Detects flow blockage and stops/alerts (`IFU §8.1, §12.2`) | Step 3 — Automation & detection | No |
| Sensor signal-loss detection & Safe Basal | Detects missing CGM data and transitions to Safe Basal (`IFU §7.4`) | Step 3 — Automation & detection | No |
| Pump/app alert tones & vibration | Automatic audio/vibration signaling (`IFU §2.2, §8`) | Step 3 — Automation & detection | No |
| On-screen disconnect prompt (`Fill Tubing`) | Task-specific prompt above `Fill` button (`D3.3`, `IFU §4.3`) | Step 4 — Just-in-time guidance | No |
| On-screen settings-acceptance prompt | Prompts `"7 changes. Accept?"` without listing values (`D3.4`, `IFU §9.1`) | Step 4 — Just-in-time guidance | No |
| 2-hour onboarding & 4 online modules | Formal instruction before use (`D4`) | Step 5 — Training | Yes |
| IFU procedural & troubleshooting steps | Detailed reference manual (`IFU §§1–12`) | Step 6 — User manual | Yes |
| All IFU warnings & cautions (`W-01..W-35`, `C-01..C-12`) | Communicates residual danger (remote-bolus retry, dose check, mode exit, alerts, child supervision) without physical prevention (`D4`, `IFU §§1–10`) | Step 7 — Warnings | Yes |
| Small mode icons & Training Mode watermark | Safety depends on user noticing/interpreting small indicators (`IFU §§2.4, 9.3`) | Step 8 — Vigilance / recognition | Yes |
| Regular glucose & pump-status checks | Relies on repeated user monitoring (`IFU W-06, W-28`) | Step 8 — Vigilance | Yes |
| Check pump history before remote-bolus retry | Requires recalling recovery step during uncertainty (`IFU W-24`) | Step 8 — Vigilance / memory | Yes |
| Manage phone OS, battery & alert permissions | Depends on users maintaining phone background operation (`D3.6`, `IFU W-11, W-12`) | Step 8 — Vigilance / memory | Yes |

- **Proportion at Weak End (Steps 5–8):** `7 / 16 × 100 = 43.75%` of grouped control families sit at Steps 5–8 (1 at Step 5, 1 at Step 6, 1 at Step 7, and 4 at Step 8). If each of the `47` individual IFU warnings/cautions is counted separately rather than grouped, the weak-end proportion is substantially higher (`> 80%`).
- **Critique of Dossier D4 Claim (*"adequately controlled by comprehensive training and labelling"*):** Not supported. Training and labels do not fix a `Try again?` button that risks duplicate boluses, silent Auto Mode exits, unshown clinic setting values, a `Fill` button placed in the `Next` position, or phone OS background kills. The two `Fill Tubing` close calls in `D5`—stopped only by moderator intervention in an idealized lab—confirm that training alone cannot prevent this hazard.

---

### K2.4 Row-by-Row Critique of Previous Team's Risk Analysis (Dossier D6, `R-01` to `R-06`)

| D6 ID | Previous Team Claim | Sound? | Named Error Category(ies) | Detailed Critique |
|---|---|---|---|---|
| `R-01` | User enters wrong bolus (`S=3`, IFU/training) | No | **User blame; Weak-control reliance** | Calling cause `"User carelessness"` ignores accelerated wheel scrolling and trailing-zero presentation (`D3.1`). Eating carbs does not make an overdose safe; severity must reflect plausible severe hypoglycaemia (`S=4–5`), and IFU/training are insufficient. |
| `R-02` | Pump motor over-delivery (`S=5`, watchdog) | Partly | **Reliability confused with safety** | Watchdog and occlusion detection cover hardware/firmware mismatches but not all over-delivery pathways; must separate mechanical faults from use-related pathways and verify residual-risk evidence. |
| `R-03` | App alerts not delivered (`Out of scope`) | No | **Wrong system boundary** | The smartphone app is explicitly part of the K3 distributed system (`D1`). Phone OS background kills, DND, and notification permissions must be inside the system risk analysis. |
| `R-04` | Fill Tubing while connected (`Off-label`) | No | **Use error wrongly called abnormal use; Absence of evidence treated as evidence of absence** | `Fill` sits in `Next`'s location with small disconnect text (`D3.3`), making the error foreseeable in normal workflow. `D5` actually had **two close calls**, not zero risk. |
| `R-05` | Alerts silenced (`Urgent Low unmutable`) | No | **Weak-control reliance** | Unmutable on the pump does not guarantee perception: Urgent Low still uses user volume or `Vibrate only`, and `Sync alert settings` + phone DND can suppress phone alerts (`D3.5`). |
| `R-06` | CGM inaccurate (`9% MARD reliable`) | No | **Reliability confused with safety** | MARD is an average accuracy metric, not proof that individual readings cannot be falsely high (driving excess Auto Mode insulin) or falsely low; safeguards for discordant symptoms (`W-10`, `W-21`) must be evaluated. |

- **Six Topics Omitted from Dossier D6 (Brief §5.6):** D6 contains **zero rows** addressing (1) **display units** (`mg/dL` vs `mmol/L` mismatch), (2) **clinic-portal settings** (unitless ISF upload & `"7 changes. Accept?"`), (3) **remote-bolus confirmation timeout** (`"Try again?"`), (4) **mode transitions** (Auto Mode → Safe Basal → Manual Mode), (5) **Training Mode** (small grey watermark), and (6) **child access / PIN lock** (4-digit PIN OFF by default).
