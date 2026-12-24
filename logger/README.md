# Logger definitions

A file for **RomRaider Logger**, to log your car over the OBD port with a J2534 cable (Tactrix OpenPort 2.0 or similar).
`H4NA_Logger_SUBUDS.xml` covers every SH72531 and MPC574xR ROM this repo supports, BRZ and GR86 included
(387 ROMs).

## Which file do I use?

It works with a stock or tuned ROM; nothing needs patching. Use **RomRaider 1.2.0** or later.

| Your car | Use |
|---|---|
| SH72531 ECU: 2013–2020 Impreza, XV / Crosstrek, Forester, Legacy, Outback (EA1…, EB4…, EM2…); 2013–2020 BRZ (ZA1…) | `H4NA_Logger_SUBUDS.xml`, protocol **SH725XX** |
| MPC574xR ECU: 2017–2021 Impreza, XV / Crosstrek, Forester, Legacy (EH3…, XH3…, XS1…, XE1…, XHV…); 2022+ BRZ and GR86 (ZF2…, XF2…, ZSUB…) | `H4NA_Logger_SUBUDS.xml`, protocol **MPC574XR** |
| SH7058 ECU: 2011–2016 Impreza, XV / Crosstrek, Forester (EP5…) | Not covered: this ECU has no UDS logging. It answers RomRaider's standard SSM logging |

In RomRaider, load the file under Settings → Logger Definition Location, and pick the protocol under Settings → Logger
Protocol. RomRaider logs one protocol at a time.

## What you can log

Every value is one the ECU's own code uses, in engineering units: the inputs its tables are looked up with (engine
speed, load, temperatures and so on), the outputs it reports for OBD (ignition timing, fuel trims, commanded lambda and
throttle), its knock values, and values the OBD and SSM lists don't carry:

* **Torque:** requested torque, and on the 2013–2020 BRZ the requested torque ratio its throttle table is looked up with
* **Fuel:** A/F sensor lambda, injector pulse width and latency, per-cylinder pulse widths (SH72531, 2013–2020 BRZ),
  the direct-injection pulses and their count (MPC574xR, 2022+ BRZ and GR86), injected quantity, and the target rail
  pressure and its error
* **Cams:** actual, target and error for each cam and bank
* **Engine and car:** gear, misfire counts per cylinder, TGV positions (right and left where the ECU has two sensors),
  EGR, throttle plate angle, manifold vacuum
* **Switches and fan:** clutch, brake, stop light, neutral and A/C switches; the radiator fan stage the coolant asks
  for and the fan command
* **Calculated:** total injection time (the sum of the pulses) and injector duty cycle, built by RomRaider from other
  parameters when the ROM has them all

### Parameter IDs

Parameters use RomRaider's standard Logger IDs wherever the value has a standard equivalent: Engine Speed is P8,
Coolant Temperature P2, Mass Airflow P12, Feedback Knock Correction E10, and so on. That lets RomRaider's editor show live
values on table axes and its Dyno and MAF tabs find what they need. Values with no standard equivalent have H IDs.

The RomRaider definitions tag their axes with these IDs. Open the ROM in RomRaider's editor, tick **Overlay Log**, and
start logging: each open table marks the breakpoint the engine is at. Pick the same unit in the logger as the table
shows (the first unit is the default on both).

### Parameters

A parameter is listed for a ROM only where that ROM's code was read for it, so the count differs per parameter.

| ID | Parameter | Units | SH725XX ROMs | MPC574XR ROMs | What it is |
|---|---|---|---|---|---|
| P8 | Engine Speed | rpm | 192 | 195 | Engine speed as the engine control uses it. |
| P2 | Coolant Temperature | F, C | 192 | 195 | Engine coolant temperature. |
| P11 | Intake Air Temperature | F, C | 192 | 195 | Intake air temperature. |
| P12 | Mass Airflow | g/s | 192 | 195 | Measured mass airflow. |
| P18 | MAF Sensor Voltage | V | 45 | — | Mass airflow sensor voltage. |
| H01 | Engine Load | g/rev | 192 | 195 | Engine load: intake air mass per revolution. |
| H02 | Engine Load (Relative) | % | 55 | 36 | Engine load as a percentage. |
| P7 | Manifold Absolute Pressure | psia, kPa, mmHg | 192 | 195 | Intake manifold pressure. |
| P25 | Manifold Relative Pressure | psi, kPa, mmHg | 150 | 27 | Intake manifold pressure relative to atmospheric. |
| P24 | Barometric Pressure | psia, kPa, mmHg | 192 | 195 | Atmospheric pressure. |
| P9 | Vehicle Speed | km/h, mph | 192 | 195 | Vehicle speed. |
| P30 | Accelerator Pedal Angle | % | 190 | 195 | Accelerator pedal position. |
| P74 | Throttle Opening | % | 192 | 195 | Throttle plate opening. |
| P17 | Battery Voltage | V | 192 | 195 | Battery voltage. |
| P46 | Alternator Duty | % | 131 | 134 | Alternator field duty. |
| P38 | Purge Valve Duty | % | 192 | 195 | Evaporative purge valve duty. |
| P78 | Fuel Rail Pressure | psi, MPa | 55 | 167 | Direct-injection fuel rail pressure. |
| P90 | Knock Learning (IAM) | IAM (0-1), DAM (0-16) | 192 | 189 | Ignition advance multiplier: the learned share of the knock advance that is applied. |
| P10 | Ignition Timing | degrees | 192 | 195 | Ignition timing, as the ECU reports it for OBD (degrees before top dead centre). |
| P3 | Short-Term Fuel Trim | % | 192 | 195 | Closed-loop fuel correction (short-term fuel trim), as reported for OBD. |
| P4 | Long-Term Fuel Trim (Learned Cell) | % | 192 | 195 | A/F learning of the current airflow range (long-term fuel trim), as reported for OBD. |
| E10 | Feedback Knock Correction | degrees | 192 | 189 | Fast knock correction: timing pulled (negative) or returned while knock is detected. |
| E12 | Fine Learning Knock Correction (Applied) | degrees | 55 | 32 | The learned knock correction of the current RPM/load range, as applied (capped and filtered). |
| L07 | Total Knock Correction | degrees | 137 | 157 | Learned knock correction of the current RPM/load range plus the feedback knock correction. |
| P13 | Commanded Throttle | % | 192 | 195 | Commanded throttle actuator position, as reported for OBD. |
| H12 | Commanded Lambda | lambda, AFR (gasoline) | 192 | 30 | Commanded air/fuel equivalence ratio (lambda), as reported for OBD. |
| H03 | Engine Oil Temperature | F, C | 192 | 195 | Engine oil temperature. |
| H04 | Ambient Air Temperature | F, C | 192 | 195 | Ambient air temperature. |
| H05 | Target Idle Speed | rpm | 192 | 195 | Idle speed target. |
| H07 | Requested Torque | ft-lb, Nm | 188 | 134 | Torque requested from the engine; the target throttle tables are looked up with it (2013-2020 BRZ: with its ratio, H83). |
| H08 | Torque Reduction Request | % | 120 | 30 | Torque reduction requested from the engine. |
| H09 | Exhaust Temperature (Estimated) | F, C | 15 | 150 | Modelled exhaust temperature. |
| H10 | Port Injection Ratio | % | 55 | — | Share of the fuel delivered by the port injectors. |
| P58 | A/F Sensor #1 | AFR, lambda | 192 | 195 | Front A/F sensor reading: the sensor signal through the sensor scaling table, corrected for atmospheric pressure (1.0 while the sensor is not active). The value the ECU reports for OBD PIDs 24/34. |
| H11 | Front A/F Sensor Current | mA | 192 | 195 | Front air/fuel sensor current. |
| P21 | Fuel Injector Pulse Width | ms, us | 192 | 58 | Fuel injector pulse width: base fuel with trims and compensations, without injector latency. On the 2022+ BRZ / GR86 (MPC574xR, FA24, port and direct injection) this is the port injectors. |
| H37 | Fuel Injector Latency | ms, us | 192 | 58 | Injector latency the ECU adds to the pulse width (from the injector latency table, battery voltage). |
| P48 | Intake Cam Angle | degrees | 105 | — | Intake camshaft (AVCS) advance angle. |
| P82 | Cruise Control Set Speed | km/h, mph | 184 | — | Speed the cruise control is working to. With cruise on it ramps to the set speed; with cruise off it follows vehicle speed. |
| H21 | Throttle Plate Angle | degrees | 116 | 187 | Throttle plate angle. MPC574xR (FB): the angle its Throttle Above Offset is worked out from, with the ECU's fail-safe value (7 or 9 deg) in its place on a throttle sensor fault. |
| H22 | Battery Temperature | F, C | 111 | — | Battery temperature. |
| H23 | Cold Start Timing Retard | degrees | 122 | — | Ignition timing retard applied for catalyst warm-up after a cold start. |
| H36 | Gear (Calculated) | gear | 127 | 187 | Gear the ECU has worked out (0 = neutral), from the transmission or from engine speed over vehicle speed. MPC574xR: the gear its Gear-axis tables (torque limits, cruise) are looked up with. |
| H38 | TGVs Closed | state | 137 | — | Both tumble generator valves closed (1), from the TGV switches or position sensors (under 20 %). The ECU uses the Cruise (TGV Closed) fuel tables while this is 1 and the Non-Cruise (TGV Open) ones otherwise. |
| H39 | TGVs Open | state | 134 | — | Both tumble generator valves open (1): switches, or position sensors at 80 % or over. 0 for both flags while the valves move. |
| H40 | TGV Position Right | % | 48 | — | Right (bank 1, cylinders 1 and 3) TGV position sensor (% open), on ROMs with TGV position sensors. |
| H41 | TGV Position Left | % | 48 | — | Left (bank 2, cylinders 2 and 4) TGV position sensor (% open), on ROMs with TGV position sensors. |
| H44 | Misfire Count Cylinder 1 | count | 192 | 195 | Misfires the ECU has counted on cylinder 1 this driving cycle. Cleared at start-up, and again after the first 200-revolution windows if they held few misfires. |
| H45 | Misfire Count Cylinder 2 | count | 192 | 195 | Misfires the ECU has counted on cylinder 2 this driving cycle. Cleared at start-up, and again after the first 200-revolution windows if they held few misfires. |
| H46 | Misfire Count Cylinder 3 | count | 192 | 195 | Misfires the ECU has counted on cylinder 3 this driving cycle. Cleared at start-up, and again after the first 200-revolution windows if they held few misfires. |
| H47 | Misfire Count Cylinder 4 | count | 192 | 195 | Misfires the ECU has counted on cylinder 4 this driving cycle. Cleared at start-up, and again after the first 200-revolution windows if they held few misfires. |
| H48 | Misfire Count Total | count | 192 | 195 | Misfires the ECU has counted on all cylinders this driving cycle. Cleared at start-up, and again after the first 200-revolution windows if they held few misfires. |
| H63 | A/F Sensor #1 (Filtered) | lambda, AFR | 112 | 144 | The front A/F sensor lambda after the ECU's filter, as its Lambda-axis tables are looked up with. |
| H69 | Fuel Injector Pulse Width (Before Low Pulse Width Compensation) | us, ms | 137 | 28 | Injector pulse width before "Low Pulse Width Fuel Injector Compensation", which is looked up with it (its Injector Pulse Width axis, 300-650 us). P21 is this times that compensation. |
| H70 | Manifold Vacuum | mmHg, kPa, inHg, psi | 179 | 189 | Atmospheric pressure less manifold absolute pressure, as the Manifold Vacuum axis tables (Airflow Adder, purge flow and duty, tip-in) are looked up with it. Positive is vacuum. |
| H76 | Radiator Fan Command | state | 155 | 183 | Radiator fan stage the ECU commands, after the vehicle speed and A/C requests are combined with H65: 0 off, 1 stage 1, 2 stage 2. On MPC574xR ROMs fault and after-run branches also set 3 or 4. |
| H79 | Fuel Injector Pulse Width Cylinder 1 | ms, us | 192 | — | Pulse width the cylinder 1 injector is given, after its per-injector compensation, without latency (H37). |
| H80 | Fuel Injector Pulse Width Cylinder 2 | ms, us | 192 | — | Pulse width the cylinder 2 injector is given, after its per-injector compensation, without latency (H37). |
| H81 | Fuel Injector Pulse Width Cylinder 3 | ms, us | 192 | — | Pulse width the cylinder 3 injector is given, after its per-injector compensation, without latency (H37). |
| H82 | Fuel Injector Pulse Width Cylinder 4 | ms, us | 192 | — | Pulse width the cylinder 4 injector is given, after its per-injector compensation, without latency (H37). |
| H71 | Clutch Switch | state | 70 | 40 | Clutch switch: 1 as soon as the input is on, 0 after it has been off for 74 samples. Manual-transmission calibrations only. |
| H72 | Brake Switch | state | 192 | 193 | Brake switch. |
| H73 | Stop Light Switch | state | 192 | 193 | Stop light switch. The P0504 check compares it with the brake switch (H72). |
| H74 | Neutral Position Switch | state | 192 | 193 | Neutral position (inhibitor) switch input, the one the P0851 / P0852 monitors check. |
| H75 | A/C Switch | state | 192 | 193 | A/C switch: the A/C request input, or a second request the ECU receives. |
| H65 | Radiator Fan Stage (Coolant Request) | stage | 155 | 183 | Radiator fan stage the coolant temperature asks for: 0 off, 1 stage 1, 2 stage 2, with the on/off hysteresis of the Radiator Fan Stage constants. Other requests (vehicle speed, A/C) are combined with it afterwards, so the fan can run when this reads 0. |
| H24 | Intake Cam Angle (Bank 1) | degrees | 190 | 159 | Intake camshaft (AVCS) angle, bank 1, as the cam control uses it. |
| H25 | Intake Cam Angle (Bank 2) | degrees | 191 | 159 | Intake camshaft (AVCS) angle, bank 2, as the cam control uses it. |
| H26 | Intake Cam Target (Bank 1) | degrees | 190 | 159 | Intake camshaft (AVCS) target angle, bank 1. |
| H27 | Intake Cam Target (Bank 2) | degrees | 191 | 159 | Intake camshaft (AVCS) target angle, bank 2. |
| H28 | Exhaust Cam Angle (Bank 1) | degrees | 55 | 159 | Exhaust camshaft (AVCS) angle, bank 1, as the cam control uses it. |
| H29 | Exhaust Cam Angle (Bank 2) | degrees | 55 | 159 | Exhaust camshaft (AVCS) angle, bank 2, as the cam control uses it. |
| H30 | Exhaust Cam Target (Bank 1) | degrees | 55 | 159 | Exhaust camshaft (AVCS) target angle, bank 1. |
| H31 | Exhaust Cam Target (Bank 2) | degrees | 55 | 159 | Exhaust camshaft (AVCS) target angle, bank 2. |
| H32 | Intake Cam Error (Bank 1) | degrees | 190 | 159 | Intake camshaft (AVCS) error, bank 1: target less actual, as the cam control computes it (0 while the control is off). |
| H33 | Intake Cam Error (Bank 2) | degrees | 191 | 159 | Intake camshaft (AVCS) error, bank 2: target less actual, as the cam control computes it (0 while the control is off). |
| H34 | Exhaust Cam Error (Bank 1) | degrees | 55 | 159 | Exhaust camshaft (AVCS) error, bank 1: target less actual, as the cam control computes it (0 while the control is off). |
| H35 | Exhaust Cam Error (Bank 2) | degrees | 55 | 159 | Exhaust camshaft (AVCS) error, bank 2: target less actual, as the cam control computes it (0 while the control is off). |
| P15 | Rear O2 Sensor | V | 192 | 195 | Rear (downstream) oxygen sensor voltage, as reported for OBD. |
| P35 | Fuel Level | % | 192 | 177 | Fuel tank level, as reported for OBD. |
| H13 | Engine Load (Absolute) | % | 192 | 195 | Absolute load value, as reported for OBD: air mass per intake stroke against the engine's displacement. |
| H15 | Throttle Position (Relative) | % | 192 | 195 | Relative throttle position, as reported for OBD. |
| H16 | Throttle Position B | % | 192 | 195 | Second throttle position sensor, as reported for OBD. |
| H17 | Accelerator Pedal Position D | % | 192 | 195 | First accelerator pedal position sensor, as reported for OBD. |
| H18 | Accelerator Pedal Position E | % | 192 | 195 | Second accelerator pedal position sensor, as reported for OBD. |
| H83 | Requested Torque Ratio | ratio | 55 | — | 2013-2020 BRZ: requested torque over Requested Torque Ratio Reference; the target throttle table is looked up with it. |
| H06 | Battery State of Charge | % | — | 140 | Estimated battery state of charge. |
| H42 | TGV Position | % | — | 163 | TGV position (% open), as the TGV-position tables are looked up with. |
| H43 | EGR Rate | % | — | 6 | EGR rate (%), as the EGR-rate tables are looked up with. |
| H49 | Catalyst Temperature | C, F | — | 195 | Catalyst temperature, bank 1 sensor 1, as reported for OBD (an ECU estimate). |
| H50 | Commanded EGR | % | — | 165 | Commanded EGR, as reported for OBD. |
| H51 | EGR Error | % | — | 165 | EGR error, as reported for OBD. |
| H52 | Accelerator Pedal Position (Relative) | % | — | 195 | Relative accelerator pedal position, as reported for OBD. |
| H53 | TGV Open Factor | % | — | 157 | MPC574xR: how far the ECU has moved from its Cruise (TGV Closed) tables to its Non-Cruise (TGV Open) tables (0 % closed, 100 % open). It ramps toward open, and back toward closed while the close request is set. |
| H54 | TGV Close Request | state | — | 157 | MPC574xR: 1 while the ECU wants the TGVs closed. |
| H55 | Base Injection Time | ms, us | — | 131 | MPC574xR direct injection: the injection time for the cycle before it is split into pulses (before the small-pulse correction and the minimum pulse width). Log fuel rail pressure with it: on direct injection, time to fuel mass depends on rail pressure. |
| H56 | Number of Injections (Cylinder 1) | count | — | 137 | MPC574xR: how many pulses cylinder 1 gets this cycle (0-4); the base timing tables are split the same way (Single / Double / Triple / Quadruple Injection). |
| H57 | Injection 1 Pulse Width (Cylinder 1) | ms, us | — | 137 | MPC574xR: final width of pulse 1 for cylinder 1 this cycle, after the small-pulse correction and minimum width (0 when the cycle has fewer pulses). |
| H58 | Injection 2 Pulse Width (Cylinder 1) | ms, us | — | 137 | MPC574xR: final width of pulse 2 for cylinder 1 this cycle, after the small-pulse correction and minimum width (0 when the cycle has fewer pulses). |
| H59 | Injection 3 Pulse Width (Cylinder 1) | ms, us | — | 137 | MPC574xR: final width of pulse 3 for cylinder 1 this cycle, after the small-pulse correction and minimum width (0 when the cycle has fewer pulses). |
| H60 | Injection 4 Pulse Width (Cylinder 1) | ms, us | — | 137 | MPC574xR: final width of pulse 4 for cylinder 1 this cycle, after the small-pulse correction and minimum width (0 when the cycle has fewer pulses). |
| H64 | Injected Fuel Quantity | mg | — | 131 | MPC574xR direct injection: fuel quantity as the Injected-Quantity-axis tables are looked up with. |
| H66 | Direct Injection Pulse Width (Cylinder 1) | ms, us | — | 30 | 2022+ BRZ / GR86: first direct-injection pulse of cylinder 1, without latency (DI fuel mass x DI Injector Scaling x 0.0802 ms/mg). 0 when the cylinder has no direct injection this cycle. |
| H67 | Direct Injection Time incl. Latency (Cylinder 1) | ms, us | — | 30 | 2022+ BRZ / GR86: H66 plus the direct injector latency, the time the driver is given. |
| H68 | Port Injection Pulse Width (Cylinder 1) | ms, us | — | 30 | 2022+ BRZ / GR86: port injector time of cylinder 1 as its driver takes it, without latency. 0 when the cylinder has no port injection this cycle. |
| H77 | Target Fuel Rail Pressure | MPa, bar, psi | — | 103 | Rail pressure the high-pressure pump controller works toward (the target table result, clamped to 0-100 MPa). |
| H78 | Fuel Rail Pressure Error | MPa, bar, psi | — | 103 | H77 less Fuel Rail Pressure (P78), clamped to +-10 MPa: the Pressure Error the Fuel Pump tables are looked up with. |

## Logging with SUBUDS

**SUBUDS** is a logger protocol I added to RomRaider; it's part of RomRaider since **1.2.0**. It reads values straight
from the ECU's memory, so a **stock or tuned ROM** gives you the values standard logging can't reach, with no reflash. It
only uses diagnostic requests the ECU allows without any unlock, and it only reads: it changes nothing in the ROM or in
how the engine runs.

**You need:**

* [RomRaider 1.2.0](https://github.com/RomRaider/RomRaider/releases) or later. If you used a build from my RomRaider fork,
  switch to 1.2.0: it has everything they had.
* `H4NA_Logger_SUBUDS.xml` from this folder. The release has a copy too; this folder always has the latest.
* A J2534 cable.

**To use it:** load the file, choose the logger protocol for your ECU, and connect. The file has one SUBUDS protocol
per ECU, each with its own parameters, so they don't mix:

* **SH725XX**: the SH72531 ECUs, 86 parameters across the ROMs;
* **MPC574XR**: the MPC574xR ECUs, 92 parameters across the ROMs. This ECU takes fewer requests at once, so if
  RomRaider says too many parameters are selected, untick some.

RomRaider identifies your ECU by its ECU ID and shows only the parameters that ROM has, at its own addresses (they
differ from ROM to ROM; [docs/ROM_IDS.md](../docs/ROM_IDS.md) lists each ROM's ECU ID). If your ECU isn't one of the
supported calibrations, no parameters show up; nothing is guessed.

### Trouble codes and learned values over SUBUDS

Not tried on a car yet.

* **Read Codes** (Tools menu) asks the ECU for its trouble codes with one standard UDS request. It works on a stock ROM and
  shows every code the ECU has set, as pending or stored. Some maker-specific codes show the code alone.
* **Learning Table Values** (Tools menu) reads the learned values straight from the ECU's memory:
  * fine learning knock correction, the whole table: 8 × 8 cells (Impreza, XV / Crosstrek, Forester, Legacy, Outback) or
    7 × 5 (BRZ and GR86), in degrees;
  * A/F learning, the cell of each airflow range (not on the BRZ and GR86), in %;
  * IAM (shown as DAM, 0–1).

  Rows and columns are numbered, not labelled with their RPM and load ranges.

## Status and feedback

The file hasn't been run on a car yet. It is loaded with RomRaider's own code, every address was read from each ROM's own
code, and on the SH72531 ROMs (2013–2020 BRZ included) the timing, trim, knock, cam, injection, misfire, requested torque
and radiator fan addresses were also checked by running the ROM's own code in an emulator, but real-world confirmation is
still needed. If a value sits at a constant or reads nonsense, please
[report it](../../../issues/new?template=bug_report.yml), with your car, ROM and file. If you try SUBUDS, please
[let me know](../../../issues/new/choose) how it went.

Requested Torque (H07) logged on an MPC574xR Impreza, XV / Crosstrek, Forester or Legacy with a file from before
v0.1.7.1-beta reads about 36 % high: a value logged as ft-lb is Nm.
