# Logger definition

`H4NA_Logger_SUBUDS.xml` is a **RomRaider Logger** definition for the SH72531 and MPC574xR ECUs, BRZ and GR86 included
(387 ROMs). Log over the OBD port with a J2534 cable (Tactrix OpenPort 2.0 or similar).

## SUBUDS

SUBUDS is a RomRaider logger protocol that reads values straight from the ECU's RAM over CAN, with UDS services these
ECUs allow without a security unlock: it opens a diagnostic session, defines identifiers by memory address, and reads
them back each poll. It works on a **stock ROM, with no reflash**, and doesn't write anything to the ECU.

It needs a RomRaider build with the SUBUDS protocols. They're in a pull request to RomRaider (the
[`subuds-pr` branch of my fork](https://github.com/Jengacat/RomRaider/tree/subuds-pr)) and not yet in a RomRaider
release. **It hasn't been run on a car yet.** If you try it, please [open an issue](../../../issues/new/choose) with
how it went.

## Which protocol do I use?

In RomRaider, load the file under Settings → Logger Definition Location, and pick the protocol under Settings →
Logger Protocol:

| Your ECU | Protocol |
|---|---|
| SH72531: 2013–2020 Impreza, XV / Crosstrek, Forester, Legacy, Outback (EA1…, EB4…, EM2…); 2013–2020 BRZ (ZA1…) | **SH725XX** |
| MPC574xR: 2017–2021 Impreza, XV / Crosstrek, Forester, Legacy (EH3…, XH3…, XS1…, XE1…, XHV…); 2022+ BRZ and GR86 (ZF2…, XF2…, ZSUB…) | **MPC574XR** |
| SH7058: 2011–2016 Impreza, XV / Crosstrek, Forester (EP5…) | not covered: these ECUs answer RomRaider's standard SSM logging |

RomRaider identifies the ECU by its ECU ID and shows the parameters that ROM has, at its own addresses (they differ
between ROMs). [docs/ROM_IDS.md](../docs/ROM_IDS.md) lists each ROM's ECU ID.

## What you can log

Every value is a 4-byte float the ECU's own code uses, in engineering units: the inputs its tables are looked up
with (engine speed, load, temperatures and so on), the outputs it reports for OBD (ignition timing, fuel trims,
commanded lambda and throttle) and its knock values. The first unit of each parameter is the RomRaider definitions'
default (°F, psia / psi, km/h, ft-lb), so RomRaider's live marker on table axes lines up by default; switch units in
the logger as usual.

| ID | Parameter | Units | SH725XX ROMs | MPC574XR ROMs | What it is |
|---|---|---|---|---|---|
| P8 | Engine Speed | rpm | 192 | 195 | Engine speed as the engine control uses it. |
| P2 | Coolant Temperature | F, C | 192 | 195 | Engine coolant temperature. |
| P11 | Intake Air Temperature | F, C | 192 | 189 | Intake air temperature. |
| P12 | Mass Airflow | g/s | 192 | 165 | Measured mass airflow. |
| P18 | MAF Sensor Voltage | V | 45 | — | Mass airflow sensor voltage. |
| H01 | Engine Load | g/rev | 192 | 195 | Engine load: intake air mass per revolution. |
| H02 | Engine Load (Relative) | % | 55 | 36 | Engine load as a percentage. |
| P7 | Manifold Absolute Pressure | psia, kPa, mmHg | 157 | 195 | Intake manifold pressure. |
| P25 | Manifold Relative Pressure | psi, kPa, mmHg | 150 | — | Intake manifold pressure relative to atmospheric. |
| P24 | Barometric Pressure | psia, kPa, mmHg | 192 | 195 | Atmospheric pressure. |
| P9 | Vehicle Speed | km/h, mph | 137 | 165 | Vehicle speed. |
| P30 | Accelerator Pedal Angle | % | 190 | 195 | Accelerator pedal position. |
| P74 | Throttle Opening | % | 188 | 159 | Throttle plate opening. |
| P17 | Battery Voltage | V | 181 | 139 | Battery voltage. |
| P46 | Alternator Duty | % | 131 | 134 | Alternator field duty. |
| P38 | Purge Valve Duty | % | 137 | 159 | Evaporative purge valve duty. |
| P78 | Fuel Rail Pressure | psi, MPa | 55 | 167 | Direct-injection fuel rail pressure. |
| P90 | Knock Learning (IAM) | IAM (0-1), DAM (0-16) | 192 | 189 | Ignition advance multiplier: the learned share of the knock advance that is applied. |
| P10 | Ignition Timing | degrees | 192 | 195 | Ignition timing, as the ECU reports it for OBD (degrees before top dead centre). |
| P3 | Short-Term Fuel Trim | % | 192 | 195 | Closed-loop fuel correction (short-term fuel trim), as reported for OBD. |
| P4 | Long-Term Fuel Trim (Learned Cell) | % | 192 | 195 | A/F learning of the current airflow range (long-term fuel trim), as reported for OBD. |
| E10 | Feedback Knock Correction | degrees | 192 | 189 | Fast knock correction: timing pulled (negative) or returned while knock is detected. |
| E12 | Fine Learning Knock Correction (Applied) | degrees | 55 | 32 | The learned knock correction of the current RPM/load range, as applied (capped and filtered). |
| L07 | Total Knock Correction | degrees | 137 | 157 | Learned knock correction of the current RPM/load range plus the feedback knock correction. |
| H12 | Commanded Lambda | lambda, AFR (gasoline) | 192 | 30 | Commanded air/fuel equivalence ratio (lambda), as reported for OBD. |
| H03 | Engine Oil Temperature | F, C | 137 | 159 | Engine oil temperature. |
| H04 | Ambient Air Temperature | F, C | 130 | — | Ambient air temperature. |
| H05 | Target Idle Speed | rpm | 192 | 189 | Idle speed target. |
| H08 | Torque Reduction Request | % | 120 | 30 | Torque reduction requested from the engine. |
| H09 | Exhaust Temperature (Estimated) | F, C | 15 | 144 | Modelled exhaust temperature. |
| H10 | Port Injection Ratio | % | 55 | — | Share of the fuel delivered by the port injectors. |
| H11 | Front A/F Sensor Current | mA | 54 | — | Front air/fuel sensor current. |
| P13 | Commanded Throttle | % | — | 195 | Commanded throttle actuator position, as reported for OBD. |
| H06 | Battery State of Charge | % | — | 140 | Estimated battery state of charge. |
| H07 | Requested Torque | ft-lb, Nm | — | 134 | Torque requested from the engine. |

Parameters with a standard RomRaider ID (P…, E…, L…) are the same quantity as RomRaider's standard parameter of that
ID; the others have H IDs. A parameter is listed for a ROM only where that ROM's code was read for it, so the count
differs per parameter.

## Trouble codes and learned values

- **Read Codes (DTC tab):** every trouble code the definitions name, read with one UDS request (19 02 FF). Each shows
  as pending or stored. Some maker-specific codes show the code alone.
- **Learning Table Values:** the learned knock correction table (8 × 8 cells on the FB ECUs, 7 × 5 on the BRZ and
  GR86), the A/F learning cells of each airflow range (FB ECUs), and IAM (shown as DAM, 0–1). Rows and columns are
  numbered, not labelled with their RPM and load ranges.

## Status

- Not run on a car yet. The protocol was tested against recorded and modelled ECU replies; every address was read from
  each ROM's own code, and on the SH72531 ROMs the timing, trim and knock addresses were also checked by running the
  ROM's own routines in an emulator.
- That these ECUs answer 19 02 FF the way the trouble-code list expects hasn't been confirmed on a car.
