## Task F2: Real Evidence & Online Investigation (Lead: R1 Mohamed Badawy | Partners: R3, R2)

> **Integrity & Methodology Note (`EXT`):** Every record `E01–E18` below is a real, publicly retrievable FDA MAUDE, FDA Recall, UK MHRA FSN, FDA Guidance, or manufacturer IFU record retrieved on **`2026-12-03`** under [`D1_02_SP1_Shared_Search_Protocol_R1_Mohamed_R6_Nada.md`](../../D1_R0_and_Search_Protocol/D1_02_SP1_Shared_Search_Protocol_R1_Mohamed_R6_Nada.md). Per Brief §12.5, report counts are NEVER used as incidence rates, $P_1$ probabilities, or manufacturer safety rankings.

- **Shared Protocol, Search Log & Evidence Register:**
  - Protocol: [`D1_02_SP1_Shared_Search_Protocol_R1_Mohamed_R6_Nada.md`](../../D1_R0_and_Search_Protocol/D1_02_SP1_Shared_Search_Protocol_R1_Mohamed_R6_Nada.md)
  - Search Log (`11` reproducible queries incl. `0`-hit null search): [`Shared_02_Search_Log_F2_R1_Mohamed.csv`](../../D5_Editable_Registers/csv_sources/Shared_02_Search_Log_F2_R1_Mohamed.csv)
  - Evidence Register (`E01–E18`, 6-field-group schema): [`Shared_04_Evidence_Register_F2_R1_Mohamed.csv`](../../D5_Editable_Registers/csv_sources/Shared_04_Evidence_Register_F2_R1_Mohamed.csv) *(IDs `E01–E20` reserved for F2; `E21+` reserved for R6 PCA-6)*.

---

### F2.1 Search Execution Summary & Deduplication
- **Product Code Verification (`S14`):** Confirmed **`FRN`** (*Pump, Infusion*, Class II, `21 CFR 880.5725`, General Hospital Panel HO) as the primary F2 volumetric pump code (`S-F2-01`).
- **Date Window:** `2021-12-03` to `2026-12-03` (`date_received:[20211203 TO 20261203]` in `S10` openFDA / `S1` MAUDE; `event_date_initiated` for `S3` recalls).
- **Mandatory Null Search (`S-F2-02`):** Querying `FRN AND mdr_text.text:FormaFlow` returned **0 hits** (HTTP 404), confirming fictional status and establishing baseline null-query logging.
- **Deduplication Executed:** Merged **6 companion/duplicate MDRs** representing identical physical events into their primary `E`-IDs (`13437970` $\to$ `E02`; `23654208` $\to$ `E04`; `13484541` & `13484549` $\to$ `E08`; `13744677` $\to$ `E09`) and grouped multi-lot FDA recall rows by `RES` event number (`E12–E14`).

---

### F2.2–F2.5 Retrieved Real Evidence Summary (`11` MAUDE `FRN`, `4` Recalls/FSNs, `3` Open Resources)

| `E`-ID | Mechanism / Category | Source & Verified Identifier | Manufacturer & Model | Core Reported Facts vs. Engineering Interpretation |
|---|---|---|---|---|
| `E01` | Programming / Units | MAUDE `13385693` (`MW5107040`, `2022-01-27`) | B. Braun Infusomat Space | Adding 5 mL VTBI near end of KCl 20 mEq/h secondary infusion shifted concentration context and jumped rate from 50 to **311.4 mL/h** despite library guardrails; RN caught near-miss. |
| `E02` | Programming / Units | MAUDE `13436085` (`2016493-2022-102827`, `2022-02-03`) | CareFusion/BD Alaris 8100 | Pediatric DKA insulin ordered at `0.1 unit/kg/h` (`3.3 mL/h`) manually entered as `3.3 unit/kg/h` (`100 U` in 1 h), causing hypoglycemia & cerebral edema. *(Note: pediatric insulin mechanism transferred strictly for rate-vs-mass unit entry).* |
| `E03` | Programming / Conc | MAUDE `14165960` (`2016493-2022-132252`, `2022-04-21`) | CareFusion/BD Alaris 8100 | After EHR interoperability failed, manual fallback on second PCU entered `500 mg/250 mL` (`2,000 mcg/mL`) vs ordered `1,000 mcg/mL`, yielding `89.2 mL/h` instead of `17.84 mL/h`. |
| `E04` | Programming / Decimal | MAUDE `23591262` (`2016493-2025-136075`, `2025-11-19`) | CareFusion/BD Alaris 8110 | Remifentanil decimal error (`1` vs `0.1 mcg/kg/min` = `120 mL/h`); clinician clicked **`YES` to override Guardrails soft limit**, infusing full syringe in 22–24 min (hypotension/rigidity). |
| `E05` | Alarms / KVO / Silence | MAUDE `13114653` (`9615050-2021-00184`, `2021-12-29`) | ICU Medical Plum 360 | Post-op **Death**; pump tested `+2.7 mL` within $\pm 5\%$ spec, yet log showed `N186` occlusion, `VTBI complete` to KVO, and alarm silenced 31 min before power-off (`Safety != Reliability`). |
| `E06` | Alarms / Silence | MAUDE `14015405` (`3012307300-2022-05850`, `2022-04-05`) | Smiths Medical CADD 2120 | Repeated `Cassette not attached properly` alarms when door latched; log revealed **multiple high-alarm silences** before downstream occlusion sensor replacement. |
| `E07` | Battery / Transport | MAUDE `13710549` (`9615050-2022-00043`, `2022-03-09`) | ICU Medical Plum 360 | Showed **4 battery bars** on AC, then shut off immediately with no alarm on AC disconnect during norepinephrine transfer (SBP 60 mmHg); `CHARGER ERROR` & swollen 2019 battery found. |
| `E08` | Battery / Impact | MAUDE `13484412` (`3012307300-2022-02940`, `2022-02-08`) | Smiths Medical Medfusion 4000 | Alarmed `BATTERY DEPLETED` and went to black screen while displaying **83% and 91% charge** across 3 pumps; hidden bottom-housing damage found under backplate. |
| `E09` | Battery / Maintenance | MAUDE `13744649` (`3004548776-2022-00023`, `2022-03-12`) | Fresenius Volumat MC Agilia | Stopped unexpectedly during amiodarone drip (`Depleted battery pack`, overdue PM); manufacturer closed as "misuse" with no corrective action. |
| `E10` | Setup / Free-Flow | MAUDE `13527221` (`1314492-2022-00445`, `2022-02-14`) | Baxter Spectrum | Repeated occlusion/air alarms led nurse to unload/reload tubing; ferric gluconate free-flowed to pregnant patient causing dyspnea, fetal compromise & emergent C-section. |
| `E11` | Setup / Clamp / Set | MAUDE `13718497` (`2016493-2022-113044`, `2022-03-10`) | CareFusion/BD Alaris 8100 | Damaged clamp seat left tubing safety clamp open when door opened for set change; 8–10 s gravity insulin bolus (`BG 63`, D50W rescue); replicated by facility educator. |
| `E12` | Recall (SW / Battery) | FDA Recall `Z-2223-2026` (`RES 98929`, `2026-05-06`, `S12`) | Fresenius Kabi Ivenix LVP | SW `<=5.10.1` reports false `69%` battery health and shuts down unless kept on AC; coupled with `Z-1019-2025` (`RES 96085`: pump freezes if `Pause Audio` pressed $\ge 70\times$). |
| `E13` | Recall (Impact / Service) | FDA Correction `Z-0430-2026` (`RES 97669`, `2025-10-17`, `S13`) | BD Alaris Module 8100 | Dropping/jarring damages internal bezel without visible signs, causing over-/under-infusion or free flow (`BD-163124 Rev 00` mandates quarantine & biomed rate testing). |
| `E14` | Recall (UI / Occlusion) | FDA Correction `Z-0529-2022` (`RES 89017`, `2021-12-29`) | Baxter Spectrum IQ / V8 | Pressing `RUN/STOP` after upstream occlusion without clearing clamp lets pump **appear running normally** while delivering reduced or zero fluid without re-alarming. |
| `E15` | UK MHRA FSN (`S5`) | MHRA `38329736` (`2026/001/019/601/021`, `2026-01-28`) | Baxter EVO IQ LVP | Independent UK regulatory jurisdiction Field Safety Notice requiring software/device modifications on models `ELVP002UKI` / `04400121200`. |
| `E16` | HF Guidance (`S7`) | FDA CDRH (`2016-02-03`) | FDA HFE Guidance | Establishes URRA, severity-based critical tasks, representative users/environments, and preference for inherent/protective controls over IFU labeling. |
| `E17` | Pump Guidance (`S8`) | FDA CDRH (`2014-12-02`) | FDA Infusion Pumps TPLC | Maps top infusion-pump hazards (SW, UI, alarms, battery, free-flow) to TPLC safety assurance cases. |
| `E18` | **Real Pump IFU (`F2.4`)** | **`IFU0000340 (01, 2021-10)`** | **ICU Medical Plum 360 (`SW 15.x`, List `30010`)** | **Exact Sections:** `§2.2` (`p. 2-4..2-5`: 2-step `[START]` confirm, `[STOP]` line selection, `[AUDIO PAUSED]` **2-min temporary silence only**, fractional decimal digits at $\frac{3}{4}$ height); `§5.3` (`p. 5-13`: non-overridable **Hard Limits** vs Soft Limits); `§9.1` (`p. 9-1`: IEC 60601-1-8 10/3/2 beeps & ambient noise warning); `§10.4` (`p. 10-4`: annual PM & AC rules). |

---

### F2.6 Engineering Translations (`20` Traceable Links; Minimum `14` Required)

#### 1. Translations into `F3` Hazards ($\ge 6$ Required; `8` Provided)
1. **`E01` $\to$ `H-F200-01` (Programming / VTBI Edit):** Editing VTBI or `NEW CASE` retains/alters rate-concentration context silently (`F200 IFU §5–§6`), exposing patients to unintended high-rate delivery.
2. **`E02`, `E03` $\to$ `H-F200-02` (Unit & Concentration Confusion):** Switching `mL/h` $\leftrightarrow$ `mg/h` (`§5`) without converting or displaying units/concentration on `RATE` and `REVIEW` (`§6`) invites 5×–33× dosing errors.
3. **`E04` $\to$ `H-F200-03` (Decimal Error & Soft-Limit Habituation):** Overridable advisory `CONTINUE` limits (`§6`) without hard bounds or magnitude-ratio checks allow 10× decimal overdoses to start unimpeded.
4. **`E05`, `E14` $\to$ `H-F200-04` (Apparent Active Display / Silent Non-Delivery):** `READY` header in both stopped/running states (`§3`), KVO after `VTBI END` (`§8`), or unrecovered occlusion creates "apparently active" non-delivery.
5. **`E06`, `E12` $\to$ `H-F200-05` (Persistent `Audio off` / Silence Habituation):** 3-s `SILENCE` hold locks `Audio off` across `NEW CASE` and power cycles (`§8`), silencing subsequent critical `OCCL`/`AIR`/`BAT END` alarms.
6. **`E07`, `E08`, `E12` $\to$ `H-F200-06` (Deceptive Battery Bars During Transport):** 4-bar estimate (`§9`) without state-of-health (SoH) or remaining minutes fails abruptly during transport despite apparent full charge on AC.
7. **`E10`, `E11` $\to$ `H-F200-07` (Unload Free-Flow / Non-Compatible Set):** Repeated occlusion alarms trigger hasty tubing removal; relying solely on manual roller/slide clamp (`§4`) or look-alike trolley sets risks gravity free-flow.
8. **`E09`, `E13` $\to$ `H-F200-08` (Uninspected Drop Impact / Overdue PM):** Dropped/jarred pump passes startup self-test (`§10`) yet delivers inaccurate flow (`Safety != Reliability`).

#### 2. Translations into `F1 / F5` Design Requirements ($\ge 4$ Required; `6` Provided)
1. **`E02`, `E03`, `E18` $\to$ `R01` / `R02`:** `NEW CASE` MUST clear/confirm rate, unit, and concentration explicitly; `REVIEW` MUST display numeric rate, rate unit (`mL/h` or `mg/h`), concentration, and calculated `mL/h` together.
2. **`E04`, `E18` $\to$ `R03`:** Implement non-overridable **Hard Limits** (modeled on Plum 360 `§5.3`) plus mandatory magnitude-jump confirmation ($\ge 3\times$ change) and fractional decimal scaling ($\frac{3}{4}$ height per Plum 360 `§2.2`).
3. **`E06`, `E18` $\to$ `R04`:** Replace persistent `Audio off` with temporary **120-s audio pause** (`Plum 360 §2.2`), automatic re-arm on any new alarm or `NEW CASE`, and high-salience muted banner.
4. **`E14`, `E18` $\to$ `R05`:** Eliminate `READY` header ambiguity; show distinct high-contrast `INFUSING` (green animated) vs `STOPPED` (amber) vs `DEMO` (full-screen banner) states, and require active occlusion resolution before restart.
5. **`E07`, `E08`, `E12` $\to$ `R06`:** Display estimated remaining runtime (hh:mm) alongside battery SoH/degradation warning whenever aged cells fail AC-disconnect load check.
6. **`E10`, `E11`, `E13` $\to$ `R07`:** Mechanical set-recognition keying + captive anti-free-flow interlock (`F200 SET 01`) and mandatory drop/impact quarantine tag in `HISTORY`/service log.

#### 3. Translations into `F6 / F4b` Evaluation Tasks & Fault Scenarios ($\ge 4$ Required; `6` Provided)
1. **`E02`, `E03` $\to$ `F6 T1` & `F4b Tree 1 (C, D|C)`:** Program `mL/h` order immediately after `mg/h` case; tests whether `NEW CASE` context retention defeats user check.
2. **`E04` $\to$ `F6 T2` & `F4b Tree 1 (A, B|A)`:** Interrupted rate change with 10× decimal trap and soft-limit override behavior (`CONTINUE` vs hard block).
3. **`E05`, `E14` $\to$ `F6 T3` & `F4b Tree 2`:** Evaluate whether participant identifies `Stopped` / `Demo` / `KVO` vs actual infusion despite `READY` header.
4. **`E06`, `E10`, `E14` $\to$ `F6 T4` & `F4b Tree 2`:** Respond to `OCCL` after an earlier `SILENCE` action without causing free-flow or silent non-delivery.
5. **`E07`, `E08`, `E12` $\to$ `F6 T6`:** Transport preparation task assessing whether 4 battery bars mislead users about aged-battery runtime.
6. **`E11`, `E13` $\to$ `F7` Change Cards (`G5` look-alike set & post-impact maintenance):** Tests boundary assumptions when trolley accessories or dropped pumps enter workflow.

---

### F2.7 Disconfirming / Challenging Report & Cognitive Bias Audit

- **Selected Challenging Report:** **`E04` — MAUDE `MDR 23591262` (`2016493-2025-136075`)** *(supported by `E01` `MW5107040`)*.
- **Initial Assumption Challenged:** Our team initially assumed that placing F200 into `Library` mode with advisory dose limits (`Check value: BACK / CONTINUE`, `IFU §6`) and adding a clearer `"OK?"` confirmation prompt would effectively intercept 10× rate/decimal errors (`B|A` in `F4b`). **`E04` directly disconfirms this assumption:** on a real smart pump with a full drug library (`Guardrails`), a critical-care clinician made a 10× decimal error on remifentanil (`1` vs `0.1 mcg/kg/min` = `120 mL/h`), **received the Guardrails soft-limit warning, tapped `YES` to override it**, and infused the entire syringe in 22–24 minutes, causing refractory hypotension and chest-wall rigidity. Even worse, `E01` shows a library-programmed KCl infusion jumping to `311.4 mL/h` when a clinician merely edited VTBI!
- **Impact on F200 Redesign (`DR-M2-1` Challenge Input):** Forced us to reject soft-limit-only `"Check value"` redesigns in `F5` and instead require **non-overridable Hard Limits** (`Plum 360 §5.3`), **distinct fractional decimal typography** ($\frac{3}{4}$ height), and **rate-delta guardrails** (requiring secondary parameter confirmation if a titration jumps $>3\times$ baseline).
- **Explicit Check of Four Cognitive Traps (`Notes §1.2`):**
  1. **Confirmation Bias:** We initially looked for MAUDE reports praising smart-pump libraries; including `E04` and `E01` forced us to document library failures and soft-limit bypasses rather than cherry-picking supportive evidence.
  2. **Anchoring:** We anchored on F200 Case Observation 6 ("users bypass Library into Basic") as the sole library failure mode; `E04` proved that *even when users stay inside Library*, alert-fatigued soft-limit overrides still produce severe overdoses.
  3. **Availability Bias:** Dramatic free-flow stories (`E10`, `E11`) are vivid and easy to recall, whereas routine titration/VTBI-edit errors (`E01`, `E04`) are quiet UI interactions; `F2` weighting kept programming/override mechanisms prioritized alongside mechanical free-flow.
  4. **Over-Focus:** Focusing narrowly on the numeric keypad (`F4b` event `A`) ignores organizational alert fatigue and manufacturer `"User error"` framing (`E04` tested the wrong returned module at `+0.142%` accuracy and blamed the nurse), reminding us to evaluate the full `Perceive -> Process -> Execute` loop.

---

### F2.8 Evidence Synthesis (Mechanism-Organized)

Across eleven deduplicated MAUDE `FRN` reports (`E01–E11`), four FDA/UK MHRA corrective actions (`E12–E15`), two FDA guidance documents (`E16–E17`), and the ICU Medical Plum 360 System Operating Manual (`E18`), real-world infusion-pump safety failures cluster around four recurring human-device interaction mechanisms rather than isolated brand defects.

**1. Programming, Units, Concentration Context, and Soft-Limit Overrides (`E01–E04`, `E18`):**
Real-world reports show that severe overdoses rarely stem from inaccurate motors; instead, they arise from unit-context mismatches, manual fallback workflows, decimal misentries, and bypassed advisory alerts. In `E02`, entering a volumetric mL/h value (`3.3`) into a weight-based `unit/kg/h` field produced a 33-fold insulin overdose in a child with DKA. In `E03`, EHR interoperability failure forced manual programming on a second pump, where an incorrect concentration entry (`2,000` vs `1,000 mcg/mL`) yielded a fivefold ketamine rate error. Even when drug libraries are active, `E01` demonstrates an uncommanded jump to `311.4 mL/h` during a secondary KCl VTBI edit, and `E04` proves clinicians routinely override soft library prompts (`"YES"`) during titration, resulting in a 10-fold remifentanil overdose. Comparing F200 SW 1.4 against the real Plum 360 IFU (`E18`, `§2.2`, `§5.3`) exposes four design deficits: F200 retains unit and concentration across `NEW CASE`, omits unit/concentration on `RATE` and start `REVIEW`, renders decimal digits at identical size, and provides zero hard limits (`CONTINUE` overrides every limit without a reason code).

**2. Alarms, Silence Persistence, and Apparent Active Operation (`E05–E06`, `E14`, `E18`):**
Real post-market records reveal two coupled hazards: alarm habituation from repeated silencing (`E06`) and deceptive apparent operation (`E14`). In `E14` (Baxter Spectrum IQ `Z-0529-2022`), pressing `RUN/STOP` after an upstream occlusion alarm without clearing the line allowed the pump to display an apparently active state while delivering reduced or zero fluid without re-alarming. Similarly, `E05` illustrates how an occluded infusion transitioning to KVO and an alarm silence can precede fatal deterioration even when post-event bench testing confirms `+2.7 mL` ($\pm 5\%$) volumetric accuracy—a stark proof that device reliability does not establish clinical safety. Unlike Plum 360 (`E18`, `§2.2`), whose `[AUDIO PAUSED]` key limits silence strictly to two minutes, F200's 3-second `SILENCE` hold latches `Audio off` permanently across `NEW CASE` and power cycles (`IFU §8`), while its persistent green `READY` header masks whether fluid is actually moving (`IFU §3`).

**3. Battery Health, Power Loss, and Intrahospital Transport (`E07–E09`, `E12`, `E18`):**
Both MAUDE (`E07–E09`) and FDA recall `Z-2223-2026` (`E12`, Ivenix `LVP-SW-0005`) demonstrate that discrete charge bars or percentage readouts fail catastrophically when battery impedance degrades. In `E07`, a Plum 360 pump displayed four charge bars on AC mains yet powered off immediately without a high-priority alarm upon disconnect for norepinephrine transport, precipitating severe hypotension. In `E08`, three Medfusion 4000 pumps triggered `BATTERY DEPLETED` black-screen shutdowns while displaying 83–91% charge, and `E09` shows an amiodarone interruption linked to overdue preventive maintenance (`63` cycles). F200's four-bar indicator without estimated runtime or state-of-health diagnostics (`IFU §9`) reproduces this exact vulnerability during transport (`Case Obs. 7`, `F7 G3`).

**4. Set Loading, Anti-Free-Flow Interlocks, and Post-Impact Integrity (`E10–E11`, `E13`):**
Repeated occlusion alarms frequently trigger bedside tubing removal under stress (`E10`, culminating in emergent Cesarean delivery), while broken or defeated set-clamp interlocks allow rapid gravity free-flow (`E11`, 8–10 s insulin bolus). Furthermore, `E13` (BD Alaris `Z-0430-2026`) and `E08` confirm that dropped or jarred pumps sustain hidden internal bezel or housing damage invisible during visual inspection or startup self-tests (`F200 IFU §2`, `§10`).

**What This Evidence Supports, What It Cannot Support, and Transfer Limits:**
This evidence robustly supports **hazard identification (`F3`)**, **design requirements (`R01–R07`)**, and **Level 1–2 engineering controls (`F5`)**: explicit `NEW CASE` context clearing, hard dose limits, 3/4-height decimal typography, temporary-only 120-s alarm pause, unambiguous `INFUSING` vs `STOPPED` headers, battery runtime/SoH alerts, mechanical set-keying, and post-impact quarantine. However, per FDA MAUDE limitations (`S2`, Brief §12.5), passive surveillance lacks exposure denominators, suffers severe under-reporting and missing clinical narratives (`E02`, `E05`), and often attributes design-induced use errors to `"user error"` or `"misuse"` (`E04`, `E09`, `E10`). Consequently, these 18 records **cannot** yield $P_1$ probabilities, FMEA `O` counts, or inter-manufacturer safety rankings. Transfer to the fictional FormaFlow F200 is constrained to **shared physical and cognitive mechanisms**—F200 has no EHR interoperability (`E03`) or multi-channel syringe modules (`E11`), and real-world controls must still be verified against F200's specific single-channel linear-peristaltic architecture in `F5–F7`.
