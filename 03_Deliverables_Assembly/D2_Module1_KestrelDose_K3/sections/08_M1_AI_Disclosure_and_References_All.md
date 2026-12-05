## Module 1 Appendix Notes: AI-Use Disclosure & References

### Mandatory AI-Use Disclosure Paragraph (Brief §15)
> **AI-Use Disclosure Statement:**  
> During the preparation of this report, team members used Claude (Anthropic) strictly within the bounds of Section 15 of the project brief: to check arithmetic and unit conversions against the team's own files, to check grammar and the layout of tables, to convert document formats, to compare the text of one section with another for consistency, and to point to publicly accessible technical references that team members then opened and read themselves on the official FDA, SFDA, AHRQ and Joint Commission pages. In Module 1, R6 used it to check the K6 re-estimation arithmetic (TE-K1 baseline and controlled values) against the K4 inputs and to compare the K6, K7 and Module 2 recommendations for consistency. R3 (Ziad Osama Ismail) used Antigravity (Gemini) for CSV schema/consistency checks, cross-file Check (b) audits, and R0 PDF formatting; all 16 K3 hazard chains, D7/D8 quantitative calculations, external citations, and peer reviews were verified personally by R3. No AI tool generated hazard lists, risk scores, probability estimates, exhibit critiques, user interviews, participant observations or database report identifiers. Every score, causal chain, MAUDE or openFDA record, usability observation and engineering judgment in this submission is the team's own and was checked by the member who owns it. Values labelled PROJECTED or ASM are teaching-data assumptions and are not measured results.

### References
- Course project brief: *HFE Team Project 1 v2.0*, Sections 5–6, 15.
- Document 2: KestrelDose K3 Instructions for Use, `IFU-K3-EN Rev C`.
- Course notes, Chapters 0–1 (eight design principles; safety-control hierarchy).
- *R0 Risk Management Plan v1.1* (signed), `D1/R0_Risk_Management_Plan_v1.1_SIGNED.pdf`.
- ISO 14971:2019, *Medical devices — Application of risk management to medical devices*.
- External sources cited in K3 (`03_K3 §K3.1`; note `04_K4` uses `DOC` Brief §5.8/§6 inputs only with no additional external database IDs, and M1 AID recalls stay strictly inside M1 per `SP.1 §1`, separate from M2/M3 `E01–E44`):
  - **Sherr JL et al. (2022),** *"Automated Insulin Delivery: Benefits, Challenges, and Recommendations," Diabetes Care* 45(12):3058–3074 (`PMID: 36202061`, `DOI: 10.2337/dci22-0018`) — cited in `K3` (`HC-02`, `HC-08`, `HC-15`).
  - **Heinemann L et al. (2015),** *"Insulin Pump Risks and Benefits: A Clinical Appraisal of Pump Safety Standards, Adverse Event Reporting, and Research Needs," Diabetes Care* 38(4):716–722 (`PMID: 25784563`, `DOI: 10.2337/dc15-0168`) — cited in `K3` (`§K3.4` under-reporting factor, `HC-03`, `HC-08`).
  - **U.S. FDA Safety Communication (`2025-02-05`):** *"FDA Alerts Patients to Potential to Miss Critical Safety Alerts Due to Phone Settings When Using Smartphone-Compatible Diabetes Devices"* — cited in `K3` (`HC-05`).
  - **U.S. FDA Class I Recall `Z-1609-2024` (`RES 94312`, initiated `2024-03-05`):** *Tandem Diabetes Care `t:connect` iOS App (v2.7+)* — cited in `K3` (`HC-10`; kept strictly inside M1 per `SP.1 §1`, separate from M2/M3 `E01–E44`).
