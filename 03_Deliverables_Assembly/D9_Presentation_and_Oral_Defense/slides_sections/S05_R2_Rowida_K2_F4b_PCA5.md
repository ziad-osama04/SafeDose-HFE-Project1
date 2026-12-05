## Slides Section: R2 — Rowida Mohamed Reda (9:45–12:15) — M1 Staircase/D6 (K2) + M2 F4b Sensitivity + M3 Process URRA (PCA-5)

### Slide A — Title & Key Visual
- **Bullet Points (Max 4, concise):**
  - **K2 (K3):** 16 distinct principle violations (2/principle); **43.75%** (`7/16`) of grouped control families sit at weak Steps 5–8; D6 `R-01`–`R-06` rejected (user blame, wrong boundary, reliability ≠ safety)
  - **F4b (F200):** 2 complementary trees (`21` MCS on setting error, `13` MCS on `>5 min` interruption); `DC1` & `EX1` create common-cause coupling
  - **PCA-5 (PCA-500):** 22-row Process URRA across 11 stages (`PU-03` shortage `480`, `PU-15` alarm vol `560`, `PU-19` proxy `480`)
  - **21/22** URRA rows have `S ≥ 9` → design-level control mandatory regardless of RPN
- **Visual / Table / Chart to Embed:** 8-step safety-control staircase summary (`7/16 = 43.75%` weak end) alongside `M3_PCA5_WorkflowMap_R2_Rowida.mmd` (11-stage PCA workflow highlighting `PU-01`–`PU-22`)
- **Speaker Notes (~90 sec):** "Across all three devices, weak warnings and vigilance cannot compensate for error-prone interfaces. In Module 1 (`K2`), auditing the KestrelDose K3 against all eight Chapter 0 principles uncovered 16 distinct violations—from an accelerating bolus wheel and an unsafe remote-bolus 'Try again?' prompt to a `Fill Tubing` button placed where `Next` used to be. On the 8-step safety-control staircase, 43.75% of grouped control families sit at Steps 5 to 8, disproving Talvera's D4 claim that training and labelling alone control risk, and our row-by-row audit of D6 rejected their risk table for user blame and excluding the smartphone from the system boundary. In Module 3 (`PCA-5`), I mapped the full 11-stage PCA workflow into 22 Process URRA rows—explicitly capturing the ADC shortage substitution, bedside alarm volume at 3 of 10, and daughter proxy PCA. Twenty-one of 22 rows have severity 9 or higher, triggering mandatory design controls regardless of RPN, and four URRA rows sit outside R1's `PCA-4` fault tree, proving why bottom-up FMEA and top-down FTA are both required."

### Slide B — Quantitative / Engineering Evidence & Takeaway
- **Bullet Points (Max 4, concise):**
  - **F4b Teaching Dataset (per opp):** Baseline `P(U)=0.0050`, `P(V)=0.0040`, `P(T)_indep = 0.00898`, `P(Harm) = 8.98e-4` (**`8.98` / 10,000**)
  - **Model Projection:** `P'(T)_indep = 0.00125` (`-86.08%`), `P'(Harm) = 1.25e-4` (**`1.25` / 10,000**) — *still `R0` Level 4 Probable × S4/S5 = Unacceptable*
  - **Sensitivity (halving 1 input):** `A` and `B|A` tie at **Rank #1 (`-27.73%`)**; `C` and `D|C` tie at **Rank #3 (`-22.16%`)**
  - **Engineering takeaway:** Halving `B|A` via another warning fails under habituation; durable reduction requires Level 1–2 redesigns on `A` and `C`
- **Visual / Table / Chart to Embed:** F4b Baseline vs. Projected & Sensitivity Tornado Chart (`fig_f4b_sensitivity.png`) + relaxed-independence bounds table:

| Case (Teaching Data, `H|T = 0.10`) | `P(T)` (Indep.) | Bounds `[Lower, Upper]` | `P(Harm)` | Harmed / 10,000 |
|---|---|---|---|---|
| Baseline | `0.00898` | `[0.00500, 0.00900]` | `8.98e-4` | `8.98` |
| Projected *(Model)* | `0.00125` (`-86.08%`) | `[0.00080, 0.00125]` | `1.25e-4` | `1.25` |
| Halve `A` or `B|A` (Rank #1) | `0.00649` (`-27.73%`) | `[0.00400, 0.00650]` | `6.49e-4` | `6.49` |
| Halve `C` or `D|C` (Rank #3) | `0.00699` (`-22.16%`) | `[0.00500, 0.00700]` | `6.99e-4` | `6.99` |

- **Speaker Notes (~60 sec):** "In Module 2 (`F4b`), I built two complementary fault trees: 21 minimal cut sets for a wrong setting reaching administration, and 13 minimal cut sets for an interruption not detected and recovered within five minutes. Using the Brief's teaching dataset per programming opportunity, baseline `P(T)` under independence is 0.00898—or 8.98 harmed opportunities per 10,000—and our projected controls cut that by 86.08% to 1.25 per 10,000. Crucially, because `EX1` (workload and handover) couples both paths, true `P(T)` lies within the relaxed-independence bounds `[0.00500, 0.00900]`, and even the projected 1.25e-4 remains in `R0` Level 4 Probable, requiring formal residual-risk review. Finally, our one-at-a-time sensitivity shows `A` and `B|A` tie at 27.73% leverage—reminding us that while algebra treats them equally, real-world safety favors Level 1–2 entry and context-clearing controls over easily bypassed confirmation prompts, and classroom `F6` proportions can never replace real clinical denominators."
