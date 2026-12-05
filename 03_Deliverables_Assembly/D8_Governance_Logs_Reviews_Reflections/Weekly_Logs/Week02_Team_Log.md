# Weekly Team Log — Week 2 / Sprint 2 (`2026-12-04`)

**Planned Sprint Focus:** Module 1 (`K2`, `K3`, `K5`) & Module 2 (`F3`/`F4a`, `F4b`, `F5`/`F6`, `D6`, `D7`) core analysis; `PCA-1`, `PCA-3`, `PCA-5`; peer reviews  
*(Brief §3.3 & Check `P01`: 1 page, signed personally by all 6 members.)*

## 1. Decisions Taken This Week
| Decision ID | Date | Decision Summary | Evidence / Section Cited |
|---|---|---|---|
| `DEC-W2-01` | `2026-12-04` | Enforced strict `PROJECTED` tagging on every post-control `FMEA`/`FTA` risk score (`F4a`, `F4b`, `PCA-4`, `PCA-5`) and separated `R3`/`R5` `S=8` serious rows from mandatory `S >= 9` Level 1/2 overrides (`19` rows in `F4a`). | `M2_03_F4a_FMEA_R3_Ziad.csv`; `06_F4b` (`53b31f0`); `6201679` |
| `DEC-W2-02` | `2026-12-04` | Formally logged instructor permission (**Prof. Yasser M. Kadah**, verbal/in-course approval) and explicit `[SIMULATED]` banners across `08_F6` and `M2_06` (`SIM01–SIM08`) so illustrative simulated prototype walkthroughs are never misrepresented as real clinical participant evidence. | `08_F6_Formative_Evaluation_and_Revision_R5_Menna.md`; `bb76b9d`, `e5f3544` |
| `DEC-W2-03` | `2026-12-04` | Standardized `PCA-4` & `F4b` OR-gate evaluation on exact inclusion–exclusion ($1 - \prod(1 - p_i)$) whenever $p_i > 0.01$, exposing rare-event sum overstatement (`25.5%` on `PCA-4 P(PC)`). | `06_F4b` (`53b31f0`); `04_PCA4` (`28e46ae`) |

## 2. Dissenting Views & How Resolved
- **Simulated vs. Live Participant Evidence in `F6` (`R5` / `R4` / `R6`):** Question arose whether scripted prototype trials (`SIM01–SIM08`) could satisfy `AC1–AC5` closure. Resolved transparently per `R0 v1.1 §8` and Brief §15: retain instructor-approved simulated tables explicitly tagged `SIMULATED`, keep real `F6` evaluation open (`Proceed with conditions — NOT clinical approval`), and preserve the ready session-prep pack (`F6_Session_Prep_Pack_NOT_RESULTS`).
- **`SAFETY == RELIABILITY` Framing in `F3` & `PCA-3`:** Initial `K2`/`PCA-3` drafts risked treating `+1.8%` / `±5%` volumetric accuracy as baseline acceptability; resolved by explicitly anchoring `F3.4` (`E05`/`E04`) and `PCA-3.3` (`X8`) to concrete reliable-but-unsafe overdose/death scenarios.

## 3. Task Status Snapshot
| Member | Active Lead Task(s) | Specific Outputs Completed | Blockers / Next Step |
|---|---|---|---|
| **R1 Mohamed Badawy** | `F2`, `K1`, `PCA-4` | Maintained `SP.1` / `F2` / `PCA-4` drafts (`28e46ae`) pending peer-review synthesis. | Complete `CR_*`, `DR2`, `Reflection_R1` & `E15`/`E19` split in Sprint 3–4. |
| **R2 Rowida Mohamed Reda** | `K2`, `F4b`, `PCA-5` | Pushed `02_K2` (`5120b08`), `06_F4b` + `M2_04` + `Tree1/2`, `05_PCA5` + `M3_04`, `S05` (`53b31f0`). | Address `F4b`/`PCA-5` peer feedback & `DR1` Challenge Role. |
| **R3 Ziad Osama Ismail** | `K3`, `F3`/`F4a`, `PCA-3` | Pushed `03_K3` (`M1_01/02`), `04_F3`/`05_F4a` (`M2_02/03`), `03_PCA3`, `CR_M1_K1`, `CR_M2_F2`, `CR_M3_PCA4`, `CR_SP1`, `Reflection_R3`, `S01` (`6201679`). | Stamp `R0 v1.1 SIGNED` PDF & complete `CR_M2_F4b` + `DR4`. |
| **R4 Aya Emad Abdellatef** | `K4`, `F1a`, `PCA-2` | Shared approved `PCA-2` source draft (converted by R5 `4ea033a`) and advanced `K4` / `F1a` workflow maps. | Push `04_K4`, `01_F1a`, `DR3`, `Reflection_R4`, and 5 CRs. |
| **R5 Menna Atef** | `K5`, `F5`, `F6`, `D6`, `D7`, `PCA-1` | Pushed `05_K5` (`M1_04`), `07_F5` (`M2_05`), `08_F6` (`M2_06` + approval `bb76b9d`), `F200` v1/v2 HTML prototypes, `D7` IFU v2.1, `01_PCA1` (`M3_01`), `CR_M1_K4`, `CR_M2_F1a`, `CR_M2_F4b`, `CR_M3_PCA2`, `S04`, `Reflection_R5` (`3d59eaf`, `a709006`, `1e0b7f3`, `e5f3544`, `55c65ab`). | Await `F5/F6` peer review responses (`R6`/`R4`). |
| **R6 Nada Mostafa** | `K6`, `K7`, `F1b`, `PCA-6/7`, `F7` | Coordinated `F1b` `R01–R12`, `K6/K7`, `PCA-6/7` and draft cross-reviews. | Push `SP.1 §3A/§3B` freeze, `K6/K7`, `F1b/F7`, `PCA-6/7`, `Appendix E`, `INT`. |

## 4. Personal Sign-Offs
`R1 Mohamed Badawy | R2 Rowida Mohamed Reda | R3 Ziad Osama Ismail | R4 Aya Emad Abdellatef | R5 Menna Atef | R6 Nada Mostafa`
