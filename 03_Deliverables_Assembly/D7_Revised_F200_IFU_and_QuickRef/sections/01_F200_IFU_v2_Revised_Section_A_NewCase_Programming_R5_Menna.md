# FormaFlow F200 — Revised IFU Section A: New Case, Units & Programming (Version 2.0 | Date: 2026-12-04)

- **Author:** R5 Menna Atef | **Review:** `[PENDING: R4 Aya and R6 Nada to sign after reading; date ____ ]`
- **Supersedes:** `F200 IFU EN 014 Rev A` Sections 5 & 6 (SW 1.4)
- **Applies to:** redesigned prototype v2.0 (controls C1, C2, C4, C6, C8). Teaching document; all values illustrative.

## A.1 Starting a new case
1. Press **POWER**. After the self-test the screen shows **NEW CASE**.
2. Touch **START NEW CASE**. The pump **clears** the previous rate, unit, concentration, mode and profile. Audio is ON. Nothing from the previous patient is kept.
3. The previous case is shown only as a reference line. It is never applied.
4. NEW CASE is available only when the pump is **not delivering**. If the pump is running, press STOP first.

## A.2 Choose mode, profile and unit
1. Choose **Mode**: **Live** (delivers fluid) or **Demo** (no fluid; amber screen; START disabled).
2. Choose **Profile**: **Basic** or **Library**.
3. Choose the **dose unit**: **mL/h** or **mg/h**. Choose the unit *before* entering the number.
4. Touch **NEXT**. The button is available only when mode, profile and unit are chosen.

## A.3 Enter rate, concentration and VTBI
1. Enter **Rate**. The unit is printed next to the number the whole time.
2. Enter **Concentration** (mg/mL) from the **label on the bag or syringe**. Concentration is required for both units.
3. Enter **VTBI** (mL).
4. If you change the unit, the rate is **cleared** and you must enter it again. The pump never converts a number silently.
5. If you stop touching the screen, the pump gives a warning tone after **15 s**. After **30 s** the values are **kept** and saved as **UNCONFIRMED DRAFT - NOT DELIVERING**. Touch **RESUME ENTRY** to continue. Nothing is lost silently.

## A.4 Review and start
1. Touch **REVIEW**. The screen shows mode, profile, rate with unit, the same dose in **mL/h and mg/h**, the concentration, VTBI and the audio state.
2. **Compare the concentration on the screen with the label on the container.** If they differ, touch **EDIT**.
3. Library limits:
   - **Hard limit** (above 200 mL/h in the teaching library): the pump will not start. Edit the rate.
   - **Soft limit** (above 100 mL/h): choose a **reason code** and enter a **second operator ID** (4 digits).
4. **Hold START for 1 second.** A short press does nothing. In Demo, START is disabled.
5. The banner changes to green **DELIVERING**. The screen shows rate, unit and concentration.

## A.5 Stopping and restarting
- **STOP** works at any time. The banner shows grey **STOPPED - NOT DELIVERING**. Values are kept.
- To restart, press START: the pump shows REVIEW. Check the values and hold START again.

## A.6 Warnings
- **Warning A-1:** Check the unit and the concentration before every start. The pump cannot tell whether the label on the container matches what you entered.
- **Warning A-2:** A new patient always needs **NEW CASE**. Do not reuse a program from another patient.
- **Warning A-3:** Demo mode never delivers fluid. If the banner is amber, no infusion is running.
- **Residual risk:** these instructions do not remove the need for the hardware and software controls listed in `04_Risks_Instructions_Cannot_Control_Alone_R5_Menna.md`.

*Change history:* v2.0 (2026-12-04) replaced Rev A §5–§6: carry-over removed, unit-first entry, full review, hold-to-start, draft kept.
