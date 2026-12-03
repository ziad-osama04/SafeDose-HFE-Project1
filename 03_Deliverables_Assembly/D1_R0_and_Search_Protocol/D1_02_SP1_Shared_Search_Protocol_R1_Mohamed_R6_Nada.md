# SP.1 Shared Search Protocol (Tasks F2 & PCA-6) — Freeze Before Searching

**Document ID:** `SP1_Shared_Search_Protocol_v1.0`  
**Co-Leads:** R1 — Mohamed Badawy (`91240644`) & R6 — Nada Mostafa (`91240813`)  
**Required Peer Reviewers:** R3 — Ziad Osama Ismail (`91240310`) & R2 — Rowida Mohamed Reda (`91240303`)  
**Status:** **READY FOR FREEZE (R1 Drafted & Confirmed `2026-12-03`; Pending R6 Co-Lead & R3/R2 Reviewer Sign-Off)** — Must be marked **FROZEN [YYYY-MM-DD]** by R1, R6, R3, and R2 before official submission (Brief Sec. 3.2 item 5, F2.1, PCA-6.1).

---

## 1. Purpose & Cross-Module Deduplication Mandate
Per Brief Section 3.2(5), Tasks **F2** (FormaFlow F200 volumetric infusion pump, Module 2, Lead: R1) and **PCA-6** (Northgate PCA-500 pump, Module 3, Lead: R6) share **one search protocol**, **one search log**, and **one evidence register** (`03_Deliverables_Assembly/D5_Editable_Registers/SafeDose_Shared_Search_Log_and_Evidence_Register.xlsx`, compiled from `Shared_01..05_*.csv`). Evidence IDs run continuously from **`E01` onward** (`E01–E20` reserved for **F2**; `E21+` reserved for **PCA-6**) without gaps or duplicate incidents across modules.

---

## 2. Search Scope & Product-Code Boundaries (Verified in FDA S14)

| Module / Task | Target Device Class | FDA Product Code (Confirmed in S14) | Core Search Concepts & Exact Query Templates | Strict Exclusion Guardrail |
|---|---|---|---|---|
| **Module 2 — Task F2** | Large-volume / volumetric adult inpatient infusion pumps | **`FRN`** — *Pump, Infusion* (`21 CFR 880.5725`, Class II, General Hospital Panel HO, 510(k) required) | `infusion pump`, `volumetric pump`, `rate`, `programming`, `decimal`, `unit`, `concentration`, `alarm`, `silence`, `occlusion`, `battery`, `interruption`, `administration set`<br>*openFDA syntax:* `device.device_report_product_code:FRN+AND+date_received:[20211203+TO+20261203]+AND+mdr_text.text:<term>` | Do NOT mix insulin (`LZG`/`OZP`), enteral (`KNT`/`PIZ`), or PCA (`MEA`) devices into the core F2 sample without a stated, justified transferable mechanism. |
| **Module 3 — Task PCA-6** | Patient-controlled analgesia (PCA) infusion pumps | **`MEA`** — *Pump, Infusion, PCA* (`21 CFR 880.5725`, Class II, General Hospital Panel HO, OHT3/DHT3C) | `PCA`, `concentration`, `programming`, `proxy`, `family`, `respiratory depression`, `naloxone`, `overdose`, `default`, `barcode`, `double check`<br>*openFDA counts:* `device.device_report_product_code:MEA+AND+date_received:[20211203+TO+20261203]&count=event_type.exact` | Do NOT fabricate report numbers or treat openFDA JSON as a "second independent database" (it mirrors MAUDE MDRs). |

---

## 3. Authoritative Databases & Sources (Brief Section 12)
Both F2 and PCA-6 query **MAUDE** + **at least one other Section 12 database**, plus the mandatory F2/PCA-6 items below:

- [x] **S1 / S2:** FDA MAUDE Adverse Event Reports & Limitations (`https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/search.cfm`) — primary database; open full individual records (`Event Description` + `Manufacturer Narrative`); NEVER cite snippet summaries.
- [x] **S10:** openFDA Device Event API (`https://api.fda.gov/device/event.json`) — programmatic MDR discovery (`FRN`/`MEA`) and mandatory event-type counts (`MEA`: Death, Injury, Malfunction, Other). Explicitly documented as the **same MDR dataset** as S1, NOT an independent corroborating source.
- [x] **S14 / S15:** FDA Product Classification (`https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm`) & Total Product Life Cycle (TPLC) — confirmed `FRN` and `MEA` (`21 CFR 880.5725`, Class II).
- [x] **S3 / S4:** FDA Medical Device Recall Search (`https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm`) & Early Alerts / openFDA Device Recall API (`https://api.fda.gov/device/recall.json`) — distinguish *correction* vs *removal*, and classify Class I/II/III.
- [x] **S5:** UK MHRA Device Alerts & Field Safety Notices (`https://www.gov.uk/drug-device-alerts`) — independent regulatory jurisdiction outside the US FDA.
- [ ] **S16 / S17 / S18 / S20:** SFDA NCMDR Warnings (`https://www.sfda.gov.sa`), TGA DAEN, Health Canada Medical Device Incidents, ICIJ Database — queried for PCA-6/SFDA reporting verification and cross-jurisdiction recalls as needed.
- [x] **S7 / S8 / S12 / S13 / S21 / S22:** FDA HFE Guidance (Feb 2016, *Applying Human Factors and Usability Engineering to Medical Devices*), FDA *Infusion Pumps Total Product Life Cycle* Guidance (Dec 2014), Ivenix LVP software correction (`S12`), BD Alaris use-instructions correction (`S13`), ISMP Canada (`S21`), Joint Commission Sentinel Event Alert 49 (`S22`), plus **at least one real manufacturer volumetric pump IFU** (exact model, SW applicability, document ID, revision, section numbers).

---

## 4. Exact Date Window & Fallback Rule (Brief F2.1 & p. 17)
- **Primary Search Window:** Five (5) calendar years ending on the search execution date: **`2021-12-03` to `2026-12-03`** (`date_received:[20211203 TO 20261203]`; note openFDA MDR index last updated `2026-11-25`).
- **Date Field Rule:** Filter using **FDA Received Date** (`date_received`) when available; record **Event Date** (`date_of_event`) separately in the Evidence Register (mark missing event dates explicitly as `Unknown`—never guess).
- **Empty/Low-Hit Extension Rule:** If a mandatory category yields 0 or insufficient records in the 5-year window, log the 0-hit or low-hit search in `Search_Log` (`Shared_02` / `Shared_03`) first, state the exact reason, and extend the window explicitly (e.g., to 10 years, `2016-12-03 to 2026-12-03`) with documented justification. **NEVER invent a record to satisfy a quota.**
- **Null Searches Rule (F2.1):** Every search returning **0 results** MUST be recorded in `Search_Log` with its exact database, filter, query string, date window, and `Raw Hits = 0`.

---

## 5. Inclusion Criteria, Exclusion Criteria & Deduplication Rules

### Inclusion Criteria
1. Real, publicly retrievable record with verified identifier (`MDR Report Key` / `MW` report no. / FDA Recall `Z-number` or `res_event_number` / MHRA FSN ref / official guidance or IFU document ID & URL) and recorded access date (`2026-12-03`).
2. Full narrative text (`Event Description` AND `Manufacturer Narrative` if present) opened and read in full—never search-result snippets only.
3. Matches target product code (`FRN` for F2; `MEA` for PCA-6) or explicitly tagged cross-jurisdictional / guidance / real volumetric pump IFU scope.
4. Directly informs at least one required mechanism:
   - **F2 (Module 2):** (i) programming / decimal / units / concentration, (ii) alarms / silence / audio / interruption, (iii) battery / power / transport, (iv) setup / door / occlusion / accessories, (v) software or UI recall/FSN.
   - **PCA-6 (Module 3):** concentration error, proxy activation, respiratory depression / opioid monitoring, or SFDA/FDA reporting criteria.

### Exclusion Criteria
1. Search snippets only (without opening full individual record).
2. Duplicate, follow-up, or supplemental MDR referring to the exact same underlying patient/device event without distinct primary info (merged into the primary `E`-ID).
3. Unverifiable third-party blogs or AI-summarized claims lacking a primary regulator/manufacturer identifier.
4. Insulin-pump (`LZG`/`OZP`), enteral-feeding, or PCA (`MEA`) incidents inside the core F2 sample (kept separate unless cross-referenced with explicit transfer justification).

### Mandatory Deduplication Method
1. Index every candidate record by **(a) `mdr_report_key` / `report_number` / Recall `product_res_number` / MHRA FSN ID**, **(b) Manufacturer + Model + `date_of_event` + narrative signature**, and **(c) Recall Event Group (`recall_number` / `event_id`)**: multiple FDA recall Z-numbers for different software lots/serials of the exact same corrective action are merged and counted as **ONE** recall action (`Duplicate / Related-Record Note` lists grouped Z-numbers).
2. If initial + supplemental/follow-up MDRs exist (`report_to_fda` / follow-up text), merge them into **one** `E`-ID row and record secondary report numbers in `Duplicate / Related Note`.
3. Cross-check R1 (`E01–E20`) against R6 (`E21+`) in `Evidence_Register_Shared` before final compilation (`build_all_deliverables.py` automatically checks for duplicate E-IDs).
4. Explicitly state that **openFDA (`api.fda.gov`) queries the exact same MDR dataset as FDA MAUDE**, so an openFDA hit and a MAUDE web hit with the same `mdr_report_key` represent **one** record, not two corroborating sources.

---

## 6. Protocol Freeze Sign-Off (Complete Before Official Submission)
- **Date Protocol Drafted & Ready for Freeze:** `2026-12-03` *(Enter official frozen date once all 4 sign-offs complete)*
- **R1 Lead (Mohamed Badawy):** `Confirmed / 2026-12-03`
- **R6 Co-Lead (Nada Mostafa):** `[Pending R6 confirmation / Date]`
- **R3 Reviewer (Ziad Osama Ismail):** `[Pending R3 review & sign-off / Date]`
- **R2 Reviewer (Rowida Mohamed Reda):** `[Pending R2 review & sign-off / Date]`
