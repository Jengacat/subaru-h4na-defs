# Changelog

## Unreleased

- **READMEs brought up to date** and laid out like the ones in subaru-dit-defs:
  - Logging needs only the regular RomRaider 1.2.0 or later: SUBUDS is part of it, so no special build is needed.
  - The FastECU protocol for each ECU, which ROMs FastECU corrects the checksum of, and which ones need the checksum tool.
  - New: which ROMs have no definition yet, notes on individual ROMs, and credits.
- **Logger:** clearer parameter descriptions. The parameters and their addresses are unchanged.
- **Release zips:** from the next release, every zip has a folder per ECU, with the checksum tool in `checksum/`.

## v0.1.7.1-beta (2026-12-21)

- **Tables are renamed again: check your favorites.** The same idea is now worded the same way on every platform,
  with the community names where they exist. About 640 names change; table data and addresses do not, so saved ROMs are unaffected.
  - "(TGV Closed)" / "(TGV Open)" maps are "Cruise" / "Non-Cruise" again for base timing, primary open loop fueling,
    knock correction advance, engine load compensation and target throttle. The descriptions say which TGV state it is.
  - One spelling for inputs and gearboxes: ECT, IAT, MAP, RPM, "Atm. Pressure", (MT), (AT), (CVT).
  - Conditions now sit inside the brackets: "Injection Timing Cruise (Low IAM)", "Idle Airflow Base (Warm, TGV Closing,
    CVT)", "Rev Limit Resume (Neutral)", "Transient Fuel MP Rate Accel Gain (ECT) (In Gear)".
  - One name per target: "Idle Speed Target" (was "Target Idle Speed" on the 2022+ BRZ and GR86) and "Fuel Rail Pressure
    Target" (was "Target Fuel Rail Pressure" or "Target Fuel Pressure").
  - More letters are replaced by the condition that selects the table: the fuel cut step delays "(A/C On)", the restore
    delays "(CVT, Cruise Active)", the pedal torque signal "(EyeSight)", the A/F sensor heater "(Cold Start)" /
    "(Warm Start)", cruise control "(Adaptive)".
- **"Top Speed Limit" on the 2013–2020 BRZ is "Accelerator Limit Factor (Vehicle Speed)",** the name the other platforms
  use: it scales the accelerator pedal position down, it does not cut fuel. The B and D copies, which the ECU never
  selects, are removed, and the RPM and reverse tables are added.
- **Intake Cam Duty Oil Temperature Factor on MPC574xR ECUs: check which table you edit.** The plain name has moved. The
  table used once cam control has started now says "(Cam Control Started)"; the table used before that, formerly "B", has
  the plain name. This matches SH7058 and SH72531.
- **Logger fix: Requested Torque (H07) on MPC574xR ECUs.** The ECU holds this value in Nm, but the logger showed the
  number as ft-lb, about 36% too high, and the Nm option was too high by the same factor. Both units are now right.
  Logs already taken: a value logged as ft-lb is Nm.
- **Logger: Requested Torque on SH72531 and 2013–2020 BRZ, and Requested Torque Ratio (H83) on the 2013–2020 BRZ:** the
  inputs of the target throttle tables, so those tables can show the live cell.
- **Logger: Gear (Calculated)** on 19 more 2013–2020 BRZ ROMs, and the radiator fan values on one more.

## v0.1.7-beta (2026-12-16)

- **Many tables are renamed: check your favorites.** Table names now say what selects each table, instead of letters
  or placeholders such as "A / B", "Mode Flag" or "Unused". About 890 names change across the platforms. The table
  data and addresses are unchanged, so saved ROMs are unaffected, but RomRaider favorites and comparisons by name will
  show the new names. Examples:
  - sets chosen by the TGVs, the A/C relay, gear, neutral, throttle or coolant say so: "(TGV Closed)", "(A/C On)",
    "(In Gear, Throttle Open)", "(Warm)", "(Restart)", "(Stop-Start Restart, Late)";
  - "Cruise" / "Non-Cruise" keep their usual names; their descriptions say they are the TGV-closed and TGV-open maps;
  - terms that are added together have names for their role, such as the after-start enrichment "Ratio Term" and
    "Step Term";
  - SI-Drive mode 4 is "Sport Sharp".
- **New tables on every platform:**
  - deceleration fuel cut: the cylinder-by-cylinder cut and restore steps by gear and rpm, the hot-catalyst hold and the
    fuel-return timing retard;
  - the tip-out torque ramp (torque follower): ceiling, ramp rates and transition, with the A/C-on and torque monitor
    copies;
  - the tip-in torque ramp;
  - idle airflow: dashpot, coast-down, feedback, damping and stall prevention terms;
  - the catalyst and exhaust temperature models (SH7058, SH72531 and 2013–2020 BRZ);
  - the engine torque model (MPC574xR, 2022+ BRZ and GR86).

  Definitions grow by about 30 entries per ROM on average (80 on the BRZ and GR86).
- **Tables removed:** about 57 tables the ECU never selects, such as the unused target throttle blend, idle states that
  are never set, and on the 2022+ BRZ and GR86 the TGV and EGR maps (the FA20D and FA24D have neither).
- **Fix:** on 91 SH72531 ROMs, "Fuel Cut Cylinder Step Delay Gear 6 B" was on the wrong table; the fuel cut step
  tables are now placed from the code on every ROM.
- **ECU ID in every definition:** the RomRaider and EcuFlash files now carry each ROM's ECU ID (the ID the ECU reports
  to a logger), which was left blank before.

## v0.1.6-beta (2026-12-14)

- **Logger: much more to log.** The SH725XX protocol goes from 32 to 84 parameters and MPC574XR from 30 to 91, with
  values standard SSM logging doesn't show:
  - fuel: A/F sensor lambda, injector pulse width and latency, pulse width per cylinder (SH72531 and 2013–2020 BRZ),
    the direct-injection pulses and their count (MPC574xR, 2022+ BRZ and GR86), injected quantity, target rail
    pressure and its error;
  - cams: actual, target and error per cam and bank;
  - gear, misfire counts per cylinder, TGV positions (right and left where there are two sensors), EGR, throttle
    plate angle, manifold vacuum, and the OBD extras (catalyst temperature, commanded EGR, relative pedal);
  - clutch, brake, stop light, neutral and A/C switches; the radiator fan stage and fan command;
  - calculated parameters for total injection time and injector duty cycle.

  Every parameter of v0.1.5-beta is unchanged, at the same addresses.
- **Live values in the editor:** table axes such as gear, A/F, lambda, cam error, TGV position, injected quantity,
  injector pulse width, manifold vacuum and rail pressure error are tagged with their logger parameter, so RomRaider
  marks the live value on those tables while you log.
- **Unit fix:** the "Injector Pulse Width" axis of Low Pulse Width Fuel Injector Compensation is in microseconds
  (300–650), not milliseconds; the label is corrected. The values are unchanged.
- **ROM list:** `docs/ROM_IDS.md` now gives the ECU ID of the 38 SH7058 ROMs added in v0.1.5-beta.

## v0.1.5-beta (2026-12-10)

- **107 more ROMs (555 in all):** stock reads shared on the RomRaider forum, plus a second set of 2013–2020 BRZ ROMs:
  38 SH7058 (Impreza, XV / Crosstrek, Forester), 30 SH72531 (Impreza, XV / Crosstrek, Forester, Legacy, Outback),
  37 2013–2020 BRZ and 2 MPC574xR. ROMs whose model and year aren't known are listed as such.
- **Logger:** the SUBUDS logger covers 69 more of them (387 ROMs).
- **2013–2020 BRZ:** more tables named, among them idle timing, the closed loop target and open-loop conditions, cam duty
  correction, cranking and start presets, tip-in pulse, speed limits and per-cylinder corrections. The fixed limits in
  the program (engine load cap, A/F correction limits) are now listed as single values.
- **SH7058 placement fixes:** a few tables had the name of their neighbour, which is a different kind of table. Names
  now go only to tables of the same kind: the after-start multiplier in EP5Q200U, the rear O2 heater set in the
  EP5D ROMs (2011 Forester), the cold start retard set, and the idle airflow after-start set in EP5GD00A.

## v0.1.4-beta (2026-12-08)

- **Checksum in RomRaider, corrected docs:** the docs said RomRaider doesn't correct the SH7058 and MPC574xR
  checksums. It does: those files carry RomRaider's own Checksum Fix, and an edit saved in RomRaider verifies with
  `checksum.py` on every platform. No definition changed.

## v0.1.3-beta (2026-12-08)

- **EcuFlash and the 2013–2020 BRZ:** EcuFlash reads and flashes this ECU, so the docs list it with the SH7058 as an
  EcuFlash ECU, and the BRZ EcuFlash files now name EcuFlash's BRZ flash method (`subarubrz`).

## v0.1.2-beta (2026-12-08)

- **Use a tool that can read and flash your ECU:** the docs now steer EcuFlash users to RomRaider and FastECU for the
  SH72531 and MPC574xR ECUs (BRZ and GR86 included), which EcuFlash can't read or flash. The EcuFlash-format files stay,
  for FastECU and for EcuFlash on SH7058 ROMs.
- **`ef_view.py` removed:** it made padded copies of MPC574xR ROMs so EcuFlash could open them, an extra step that was
  easy to get wrong. Edit those ROMs in RomRaider or FastECU at their own size.

## v0.1.1-beta (2026-12-07)

- **Readable numbers in RomRaider:** values too wide for RomRaider's default cell (shown as "1200…") now fit. Engine
  speeds and fuel rail pressure in psi show whole numbers; other tables drop decimals only where their values need the
  room. The values themselves are unchanged, in RomRaider and EcuFlash.
- **Axis names:** an axis no longer repeats its unit ("Engine Load (%) (%)" is now "Engine Load (%)"), and the
  manifold pressure axes labelled "x100 mmHg" are now "Manifold Pressure", since they show psia by default.

## v0.1.0-beta (2026-12-07)

First release.

- **Definitions** for 448 ROMs, RomRaider and EcuFlash, on five ECU platforms: SH7058 (2011–2016 Impreza, XV /
  Crosstrek, Forester), SH72531 (2013–2020 Impreza, XV / Crosstrek, Forester, Legacy, Outback), MPC574xR (2017–2021
  Impreza, XV / Crosstrek, Forester, Legacy), the 2013–2020 BRZ and the 2022+ BRZ / GR86.
- **Imperial and metric units:** the RomRaider files carry both (°F, psi and ft-lb by default; °C, kPa, Nm and mph in
  each table's View menu), and EcuFlash comes in an Imperial and a Metric set.
- **Logger definition** `logger/H4NA_Logger_SUBUDS.xml` for the SH72531 and MPC574xR ECUs (318 ROMs), over
  SUBUDS: parameters, trouble codes and learned values on a stock ROM.
- **Tools:** `checksum.py` for every supported ROM size, `ef_view.py` for MPC574xR ROMs in EcuFlash, and the SH72531
  checksum module for RomRaider.
