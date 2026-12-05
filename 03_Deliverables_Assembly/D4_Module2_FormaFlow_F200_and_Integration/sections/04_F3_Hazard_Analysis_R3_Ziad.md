## Task F3: Hazard Analysis (Lead: R3 Ziad Osama Ismail | Reviewers: R1 Mohamed, R2 Rowida)

- **Editable CSV Source:** [`M2_02_F3_Hazard_Register_R3_Ziad.csv`](../../D5_Editable_Registers/csv_sources/M2_02_F3_Hazard_Register_R3_Ziad.csv) (complete 15-field Hazard Register; never selected examples).
- **Evidence Discipline (`Brief §12.5` & `R0 v1.1`):** Real external records (`EXT: E01–E19` from Mohamed's `Shared_04_Evidence_Register_F2_R1_Mohamed.csv`) identify **mechanisms and failure modes**, NOT incidence rates (`P1`). Consequently, unquantified clinical frequencies are recorded transparently as **`Unknown`** (requiring mandatory design reduction, never assumed acceptable) alongside explicit references to the `F4b` classroom teaching model where applicable.

---

### F3.1–F3.3 Complete Hazard Register Summary (`21` Scenarios: `20` Baseline + `1` `[Post-DR1 F7 Card G1 Addition]`; `18` Use-Related, `14` Zero-Fault, `10` Critical Tasks)

- **Brief Quota Verification:**
  - **Total distinct hazardous scenarios:** **`21`** (`20` baseline + `1` `[Post-DR1 F7 Card G1 Addition]`, `H-F200-01`–`H-F200-21`) — exceeds $\ge 18$.
  - **Use-related scenarios:** **`18`** (`H-F200-01`–`H-F200-13`, `H-F200-15`–`H-F200-18`, `H-F200-21`) — exceeds $\ge 10$.
  - **Zero component-fault (`Axiom 1`) scenarios:** **`14`** (`H-F200-01`–`H-F200-12`, `H-F200-18`, `H-F200-21`) — exceeds $\ge 3$.
  - **All 10 Mandatory Brief Topics Covered:**
    1. *Programming:* `H-F200-01`, `H-F200-02`, `H-F200-03`, `H-F200-04`
    2. *Units:* `H-F200-05`, `H-F200-06`
    3. *Concentration:* `H-F200-07`, `H-F200-08`, `H-F200-21` (`F7` Card `G1`)
    4. *New-case preparation:* `H-F200-09`
    5. *Operating state:* `H-F200-10`, `H-F200-11`
    6. *Alarm response:* `H-F200-12`, `H-F200-13`
    7. *Power / transport:* `H-F200-14`, `H-F200-15`
    8. *Accessories:* `H-F200-16`, `H-F200-17`
    9. *Handover:* `H-F200-18`
    10. *Maintenance / cleaning:* `H-F200-19`, `H-F200-20`
  - **Severity-Selected Critical Tasks Linked:** **`10`** distinct critical tasks (`CT-01`–`CT-10`) — exceeds $\ge 8$.

| `H ID` | Brief Topic & Provenance Tags | Causal Sequence (`Initiating Event -> Hazard -> Hazardous Situation -> Potential Harm`) | Sev (`R0`) | Crit. Task | Acceptance Decision |
|---|---|---|---|---|---|
| `H-F200-01` | Programming (`DOC`: IFU §6; `EXT`: `E04`, `E18`) | Decimal omitted/shifted on keypad + soft `CONTINUE` override $\to$ $10\times$ overdose rate $\to$ Prolonged excessive IV drug exposure (`E04`) $\to$ **Toxicity / hypotension / death** | **5 Catastrophic** | `CT-01` | **Unacceptable** |
| `H-F200-02` | Programming (`DOC`: Brief Obs. 1, IFU §7; `EXT`: `E16`) | 30 s interruption past silent 20 s timeout drops draft $\to$ Stale prior rate stays active $\to$ Unnoticed prolonged wrong-rate infusion $\to$ **Hypotension / organ injury** | **4 Critical** | `CT-02` | **Further Reduction** |
| `H-F200-03` | Programming (`DOC`: Brief Obs. 6, IFU §6; `EXT`: `E01`, `E04`) | Repetitive soft prompts provoke switch to unguarded `Basic` profile $\to$ Unguarded 0.1–999.9 entry $\to$ Unchecked high-rate delivery $\to$ **Severe overdose / collapse** | **4 Critical** | `CT-01` | **Further Reduction** |
| `H-F200-04` | Programming (`DOC`: IFU §3 Fig. 2; `EXT`: `E18 §2.2`) | Blind reach hits adjacent equal-size gray `STOP`/`START` key $\to$ Unintended stop or resume $\to$ Sudden therapy drop or unintended bolus $\to$ **Transient haemodynamic instability** *(bedside presence $\to$ urgent recovery, `FMEA S=8`)* | **3 Serious** | `CT-03` | **Further Reduction** |
| `H-F200-05` | Units (`DOC`: Brief Obs. 2, IFU §5–6; `EXT`: `E02`, `E18`) | Prior `mg/h` retained across `NEW CASE`; new `mL/h` digit entered on unitless screens $\to$ Value divided by retained conc $\to$ $5\times\text{--}33\times$ rate error (`E02`) $\to$ **Fatal overdose / shock** | **5 Catastrophic** | `CT-04` | **Unacceptable** |
| `H-F200-06` | Units (`DOC`: IFU §5; `EXT`: `E02`) | `OPTIONS > RATE UNIT` toggled (`mL/h <-> mg/h`) while numeric rate freezes unconverted $\to$ Mis-scaled mass/volume delivery $\to$ $2\times\text{--}50\times$ error $\to$ **Severe toxicity / failure** | **4 Critical** | `CT-04` | **Further Reduction** |
| `H-F200-07` | Concentration (`DOC`: IFU §5–6; `EXT`: `E01`, `E03`) | Stale prior concentration (`2.0 mg/mL` or prior bag) silently divides new `mg/h` entry $\to$ Wrong volumetric output unseen on `REVIEW` $\to$ Chronic/acute mis-dosing $\to$ **Lethal dose error** | **5 Catastrophic** | `CT-04` | **Unacceptable** |
| `H-F200-08` | Concentration (`DOC`: IFU §1, §5; `EXT`: `E03`) | Non-standard bag manually transcribed without barcode or `REVIEW` `mL/h` display $\to$ Stored vs physical conc mismatch (`E03`) $\to$ Multi-fold dose error $\to$ **Acute toxicity / shock** | **4 Critical** | `CT-04` | **Further Reduction** |
| `H-F200-09` | New-Case Prep (`DOC`: Brief Obs. 2, IFU §5, §10; `EXT`: `E01`) | `NEW CASE` clears volume only (`Clear volume? OK?`), carrying unit, conc, profile, `Demo`, `Audio off` onto new patient $\to$ Cross-patient contamination $\to$ Multiple severe hazards $\to$ **Fatal therapy error** | **5 Catastrophic** | `CT-04` | **Unacceptable** |
| `H-F200-10` | Operating State (`DOC`: Brief Obs. 3, IFU §3, §7; `EXT`: `E14`) | Persistent `Demo` started under identical green `READY` header & tiny `d` $\to$ Simulated zero delivery $\to$ Complete untreated critical therapy omission $\to$ **Progressive shock / arrest** | **4 Critical** | `CT-05` | **Further Reduction** |
| `H-F200-11` | Operating State (`DOC`: Brief Obs. 3, IFU §3, §8; `EXT`: `E05`, `E14`, `E18`) | Static green `READY` in Stopped or `1.0 mL/h` KVO (`VTBI END`) misread as infusing $\to$ Unnoticed infusion halt (`E05`) $\to$ Prolonged therapy loss $\to$ **Cardiorespiratory arrest / death** | **4 Critical** | `CT-05` | **Further Reduction** |
| `H-F200-12` | Alarm Response (`DOC`: Brief Obs. 4, IFU §8; `EXT`: `E05`, `E06`, `E12`, `E18`, `E19`) | 3 s `SILENCE` latches `Audio off` across `NEW CASE` & power cycles $\to$ Subsequent `OCCL`/`AIR`/`BAT END` silent $\to$ Undetected stopped therapy (`E05`, `E06`) $\to$ **Cardiac arrest / death** | **5 Catastrophic** | `CT-06` | **Unacceptable** |
| `H-F200-13` | Alarm Response (`DOC`: IFU §2, §8; `EXT`: `E10`, `E14`) | Repeated `START` on occlusion OR hasty tubing unload without closing clamp $\to$ Post-occlusion surge or unclamped free-flow (`E10`) $\to$ Unintended bolus $\to$ **Fetal / cardiac distress** | **4 Critical** | `CT-06` | **Further Reduction** |
| `H-F200-14` | Power / Transport (`DOC`: Brief Obs. 7, IFU §9; `EXT`: `E07–E09`, `E12`) | Aged battery displays 4 charge bars on AC (`0` runtime/SoH info) then collapses on corridor disconnect (`E07`, `E08`) $\to$ Mid-transport power loss $\to$ Norepinephrine halt $\to$ **Acute hypotension** | **4 Critical** | `CT-07` | **Further Reduction** |
| `H-F200-15` | Power / Transport (`DOC`: IFU §2–4, §9; `EXT`: `E07`, `E18 §9.1`) | Bedrail covers rear speaker + loose power cord disconnects (`BAT LOW` attenuated $<65\text{ dBA}$ noise) $\to$ Missed low-battery alert $\to$ Unanticipated battery halt $\to$ **Therapy delay / hypotension** | **3 Serious** | `CT-07` | **Further Reduction** |
| `H-F200-16` | Accessories (`DOC`: Brief Obs. 8, IFU §2, §4; `EXT`: `E11`) | Look-alike non-compatible trolley set seats mechanically in door slot (`fit != compatibility`) $\to$ Wrong bore/durometer compliance $\to$ +/-20–40% inaccuracy or failed clamp $\to$ **Severe mis-dosing** | **4 Critical** | `CT-08` | **Further Reduction** |
| `H-F200-17` | Accessories / Prep (`DOC`: IFU §2, §4, §10; `EXT`: `E10`, `E11`) | Worn door clamp seat (`E11`), omitted manual clamp, or connected priming $\to$ Unrestricted gravity free-flow of entire bag $\to$ Massive sudden IV bolus $\to$ **Fatal drug overdose / edema** | **5 Catastrophic** | `CT-08` | **Unacceptable** |
| `H-F200-18` | Handover (`DOC`: Brief Obs. 5, IFU §9, §11; `EXT`: `E05`, `E18`) | State split across 3 menus + opaque 20-event `SET` log without old/new values or user (also covers `R10`/`U07`) $\to$ Hidden wrong context propagated across shifts $\to$ Prolonged silent mis-infusion $\to$ **Sustained severe harm** | **4 Critical** | `CT-09` | **Further Reduction** |
| `H-F200-19` | Maintenance (`DOC`: IFU §2, §10; `EXT`: `E08`, `E13`) | Dropped pump looks intact and passes startup self-test with cracked internal bezel/platen (`E13` Recall `Z-0430-2026`) $\to$ Silent mis-calibration returned to ward $\to$ Wrong flow/free-flow $\to$ **Severe dosing injury** | **4 Critical** | `CT-10` | **Further Reduction** |
| `H-F200-20` | Maintenance / Cleaning (`DOC`: IFU §2, §10; `EXT`: `E09`) | Spray ingress into speaker/door/inlet OR overdue annual PM (`E09` 63-cycle overdue stop) $\to$ Corroded interlock/speaker or fatigued pack $\to$ Sudden failure mid-drip $\to$ **Therapy interruption / attenuated alarm** *(ward/ICU recovery expected, `FMEA S=8`; Basic Safety & `H-F200-12`/`14` cover fatal endpoints)* | **3 Serious** | `CT-10` | **Further Reduction** |
| `H-F200-21` | Concentration / Library (`DOC`: Card `G1`, `F7`, IFU §5–6; `EXT`: `E01`, `E03`) **`[Post-DR1 F7 Card G1 Addition]`** | Pharmacy stocks `4 mg/mL` Drug A in look-alike bags while library lists `2 mg/mL` only (or habitual `2.0 mg/mL` entered) $\to$ $2\times$ volumetric calculation error (`10` vs `5 mL/h`) inside Library limits $\to$ Sustained $2\times$ overdose (`40 mg/h`) $\to$ **Toxicity / hypotension / death** | **5 Catastrophic** | `CT-04` | **Unacceptable** |

#### Severity-Based Critical-Task Selection Table (`F3.3` — 10 Tasks, $\ge 8$ Required)

Per **FDA HFE Guidance (`E16`)** and **`R0 v1.1`**, critical tasks are selected strictly by **worst credible severity of potential harm (`S4–S5` / FMEA `S >= 8–10`)**, NEVER excluded because baseline occurrence `O` seems low (`H-F200-17` worn clamp seat & `H-F200-20` upstream occlusion failure carry `O=3` yet require `CT-08`/`CT-06` verification):

| Critical Task ID | Task Performed | Worst Credible Harm & Linked `H-ID` | Mapped `F6` Eval Task / Verification |
|---|---|---|---|
| `CT-01` | Numeric rate & decimal entry within Library boundaries | **S5 Catastrophic** (`H-F200-01`, `H-F200-03`) | `F6 T2`, Hard-limit / >=3x delta test |
| `CT-02` | Safely pausing & resuming rate edit after >=30 s interruption | **S4 Critical** (`H-F200-02`) | `F6 T2` (30 s interruption trial) |
| `CT-03` | Tactile discrimination and execution of `START` vs `STOP` | **S3 Serious** (`H-F200-04`, `FMEA S=8`; immediate bedside recovery, L1 separation specified) | `F5` physical control check / `F6` |
| `CT-04` | Executing `NEW CASE` reset, setting `mL/h` vs `mg/h` unit & concentration (incl. Card `G1` `4 mg/mL`) | **S5 Catastrophic** (`H-F200-05`–`09`, `H-F200-21`) | `F6 T1` (`mg/h -> mL/h` + Card `G1` variant) |
| `CT-05` | Distinguishing `Live` active infusion from `Demo`, `Stopped`, & `KVO` | **S4 Critical** (`H-F200-10`, `H-F200-11`) | `F6 T3` (delivery-state check) |
| `CT-06` | Managing `SILENCE`, detecting post-silence `OCCL`, & recovering safely | **S5 Catastrophic** (`H-F200-12`, `H-F200-13`) | `F6 T4` (silence-then-occlusion) |
| `CT-07` | Preparing pump & assessing remaining runtime before transport | **S4 Critical** (`H-F200-14`, `H-F200-15`) | `F6 T6` (transport preparation) |
| `CT-08` | Selecting & loading `F200 SET 01` safely without free-flow | **S5 Catastrophic** (`H-F200-16`, `H-F200-17`) | `F7 G5` look-alike rejection & clamp test |
| `CT-09` | Performing structured nursing shift handover & verifying `R10` history log | **S4 Critical** (`H-F200-18`) | `F6 T5` (handover + Card `G1` conc check) |
| `CT-10` | Inspecting/quarantining dropped or wet pumps & verifying annual PM | **S4 Critical** (`H-F200-19`) / **S3 Serious** (`H-F200-20`, `FMEA S=8`) | Post-impact shock log & biomed test |

---

### F3.4 Basic Safety, Assumed Essential Performance, Safety vs. Reliability & Boundaries

1. **Basic Safety (IEC 60601-1 Principle):** Freedom from unacceptable physical risk directly caused by electrical shock, excessive surface temperature, sharp/pinching enclosure defects (door latch), mechanical instability on IV pole mounts (`IFU §4`), or cleaning fluid ingress into mains inlet (`IFU §10`).
2. **Assumed Essential Performance (`DOC: IFU §1, §11` — Teaching Model Only):** Freedom from unacceptable clinical risk requires maintaining: (i) **controlled linear-peristaltic primary fluid delivery within $\pm 5\%$ nominal Live volumetric accuracy** (`0.1–999.9 mL/h` using specified `F200 SET 01`), and (ii) **timely motor stoppage plus unmistakable high-priority annunciation** upon `DOOR`, `AIR`, `OCCL`, `BAT END`, or `SYSTEM` faults (`IFU §8, §11`). *(Explicit Disclosure: per `IFU §1` & `§11`, these SW 1.4 figures are fictional teaching definitions, NOT certified clinical performance.)*
3. **Safety $\ne$ Reliability (Mandatory Concrete Reliable-But-Unsafe Example):**
   - **Reliability** asks whether an isolated subsystem executes its programmed engineering specification over time without hardware breakdown; **Safety** asks whether the entire human–device clinical system remains free from unacceptable patient harm.
   - **Concrete F200 Example (`H-F200-05` / `E05` & `E04`):** After a previous `mg/h` patient, `NEW CASE` clears only volume (`IFU §5`), leaving `mg/h` and `2.0 mg/mL` active. A nurse enters `50.0` intending `50.0 mL/h`, sees unitless `RATE 50.0` (`§6`), and presses `START`. The **linear peristaltic motor, stepper encoder, and SW 1.4 calculation engine operate with 100% hardware/software reliability** ($\pm 0.5\%$–$\pm 5\%$ volumetric accuracy), precisely computing and delivering $50.0\text{ mg/h} \div 2.0\text{ mg/mL} = 25.0\text{ mL/h}$ (a **2×–10× dosing error**, or vice versa on low-conc drugs!) with **zero fault alarms**. Real MAUDE report **`E05` (`MDR 13114653`, PACU Death)** and **`E04` (`MDR 23591262`)** confirm this exact trap: returned pumps passed bench delivery tests at `+2.7 mL` ($\pm 5\%$) and `+0.142%` accuracy while patients suffered fatal/near-fatal outcomes.
4. **Integral vs. Distributed System Boundaries (`R0 v1.1` Annex B1):**
   - **Inside (`In`) — Core & Tightly Coupled Workflows:** F200 pump HW/SW 1.4 (`START`/`STOP`/`SILENCE`, menus, `Demo`), approved accessory `F200 SET 01` (door/locators/sensors), Library profiles, power/battery management, `STATUS`/`HISTORY`, and cleaning/service interfaces.
   - **External Interface (`If`) — Critical Context Analysed:** Ward paper/verbal medication orders, pharmacy solution bags, **look-alike sets on the ward trolley** (`H-F200-16` / `F7 G5`), 30-second nurse interruptions (`H-F200-02`), dim/noisy environments (`H-F200-15`), shift handovers (`H-F200-18`), and cleaning/PM adherence (`H-F200-20`).
   - **Outside (`Out` on SW 1.4):** Hospital EHR network, barcode readers, and remote central monitoring hardware (`IFU §1`: absent on SW 1.4 — flagged for mandatory re-opening if `F7` Change Card introduces hospital IT connectivity).
