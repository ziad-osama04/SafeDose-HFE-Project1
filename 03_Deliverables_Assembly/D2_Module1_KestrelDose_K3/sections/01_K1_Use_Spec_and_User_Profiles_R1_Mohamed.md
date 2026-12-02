## Task K1: Use Specification and User Profiles (Lead: R1 Mohamed Badawy | Reviewer: R3 Ziad)

> **Evidence Note:** All K3 device claims below are `DOC` (Dossier D1–D8 & Document 2 K3 IFU Rev C) unless tagged `EXT` or `ASM`.

### K1.1 Lifecycle User Groups (Minimum 8 Required)
| Group ID | User Group | Lifecycle Tasks Performed | Capabilities & Limitations (Principle 3) | Preferences (Principle 4) | Source (`DOC`/`ASM`) |
|---|---|---|---|---|---|
| `UG-01` | Adult T1D Users (18–64) | [TODO] | [TODO] | [TODO] | [TODO] |
| `UG-02` | Adolescent T1D Users (14–17) | [TODO] | [TODO] | [TODO] | [TODO] |
| `UG-03` | Children Aged 7–13 | [TODO] | [TODO] | [TODO] | [TODO] |
| `UG-04` | Parents & Caregivers (Follow/Pump) | [TODO] | [TODO] | [TODO] | [TODO] |
| `UG-05` | School Staff / School Nurses | [TODO] | [TODO] | [TODO] | [TODO] |
| `UG-06` | Older Adults (65+, 9% in D8) | [TODO] | [TODO] | [TODO] | [TODO] |
| `UG-07` | Prescribing Clinicians (Kestrel Clinic Portal) | [TODO] | [TODO] | [TODO] | [TODO] |
| `UG-08` | Certified Trainers / Pharmacists / Suppliers | [TODO] | [TODO] | [TODO] | [TODO] |
| `UG-09` | Customer & Technical Support Staff | [TODO] | [TODO] | [TODO] | [TODO] |

### K1.2 Use Environments & Device Demands (Minimum 6 Required — Principle 6)
| Env ID | Use Environment | Physical / Cognitive / Environmental Demands on K3 | Relevant K3 Features & Risks (Cite IFU §) |
|---|---|---|---|
| `ENV-01` | Sleep at home | [TODO] | [TODO] |
| `ENV-02` | School (child 7–13 + school staff) | [TODO] | [TODO] |
| `ENV-03` | Sport, contact play & swimming | [TODO] | [TODO] |
| `ENV-04` | Driving | [TODO] | [TODO] |
| `ENV-05` | Air travel across time zones | [TODO] | [TODO] |
| `ENV-06` | Hospital admission / X-ray / CT / MRI | [TODO] | [TODO] |

### K1.3 System-Boundary Diagram & Integration Tasks (5 Components)
- **Diagram File:** See `D6_Diagrams_Prototype_and_Evaluation/Workflow_and_Boundary_Diagrams/M1_K1_SystemBoundary_R1_Mohamed.mmd`
- [TODO: R1 Mohamed — Embed diagram/export and list every data/physical interface and user integration task: pairing phone/sensor, granting Critical Alerts/DND/battery-opt, setting display units, accepting "7 changes" from clinic portal, Fill Tubing disconnect.]

### K1.4 Critique of Formative Study `FUS-K3-02` (Dossier D5 vs. Principle 1 & Worked Example 0.1)
- [TODO: R1 Mohamed — Critique participant sampling bias (8 Ambassador adults + 2 CDEs; 0 children/caregivers/older adults), idealized lab (quiet 500 lux, company phone w/ Critical Alerts ON), incomplete task coverage, and improper dismissal of 2/10 Fill Tubing close calls.]

### K1.5 Specification of Replacement Formative Study
| Study Element | Replacement Specification (`ASM`) |
|---|---|
| Target User Groups & Sample Sizes | [TODO: include adults, adolescents, 7–13 caregiver pairs, older adults 65+, clinicians on portal] |
| Simulated Environments & Conditions | [TODO: dim light, background noise, wet/gloved fingers, personal iOS/Android w/ battery opt & DND] |
| Critical Tasks Tested | [TODO: set change + Fill Tubing, pump & remote bolus w/ 60s timeout, Auto Mode exit overnight, portal unit sync] |
| Close-Call Handling Rule | [TODO: classify as design-induced use error triggers; require root UI revision, never dismiss] |
