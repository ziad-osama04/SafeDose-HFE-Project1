# SP.1 Shared Search Protocol (Tasks F2 & PCA-6) — Freeze Before Searching

**Document ID:** `SP1_Shared_Search_Protocol_v1.0`  
**Co-Leads:** R1 — Mohamed Badawy (`91240644`) & R6 — Nada Mostafa (`91240813`)  
**Required Peer Reviewers:** R3 — Ziad Osama Ismail (`91240310`) & R2 — Rowida Mohamed Reda (`91240303`)  
**Status:** DRAFT — Must be completed, reviewed, and marked **FROZEN [YYYY-MM-DD]** before ANY F2 or PCA-6 database queries are logged as official evidence (Brief Sec. 3.2 item 5, F2.1, PCA-6.1).

---

## 1. Purpose & Cross-Module Deduplication Mandate
Per Brief Section 3.2(5), Tasks **F2** (FormaFlow F200 infusion pump, Module 2) and **PCA-6** (Northgate PCA-500 pump, Module 3) share **one search protocol**, **one search log**, and **one evidence register** (`D5_Editable_Registers/csv_sources/Shared_02..05_*.csv` (compiled into `SafeDose_Shared_Search_Log_and_Evidence_Register.xlsx`)). Evidence IDs run continuously from **`E01` onward** without gaps or duplicate incidents across modules.

---

## 2. Search Scope & Product-Code Boundaries

| Module / Task | Target Device Class | FDA Product Code (Confirm in S14) | Core Search Concepts | Strict Exclusion Guardrail |
|---|---|---|---|---|
| **Module 2 — Task F2** | Large-volume / volumetric adult inpatient infusion pumps | **`FRN`** (verify exact class & regulation no. in S14; expand only if justified) | `infusion pump`, `volumetric pump`, `rate`, `programming`, `decimal`, `unit`, `concentration`, `alarm`, `silence`, `occlusion`, `battery`, `interruption`, `administration set` | Do NOT mix insulin, enteral, or PCA devices into the core F2 sample without a stated, justified transferable mechanism. |
| **Module 3 — Task PCA-6** | Patient-controlled analgesia (PCA) infusion pumps | **`MEA`** (confirm in S14) | `PCA`, `concentration`, `programming`, `proxy`, `family`, `respiratory depression`, `naloxone`, `overdose`, `default`, `barcode`, `double check` | Do NOT fabricate report numbers or use openFDA JSON as a "second independent database" (it mirrors MAUDE MDRs). |

---

## 3. Authoritative Databases & Sources (Brief Section 12)
Mark which sources each lead will query (minimum required = **MAUDE** + **at least one other Section 12 database** for both F2 and PCA-6, plus **openFDA API** mandatory for PCA-6 counts, plus **FDA/MHRA recalls** & **guidance/IFUs** for F2):

- [ ] **S1 / S2:** FDA MAUDE Adverse Event Reports & Limitations (primary database; open full individual records—NEVER cite snippet summaries!)
- [ ] **S10:** openFDA Device Event API (`https://api.fda.gov/device/event.json`) — counts by `event_type.exact` (`MEA`) & record discovery (`FRN`/`MEA`)
- [ ] **S14 / S15:** FDA Product Classification (`FRN`, `MEA`) & Total Product Life Cycle (TPLC)
- [ ] **S3 / S4:** FDA Medical Device Recall Search & Early Alerts (distinguish *correction* vs *removal*)
- [ ] **S5:** UK MHRA Device Alerts & Field Safety Notices (independent jurisdiction)
- [ ] **S16 / S17 / S18 / S20:** SFDA NCMDR Warnings, TGA DAEN, Health Canada Medical Device Incidents, ICIJ Database
- [ ] **S7 / S8 / S12 / S13 / S21 / S22:** FDA HFE Guidance, FDA Infusion Pumps TPLC Guidance, Ivenix & BD Alaris corrections, ISMP Canada, Joint Commission Sentinel Event Alert 49, plus at least one **real manufacturer volumetric pump IFU** (exact model, SW revision, document ID, section numbers).

---

## 4. Exact Date Window & Fallback Rule (Brief F2.1 & p. 17)
- **Primary Search Window:** Five (5) calendar years ending on the exact freeze/search date: **[YYYY-MM-DD minus 5 years] to [YYYY-MM-DD]**.
- **Date Field Rule:** Filter using **FDA Received Date** (`date_received`) when available; record **Event Date** (`date_of_event`) separately in the Evidence Register (mark missing dates explicitly as `Unknown`—never guess).
- **Empty/Low-Hit Extension Rule:** If a mandatory category yields insufficient records in the 5-year window, log the 0-hit or low-hit search in `Search_Log` first, document the reason, and extend the window explicitly (e.g., to 10 years, the full live MAUDE rolling window) with justification. **NEVER invent a record to satisfy a quota.**
- **Null Searches Rule (F2.1):** Every search returning **0 results** MUST be recorded in `Search_Log` alongside productive searches.

---

## 5. Inclusion Criteria, Exclusion Criteria & Deduplication Rules

### Inclusion Criteria
1. Real, publicly retrievable record with verified identifier (`MDR Report Key` / `MW` report no. / Recall ID / FSN ref / PubMed/DOI / official PDF URL) and recorded access date.
2. Full narrative text (`Event Description` AND `Manufacturer Narrative` if present) opened and read.
3. Matches target product code (`FRN` for F2; `MEA` for PCA-6) or justified transferable infusion mechanism (explicitly tagged).
4. Relevant to at least one mechanism required by F2 (programming/units, alarms/interruption, battery/power, setup/accessories, SW/UI recall) or PCA-6 (concentration error, proxy activation, respiratory depression/monitoring).

### Exclusion Criteria
1. Search snippets only (without opening full individual record).
2. Duplicate, follow-up, or supplement report referring to the exact same underlying patient/device event without new unique information (merged under primary `E`-ID).
3. Unverifiable third-party blog summaries lacking primary database identifier.
4. Pediatric/home-insulin/enteral records in F2 core sample (unless separately flagged as cross-module/transferable).

### Mandatory Deduplication Method
1. Sort and index every candidate record by **(a) MDR Report Number / Recall Number / FSN ID**, **(b) Manufacturer + Model + Event Date + Narrative signature**, and **(c) Recall Group / Z-number** (multiple FDA recall rows for different lots/serials of the same software action count as **ONE** recall action).
2. If follow-up reports exist (`initial` + `supplemental`/`follow-up`), merge them into **one** `E`-ID row and record the secondary report numbers in `Duplicate / Related-Record Note`.
3. Cross-check between R1 (F2) and R6 (PCA-6) in `Evidence_Register_Shared` before assigning `E01+` IDs so no physical incident is double-counted across Modules 2 and 3.
4. Note explicitly that **openFDA (`api.fda.gov`) queries the exact same MDR dataset as MAUDE**, so an openFDA hit and a MAUDE web hit with the same MDR Report Key are **one record**, not two corroborating sources.

---

## 6. Protocol Freeze Sign-Off (Complete Before Any Official Search)
- **Date Protocol Frozen:** `[YYYY-MM-DD]` *(Enter on Team Info sheet once signed)*
- **R1 Lead (Mohamed Badawy):** `[Confirmed / Date]`
- **R6 Co-Lead (Nada Mostafa):** `[Confirmed / Date]`
- **R3 Reviewer (Ziad Osama Ismail):** `[Reviewed / Date]`
- **R2 Reviewer (Rowida Mohamed Reda):** `[Reviewed / Date]`
