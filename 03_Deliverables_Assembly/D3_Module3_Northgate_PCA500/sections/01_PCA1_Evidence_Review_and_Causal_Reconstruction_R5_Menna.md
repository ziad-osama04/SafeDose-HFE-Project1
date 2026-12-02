## Task PCA-1: Evidence Review and Causal Reconstruction (Lead: R5 Menna Atef | Reviewer: R4 Aya)

- **Editable CSV Source:** `D5_Editable_Registers/csv_sources/M3_01_PCA1_Morphine_and_Chain_R5_Menna.csv`
- **Timeline Diagram:** `D6/Workflow_and_Boundary_Diagrams/M3_PCA1_AnnotatedTimeline_R5_Menna.mmd`

### PCA-1.1 Morphine Delivery Arithmetic (`X1`, `X2`, `X4`, `X6`)
- **Prescription (`X1`):** `1 mg/mL` standard; loading `2 mg`; demand `1 mg`; lockout `8 min`; 4-hr limit `20 mg`.
- **Installed Syringe (`X1`, `X6`):** `5 mg/mL` (30 mL).
- **Exact Arithmetic (`X4`):**
  - Loading dose (`18:25:10`): `2.00 mL` = `2.0 mg` calculated by pump vs **`10.0 mg` actual** (`5x`).
  - Patient demands (`18:25–21:00`): `6` delivered (`1.00 mL` each) = `6.0 mg` calculated vs **`30.0 mg` actual**.
  - Proxy daughter demands (`21:05–21:50`): `3` delivered (`1.00 mL` each) = `3.0 mg` calculated vs **`15.0 mg` actual**.
  - **Total (`18:25–23:10`, `11.00 mL`):** **`11.0 mg` pump-calculated** (below `20 mg` 4-hr limit!) vs **`55.0 mg` actual morphine delivered**!
- [TODO: R5 Menna — Verify & format comparison table and clinical commentary.]

### PCA-1.2 ISO 14971 Causal Chain & Axioms 1 & 3 Classification
- [TODO: Write full chain `Initiating Event(s) -> Hazard -> Hazardous Situation -> Harm` tagging every element as `Device Fault (None)`, `Use Error (Design-Induced)`, or `Neither / Systemic Condition`.]

### PCA-1.3 Annotated Timeline Figure (Stopping Points & Failed Barriers)
- [TODO: Embed figure from `M3_PCA1_AnnotatedTimeline_R5_Menna.mmd` marking `18:10`, `18:21`, `18:24`, `21:05`, `21:15–21:20`, `22:30`.]

### PCA-1.4 Exhibit Inconsistencies & Questionable Statements (`>=4` Required)
| Conflict ID | Conflicting Exhibits | Statement A | Statement B | Accepted Version & Forensic Reason |
|---|---|---|---|---|
| `CONF-01` | [TODO e.g., X10 vs X4/X5/X7] | | | |
| `CONF-02` | [TODO e.g., X9 "independent" vs X3-b/X5] | | | |
| `CONF-03` | [TODO e.g., X3-a vs X4 1.6s] | | | |
| `CONF-04` | [TODO e.g., X3-c vs X3-e/X5] | | | |

### PCA-1.5 Evidence Handling Commentary (`X8` Return to Service)
- [TODO: Analyse what physical/digital evidence was lost at 09:30–10:15 (`X8`, compare `X12` F-4) and what preservation protocol was required.]
