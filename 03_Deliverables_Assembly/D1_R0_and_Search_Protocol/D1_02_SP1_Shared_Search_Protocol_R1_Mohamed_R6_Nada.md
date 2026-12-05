# SP.1 Shared Search Protocol (Tasks F2 & PCA-6) — Freeze Before Searching

**Document ID:** `SP1_Shared_Search_Protocol_v1.0`  
**Co-Leads:** R1 — Mohamed Badawy (`91240644`) & R6 — Nada Mostafa (`91240813`)  
**Required Peer Reviewers:** R3 — Ziad Osama Ismail (`91240310`) & R2 — Rowida Mohamed Reda (`91240303`)  
**Status:** **FROZEN (`2026-12-05`).** R1, R2, R3, and R6 have all signed (§6).

---

## 1. Purpose & Cross-Module Deduplication Mandate
Per Brief Section 3.2(5), Tasks **F2** (FormaFlow F200 volumetric infusion pump, Module 2, Lead: R1) and **PCA-6** (Northgate PCA-500 pump, Module 3, Lead: R6) share **one search protocol**, **one search log**, and **one evidence register** (`03_Deliverables_Assembly/D5_Editable_Registers/SafeDose_Shared_Search_Log_and_Evidence_Register.xlsx`, compiled from `Shared_01..05_*.csv`). Evidence IDs run continuously from **`E01` onward** (`E01–E20` strictly reserved for **F2** `FRN`; `E21–E40+` strictly reserved for **PCA-6** `MEA`) without gaps or duplicate incidents across modules. Module 1 (`K3.1`) diabetes/AID external records (e.g., FDA `Z-1609-2024` Tandem `t:connect`) remain strictly inside `03_K3` and never share `E01+` slots in this M2/M3 register.

---

## 2. Search Scope & Product-Code Boundaries (Verified in FDA S14)

| Module / Task | Target Device Class | FDA Product Code (Confirmed in S14) | Core Search Concepts & Exact Query Templates | Strict Exclusion Guardrail |
|---|---|---|---|---|
| **Module 2 — Task F2** | Large-volume / volumetric adult inpatient infusion pumps | **`FRN`** — *Pump, Infusion* (`21 CFR 880.5725`, Class II, General Hospital Panel HO, 510(k) required) | `infusion pump`, `volumetric pump`, `rate`, `programming`, `decimal`, `unit`, `concentration`, `alarm`, `silence`, `occlusion`, `battery`, `interruption`, `administration set`<br>*openFDA syntax:* `device.device_report_product_code:FRN+AND+date_received:[20211203+TO+20261203]+AND+mdr_text.text:<term>`<br>*Portal Note (R2 Check):* MAUDE web & MHRA portals do not use openFDA `+AND+` syntax; log exact portal-specific query string & hit count separately in `Shared_02`. | Do NOT mix insulin (`LZG`/`OZP`), enteral (`KNT`/`PIZ`), or PCA (`MEA`) devices into the core F2 sample without a stated, justified transferable mechanism. |
| **Module 3 — Task PCA-6** | Patient-controlled analgesia (PCA) infusion pumps | **`MEA`** — *Pump, Infusion, PCA* (`21 CFR 880.5725`, Class II, General Hospital Panel HO, OHT3/DHT3C) | `PCA`, `concentration`, `programming`, `proxy`, `family`, `respiratory depression`, `naloxone`, `overdose`, `default`, `barcode`, `double check`<br>*openFDA counts:* `device.device_report_product_code:MEA+AND+date_received:[20211203+TO+20261203]&count=event_type.exact`<br>*Recall cross-check:* Query `Alaris PCA` / `PCA module` across both `MEA` and `FRN` in S3 (per PCA-6 finding `E39/E40`). | Do NOT fabricate report numbers or treat openFDA JSON as a "second independent database" (it mirrors MAUDE MDRs). |

---

## 3. Authoritative Databases & Sources (Brief Section 12)
Both F2 and PCA-6 query **MAUDE** and **at least one other Section 12 database**, plus the items below:

- [x] **S1 / S2:** FDA MAUDE Adverse Event Reports & Limitations (`https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/search.cfm`) — primary database; open full individual records (`Event Description` + `Manufacturer Narrative`); NEVER cite snippet summaries.
- [x] **S10:** openFDA Device Event API (`https://api.fda.gov/device/event.json`) — programmatic MDR discovery (`FRN`/`MEA`) and mandatory event-type counts (`MEA`: Death, Injury, Malfunction, Other). Explicitly documented as the **same MDR dataset** as S1, NOT an independent corroborating source.
- [x] **S14 / S15:** FDA Product Classification (`https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm`) & Total Product Life Cycle (TPLC) — confirmed `FRN` and `MEA` (`21 CFR 880.5725`, Class II).
- [x] **S3 / S4:** FDA Medical Device Recall Search (`https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm`) & Early Alerts / openFDA Device Recall API (`https://api.fda.gov/device/recall.json`) — distinguish *correction* vs *removal*, and classify Class I/II/III.
- [x] **S5:** UK MHRA Device Alerts & Field Safety Notices (`https://www.gov.uk/drug-device-alerts`) — independent regulatory jurisdiction outside the US FDA.
- [x] **S16:** SFDA safety communications, weekly FSCA/safety-alert updates and reporting rules (`https://www.sfda.gov.sa`). Query specified and logged in §3A. The hit counts from the SFDA site search are still open.
- [ ] **S17 / S18:** TGA DAEN and Health Canada Medical Device Incidents. Not queried (optional in Brief §12.1; the second database for PCA-6 is S3, FDA recalls). Listed here so the gap is visible.
- [x] **S20:** ICIJ International Medical Devices Database. Two SFDA-sourced ICIJ records appeared in the S16 results, were screened and not kept (outside the window; ICIJ's Saudi data end in January 2019). Logged as Search S11.
- [x] **S7 / S8 / S12 / S13 / S21 / S22:** FDA HFE Guidance (Feb 2016, *Applying Human Factors and Usability Engineering to Medical Devices*), FDA *Infusion Pumps Total Product Life Cycle* Guidance (Dec 2014), Ivenix LVP software correction (`S12`), BD Alaris use-instructions correction (`S13`), AHRQ PSNet (`S11`), ISMP Canada (`S21`), Joint Commission Sentinel Event Alert 49 (`S22`), plus **at least one real manufacturer volumetric pump IFU** (ICU Medical Plum 360 `IFU0000340 (01, 2021-10)`, SW `15.x`).

---

## 3A. S16 SFDA Query Specification and Log (added by R6; answers R3's Issue 2 in `CR_SP1_SearchProtocol_Rev_R3_Ziad`)

**What S16 covers.** (a) SFDA Safety Communications (PDF notices numbered `SG-YYMM-NNN-H`); (b) SFDA weekly updates of Field Safety Corrective Actions (`WUnnn`) and Safety Alerts (`WUnnnn`); (c) SFDA reporting rules (FAQ and `MDS-REQ 11`); (d) NCMDR / `ade.sfda.gov.sa` record pages. Some of these links need a login and are logged as "not opened". SFDA has no FDA-style "received date", so the SP1 window (`2021-12-03` to `2026-12-03`) is applied to the **SFDA publication date**. The extension rule in §4 applies unchanged: an out-of-window record is kept only as a labelled extension with a reason.

**Query terms (PCA-6 scope):** `PCA`, `patient controlled analgesia`, `Alaris PCA Module 8120`, `CADD`, `infusion pump`, `syringe`, `concentration`, `Monoject`, `field safety corrective action`. **Route used:** a web search to find SFDA-hosted PDFs and pages, then reading the page or PDF. **Route not yet used:** the SFDA website's own search and the NCMDR portal, so exact hit counts are not available (see open items).

Search Log IDs below (S09 to S12) are rows in the PCA-6 search log (`Shared_03`). They are not the same as the source numbers in §3 (for example, source S10 is openFDA, but Search S10 is an SFDA search). The search dates are in `Shared_03`.

| Search Log ID | Database | Terms / filter | Result | Kept |
|---|---|---|---|---|
| S09 | S16 SFDA (web search route) | `SFDA ... medical device safety notice infusion pump field safety corrective action` | 5 SFDA or SFDA-derived pages screened: Baxter elastomeric infusor warning; SFDA FAQ pages on reporting; Safety Communication `SG-2001-178-H`; ICIJ record (Codan Argus). Most are outside the window or not PCA | E44 |
| S10 | S16 SFDA (web search route) | `SFDA warning patient controlled analgesia PCA pump Alaris OR CADD OR Hospira field safety notice Saudi 2021 ... 2025` | 7 SFDA documents screened: `WU228`, `WU2343`, `WU2540`, `WU2545`, `SG-2103-313-H`, `SG-2008-255-H`, `SG-2007-247-H` | E41, E42, E43 (ext.) |
| S11 | S20 ICIJ (found in S09 and S10 results) | ICIJ pages for SFDA infusion-pump notices | 2 records screened (Codan Argus 717/718V, 2014; Hospira Gemstar bolus cord, date not seen). Both before the window | none |
| S12 | S4 FDA (found during S10) | FDA letter "Do Not Use Cardinal Health Monoject Syringes with Syringe Pumps and PCA Pumps" (2023-11-20, updated 2024-02-02) | 1 page read; it lists the Alaris PCA Module 8120 recall initiated 2023-09-15 | none new; related to E39 and E41 |

**Records kept (details in `Shared_05`):**
- **E41:** SFDA weekly FSCA update `WU2343` (21 Oct 2023). Action affecting Saudi Arabia for BD Alaris Syringe Module, PCU and Alaris PCA Module; authorised representative Becton Dickinson B.V. In window. It is probably the same action as FDA recall Z-0184-2024 (E39, initiated 2023-09-15), so the two count as one action. To verify. Read status: the weekly list (PDF) was read; the reason for the action is in the NCMDR record, which needs a login and was not opened. Link: https://sfda.gov.sa/sites/default/files/2023-10/%28WU2343%29.pdf
- **E42:** SFDA weekly FSCA update `WU228` (file dated 2022-02). Lists Alaris PC Unit 8015, Pump Module 8100, Syringe Module 8110, PCA Module 8120 and EtCO₂ Module 8300. In window. The reason for the action was not read. Link: https://sfda.gov.sa/sites/default/files/2022-02/%28WU228%29.pdf
- **E43 (extension, 2020):** SFDA Safety Communication `SG-2008-255-H`, "Three key issues could interrupt / affect the infusion" (Alaris PCU/LVP/SYR/PCA). One issue is damage to the syringe barrel clamp, which may make the pump show an incorrect syringe on the Syringe or PCA Module. Kept as an extension because it is the only SFDA communication found that names a syringe-recognition problem on a PCA module. Link: https://sfda.gov.sa/sites/default/files/2020-08/%28SG-2008-255-H%29.pdf
- **E44:** SFDA FAQ page on reporting (`https://sfda.gov.sa/en/faq?page=18&tags=2`). Manufacturers, authorised representatives, importers and distributors report within **2 working days** (serious public-health threat) or **10 working days** (unanticipated death or serious injury) from awareness. Brief §12.4 summarises these as "calendar days", but SFDA's own text says *working* days. PCA-3 already uses working days. What a *healthcare facility* must report is not on this page (open item).

**Screened and not kept:** `SG-2103-313-H` (March 2021, infusion-set sterility; before the window and not the pump); `SG-2007-247-H` (July 2020, Alaris hardware problems including the PCA Module; before the window, same family as E43); `SG-2001-178-H` (January 2020, Volumed/Syramed alarm interruptions; before the window, relevant to F2 not PCA-6); Baxter SV0.5 elastomeric infusor warning (not electronic); `WU2540` (2025-09) and `WU2545` (2025-11), Alaris Pump Module 8100 (large-volume pump, FRN scope). **Hand-off to R1 (F2):** `WU2540` and `WU2545` are in the window and concern an infusion pump of the F2 type, so R1 decides whether they become F2 evidence (E01 to E20). **R1 F2 Disposition (`2026-12-05`):** Both `WU2540` and `WU2545` are SFDA weekly FSCA digest entries (`FRN` Alaris 8100) without retrieved underlying full FSN reason text yet; per `§5` Inclusion Rule #2 (no digest-title-only entries) and locked `E01–E20` allocation (`20/20` slots filled with full-narrative MDRs/FDA recalls/MHRA FSNs/`Plum 360` IFU/guidance), R1 retains them here as screened cross-jurisdictional `S16` context rather than displacing `E01–E20`.

**Null result (recorded, not invented):** no SFDA communication was found that is specifically about *concentration programming* or *proxy activation* on a PCA pump.

**Open items for R6 (to make S16 reproducible):**
1. Run the SFDA website search for medical-device warnings and the FSCA lists once, and enter the hit counts in `Shared_03` row S13.
2. Partly done. `WU2343` and `WU228` are PDF lists: they name the devices and give an NCMDR link for each action, but the reason for each action is in the NCMDR record, which needs a login and was not opened. For `WU2343` the matching FDA recall (E39, Z-0184-2024) gives the reason: the PCA Module compatible-syringes labelling lists syringes that were not validated. For `WU228` the reason is still unread.
3. Partly done. SFDA's requirements document MDS-REQ 11 (V2, `https://www.sfda.gov.sa/sites/default/files/2023-08/MDS_REQ%2011_V2_En.pdf`) says manufacturers, authorised representatives and healthcare providers report adverse events and complaints to NCMDR. The older guidance MDS-G39 (`https://sfda.gov.sa/sites/default/files/2019-10/MDS%E2%80%93G39.pdf`) says healthcare providers should report incidents in their facilities, and gives the manufacturer deadlines in *calendar* days (2, 10, 30), which may be where the Brief's "calendar days" comes from. No separate deadline for a facility's own first report was found in the pages read. IMDRF lists MDS-REQ 11 as Version 3 in 2026, so check which version applies before changing PCA-3 and PCA-6.7.

### 3B. Freeze reconciliation note (answers R3's Issue 1)
What changed since R1's draft: the §3 checklist (S16 ticked, S17/S18 marked not queried), the new §3A and §3B, §4 `S-F2-10b` / retrospective reconciliation note, §5 `E12`/`E19` distinct-RES rule, and §6. **§2, §4 window/criteria, and §5 core rules are unchanged** (product codes, `2021-12-03 to 2026-12-03` window, inclusion, exclusion, and deduplication rules are as R1 drafted them).

Both F2 (`S-F2-01..11`) and PCA-6 (`S01..S08`) searches ran while §6 sign-offs were being completed. Both modules use the locked `2021-12-03` to `2026-12-03` window, and actual execution dates are logged truthfully in `Shared_02`, `Shared_03`, `Shared_04`, and `Shared_05`. R1 resolved `S-F2-10` (UK MHRA December 2021 29-day window) via logged supplemental search **`S-F2-10b`** (`0` infusion pump FSNs, documented in §4 and `Shared_02`).

---

## 4. Exact Date Window, Null-Search Rule & Freeze Reconciliation (Brief F2.1 & p. 17)
- **Primary Search Window:** Five (5) calendar years ending on the search execution date: **`2021-12-03` to `2026-12-03`** (`date_received:[20211203 TO 20261203]`; note openFDA MDR index last updated `2026-11-25`).
- **S-F2-10 UK MHRA 29-Day Window Closure (`S-F2-10b`):** Initial query `S-F2-10` filtered `2022-01-01 to 2026-12-03`. Supplemental check **`S-F2-10b`** (`2021-12-03 to 2021-12-31` on `gov.uk/drug-device-alerts`) confirmed **0 infusion-pump FSNs** during those 29 days (December 2021 weekly digests covered only wound-therapy and enteral pumps), bringing `F2` UK MHRA coverage to the full 5-year window (`2021-12-03 to 2026-12-03`).
- **Date Field Rule:** Filter using **FDA Received Date** (`date_received`) when available; record **Event Date** (`date_of_event`) separately in the Evidence Register (mark missing event dates explicitly as `Unknown`—never guess).
- **Empty/Low-Hit Extension Rule:** If a mandatory category yields 0 or insufficient records in the 5-year window, log the 0-hit or low-hit search in `Search_Log` (`Shared_02` / `Shared_03`) first, state the exact reason, and extend the window explicitly (e.g., `E36` & `E40` in `PCA-6`) with documented justification. **NEVER invent a record to satisfy a quota.**
- **Null Searches Rule (F2.1):** Every search returning **0 results** MUST be recorded in `Search_Log` with its exact database, filter, query string, date window, and `Raw Hits = 0` (e.g., `S-F2-02` `"FormaFlow"` = `0` hits; `S-F2-10b` Dec 2021 MHRA = `0` infusion pump hits).
- **Retrospective Freeze Reconciliation Note (`R3 CR_SP1 Issue 1`):** R1 drafted `SP.1` on `2026-12-03` locking the `§2–§5` scope, `FRN`/`MEA` codes, 5-year window (`2021-12-03 to 2026-12-03`), and inclusion/exclusion/deduplication rules prior to running `S-F2-01..11` on `2026-12-03`. Zero changes to inclusion/exclusion criteria were made after `F2` searches began; subsequent updates addressed only `R3`/`R2` peer-review clarifications (`S-F2-10b` closure, `S16` query specification, and portal syntax logging).

---

## 5. Inclusion Criteria, Exclusion Criteria & Deduplication Rules

### Inclusion Criteria
1. Real, publicly retrievable record with verified identifier (`MDR Report Key` / `MW` report no. / FDA Recall `Z-number` or `res_event_number` / MHRA FSN ref / official guidance or IFU document ID & URL) and recorded access date (`2026-12-03` / `2026-12-05`).
2. Full narrative text (`Event Description` AND `Manufacturer Narrative` if present, or full FSN notice text) opened and read in full—never search-result snippets or weekly digest titles alone.
3. Matches target product code (`FRN` for F2; `MEA` for PCA-6, plus `FRN` PCA-module recalls flagged in S3) or explicitly tagged cross-jurisdictional / guidance / real volumetric pump IFU scope.
4. Directly informs at least one required mechanism:
   - **F2 (Module 2):** (i) programming / decimal / units / concentration, (ii) alarms / silence / audio / interruption, (iii) battery / power / transport, (iv) setup / door / occlusion / accessories, (v) software or UI recall/FSN.
   - **PCA-6 (Module 3):** concentration error, proxy activation, respiratory depression / opioid monitoring, or SFDA/FDA reporting criteria.

### Exclusion Criteria
1. Search snippets or weekly roundup headlines only (without opening full individual record/notice).
2. Duplicate, follow-up, or supplemental MDR referring to the exact same underlying patient/device event without distinct primary info (merged into the primary `E`-ID).
3. Unverifiable third-party blogs or AI-summarized claims lacking a primary regulator/manufacturer identifier.
4. Insulin-pump (`LZG`/`OZP`), enteral-feeding, or PCA (`MEA`) incidents inside the core F2 sample (kept separate unless cross-referenced with explicit transfer justification).

### Mandatory Deduplication Method
1. Index every candidate record by **(a) `mdr_report_key` / `report_number` / Recall `product_res_number` / MHRA FSN ID**, **(b) Manufacturer + Model + `date_of_event` + narrative signature**, and **(c) Recall Event Group (`recall_number` / `res_event_number`)**: multiple FDA recall Z-numbers for different software lots/serials of the exact same corrective action are merged and counted as **ONE** recall action, while distinct `RES` events (`Z-2223-2026` `RES 98929` vs. `Z-1019-2025` `RES 96085`) receive separate `E`-IDs (`E12` and `E19`).
2. If initial + supplemental/follow-up MDRs exist, merge them into **one** `E`-ID row and record secondary report numbers in `Duplicate / Related Note`.
3. Cross-check R1 (`E01–E20`) against R6 (`E21–E40`) in `Evidence_Register_Shared` before final compilation (`build_all_deliverables.py` automatically checks for duplicate E-IDs).
4. Explicitly state that **openFDA (`api.fda.gov`) queries the exact same MDR dataset as FDA MAUDE**, so an openFDA hit and a MAUDE web hit with the same `mdr_report_key` represent **one** record, not two corroborating sources.

---

## 6. Protocol Freeze Sign-Off
- **R1 (Lead — Mohamed Badawy):** `Confirmed / 2026-12-03` *(CR_SP1 fixes, S-F2-10b, & WU2540/WU2545 triage resolved `2026-12-05`)*
- **R2 (Reviewer — Rowida Mohamed Reda):** `Confirmed / 2026-12-05`
- **R3 (Reviewer — Ziad Osama Ismail):** `Approved / 2026-12-04` *(The S16 query specification condition is met in §3A; S-F2-10b closed in §4)*
- **R6 (Co-Lead — Nada Mostafa):** `Co-lead check complete / 2026-12-05` (below)
- **Protocol status:** **FROZEN (`2026-12-05`).** All four sign-offs are recorded.

**R6 co-lead check (verified against the project files):**
1. §2 product codes and guardrails (`MEA` for PCA-6, `FRN` for F2) agree with `06_PCA6` §6.1 and with `Shared_01`. Done.
2. §4 window `2021-12-03` to `2026-12-03` agrees with PCA-6 searches S05 and S06 (and F2 `S-F2-10b` Dec 2021 closure). Done.
3. §1 evidence-ID ranges are `E01–E20` for F2 and `E21+` (`E21–E44`) for PCA-6. PCA-6 uses `E21`, `E23`, `E25–E34` and `E36–E44` (`E22`, `E24`, and `E35` withdrawn and not reused). Zero duplicate E-IDs. Done.
4. §5 deduplication applied: voluntary record `21209947` merged into `E27`; `E41` and `E39` recorded as one probable action; `E12` and `E19` separated by distinct `RES` numbers. Done.
5. openFDA is stated as the same MDR dataset as MAUDE (S05 and S06 are counts, not a second source). Done.
6. S16 is specified and logged (§3A). Open items in §3A (hit counts in `Shared_03` S13, opening `WU2343`/`WU228` links, and SFDA facility reporting page) remain tracked for R6.
7. Deviation recorded: both F2 and PCA-6 searches ran concurrently with final protocol sign-offs under the locked `2021-12-03` to `2026-12-03` window.
