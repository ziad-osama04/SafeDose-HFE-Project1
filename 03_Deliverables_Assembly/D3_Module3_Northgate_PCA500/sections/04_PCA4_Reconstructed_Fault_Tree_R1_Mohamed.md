## Task PCA-4: Reconstructed Fault Tree `TE-PCA` (Lead: R1 Mohamed Badawy | Reviewer: R3 Ziad)

> **Evidence Note:** All baseline and Ward X10 parameters are `DOC` (Brief §10, pp. 28–29; Exhibits `X1–X11`). All Team `PCA-7` post-control parameters (except `PB2 = 0.05` from Brief §10) are tagged **`PROJECTED [ASM]`** per `R0 v1.1` until implemented and verified.

- **Diagram:** [`M3_PCA4_TE_PCA_FaultTree_R1_Mohamed.mmd`](../D6_Diagrams_Prototype_and_Evaluation/Fault_Trees/M3_PCA4_TE_PCA_FaultTree_R1_Mohamed.mmd)
- **CSV Calculator:** [`M3_03_PCA4_FTA_TE_PCA_Calc_R1_Mohamed.csv`](../D5_Editable_Registers/csv_sources/M3_03_PCA4_FTA_TE_PCA_Calc_R1_Mohamed.csv)
- **Downstream Check `(b)` Traceability:** All `PA1–PA4`, `PB1–PB3`, `PC1–PC3`, and `P2` events cross-link directly to Rowida's `PCA-5` Process URRA rows [`PU-01..PU-22`](05_PCA5_Process_URRA_PCA_Workflow_R2_Rowida.md) (`M3_04`) and Nada's `PCA-6` real `MEA` post-market evidence [`E21–E40`](06_PCA6_Post_Market_Database_Study_R6_Nada.md) (`M3_05`).

---

### PCA-4.1 Baseline `TE-PCA` Tree & Quantification (6,000 Initiations/Year)

**Top Event (`TE-PCA`):** *A PCA patient suffers opioid-induced respiratory arrest because of a drug-concentration mismatch*, measured **per PCA initiation** across Westbrook University Hospital's **6,000 PCA initiations/year** (overdose direction only, `DOC` Brief §10).

1. **Mismatch Initiating Events (`PA` — OR gate, per initiation):**
   - `PA1` (wrong syringe from ADC matrix drawer, `PU-01/03/04/05/21`): $8.0 \times 10^{-4}$ (`X3-a`, `X3-d`, `X6`)
   - `PA2` (5 mg/mL syringe loaded, pre-highlighted 1 mg/mL default accepted, `PU-07/08/09`): $1.0 \times 10^{-3}$ (`X4`, `X5`, `X7`)
   - `PA3` (pharmacy dispenses/labels wrong concentration, `PU-03/04`): $1.0 \times 10^{-4}$ (`X6`)
   - `PA4` (drug-library concentration entered incorrectly, `PU-09`): $1.0 \times 10^{-5}$ (`X7`)
   - Exact OR probability:
     $$P(\text{PA}) = 1 - (1 - 8.0\times 10^{-4})(1 - 1.0\times 10^{-3})(1 - 1.0\times 10^{-4})(1 - 1.0\times 10^{-5}) = 1.90900 \times 10^{-3}$$
     *(Rare-event sum $\sum \text{PA}_i = 1.910 \times 10^{-3}$ differs by only $0.052\%$ because each $\text{PA}_i \le 10^{-3}$.)*

2. **Pre-Start Safeguards Fail (`PB` — AND gate, conditional on mismatch):**
   - `PB1` (2nd-nurse settings-only check fails; label hidden behind opaque door, `X3-b`, `X5`, `PU-10/11/12`; mirrored in `E25`, `E37`): $0.30$
   - `PB2` (barcode verification disabled hospital-wide since 2024, `X3-d`, `X4`, `X7`, `PU-06`; `E25`): $1.00$
   - `PB3` (pump dose/4-hr limits are mass-based and blind to concentration, `X4`, `X7`, `PU-10/13`): $1.00$
   - AND probability (noting `PB2` and `PB3` are deterministic failures at baseline):
     $$P(\text{PB}) = 0.30 \times 1.00 \times 1.00 = 0.30$$

3. **Respiratory Depression Undetected Before Arrest (`PC` — OR gate, conditional on undetected overdose):**
   - `PC1` ($\text{SpO}_2$ masked by $2\text{ L/min}$ supplemental $\text{O}_2$, `X1`, `X9`, `PU-02/14`, `E23`): $0.35$
   - `PC2` (bedside monitor alarm vol $3/10$, no central station, dismissed as "artefact", `X2`, `X3-e`, `X9`, `PU-15/16`): $0.20$
   - `PC3` (scheduled hourly RR/sedation observation missed due to 7-patient load, `X2`, `X3-a`, `X9`, `PU-17/18`): $0.15$
   - **Mandatory Exact OR Rule (`R0 v1.1` §4 & Brief App. C):** Because all $\text{PC}_k > 0.01$, naive addition is invalid:
     $$P(\text{PC})_{\text{exact}} = 1 - (1 - 0.35)(1 - 0.20)(1 - 0.15) = 1 - (0.65 \times 0.80 \times 0.85) = 1 - 0.442 = \mathbf{0.558}$$
     *(Contrast: naive rare-event sum $0.35 + 0.20 + 0.15 = 0.70$ overstates $P(\text{PC})$ by **25.45%**!)*

4. **Top Event Probability & Expected Annual Events (`P2 = 0.25`, includes proxy-PCA effect, `X3-e`, `X4`, `PU-19`):**
   - Probability of undetected $5\times$ overdose reaching patient:
     $$P(\text{Undetected OD}) = P(\text{PA}) \times P(\text{PB}) \times P(\text{PC}) = 1.90900 \times 10^{-3} \times 0.30 \times 0.558 = 3.19567 \times 10^{-4}\text{ per initiation}$$
   - Top event probability per initiation:
     $$P(\text{TE-PCA}) = 3.19567 \times 10^{-4} \times 0.25 = \mathbf{7.989 \times 10^{-5}}\text{ per initiation } (\approx \text{1 in 12,517 initiations})$$
     *On R0 v1.1 per-use scale:* $10^{-5} \le 7.989\times 10^{-5} < 10^{-4} \implies$ **Level 3 (Occasional)**. Paired with Severity **Level 4–5 (Critical/Catastrophic)**, this sits squarely in the **Unacceptable (`S5`) / Unacceptable–Further Reduction (`S4`)** zone.
   - Expected events/year across $n = 6{,}000$ PCA initiations:
     $$E[\text{Events/yr}] = 6{,}000 \times 7.98917 \times 10^{-5} = \mathbf{0.4794\text{ events/year}}\quad (\approx \text{1 respiratory arrest every 2.09 years})$$
     $$P(\ge 1\text{ arrest/yr}) = 1 - (1 - 7.98917\times 10^{-5})^{6000} = 38.08\%$$

---

### PCA-4.2 Minimal Cut Sets & Dominant Contributors

Expanding $(\text{PA}_1 \lor \text{PA}_2 \lor \text{PA}_3 \lor \text{PA}_4) \land (\text{PB}_1 \land \text{PB}_2 \land \text{PB}_3) \land (\text{PC}_1 \lor \text{PC}_2 \lor \text{PC}_3)$ yields **$4 \times 1 \times 3 = 12$ Minimal Cut Sets** (5th-order structurally; effectively 3rd-order at baseline because $\text{PB}_2 = 1.0$ and $\text{PB}_3 = 1.0$ are always-failed barriers):

| Rank | Minimal Cut Set | MCS Probability ($\times P_2 = 0.25$) | Share of Rare-Event Sum | Expected Events / Yr | Physical Meaning (`DOC` Exhibits & `PCA-5` URRA Link) |
|---|---|---|---|---|---|
| **1** | **`PA2 * PB1 * PB2 * PB3 * PC1`** | **$2.625 \times 10^{-5}$** | **26.18%** | **0.1575** | Default `1 mg/mL` accepted on `5 mg/mL` syringe + 2nd check fails + barcode/limits blind + $\text{O}_2$ masks $\text{SpO}_2$ *(primary IR-2026-04417 path; `PU-07/11/14`)* |
| **2** | **`PA1 * PB1 * PB2 * PB3 * PC1`** | **$2.100 \times 10^{-5}$** | **20.94%** | **0.1260** | Wrong syringe from ADC matrix drawer + pre-start checks fail + $\text{O}_2$ masks $\text{SpO}_2$ (`PU-03/05/14`) |
| **3** | **`PA2 * PB1 * PB2 * PB3 * PC2`** | **$1.500 \times 10^{-5}$** | **14.96%** | **0.0900** | Default `1 mg/mL` accepted + pre-start checks fail + bedside alarm ($3/10$) missed/dismissed as artefact (`PU-07/15/16`) |
| 4 | `PA1 * PB1 * PB2 * PB3 * PC2` | $1.200 \times 10^{-5}$ | 11.97% | 0.0720 | Wrong ADC syringe + pre-start checks fail + monitor alarm missed/dismissed (`PU-05/15/16`) |
| 5 | `PA2 * PB1 * PB2 * PB3 * PC3` | $1.125 \times 10^{-5}$ | 11.22% | 0.0675 | Default `1 mg/mL` accepted + pre-start checks fail + hourly RR/sedation obs missed (`PU-07/17/18`) |
| 6 | `PA1 * PB1 * PB2 * PB3 * PC3` | $9.000 \times 10^{-6}$ | 8.98% | 0.0540 | Wrong ADC syringe + pre-start checks fail + scheduled RR/sedation obs missed (`PU-05/17/18`) |
| 7 | `PA3 * PB1 * PB2 * PB3 * PC1` | $2.625 \times 10^{-6}$ | 2.62% | 0.0158 | Pharmacy mislabels/dispenses + pre-start checks fail + $\text{O}_2$ masks $\text{SpO}_2$ (`PU-03/04/14`) |
| 8 | `PA3 * PB1 * PB2 * PB3 * PC2` | $1.500 \times 10^{-6}$ | 1.50% | 0.0090 | Pharmacy error + pre-start checks fail + alarm missed |
| 9 | `PA3 * PB1 * PB2 * PB3 * PC3` | $1.125 \times 10^{-6}$ | 1.12% | 0.0068 | Pharmacy error + pre-start checks fail + obs missed |
| 10 | `PA4 * PB1 * PB2 * PB3 * PC1` | $2.625 \times 10^{-7}$ | 0.26% | 0.0016 | Drug-library conc wrong (`PU-09`) + pre-start checks fail + $\text{O}_2$ masks $\text{SpO}_2$ |
| 11 | `PA4 * PB1 * PB2 * PB3 * PC2` | $1.500 \times 10^{-7}$ | 0.15% | 0.0009 | Drug-library conc wrong + pre-start checks fail + alarm missed |
| 12 | `PA4 * PB1 * PB2 * PB3 * PC3` | $1.125 \times 10^{-7}$ | 0.11% | 0.0007 | Drug-library conc wrong + pre-start checks fail + obs missed |

> **MCS Sum vs. Exact Top-Event Reconciliation Note (`R3 Check (b)`):** Summing the 12 individual cut-set columns above yields a **rare-event sum of $1.0028 \times 10^{-4}/\text{init}$ (`0.6017 events/yr`)**, whereas `§PCA-4.1` computes the exact **$7.989 \times 10^{-5}/\text{init}$ (`0.4794 events/yr`)**. The **$25.5\%$ (`0.1223/yr`) gap** occurs because the rare-event sum double- and triple-counts joint overlaps among non-rare `PC1 (0.35)`, `PC2 (0.20)`, and `PC3 (0.15)`; exact inclusion-exclusion (`1 - \prod(1 - PC_k) = 0.558` vs sum `0.70`) governs all `TE-PCA` reporting, while the MCS sum provides exact relative ranking shares (`PU-01..PU-22`).

**Dominant Contributors:** `PA2` ($52.4\%$ of total mismatch rate) and `PA1` ($41.9\%$) together cause **94.2%** of initiating mismatches; `PC1` ($\text{O}_2$ masking $\text{SpO}_2$) accounts for **50.0%** of the rare-event detection failure share (`0.35 / 0.70`), and `PB2 = PB3 = 1.0` means two of three pre-start barriers offer **zero** protection. *(PCA-1 Reconciliation: In incident `IR-2026-04417`, `PA1` (`I-1`, wrong ADC syringe) and `PA2` (`I-2`, pre-highlighted `1 mg/mL` default accepted) occurred together in series; the `PA` OR gate captures their exact union $1 - \prod(1 - \text{PA}_i)$ without double-counting joint realisations.)*

---

### PCA-4.3 Ward `X10` Re-Computation (`PA1=6.0e-4`, `PA2=7.0e-4`, `PB1=0.25`) & Fading Benefit

With the Ward `X10` actions (re-educating Nurses A/B, 3-month restriction, mandatory PCA e-learning, yellow `"CHECK CONCENTRATION!"` pump sticker, and double-check reminder memo):
- $P(\text{PA})_{\text{Ward}} = 1 - (1 - 6.0\times 10^{-4})(1 - 7.0\times 10^{-4})(1 - 1.0\times 10^{-4})(1 - 1.0\times 10^{-5}) = \mathbf{1.40944 \times 10^{-3}}$
- $P(\text{PB})_{\text{Ward}} = 0.25 \times 1.00 \times 1.00 = \mathbf{0.25}$ (`PB2` barcode remains disabled; `PB3` mass limits remain blind)
- $P(\text{PC})_{\text{Ward}} = \mathbf{0.558}$ (unchanged: no capnography, alarm volume still $3/10$, 7-patient load unchanged)
- $P(\text{TE-PCA})_{\text{Ward}} = 1.40944 \times 10^{-3} \times 0.25 \times 0.558 \times 0.25 = \mathbf{4.915 \times 10^{-5}}$ **per initiation** ($\approx$ 1 in 20,344)
- **Expected events/year (Year 1):** $6{,}000 \times 4.91541 \times 10^{-5} = \mathbf{0.2949\text{ events/year}}$ (**38.5% reduction** in Year 1; still **1 arrest every 3.39 years**, and still **Level 3 Occasional** on R0!).

**Why Benefit Fades Over Time:** All four Ward `X10` actions sit at **Steps 1–3 of the Safety-Control Staircase / ISO 14971 Level 3 (Information for Safety)**—memos, e-learning, and a yellow sticker. None alters the open ADC matrix drawer (`X3-d`), the pre-highlighted `1 mg/mL` default (`X5`), the hidden rear-facing syringe label (`X3-b`), disabled barcode scanning (`X7`), or supplemental $\text{O}_2$ masking (`X1`). As newly rotated/agency nurses arrive, e-learning recall decays (Principle 5), staff habituate to the yellow sticker, and 7-patient evening workloads return, `PA1`, `PA2`, and `PB1` drift back toward baseline ($7.99\times 10^{-5}$/init).

---

### PCA-4.4 Team `PCA-7` Control Set Re-Computation & Three-Way Comparison Table

To achieve sustainable risk reduction across the **Safety-Control Staircase (Steps 5–8) / ISO 14971 Levels 1–2** (Problem 1.11), the team defines the following justified `PCA-7` control package (all post-control parameters tagged **`PROJECTED [ASM]`** until verified, except `PB2 = 0.05` from Brief §10; synced to `PCA-5 C-PCA-01..06` and `PCA-7` Memos 1 & 2):

1. **Single-concentration ward stocking / separate locked ADC pockets (`C-PCA-01`, Level 1 Inherent Safety / Step 8):** Remove `5 mg/mL` morphine from Ward 7B ADC matrix drawer; restrict `5 mg/mL` to locked, pharmacy-dispensed palliative kits only. Reduces `PA1` from $8.0\times 10^{-4}$ to **`5.0e-5`** (`PROJECTED [ASM]`, retaining small residual for rare inter-ward transfer/stocking slips).
2. **Eliminate pre-highlighted concentration default (`C-PCA-02`, Level 1 Inherent Safety / Step 8):** Software update removes reverse-video `1 mg/mL` default; user must actively select concentration from spatially separated options. Reduces `PA2` from $1.0\times 10^{-3}$ to **`1.0e-4`** (`PROJECTED [ASM]`).
3. **Distinct supplier/pharmacy high-alert packaging & segregated fill (`C-PCA-03`, Level 2 Protective / Step 5):** Tall-man lettering + distinct colour-coded caps/labels between `1 mg/mL` and `5 mg/mL`. Reduces `PA3` from $1.0\times 10^{-4}$ to **`5.0e-5`** (`PROJECTED [ASM]`). (`PA4 = 1.0e-5` kept unchanged conservatively.) $\implies P(\text{PA})_{\text{Team}} = \mathbf{2.0999 \times 10^{-4}}$.
4. **Re-enable mandatory on-pump barcode verification (`C-PCA-04`, Level 2 Protective / Step 6):** Resolve 2024 replacement-label scanner mismatch (`X3-d`, `E25`) and enforce barcode hard lock-out (`PB2' = 0.05`, `DOC` Brief §10).
5. **Visible front-facing label window + mL & mg Review Screen + authenticated independent 2nd-nurse entry (`C-PCA-05`, Level 2 Protective / Steps 5–6):** Window exposes syringe label without unlocking cover (`E27`); second clinician badge-authenticates and independently re-enters concentration (`PB1' = 0.05`, `PROJECTED [ASM]`). `PB3' = 1.0` remains unchanged structurally because mass-only limits still cannot detect a concentration mismatch if barcode is bypassed. $\implies P(\text{PB})_{\text{Team}} = 0.05 \times 0.05 \times 1.0 = \mathbf{0.0025}$ *(subject to hard-lockout CCF guard below)*.
6. **Continuous capnography ($\text{EtCO}_2$) for high-risk/$\text{O}_2$ patients + central station / alarm vol $\ge 6/10$ + labelled handset (`C-PCA-06`, Level 2 Protective / Step 4–5 + Level 3):** $\text{EtCO}_2$ detects hypoventilation regardless of supplemental $\text{O}_2$ (`PC1' = 0.05`, `ASM`, `E23`, `E37`), central/audible telemetry cuts missed alarms (`PC2' = 0.05`, `ASM`), and standardized obs/proxy-PCA handset warning cuts missed checks (`PC3' = 0.10`, `ASM`). Exact $P(\text{PC})_{\text{Team}} = 1 - (0.95)(0.95)(0.90) = \mathbf{0.18775}$. `P2' = 0.25` is held conservatively unchanged.

$$P(\text{TE-PCA})_{\text{Team}} = 2.09986 \times 10^{-4} \times 0.0025 \times 0.18775 \times 0.25 = \mathbf{2.464 \times 10^{-8}}\text{ per initiation}\quad (\approx \text{1 in 40.6 million})$$

| Scenario | `P(PA)` | `P(PB)` | `P(PC)` (Exact OR) | `P2` | `P(TE-PCA)` / Init | Expected Events / Yr (6,000) | `R0 v1.1 §5` Matrix Region & Hierarchy Basis (Problem 1.11) |
|---|---|---|---|---|---|---|---|
| **Baseline (`X1–X9`)** | `1.909e-3` | `0.3000` | `0.55800` | `0.25` | **`7.989e-5`** | **`0.4794`** | **L3 Occasional $\times$ S4/S5 $\implies$ Unacceptable (`S5`) / FR (`S4`)** — Disabled barcode (`PB2=1`), mass-blind limits (`PB3=1`), hidden label |
| **Ward `X10` (Year 1)** | `1.409e-3` | `0.2500` | `0.55800` | `0.25` | **`4.915e-5`** | **`0.2949`** *(−38.5%)* | **L3 Occasional $\times$ S4/S5 $\implies$ Unacceptable (`S5`) / FR (`S4`)** — Steps 1–3 / Level 3 only; **fades over time** |
| **Team `PCA-7` Controls (`PROJECTED`)** | `2.100e-4` | `0.0025` | `0.18775` | `0.25` | **`2.464e-8`** | **`0.00015`** *(−99.97%)* | **L1 Improbable $\times$ S4/S5 $\implies$ Further Reduction (`S4`) / Formal Benefit–Risk & Signed Residual Sign-Off (`S5` policy in `PCA-7`)** — Steps 5–8 / L1–L2 |

**Control-Hierarchy Conclusion & Operational CCF Guard (`R3 Issue 1 & 2`):** Ward `X10` relies exclusively on Step 1–3 behavioural controls, achieving at best a transient 38.5% reduction that leaves Westbrook expecting ~0.30 arrests/year (`Occasional`, unacceptable). Team `PCA-7` combines **Level 1 elimination** (single-concentration stocking, no pre-selected defaults) with **Level 2 active interlocks and independent detection** (`PB2=0.05`, `PB1=0.05`, `EtCO2` `PC1=0.05`), reducing projected `TE-PCA` probability by $>3{,}200\times$ to **L1 Improbable ($<10^{-6}$/use)**. Crucially, per **`R0 v1.1 §5`**, lowering probability to `L1 Improbable` while keeping worst-case respiratory arrest (`S4/S5`) does **not** grant automatic acceptability—**`S5 × L1` remains policy-flagged and `S4 × L1` sits in Further Reduction Required**, mandating formal benefit–risk justification and signed residual-risk acceptance in `PCA-7`. Furthermore, `P(PB') = 0.0025` strictly assumes `C-PCA-04` enforces a **hard non-overridable barcode interlock**: as Exhibit `X3-d` and `PCA-6 E25` prove, unreadable shortage labels plus evening ward workload create a **common-cause shortcut (`CCF_scan`)** across both `PB1'` and `PB2'`. Even a `1%` supervisory bypass of both checks elevates $P(\text{PB}') \approx (0.05\times 0.05) + 0.01 = 0.0125$ (`5x` higher!), demonstrating why upstream Level 1 elimination (`PA1'`, `PA2'`) and downstream `EtCO2` (`PC1'`) defense-in-depth remain indispensable.

**Conditional Dependence Sensitivity for Baseline `PB1 | PA` (`R4 DR3 Challenge Reconciliation`):** Per R4's `DR-M3` challenge, baseline `PB1 = 0.30` treats Nurse B's verification as independent of `PA1`/`PA2`, whereas `PCA-2.2` establishes that both nurses share the same missing cues (rear syringe label behind an opaque locked door, mass-only review, single `ENTER` key). Holding `P(PA) = 1.909e-3`, `PB2 = PB3 = 1.0`, `P(PC) = 0.558`, and `P2 = 0.25` from `M3_03`, the baseline point `7.989e-5` (**L3 Occasional**) sits **directly at the L3/L4 boundary under dependence**: $P(\text{TE-PCA})$ crosses into **Level 4 Probable (`>= 1.00e-4`)** at **`PB1 | PA = 0.376`** (`+0.076` above nominal), reaching **`1.60e-4`** at `PB1 | PA = 0.60` and **`2.66e-4`** at `PB1 | PA = 1.0` (`Critical × Probable = Unacceptable`). Accordingly, `C-PCA-05` pairs a transparent front label window with independent concentration re-entry so `PB1'` breaks that shared cue coupling rather than mimicking `PB1`.
