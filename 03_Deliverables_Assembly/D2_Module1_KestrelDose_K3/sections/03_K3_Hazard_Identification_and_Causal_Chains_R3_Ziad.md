## Task K3: Hazard Identification and Causal Chains (Lead: R3 Ziad Osama Ismail | Reviewer: R1 Mohamed)

- **Editable CSV Sources:** [`M1_01_K3_Hazard_Chains_R3_Ziad.csv`](../../D5_Editable_Registers/csv_sources/M1_01_K3_Hazard_Chains_R3_Ziad.csv) & [`M1_02_K3_P1_P2_Estimates_R3_Ziad.csv`](../../D5_Editable_Registers/csv_sources/M1_02_K3_P1_P2_Estimates_R3_Ziad.csv)
- **Locked Governance Basis:** `R0_Risk_Management_Plan_v1.1_SIGNED` (5-level Severity, Appendix A Per User-Year thresholds, Declared 5×5 Matrix, Axiom 1).

---

### K3.1 Evidence Sources Used (5 Distinct Sources Verified — Minimum 4 Required, Notes §1.4)

1. **`DOC` — Project Brief §5 Dossier (`D1–D8`):** K3 5-component distributed architecture (`D1`), intended use incl. caregiver-assisted children aged 7–13 (`D2`), 8 design decisions (`D3.1–D3.8`), training/labeling defense (`D4`), biased formative test `FUS-K3-02` (`D5`), flawed draft risk extract (`D6`), predecessor K2 post-market dataset across `18,400` users $\times 24\text{ months} = 36{,}800\text{ user-years}$ (`D7`), and Year-1 `12,000`-user exposure assumptions (`D8`).
2. **`DOC` — Document 2 (`KestrelDose K3 IFU Rev C`, 22 pp.):** 47 warnings/cautions (`W-01`–`W-35`, `C-01`–`C-12`), UI screens (`§2–§9`), operating specs (`§12.2`), and explicit residual workflow hazards (e.g., unitless portal `C-10`, bedtime set-change risk `W-14`, `>40°C` insulin denaturation `C-11`, MR Unsafe `W-35`, hospital migration `C-12`).
3. **`EXT` — Peer-Reviewed Diabetes Technology Consensus Reports:**
   - **Sherr JL et al. (2022),** *"Automated Insulin Delivery: Benefits, Challenges, and Recommendations," Diabetes Care* 45(12):3058–3074 (`PMID: 36202061`, `DOI: 10.2337/dci22-0018`): documents infusion-set occlusion/cannula-failure DKA mechanisms, Auto Mode masking during partial occlusion, and thermal insulin degradation (`HC-02`, `HC-08`, `HC-15`).
   - **Heinemann L et al. (2015),** *"Insulin Pump Risks and Benefits: A Clinical Appraisal of Pump Safety Standards, Adverse Event Reporting, and Research Needs," Diabetes Care* 38(4):716–722 (`PMID: 25784563`, `DOI: 10.2337/dc15-0168`): establishes substantial passive post-market under-reporting of pump use errors, bolus/priming errors, and low-basal occlusion detection lag (`K3.4` multiplier justification, `HC-03`, `HC-08`).
4. **`EXT` — U.S. FDA Safety Communication (`2025-02-05`):** *"FDA Alerts Patients to Potential to Miss Critical Safety Alerts Due to Phone Settings When Using Smartphone-Compatible Diabetes Devices"* — directly confirms real-world failure of smartphone Do-Not-Disturb, Focus Mode, OS "deep sleep"/battery optimization, and OS version mismatches (`HC-05`).
5. **`EXT` — U.S. FDA Class I Recall `Z-1609-2024` (`RES 94312`, initiated `2024-03-05`):** *Tandem Diabetes Care `t:connect` iOS App (v2.7+)* — confirms how a mobile app crash/relaunch BLE loop can rapidly drain a connected insulin pump battery and trigger unexpected shutdown/DKA (`HC-10`).

---

### K3.2 & K3.3 Sixteen ISO 14971 Hazard Chains (Strict 4-Stage Syntax & Composition Audit)

Every chain separates **Initiating Event $\to$ Hazard $\to$ Hazardous Situation $\to$ Harm** per `R0 v1.1` & Brief §6 (`K3.1`):

- **Explicit Brief Quota Audit (`16` Total Chains, `>= 15` Required):**
  - **Use-related chains (use error as initiating event):** **`12`** (`HC-01`, `HC-02`, `HC-03`, `HC-04`, `HC-06`, `HC-08`, `HC-09`, `HC-11`, `HC-12`, `HC-14`, `HC-15`, `HC-16`) — **exceeds $\ge 8$**.
  - **Component-interface chains (distributed 5-component links):** **`9`** (`HC-02`, `HC-03`, `HC-04`, `HC-05`, `HC-06`, `HC-08`, `HC-09`, `HC-10`, `HC-12`) — **exceeds $\ge 3$**.
  - **No faulty component chains (`Axiom 1`):** **`9`** explicitly tagged (`HC-01`, `HC-02`, `HC-03`, `HC-05`, `HC-11`, `HC-12`, `HC-13`, `HC-14`, `HC-15`; zero K3 pump HW/SW faults) — **exceeds $\ge 2$**.
  - **Device-migration / off-label context chains:** **`1`** multi-context migration/off-label chain (`HC-13`: acute hospital admission without bridge therapy `C-12`, MR Unsafe MRI entry `W-35`/`C-01`, or child $<7\text{ yr}$ `D2`) — **meets $\ge 1$**.
  - **Under-delivery $\to$ DKA chains:** **`4`** (`HC-08`, `HC-09`, `HC-10`, `HC-15`, plus hospital suspension in `HC-13`) — **exceeds $\ge 1$**.

| HC ID | Category & Evidence Tag | Initiating Event $\to$ Hazard $\to$ Hazardous Situation $\to$ Harm | Sev / Prob (User-Yr) | `R0` Matrix & K4/K5 Link |
|---|---|---|---|---|
| `HC-01` | Use; No-Fault (`DOC: D3.1, D7, D8; W-22`) | Swipe wheel held $\ge$2–4 s (5 U jumps) or `25.0 U` vs `2.5 U` misread under 25 U cap $\to$ Excessive manual bolus programmed $\to$ Patient receives $\ge 2\times$ rapid insulin without cap stop $\to$ **Severe hypoglycaemia / seizure / admission** (`D7`: 27 adm). | **S4 Critical** / **L2 Remote** *(D7 adj `9.17e-4/yr`; K4 `I1` unassisted `5.45e-3/yr` L3)* | **Further Reduction** (`K4: I1, G1`) |
| `HC-02` | Use; Interface (`App–OS–Pump`); No-Fault (`DOC: D3.2, W-24; EXT: Sherr 2022`) | App times out at 60 s (`"Delivery not confirmed. Try again?"`), user taps `Try again` without checking `History` $\to$ Duplicate remote bolus commanded $\to$ Pump infuses double bolus $\to$ **Severe hypoglycaemia / coma**. | **S4 Critical** / **L3 Occasional** *(K4 `I2` branch `7.07e-3/yr`)* | **Further Reduction** (`K4: I2, G1; K5(b)`) |
| `HC-03` | Use; Interface (`Pump–Set–Body`); No-Fault (`DOC: D3.3, D5, D7, W-16`) | Muscle-memory tap of `Fill` (identical spot to `Next` below 10-pt prompt) while connected $\to$ Unmeasured pressurized U-100 prime (`<=30 U`) $\to$ Patient receives massive prime bolus $\to$ **Fatal hypoglycaemia / brain injury**. | **S5 Catastrophic** / **L2 Remote** *(D7 adj `4.89e-4/yr`; K4 `I3` branch `5.90e-3/yr` L3)* | **Unacceptable** (`K4: I3; K5(a)`) |
| `HC-04` | Use; Interface (`Portal–App–Pump`) (`DOC: D3.4, D7, C-10, W-32`) | Clinic Portal 3.1 (unitless) uploads `mg/dL` ISF to `mmol/L` pump (or vice versa); user confirms `"7 changes. Accept?"` $\to$ $18\times$ skewed ISF stored $\to$ Chronic gross over-/under-correction boluses $\to$ **Recurrent severe hypo or DKA**. | **S4 Critical** / **L2 Remote** *(K4 `I4` branch `2.15e-4/yr`; D7 2 adm)* | **Further Reduction** (`K4: I4, G1`) |
| `HC-05` | Interface (`App–OS–Pump`); No-Fault (`DOC: D3.5–3.6, D7, D8; EXT: FDA 2025-02-05`) | `Sync ON` (`88%`) + `Quiet Hours`/`Vibrate only`, OR `Critical Alerts` denied (`40%`), OR Android kills app $\to$ Dual-channel Urgent Low (`55 mg/dL`) audio lost $\to$ Sleeping user unaroused during severe hypo $\to$ **Fatal nocturnal seizure / death**. | **S5 Catastrophic** / **L2 Remote** *(D7 adj `6.20e-4/yr`; `CCF1=0.03`)* | **Unacceptable** (`K4: H2, H3, CCF1; K5(c)`) |
| `HC-06` | Use; Interface (`CGM–Pump`) (`DOC: D1, W-10, W-20, W-21, §12.2`) | Vit C $>500\text{ mg}$/hydroxyurea or rapid-trend calibration (`W-20`) holds KS10 falsely high $>30\text{ min}$ $\to$ Auto Mode escalates basal & 15-min auto-corrections ($\le 3\text{ U}$) $\to$ Inappropriate automated insulin during euglycaemia $\to$ **Severe delayed hypo**. | **S4 Critical** / **L2 Remote** *(K4 `I5` branch `4.11e-4/yr`)* | **Further Reduction** (`K4: I5, G2`) |
| `HC-07` | Technical Single Fault (`DOC: D1, D6 R-02, K4 I6/G3`) | Motor driver short or firmware fault drives runaway delivery while watchdog fails (`G3=0.01`) $\to$ Uncontrolled dump up to `300 U` $\to$ Massive subcutaneous insulin exposure before manual detach $\to$ **Fatal overdose / death**. | **S5 Catastrophic** / **L1 Improbable** *(K4 `I6 = 5.0e-5/yr × G3 = 0.01 × H = 0.17121 × P2 = 0.30 = 2.57e-8/yr`; rapid continuous motor dump may also exceed `H`'s normal detection window)* | **Unacceptable** *(All `S5` = Unacceptable per R0 §5)* (`K4: I6, G3`) |
| `HC-08` | Use; Interface (`Pump–Set–Body`); **DKA** (`DOC: D7, W-14/15/18; EXT: Heinemann 2015`) | Cannula kinks on bedtime change (`W-14`), dislodges, or traps air (`W-15`) with delayed low-basal occlusion trip $\to$ Silent prolonged insulin interruption $\to$ Hours of zero insulin under Auto Mode illusion $\to$ **DKA hospitalization** (`D7`: 22 DKA adm). | **S3 Serious** / **L2 Remote** *(D7 adj `8.97e-4/yr`)* | **Further Reduction** (`K4: TE-K2; K5(a)`) |
| `HC-09` | Use; Interface (`CGM–Pump–App`); **DKA** (`DOC: D1, D7, D8, §7.4 W-27/28`) | 20-min BLE loss $\to$ 90-min `Safe Basal` $\to$ silent exit to `Manual Mode` (`Blue A -> Grey M`, masked by `Sync ON`) $\to$ Outdated static Manual basal infused overnight $\to$ Prolonged overnight under- or over-basaling $\to$ **Severe nocturnal hypo or DKA**. | **S4 Critical** / **L2 Remote** *(D7 adj `2.45e-4/yr`)* | **Further Reduction** (`K4: TE-K2, H1; K5(c)`) |
| `HC-10` | Interface (`App–OS–Pump`); **DKA** (`DOC: D7, §8.1; EXT: FDA Recall Z-1609-2024`) | BLE crash/relaunch loop or unperceived `BAT LOW` drains pump battery $\to$ Complete loss of basal/bolus power $\to$ Unintended prolonged therapy interruption without pens/syringes (`W-02`) $\to$ **Hyperglycaemia / DKA** (`D7`: 4 adm). | **S3 Serious** / **L2 Remote** *(D7 raw `1.09e-4/yr`)* | **Further Reduction** (`K4: TE-K2 Battery`) |
| `HC-11` | Use; No-Fault (`DOC: D2, D3.7, D8, W-07, §3.5, §10.3`) | Child aged 7–13 (`18%`) or peer presses unlocked pump (`PIN OFF` by default) $\to$ Unauthorized bolus initiated at school/play $\to$ Child receives unlogged rapid bolus unable to recognize hypo (`W-07`) $\to$ **Severe pediatric hypo / seizure**. | **S4 Critical** / **Unknown** *(not separated in adult-heavy D7)* | **Further Reduction (`Unknown` $\to$ Mandatory Control)** (`K4: I1; K5(b)`) |
| `HC-12` | Use; Interface (`Training Mode`); No-Fault (`DOC: D3.8, D7, §9.3`) | User/trainer leaves `Training Mode` ON (small grey corner watermark) $\to$ Simulated CGM trace mistaken for live glucose $\to$ User doses bolus or withholds carbs/insulin from fake readings $\to$ **Severe hypo or DKA**. | **S4 Critical** / **Unknown** *(merged inside D7 158 mode reports)* | **Further Reduction (`Unknown` $\to$ Mandatory Control)** (`K4: H1/I1; K5(c)`) |
| `HC-13` | **Migration / Off-Label**; No-Fault (`DOC: D2, K1 ENV-06, C-01/12, W-35`) | Acute hospital staff detach pump without SC/IV bridge (`C-12`), bring `MR Unsafe` K3/KS10 into MRI (`W-35`), or use in child `<7 yr` (`D2`) $\to$ Abrupt insulin gap OR MRI projectile/burn $\to$ Hospitalized patient exposed to ketosis or magnet trauma $\to$ **Hospital DKA or severe MRI trauma**. | **S4 Critical** / **Unknown** *(off-label / migration)* | **Further Reduction (`Unknown` $\to$ Mandatory Control)** (`K4: TE-K2`) |
| `HC-14` | Use; No-Fault (`DOC: K1 ENV-05, W-34`) | Cross-time-zone flight without manual clock update (`W-34`; no auto-sync) $\to$ Home daytime basal infused during destination sleep $\to$ Nocturnal basal excess / daytime deficit $\to$ **Overnight severe hypo or travel ketosis**. | **S4 Critical** / **Unknown** *(no D7 travel tag)* | **Further Reduction (`Unknown` $\to$ Mandatory Control)** (`K4: TE-K2 / K5(c)`) |
| `HC-15` | Use; Env. Interface; **DKA**; No-Fault (`DOC: C-04, C-11; EXT: Sherr 2022`) | Hot tub/sauna `>40°C` (`C-11`) or storage `>37°C` (`C-04`) denatures insulin while piston runs normally (`Safety != Reliability`) $\to$ Inactive denatured insulin infused silently $\to$ 12–48 h effective insulin deficit $\to$ **Hyperglycaemia / DKA**. | **S3 Serious** / **Unknown** *(hidden inside D7 highs/occlusions)* | **Further Reduction (`Unknown` $\to$ Mandatory Control)** (`K4: TE-K2 Heat`) |
| `HC-16` | Use; Env. Interface (`DOC: D7, K1 ENV-06/07, §11, §12.2`) | Wet hands or nitrile gloves (`ENV-06/07`) defeat 2.4-in capacitive screen (`63` D7 reports, `0` adm) $\to$ Delayed/failed touch command $\to$ Missed meal bolus or delayed routine suspend $\to$ **Minor self-managed glycaemic excursion** *(escalates to S3 if urgent stop fails)*. | **S2 Minor** / **L2 Remote** *(D7 `1.71e-3` $\times$ `P2=0.50` [`ASM`] = `8.56e-4/yr`)* | **Acceptable** *(Monitor S3 escalation)* (`K5(a)/(b)`) |

> **Verification Check (K3 $\leftrightarrow$ K4 & K5 Link Rule):** All severe-hypoglycaemia chains (`HC-01`–`HC-07`, `HC-09`, `HC-11`, `HC-12`, `HC-14`) map explicitly to Aya's `K4` basic events (`I1–I6`, `G1–G3`, `H1–H4`, `CCF1`) and/or Menna's `K5` HTA/URRA critical tasks. `HC-13` (acute hospital migration / $<7\text{ yr}$ off-label) explicitly notes its external boundary relative to `TE-K1` home scope.

---

### K3.4 Five Quantitative `P1` & `P2` Estimates from D7 & D8 (`12,000` Projected K3 Users)

**Exposure Denominator (`DOC: D7`):** Predecessor K2 tracked `18,400 users` over `24 months` (`2.0 years`):
$$\text{K2 Exposure Denominator} = 18{,}400 \text{ users} \times 2.0 \text{ years} = \mathbf{36{,}800 \text{ user-years}}$$

Because `D7` is a passive post-market complaint dataset from K2 (which **lacked Remote Bolus and Auto Mode** per Brief §5.7) and K3 introduces Remote Bolus (`2/5` daily boluses = `730/yr`, `D8`), Auto Mode (`85%` of time, `D8`), and Sync Alert Settings (`88% ON`, `D8`), each raw K2 ratio is reported **both** as an unadjusted lower bound and with explicit **`ASM`** adjustment multipliers:

$$P_{1,\text{raw}} = \frac{\text{Reports}}{36{,}800},\qquad P_{1,\text{adj}} = P_{1,\text{raw}} \times k_{\text{adj}},\qquad P_2 = \frac{\text{Admissions}}{\text{Reports}},\qquad P_{\text{harm}} = P_{1,\text{adj}} \times P_2,\qquad E[\text{Harms/yr}] = 12{,}000 \times P_{\text{harm}}$$

> **`P2` Under-Reporting Bias Assumption (`R1 CR_M1_K3`):** Scaling `P1_raw` by `k_adj` while holding `P2 = Admissions / Reports` constant assumes passive under-reporting affects customer complaints and unattributed ER hospitalizations proportionally (conservative central `ASM` estimate; if milder complaints are under-reported more steeply than hospitalizations, true `P2` would decrease while `P1_adj` rose, keeping `P_harm` bounded below by the raw admission rate `Admissions / 36,800`).

1. **`HC-03` — Fill Tubing Performed While Connected (`D7`: `37` reports, `9` hospital admissions):**
   - $P_{1,\text{raw}} = \frac{37}{36{,}800} = 1.0054 \times 10^{-3}\text{ /user-yr}$ *(at `122` set changes/yr in `D8`, $P_{1,\text{raw}}/\text{set change} = \frac{1.0054\times 10^{-3}}{122} = 8.24\times 10^{-6}$, lower than K4's `I3 = 1.0e-3`/set change because D7 captures only self-reported complaints)*.
   - **`ASM` ($k = 2.0\times$):** Passive complaint under-reporting factor of `2.0x` (per Heinemann 2015: users rarely attribute unexplained hypoglycemia post-set-change to priming error, and ER admissions arrive without root-cause attribution); K3 keeps identical `Fill`-under-`Next` 10-pt UI (`D3.3`) plus `18%` pediatric cohort (`D8`).
   - $P_{1,\text{adj}} = 2.0 \times 1.0054\times 10^{-3} = \mathbf{2.011 \times 10^{-3}\text{ /user-yr}}$; $P_2 = \frac{9}{37} = \mathbf{0.2432}$.
   - $P_{\text{harm}} = 2.0109\times 10^{-3} \times 0.24324 = \mathbf{4.891 \times 10^{-4}\text{ /user-yr}}$ $\implies$ **L2 Remote** ($10^{-4} \le p < 10^{-3}$).
   - $\mathbf{E[\text{Harms/yr}]_{12\text{k}} = 5.87\text{ admissions/yr}}$ *(raw unadjusted lower bound = $\frac{9}{36{,}800}\times 12{,}000 = 2.93\text{ /yr}$)*. Paired with **S5 Catastrophic** $\implies$ **Unacceptable**.

2. **`HC-01` — More Insulin Delivered Than Expected (`D7`: `212` reports, `27` hospital admissions):**
   - $P_{1,\text{raw}} = \frac{212}{36{,}800} = 5.7609 \times 10^{-3}\text{ /user-yr}$.
   - **`ASM` ($k = 1.25\times$):** K3 adds Remote Bolus (`2/5` boluses with `60 s` retry trap `D3.2`) and `85%` Auto Mode (`D8`)—features absent on K2—while keeping the `25 U` default cap (`70%` of users, `D8`) and swipe-wheel acceleration (`D3.1`).
   - $P_{1,\text{adj}} = 1.25 \times 5.7609\times 10^{-3} = \mathbf{7.201 \times 10^{-3}\text{ /user-yr}}$; $P_2 = \frac{27}{212} = \mathbf{0.1274}$.
   - $P_{\text{harm}} = 7.2011\times 10^{-3} \times 0.12736 = \mathbf{9.171 \times 10^{-4}\text{ /user-yr}}$ $\implies$ **L2 Remote**.
   - $\mathbf{E[\text{Harms/yr}]_{12\text{k}} = 11.01\text{ admissions/yr}}$ *(raw lower bound = `8.80/yr`)*. Paired with **S4 Critical** $\implies$ **Further Reduction Required**.

3. **`HC-05` — Did Not Receive or Did Not Hear an Alert (`D7`: `341` reports, `19` hospital admissions):**
   - $P_{1,\text{raw}} = \frac{341}{36{,}800} = 9.2663 \times 10^{-3}\text{ /user-yr}$.
   - **`ASM` ($k = 1.20\times$):** K3 extends alerting across smartphone OS interfaces where `40%` fail to grant `Critical Alerts` (`D8`), `88%` keep `Sync alert settings ON` (`D8`), and Android battery optimization kills background execution (`D3.6`, confirmed by `EXT` FDA `2025-02-05`).
   - $P_{1,\text{adj}} = 1.20 \times 9.2663\times 10^{-3} = \mathbf{1.112 \times 10^{-2}\text{ /user-yr}}$; $P_2 = \frac{19}{341} = \mathbf{0.0557}$.
   - $P_{\text{harm}} = 1.1120\times 10^{-2} \times 0.05572 = \mathbf{6.196 \times 10^{-4}\text{ /user-yr}}$ $\implies$ **L2 Remote**.
   - $\mathbf{E[\text{Harms/yr}]_{12\text{k}} = 7.43\text{ admissions/yr}}$ *(raw lower bound = `6.20/yr`)*. Paired with nocturnal **S5 Catastrophic** $\implies$ **Unacceptable**.

4. **`HC-08` — Occlusion Not Detected Before High Glucose / DKA (`D7`: `74` reports, `22` DKA admissions):**
   - $P_{1,\text{raw}} = \frac{74}{36{,}800} = 2.0109 \times 10^{-3}\text{ /user-yr}$.
   - **`ASM` ($k = 1.50\times$):** Same `KestrelFlow` 6/9 mm cannula (`D1`) plus under-reporting and K3's `85%` Auto Mode (`D8`) aggressively delivering micro-boluses against partial occlusion before hitting `W-17` or pressure limits, masking early hyperglycaemia (`EXT`: Sherr 2022).
   - $P_{1,\text{adj}} = 1.50 \times 2.0109\times 10^{-3} = \mathbf{3.016 \times 10^{-3}\text{ /user-yr}}$; $P_2 = \frac{22}{74} = \mathbf{0.2973}$ *(highest conditional harm severity conversion in D7!)*.
   - $P_{\text{harm}} = 3.0163\times 10^{-3} \times 0.29730 = \mathbf{8.967 \times 10^{-4}\text{ /user-yr}}$ $\implies$ **L2 Remote**.
   - $\mathbf{E[\text{Harms/yr}]_{12\text{k}} = 10.76\text{ DKA admissions/yr}}$ *(raw lower bound = `7.17/yr`)*. Paired with **S3 Serious** (`R0 v1.1` FMEA `S=7` DKA unplanned-admission benchmark) $\implies$ **Further Reduction Required**.

5. **`HC-09` — Confused About Which Mode or Setting Was Active (`D7`: `158` reports, `6` hospital admissions):**
   - $P_{1,\text{raw}} = \frac{158}{36{,}800} = 4.2935 \times 10^{-3}\text{ /user-yr}$.
   - **`ASM` ($k = 1.50\times$):** K2 had **no Auto Mode** (`D7`), whereas K3 introduces `Auto Mode` (`85%` D8), `Safe Basal` (20+90 min), silent `Blue A -> Grey M` exit to `Manual Mode` (`D1`), and weak `TRAINING` watermark (`D3.8`), materially increasing mode-confusion exposure.
   - $P_{1,\text{adj}} = 1.50 \times 4.2935\times 10^{-3} = \mathbf{6.440 \times 10^{-3}\text{ /user-yr}}$; $P_2 = \frac{6}{158} = \mathbf{0.0380}$.
   - $P_{\text{harm}} = 6.4402\times 10^{-3} \times 0.03797 = \mathbf{2.446 \times 10^{-4}\text{ /user-yr}}$ $\implies$ **L2 Remote**.
   - $\mathbf{E[\text{Harms/yr}]_{12\text{k}} = 2.93\text{ admissions/yr}}$ *(raw lower bound = `1.96/yr`)*. Paired with **S4 Critical** $\implies$ **Further Reduction Required**.

> **Methodological Reconciliation (`K3.4` Passive Complaints vs. `K4` FTA Exposure Rates):** `D7`-derived `P_harm` values (`2.4e-4` to `9.2e-4/user-yr`) reflect **voluntary customer-support complaint reports**, whereas Aya's `K4` fault tree models **true prospective clinical event rates** per bolus/set change (`I3 = 1.0e-3/set change` $\times 122 = 0.1149/\text{yr} \implies P_{\text{harm}}(I3) = 5.90\times 10^{-3}/\text{yr}$, roughly `12x` above D7-reported Fill Tubing harms). Reconciling both proves why passive post-market complaints under-count design-induced use errors and why `K4`'s `20%` close-call finding in `FUS-K3-02` (`D5`) cannot be dismissed using `D7` denominators alone.

---

### K3.5 Placement of All 16 Chains on the `R0 v1.1` Risk Matrix (Per User-Year Thresholds)

*(R0 Appendix A Per User-Year thresholds: **L1 Improbable** $<10^{-4}$ | **L2 Remote** $10^{-4}\text{ to }<10^{-3}$ | **L3 Occasional** $10^{-3}\text{ to }<10^{-2}$ | **L4 Probable** $10^{-2}\text{ to }<10^{-1}$ | **L5 Frequent** $\ge 10^{-1}$.)*

| Severity $\downarrow$ / Prob (User-Yr) $\rightarrow$ | **1 Improbable** ($<10^{-4}$) | **2 Remote** ($10^{-4}\text{--}10^{-3}$) | **3 Occasional** ($10^{-3}\text{--}10^{-2}$) | **4 Probable** ($10^{-2}\text{--}10^{-1}$) | **5 Frequent** ($\ge 10^{-1}$) | **Unknown** *(Cannot Accept)* |
|---|---|---|---|---|---|---|
| **5 Catastrophic** | **`HC-07`** *(U)* | **`HC-03`**, **`HC-05`** *(U)* | *(K4 unassisted `I3`: `5.9e-3`, U)* | — | — | — |
| **4 Critical** | — | **`HC-01`**, **`HC-04`**, **`HC-06`**, **`HC-09`** *(FR)* | **`HC-02`** *(K4 `I2`: `7.07e-3`, FR)* | *(K4 unassisted `I1`+`I2`: `1.25e-2`, U)* | — | **`HC-11`**, **`HC-12`**, **`HC-13`**, **`HC-14`** *(FR Mandatory)* |
| **3 Serious** | — | **`HC-08`** *(DKA)*, **`HC-10`** *(FR)* | — | — | — | **`HC-15`** *(DKA, FR Mandatory)* |
| **2 Minor** | — | **`HC-16`** *(A)* | — | — | — | — |
| **1 Negligible** | — | — | — | — | — | — |

**Region Legend (`R0 v1.1 §5`):** *(U) = Unacceptable (Mandatory Design Redesign)* | *(FR) = Further Reduction Required (Controls + Benefit-Risk if residual remains)* | *(A) = Acceptable*.  
**Summary Verdict:** Out of `16` chains, **`3` are Unacceptable** (`HC-03`, `HC-05`, `HC-07`), **`12` require Further Reduction** (`HC-01`, `HC-02`, `HC-04`, `HC-06`, `HC-08`, `HC-09`, `HC-10`, plus `5` `Unknown`-probability chains `HC-11`–`HC-15` which CANNOT be accepted by default under `R0 v1.1`), and only **`1`** (`HC-16` routine wet-finger UI delay, zero admissions) is `Acceptable` provided urgent suspend escalation is monitored. Returning K3 for **redesign before freeze (`K7`)** is non-negotiable.

---

### K3.6 Documented Team Cognitive Trap & Countermeasure (Notes §1.2)

- **Cognitive Trap Encountered — *Super-Focus* Coupled with *Incredulity* (`Notes §1.2`):** During initial M1 scoping, our team exhibited **super-focus** on pump-screen arithmetic interactions (wheel acceleration `D3.1` and manual dose digits) while showing mild **incredulity** toward two cross-component hazards: (1) thinking no real clinic-portal clinician and patient would accept an `18x` `mg/dL` vs `mmol/L` mismatch (`HC-04`), and (2) assuming a muted phone alert was harmless because "Urgent Low cannot be muted on the pump" (`D6 R-05`, forgetting `D3.5` `Sync alert settings ON` disables phone Quiet Hours simultaneously and `Vibrate only` softens the pump buzzer).
- **Applied Countermeasure:** Enforcing **Mohamed's `K1.3` 5-component distributed boundary diagram** (`Portal -> App -> Phone OS -> Pump`) alongside **Aya's `K4` `CCF1` common-cause gate** forced our team to trace every cross-component integration task (`IT-1`..`IT-5`) rather than auditing the pump screen in isolation. Cross-checking `D3.4` (`"7 changes. Accept?"` + unitless portal ISF field) and `D8` (`88% Sync ON`) overturned our initial disbelief, elevating `HC-04` and `HC-05` (`CCF1`) to primary severity-override control targets in `K6`.
