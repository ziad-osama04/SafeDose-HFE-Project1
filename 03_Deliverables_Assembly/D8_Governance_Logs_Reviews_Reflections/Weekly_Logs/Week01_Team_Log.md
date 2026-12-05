# Weekly Team Log — Week 1 / Sprint 0–1 (`2026-11-14` to `2026-12-03`)

**Planned Sprint Focus:** `R0 v1.1` calibration & sign-off; `SP.1` protocol definition; parallel start of `K1`, `F2`, `PCA-4`, and modular repo setup  
*(Brief §3.3 & Check `P01`: 1 page, signed personally by all 6 members.)*

## 1. Decisions Taken This Week
| Decision ID | Date | Decision Summary | Evidence / Section Cited |
|---|---|---|---|
| `DEC-W1-01` | `2026-12-02` | Merged six individual `R0 v1.0` role drafts into one locked `R0_Risk_Management_Plan_v1.1` declaring the 5×5 matrix, Appendix A per-user-year vs. per-use scales, 10-point `S/O/D` scales, and mandatory `S >= 9` Level 1/2 design-control override before scoring. | `01_Shared_Foundation.../R0_Risk_Management_Plan_v1.1_FINAL.html` (§2–§6) |
| `DEC-W1-02` | `2026-12-02` | Established direct-to-`main` single-owner modular architecture (`D1–D9`) with automated GitHub Actions compilation (`scripts/build_all_deliverables.py`) to avoid merge conflicts across `.xlsx` and compiled reports. | `00_MASTER_PROJECT_PLAN.md`; `GITHUB_WORKFLOW_GUIDE.md` |
| `DEC-W1-03` | `2026-12-03` | Partitioned shared evidence-register IDs cleanly across Module 2 and Module 3: `E01–E20` reserved for `M2 F2` (`FRN`) and `E21+` reserved for `M3 PCA-6` (`MEA`), keeping M1 AID citations strictly inside `03_K3`/`08_M1`. | `D1/D1_02_SP1_Shared_Search_Protocol.md` (§1, §5) |

## 2. Dissenting Views & How Resolved
- **Initial M2 Requirement Numbering (`R01–R07` in `03_F2` vs. `R01–R12` in `02_F1b`) & `M1`/`M2` External Evidence Mixing:** Early discussion considered placing all real MAUDE/recall IDs (incl. Tandem `t:connect`) in one flat table and numbering `F2` requirements `R01–R07`. Resolved by enforcing `SP.1 §1`/`§5` separation (`M1` AID sources stay in `M1`; `E01–E20` = `FRN`; `E21+` = `MEA`) and standardizing downstream traceability to `R6`'s `R01–R12`.

## 3. Task Status Snapshot
| Member | Active Lead Task(s) | Specific Outputs Completed | Blockers / Next Step |
|---|---|---|---|
| **R1 Mohamed Badawy** | `SP.1`, `K1`, `F2`, `PCA-4` | Committed initial `SP.1` (`Shared_01`), `01_K1` + `M1_K1.mmd`, `03_F2` + `Shared_02/04` (`FRN`), `04_PCA4` + `M3_PCA4.mmd` + `M3_03`, `S02` (`28e46ae`). | Await `SP.1` freeze sign-offs (`R2/R3/R6`) & peer reviews. |
| **R2 Rowida Mohamed Reda** | `K2`, `F4b`, `PCA-5` | Audited `K2` priorities/principles and structured `F4b` Fault Trees & `PCA-5` workflow URRA. | Complete full prose/CSVs & `Check (d)` in Sprint 2. |
| **R3 Ziad Osama Ismail** | `R0 v1.1`, `K3`, `F3`/`F4a`, `PCA-3` | Created repo (`2daeb04`), locked `R0 v1.1` core HTML/TeX & `stamp_r0_signatures.py`; drafted `K3`/`F3`/`F4a` hazard chains. | Stamp signed `R0 v1.1` once all 6 confirm; finish M1–M3 deliverables. |
| **R4 Aya Emad Abdellatef** | `K4`, `F1a`, `PCA-2` | Designed `K4` FTA (`CCF1` structure) and prepared simulated user-role scripts (`F1a`). | Deliver `04_K4`, `01_F1a`, `02_PCA2` & peer reviews. |
| **R5 Menna Atef** | `K5`, `F5`/`F6`, `PCA-1` | Built `K5` URRA task hierarchy, `PCA-1` chain, and started F200 prototype UI + IFU draft (`D7`). | Complete M2 prototypes, simulated evaluation & `PCA-1`. |
| **R6 Nada Mostafa** | `SP.1` co-lead, `K6/K7`, `F1b`, `PCA-6/7` | Configured sprint plan coordination (`Week01` governance basis) and reviewed `SP.1` draft criteria. | Add `S16` SFDA spec to `SP.1` and start `K6/F1b/PCA-6`. |

## 4. Personal Sign-Offs
`R1 Mohamed Badawy | R2 Rowida Mohamed Reda | R3 Ziad Osama Ismail | R4 Aya Emad Abdellatef | R5 Menna Atef | R6 Nada Mostafa`
