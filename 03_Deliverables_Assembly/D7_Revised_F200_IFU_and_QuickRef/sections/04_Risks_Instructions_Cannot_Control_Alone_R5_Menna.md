# Risks That Revised F200 Instructions Cannot Adequately Control Alone (`F5.7`)

Instructions, warnings, the Quick Reference and training are **ISO 14971 Level 3** (information for safety, staircase steps 1–3). They cannot by themselves satisfy the R0 v1.1 severity override (S ≥ 9 needs L1 or L2). Five risks remain that text cannot control; each is tied to the design control that does the real work.

| # | Risk | Why instructions alone fail | Design control that must carry it |
|---|---|---|---|
| 1 | **Values carried across NEW CASE** (previous rate, unit, concentration) | A step "check the old values" competes with workload and interruptions; people accept what is on screen. The error needs no knowledge gap, only a missed glance. | **C1** (L1) clear all at NEW CASE; **C2** (L1) unit-first, no silent conversion |
| 2 | **Adjacent equal START/STOP keys (negative transfer)** | Users operate other pumps with different key layouts; a warning cannot overwrite habit under stress or with gloves. | **C5** (L2) different shape/size/position, START hold and only on Review/Stopped |
| 3 | **Demo looks like Live** (silent mimicry) | A sentence in the IFU does not make a 10-px `d` visible across a room; the error is perceptual. | **C3** (L1) Demo cannot deliver, amber layout, START blocked; **C11** banner |
| 4 | **Persistent Audio Off** under alarm fatigue | Staff silence nuisance alarms because they are rational under load; "do not leave audio off" is ignored when the off state is hidden and persists across cases. | **C7** (L2) no Audio Off, 2-min silence, re-arm |
| 5 | **Entry timeout and interruptions** (30-second interruptions are normal) | Telling users "do not be interrupted" is impossible on a ward. | **C8** (L2) draft kept; **C4** (L2) full Review catches stale draft |

**Also not controllable by text:** unit and concentration *selection* errors on the first entry (needs **C4** full review and the label check), and **overlooked low battery** (needs **C10** runtime range).

**Conclusion.** The revised IFU Sections A and B and the Quick Reference are useful and necessary (they teach the new behaviours, and they document residual risk), but each S ≥ 9 hazard above is controlled by L1/L2 design in F5, not by the text. If a control were removed from the design, the instruction could not replace it. Effectiveness of the instructions themselves is checked in F6 (T1–T6 use the revised IFU in the redesign condition).
