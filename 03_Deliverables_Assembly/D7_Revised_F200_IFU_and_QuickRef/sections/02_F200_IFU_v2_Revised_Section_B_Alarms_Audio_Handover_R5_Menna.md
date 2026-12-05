# FormaFlow F200 — Revised IFU Section B: Alarms, Audio State & Shift Handover (Version 2.1 | Date: 2026-12-04)

- **Author:** R5 Menna Atef | **Review:** `R4 Aya Emad Abdellatef | R6 Nada Mostafa`
- **Supersedes:** `F200 IFU EN 014 Rev A` Sections 8 & 9 (SW 1.4)
- **Applies to:** redesigned prototype v2.0 (controls C3, C7, C9, C10, C11). Teaching document; values illustrative.

## B.1 State banner
The top line of every screen states what the pump is doing:

| Banner | Meaning |
|---|---|
| Green **DELIVERING** | Fluid is being delivered now |
| Grey **STOPPED - NOT DELIVERING** | No delivery; values kept |
| Grey **UNCONFIRMED DRAFT - NOT DELIVERING** | Entry interrupted; nothing delivered |
| Blue **SETUP - NOT DELIVERING** | Programming |
| Amber **DEMO MODE - NO FLUID IS DELIVERED** | Demo; START disabled |
| Red **ALARM: name** | Alarm; the banner also says whether the pump is delivering |

## B.2 Alarms
| Alarm | Pump action | What you do |
|---|---|---|
| **OCCL** | Stops. No automatic restart | Check line and clamp; clear the blockage; touch CAUSE CLEARED; review values; hold START |
| **AIR** | Stops | Remove air per cleaning section; same restart steps |
| **DOOR** | Stops | Close and latch the door; same restart steps |
| **BAT LOW** | Continues | Connect mains power |
| **BAT END** | Stops | Connect mains power; same restart steps |
| **VTBI END** | Continues at KVO 1.0 mL/h | Decide next step; the banner shows KVO |
| **Power loss** | Stops; no automatic restart | Review values; hold START |

After any alarm that stops delivery, the pump stays **STOPPED** until you review and restart. It never resumes by itself.

## B.3 SILENCE and audio
1. Press **SILENCE** to silence the tone for **2 minutes**. The alarm text stays on screen and the tone **returns** after 2 minutes if the cause remains. **Any new, different alarm overrides an active silence and sounds immediately.**
2. Holding SILENCE does **not** switch audio off. **Audio cannot be switched off.** The strip always shows **AUDIO ON** and the silence countdown.
3. The audio state is reset to ON at every NEW CASE and every power-on.
4. **Warning B-1:** Do not cover or block the loudspeaker. Report ward conditions in which alarms cannot be heard.

## B.4 Demo mode
Demo is shown by an amber banner on every screen. START is disabled and no fluid moves. You leave Demo only through **NEW CASE**. Never connect a patient while the banner is amber.

## B.5 Shift handover
1. On the Running or Stopped screen touch **HANDOVER**.
2. The **one-screen summary** starts with a large line, **DELIVERING** or **NOT DELIVERING** (added in v2.1), then shows: mode, state, rate and unit, concentration, infused / VTBI, audio state, recent events, battery estimate.
3. The outgoing nurse reads the summary **at the bedside** against the container label and the patient.
4. The incoming nurse enters a 4-digit ID and touches **ACKNOWLEDGE**.

## B.6 Battery and transport
1. Touch **BATTERY / TRANSPORT**. The pump shows an **estimated range in hours** at the current rate, not bars. The range is an estimate and changes with load.
2. Before transport: connect mains if the range is under 1 hour; check the door is latched, the line is clamped, there is no air; on arrival check the state banner.
3. **Warning B-2:** the estimate can be wrong when the rate changes or the battery is old.

*Change history:* v2.0 (2026-12-04) replaced Rev A §8–§9: state banner, no Audio Off, 2-min silence, one-screen handover, runtime range. v2.1 (2026-12-04): large DELIVERING / NOT DELIVERING line at the top of the Handover screen (response to simulated F6 critical error E1). v2.1 update (2026-12-05): added explicit rule in `B.3` that any new, different alarm overrides an active silence and sounds immediately (`C7` / `R04`).
