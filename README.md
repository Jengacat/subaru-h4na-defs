# subaru-h4na-defs

RomRaider and EcuFlash definitions and a RomRaider logger definition for Subaru's naturally aspirated boxer-four engine
ECUs: the FB16, FB20 and FB25 (Impreza, XV / Crosstrek, Forester, Legacy and Outback) and the FA20 and FA24 of the BRZ
and GR86. The list of supported ROMs is below.

The definitions were built from my own analysis of stock ROMs: every table in every ROM's definition is placed from
that ROM's own code, and its name and description come from what the code does with it. Tables whose purpose isn't
known are left out.

Across the 555 supported ROMs, each definition averages about **780 entries** (maps, curves, single
values and switches), plus a switch for every trouble code (about 240). The exact count for each ROM is in the
[ROM lists](#rom-lists).

> **Status: beta.** Nothing here has been flashed to a car yet. Read the [known issues](#known-issues) before you use
> them, and always keep a stock read of the ECU.

## Downloads

Download the zip for the tool you use from the [releases](../../releases), or Universal for everything. Each has a
folder per ECU platform, plus a `START_HERE.md` with the steps:

| Zip | Contents |
|---|---|
| `subaru-h4na-defs_<version>_EcuFlash-Imperial.zip` | EcuFlash-format definitions (FastECU; EcuFlash for SH7058 and 2013–2020 BRZ ROMs), imperial units, with the checksum tool |
| `subaru-h4na-defs_<version>_EcuFlash-Metric.zip` | EcuFlash-format definitions (FastECU; EcuFlash for SH7058 and 2013–2020 BRZ ROMs), metric units, with the checksum tool |
| `subaru-h4na-defs_<version>_RomRaider.zip` | RomRaider definitions with their checksum plug-in, and the checksum tool |
| `subaru-h4na-defs_<version>_Logging.zip` | The RomRaider SUBUDS logger definition |
| `subaru-h4na-defs_<version>_Universal.zip` | All of the above in this repository's layout, with the READMEs |

| Platform | Cars |
|---|---|
| `SH7058` | 2011–2016 Impreza, XV / Crosstrek and Forester (1 MB ECU; calibration IDs EP5…) |
| `SH72531` | 2013–2020 Impreza, XV / Crosstrek, Forester, Legacy and Outback (1.25 MB ECU; EA1…, EB4…, EM2…) |
| `MPC574xR` | 2017–2021 Impreza, XV / Crosstrek, Forester and Legacy (1.5 MB and 4 MB ECUs; EH3…, XH3…, XS1…, XE1…, XHV…) |
| `BRZ_SH72531` | 2013–2020 BRZ (1.25 MB ECU; ZA1…) |
| `BRZ_GR86_MPC574xR` | 2022+ BRZ and GR86 (4 MB ECU; ZF2…, XF2…, ZSUB…) |

The zips are as of their release; this repository always has the newest files (the [changelog](CHANGELOG.md) lists
what changed).

## Quick start

Check that your ROM is supported first: find its calibration ID in the [ROM lists](#rom-lists) below.

### Editing with RomRaider
1. Use **[RomRaider 1.1.1](https://github.com/RomRaider/RomRaider/releases)** or later.
2. Add your platform's file from `definitions/romraider/` in RomRaider's Definition Manager (`H4NA_SH72531_RomRaider.xml`
   and so on; having several installed is fine), and keep the `checksum/` folder next to it.
3. Open your ROM. Tables are grouped by purpose (Fueling, Ignition Timing, Idle, …) in tuning order.
4. Set the user level (Settings → User Level): **Beginner** and **Intermediate** cover normal tuning; **Debug** shows
   tables that ROM's calibration doesn't use and tables of code paths it doesn't take. Untick "List tables that are
   above my userlevel" to hide higher-level tables rather than grey them out.

**Checksum:** every file corrects the checksum when RomRaider saves. The SH72531 files (Impreza, XV, Forester, Legacy
and Outback 2013–2020, and the 2013–2020 BRZ) do it with the plug-in in `checksum/`; the SH7058 and MPC574xR files with
RomRaider's own Checksum Fix. Run the [checksum tool](tools/README.md#checksum)'s `verify` on the saved file before
flashing anyway.

**Trouble codes (DTCs)** are in the Diagnostic Trouble Codes folder, one switch per code: on = the code can set and
report, off = it never sets. Disabling a trouble code is for off-road use only.

### Editing with FastECU or EcuFlash
**Use a tool that can also read and flash your ECU.** Among these, EcuFlash reads and flashes the SH7058 ECU and the
2013–2020 BRZ's SH72531 ECU. For the SH72531 ECU of the Impreza, XV / Crosstrek, Forester, Legacy and Outback, and the
MPC574xR ECUs (2022+ BRZ / GR86 included), edit in **RomRaider** or **FastECU** and read and flash with **FastECU**;
don't edit these ROMs in EcuFlash.

The EcuFlash-format files in `definitions/ecuflash/` are for FastECU, and for EcuFlash on SH7058 and 2013–2020 BRZ
ROMs. Pick a unit
system: `Imperial/` (°F, psi, ft-lb, mph) or `Metric/` (°C, kPa / MPa, Nm, km/h), and install only one of the two:
both use the same ROM IDs. Keep each platform folder together: the `H4NA_…_BASE` file (or `H4NA_…_BASE_METRIC`) holds
the table definitions, and each ROM's file only its addresses.

- **FastECU** reads these files (Edit → Settings, "EcuFlash Definition Files Directory"; subfolders are searched) and
  opens every supported ROM at its own size. I haven't tested these files in FastECU yet.
- **EcuFlash, SH7058 and 2013–2020 BRZ ROMs:** copy the `SH7058` or `BRZ_SH72531` folder under your EcuFlash metadata
  folder and restart EcuFlash. It opens the ROM and corrects the checksum when it saves. The BRZ files name EcuFlash's
  BRZ flash method (`subarubrz`).
- **EcuFlash, other ROMs:** not supported. EcuFlash can't read or flash these ECUs, and it can't open the MPC574xR
  ROMs at all: it has no memory model of their size.

### Logging

`logger/H4NA_Logger_SUBUDS.xml` is a RomRaider logger definition for the SH72531 and MPC574xR ECUs, BRZ and GR86
included: 387 ROMs. It logs over **SUBUDS**, a RomRaider logger protocol I added that reads values straight
from the ECU's RAM over CAN, with diagnostic services the ECU allows without a security unlock. It works on a stock
ROM with no reflash.

- Engine speed, load, airflow, pressures, temperatures, pedal and throttle, ignition timing, fuel trims, commanded
  lambda, IAM, feedback and total knock correction, alternator and purge duty, idle target and more, at each ROM's
  own addresses.
- Values standard logging can't see: A/F lambda, injector pulse widths (per cylinder on SH72531 ROMs, per pulse on
  direct injection), cam targets and errors per bank, gear, misfire counts, TGV positions, rail pressure target,
  switches (clutch, brake, neutral, A/C) and the radiator fan command.
- Live values on table axes in the RomRaider editor while you log.
- Trouble codes in RomRaider's DTC tab, and the learned knock and A/F tables in Learning Table Values.
- Pick the logger protocol for your ECU: **SH725XX** (SH72531, 2013–2020 BRZ) or **MPC574XR** (MPC574xR, 2022+ BRZ
  and GR86).

It needs a RomRaider build with the SUBUDS protocols: they're in a [pull request to RomRaider](https://github.com/Jengacat/RomRaider/tree/subuds-pr),
and not yet in a RomRaider release. It hasn't been run on a car yet; if you try it, please
[open an issue](../../issues/new/choose) with how it went. Details: [logger README](logger/README.md).

The SH7058 ECUs (calibration IDs EP5…) answer RomRaider's standard SSM logging; this repository has no logger file of
its own for them yet.

## What's included

| Folder | Contents |
|---|---|
| `definitions/romraider/` | One file per ECU platform; RomRaider picks the ROM's section from its calibration ID. `checksum/` holds the SH72531 checksum plug-in (RomRaider 1.1.1 or later). |
| `definitions/ecuflash/Imperial/`, `definitions/ecuflash/Metric/` | The same definitions in EcuFlash format, for FastECU (and EcuFlash on SH7058 and 2013–2020 BRZ ROMs), in two unit systems (install one): one folder per platform, each with a base file per software family plus one small file per ROM. |
| `logger/` | `H4NA_Logger_SUBUDS.xml`: the SUBUDS logger definition (protocols SH725XX and MPC574XR). |
| `tools/checksum.py` | Check and fix the ROM checksum of every supported ROM size ([how to use](tools/README.md#checksum)). |
| `docs/ROM_IDS.md` | Every supported calibration ID with its platform, image size and the ECU ID the logger uses. |

## ROM lists

Open your model for its ROM list. Model years, markets and transmissions are as the ROMs were supplied to me (most
come from Subaru's dealer software, where they're taken from the package names); "not confirmed" marks what I couldn't
check. "Logging: SUBUDS" means the [logger definition](#logging) covers that ROM.

<details>
<summary><b>Impreza</b>: 131 ROMs, 2012–2021</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Entries | DTCs | Logging |
|---|---|---|---|---|---|---|---|---|---|
| Impreza | 2012 | FB16 | 5MT | not confirmed | **EP5GH00O** | SH7058, 1 MB | 605 | 246 | — |
| Impreza | 2012 | FB16 | 5MT | not confirmed | **EP5GH00Q** | SH7058, 1 MB | 597 | 246 | — |
| Impreza | 2012 | FB16 | 5MT | not confirmed | **EP5GH00S** | SH7058, 1 MB | 608 | 246 | — |
| Impreza | 2012 | FB16 | 5MT | not confirmed | **EP5GH00U** | SH7058, 1 MB | 601 | 246 | — |
| Impreza | 2012 | FB16 | CVT | not confirmed | **EP5GH00P** | SH7058, 1 MB | 600 | 246 | — |
| Impreza | 2012 | FB16 | CVT | not confirmed | **EP5GH00R** | SH7058, 1 MB | 610 | 246 | — |
| Impreza | 2012 | FB16 | CVT | not confirmed | **EP5GH00T** | SH7058, 1 MB | 602 | 246 | — |
| Impreza | 2012 | FB16 | CVT | not confirmed | **EP5GH00V** | SH7058, 1 MB | 611 | 246 | — |
| Impreza | 2012 | FB20 | 6MT | not confirmed | **EP5F301H** | SH7058, 1 MB | 453 | 246 | — |
| Impreza | 2012 | FB20 | 6MT | not confirmed | **EP5F302E** | SH7058, 1 MB | 607 | 246 | — |
| Impreza | 2012 | FB20 | CVT | not confirmed | **EP5GG00F** | SH7058, 1 MB | 605 | 246 | — |
| Impreza | 2012 | FB20 | CVT | not confirmed | **EP5GG00K** | SH7058, 1 MB | 446 | 246 | — |
| Impreza | 2012 | FB20 | CVT | not confirmed | **EP5GG00M** | SH7058, 1 MB | 453 | 246 | — |
| Impreza | 2012 | FB20 | CVT | not confirmed | **EP5GG01I** | SH7058, 1 MB | 453 | 246 | — |
| Impreza | 2012 | FB20 | CVT | USA | **EP5G500B** | SH7058, 1 MB | 628 | 246 | — |
| Impreza | 2012 | FB20 | CVT | USA | **EP5G600B** | SH7058, 1 MB | 628 | 246 | — |
| Impreza | 2012 | FB20 | CVT | USA | **EP5G601B** | SH7058, 1 MB | 646 | 246 | — |
| Impreza | 2012 | FB20 | CVT | USA | **EP5G602B** | SH7058, 1 MB | 628 | 246 | — |
| Impreza | 2012 | FB20 | CVT | USA | **EP5GD00B** | SH7058, 1 MB | 627 | 246 | — |
| Impreza | 2012 | FB20 | CVT | USA | **EP5GD00D** | SH7058, 1 MB | 626 | 246 | — |
| Impreza | 2012 | FB20 | MT | USA | **EP5G210C** | SH7058, 1 MB | 601 | 246 | — |
| Impreza | 2012 | FB20 | MT | USA | **EP5G500A** | SH7058, 1 MB | 616 | 246 | — |
| Impreza | 2012 | FB20 | MT | USA | **EP5G600A** | SH7058, 1 MB | 619 | 246 | — |
| Impreza | 2012 | FB20 | MT | USA | **EP5GD00A** | SH7058, 1 MB | 614 | 246 | — |
| Impreza | 2012 | FB20 | MT | USA | **EP5GD00C** | SH7058, 1 MB | 608 | 246 | — |
| Impreza | 2013 | FB16 | 5MT | not confirmed | **EP5ID00O** | SH7058, 1 MB | 615 | 215 | — |
| Impreza | 2013 | FB16 | CVT | not confirmed | **EP5ID00P** | SH7058, 1 MB | 597 | 215 | — |
| Impreza | 2013 | FB20 | 6MT | not confirmed | **EP5I012Q** | SH7058, 1 MB | 624 | 215 | — |
| Impreza | 2013 | FB20 | CVT | not confirmed | **EP5IC00R** | SH7058, 1 MB | 627 | 215 | — |
| Impreza | 2013 | FB20 | CVT | Europe | **EP5F301I** | SH7058, 1 MB | 453 | 246 | — |
| Impreza | 2013 | FB20 | CVT | USA | **EP5IA00G** | SH7058, 1 MB | 616 | 215 | — |
| Impreza | 2013 | FB20 | CVT | USA | **EP5IA00I** | SH7058, 1 MB | 611 | 215 | — |
| Impreza | 2013 | FB20 | MT | Europe | **EP5F300H** | SH7058, 1 MB | 453 | 246 | — |
| Impreza | 2013 | FB20 | MT | USA | **EP5I200F** | SH7058, 1 MB | 619 | 215 | — |
| Impreza | 2013 | FB20 | MT | USA | **EP5I400F** | SH7058, 1 MB | 630 | 215 | — |
| Impreza | 2013 | FB20 | MT | USA | **EP5I800F** | SH7058, 1 MB | 619 | 215 | — |
| Impreza | 2013 | FB20 | MT | USA | **EP5I800H** | SH7058, 1 MB | 611 | 215 | — |
| Impreza | 2014 | FB16 | 5MT | not confirmed | **EP5L700O** | SH7058, 1 MB | 622 | 215 | — |
| Impreza | 2014 | FB16 | CVT | not confirmed | **EP5L700P** | SH7058, 1 MB | 626 | 215 | — |
| Impreza | 2014 | FB16 | CVT | not confirmed | **EP5L700T** | SH7058, 1 MB | 612 | 246 | — |
| Impreza | 2014 | FB20 | 6MT | not confirmed | **EP5L001c** | SH7058, 1 MB | 456 | 246 | — |
| Impreza | 2014 | FB20 | 6MT | not confirmed | **EP5L001e** | SH7058, 1 MB | 624 | 215 | — |
| Impreza | 2014 | FB20 | CVT | not confirmed | **EP5L600R** | SH7058, 1 MB | 629 | 215 | — |
| Impreza | 2014 | FB20 | CVT | not confirmed | **EP5L601d** | SH7058, 1 MB | 456 | 246 | — |
| Impreza | 2014 | FB20 | CVT | not confirmed | **EP5L601f** | SH7058, 1 MB | 621 | 215 | — |
| Impreza | 2014 | FB20 | CVT | USA | **EP5L000G** | SH7058, 1 MB | 614 | 215 | — |
| Impreza | 2014 | FB20 | CVT | USA | **EP5L001G** | SH7058, 1 MB | 614 | 215 | — |
| Impreza | 2014 | FB20 | CVT | USA | **EP5L301G** | SH7058, 1 MB | 602 | 215 | — |
| Impreza | 2014 | FB20 | CVT | USA | **EP5L301I** | SH7058, 1 MB | 605 | 215 | — |
| Impreza | 2014 | FB20 | MT | not confirmed | **EP5L001Q** | SH7058, 1 MB | 612 | 215 | — |
| Impreza | 2014 | FB20 | MT | USA | **EP5L000F** | SH7058, 1 MB | 617 | 215 | — |
| Impreza | 2014 | FB20 | MT | USA | **EP5L001F** | SH7058, 1 MB | 617 | 215 | — |
| Impreza | 2014 | FB20 | MT | USA | **EP5L300F** | SH7058, 1 MB | 619 | 215 | — |
| Impreza | 2014 | FB20 | MT | USA | **EP5L300H** | SH7058, 1 MB | 611 | 215 | — |
| Impreza | 2015 | FB16 | 5MT | not confirmed | **EP5M001O** | SH7058, 1 MB | 622 | 215 | — |
| Impreza | 2015 | FB16 | CVT | not confirmed | **EP5M101P** | SH7058, 1 MB | 626 | 215 | — |
| Impreza | 2015 | FB20 | 6MT | not confirmed | **EA1T301N** | SH72531, 1.25 MB | 819 | 186 | SUBUDS |
| Impreza | 2015 | FB20 | CVT | not confirmed | **EA1T300F** | SH72531, 1.25 MB | 822 | 186 | SUBUDS |
| Impreza | 2015 | FB20 | CVT | not confirmed | **EA1T301L** | SH72531, 1.25 MB | 819 | 186 | SUBUDS |
| Impreza | 2015 | FB20 | CVT | not confirmed | **EP5F700M** | SH7058, 1 MB | 453 | 246 | — |
| Impreza | 2015 | FB20 | CVT | Japan | **EA1T001J** | SH72531, 1.25 MB | 834 | 186 | SUBUDS |
| Impreza | 2015 | FB20 | CVT | USA | **EA1T300A** | SH72531, 1.25 MB | 821 | 186 | SUBUDS |
| Impreza | 2015 | FB20 | CVT | USA | **EA1T600A** | SH72531, 1.25 MB | 836 | 186 | SUBUDS |
| Impreza | 2015 | FB20 | MT | not confirmed | **EA1T300H** | SH72531, 1.25 MB | 822 | 186 | SUBUDS |
| Impreza | 2015 | FB20 | MT | USA | **EA1T600C** | SH72531, 1.25 MB | 835 | 186 | SUBUDS |
| Impreza | 2016 | FB16 | 5MT | not confirmed | **EP5Q210a** | SH7058, 1 MB | 628 | 215 | — |
| Impreza | 2016 | FB16 | CVT | not confirmed | **EP5Q501b** | SH7058, 1 MB | 619 | 215 | — |
| Impreza | 2016 | FB16 | CVT | not confirmed | **EP5Q501d** | SH7058, 1 MB | 612 | 246 | — |
| Impreza | 2016 | FB16 | CVT | not confirmed | **EP5Q501f** | SH7058, 1 MB | 602 | 246 | — |
| Impreza | 2016 | FB20 | 6MT | not confirmed | **EP5Q201q** | SH7058, 1 MB | 457 | 246 | — |
| Impreza | 2016 | FB20 | CVT | not confirmed | **EP5Q201r** | SH7058, 1 MB | 457 | 246 | — |
| Impreza | 2016 | FB20 | CVT | USA | **EA1U300A** | SH72531, 1.25 MB | 848 | 186 | SUBUDS |
| Impreza | 2016 | FB20 | MT | USA | **EA1U210C** | SH72531, 1.25 MB | 851 | 186 | SUBUDS |
| Impreza | 2016 | FB20 | MT | USA | **EA1U300C** | SH72531, 1.25 MB | 848 | 186 | SUBUDS |
| Impreza | 2017 | FB16 | CVT | not confirmed | **EH3J2B0g** | MPC574xR, 1.5 MB | 932 | 229 | SUBUDS |
| Impreza | 2017 | FB16 | CVT | not confirmed | **EH3J2B0h** | MPC574xR, 1.5 MB | 932 | 229 | SUBUDS |
| Impreza | 2017 | FB16 | CVT | not confirmed | **EH3J2B0i** | MPC574xR, 1.5 MB | 932 | 229 | SUBUDS |
| Impreza | 2017 | FB16 | CVT | not confirmed | **EH3J2B0j** | MPC574xR, 1.5 MB | 932 | 229 | SUBUDS |
| Impreza | 2017 | FB20 | CVT | not confirmed | **XH3J2B0M** | MPC574xR, 1.5 MB | 1282 | 229 | SUBUDS |
| Impreza | 2017 | FB20 | CVT | not confirmed | **XH3J2B1L** | MPC574xR, 1.5 MB | 1282 | 229 | SUBUDS |
| Impreza | 2017 | FB20 | CVT | not confirmed | **XH3J2E0N** | MPC574xR, 1.5 MB | 1283 | 229 | SUBUDS |
| Impreza | 2017 | FB20 | CVT | not confirmed | **XH3J2E0O** | MPC574xR, 1.5 MB | 1283 | 229 | SUBUDS |
| Impreza | 2017 | FB20 | CVT | not confirmed | **XH3J2E0P** | MPC574xR, 1.5 MB | 1283 | 229 | SUBUDS |
| Impreza | 2017 | FB20 | CVT | USA | **XH3J2E0B** | MPC574xR, 1.5 MB | 1156 | 229 | SUBUDS |
| Impreza | 2017 | FB20 | CVT | USA | **XH3J2E0D** | MPC574xR, 1.5 MB | 1138 | 229 | SUBUDS |
| Impreza | 2017 | FB20 | MT | USA | **XH3J2C1A** | MPC574xR, 1.5 MB | 1155 | 229 | SUBUDS |
| Impreza | 2017 | FB20 | MT | USA | **XH3J2C1C** | MPC574xR, 1.5 MB | 1137 | 229 | SUBUDS |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J700g** | MPC574xR, 1.5 MB | 932 | 234 | SUBUDS |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J700v** | MPC574xR, 1.5 MB | 917 | 234 | SUBUDS |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J900g** | MPC574xR, 1.5 MB | 932 | 234 | SUBUDS |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J900i** | MPC574xR, 1.5 MB | 932 | 234 | SUBUDS |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J900j** | MPC574xR, 1.5 MB | 932 | 234 | SUBUDS |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J900o** | MPC574xR, 1.5 MB | 927 | 234 | SUBUDS |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J900v** | MPC574xR, 1.5 MB | 917 | 234 | SUBUDS |
| Impreza | 2018 | FB20 | CVT | not confirmed | **XH3J900M** | MPC574xR, 1.5 MB | 1282 | 234 | SUBUDS |
| Impreza | 2018 | FB20 | CVT | not confirmed | **XH3J900Q** | MPC574xR, 1.5 MB | 1235 | 234 | SUBUDS |
| Impreza | 2018 | FB20 | CVT | not confirmed | **XH3J901L** | MPC574xR, 1.5 MB | 1282 | 234 | SUBUDS |
| Impreza | 2018 | FB20 | CVT | not confirmed | **XH3JB00N** | MPC574xR, 1.5 MB | 1283 | 234 | SUBUDS |
| Impreza | 2018 | FB20 | CVT | not confirmed | **XH3JB00O** | MPC574xR, 1.5 MB | 1283 | 234 | SUBUDS |
| Impreza | 2018 | FB20 | CVT | not confirmed | **XH3JB00P** | MPC574xR, 1.5 MB | 1283 | 234 | SUBUDS |
| Impreza | 2018 | FB20 | CVT | USA | **XH3J2C0B** | MPC574xR, 1.5 MB | 1156 | 229 | SUBUDS |
| Impreza | 2018 | FB20 | CVT | USA | **XH3JB00D** | MPC574xR, 1.5 MB | 1138 | 234 | SUBUDS |
| Impreza | 2019 | FB16 | CVT | not confirmed | **EH3N200g** | MPC574xR, 1.5 MB | 927 | 240 | SUBUDS |
| Impreza | 2019 | FB16 | CVT | not confirmed | **EH3N500g** | MPC574xR, 1.5 MB | 927 | 240 | SUBUDS |
| Impreza | 2019 | FB16 | CVT | not confirmed | **EH3N500i** | MPC574xR, 1.5 MB | 942 | 240 | SUBUDS |
| Impreza | 2019 | FB16 | CVT | not confirmed | **EH3N500j** | MPC574xR, 1.5 MB | 942 | 240 | SUBUDS |
| Impreza | 2019 | FB16 | CVT | not confirmed | **EH3N500o** | MPC574xR, 1.5 MB | 937 | 240 | SUBUDS |
| Impreza | 2019 | FB16 | CVT | not confirmed | **EH3N500p** | MPC574xR, 1.5 MB | 942 | 240 | SUBUDS |
| Impreza | 2019 | FB20 | CVT | not confirmed | **XH3N500Q** | MPC574xR, 1.5 MB | 1284 | 240 | SUBUDS |
| Impreza | 2019 | FB20 | CVT | not confirmed | **XH3N500W** | MPC574xR, 1.5 MB | 1285 | 240 | SUBUDS |
| Impreza | 2019 | FB20 | CVT | not confirmed | **XH3N501L** | MPC574xR, 1.5 MB | 1273 | 240 | SUBUDS |
| Impreza | 2019 | FB20 | CVT | not confirmed | **XH3N800N** | MPC574xR, 1.5 MB | 1290 | 240 | SUBUDS |
| Impreza | 2019 | FB20 | CVT | not confirmed | **XH3N800O** | MPC574xR, 1.5 MB | 1290 | 240 | SUBUDS |
| Impreza | 2019 | FB20 | CVT | not confirmed | **XH3N800P** | MPC574xR, 1.5 MB | 1290 | 240 | SUBUDS |
| Impreza | 2019 | FB20 | CVT | USA | **XH3N800B** | MPC574xR, 1.5 MB | 1155 | 240 | SUBUDS |
| Impreza | 2019 | FB20 | CVT | USA | **XH3N800D** | MPC574xR, 1.5 MB | 1137 | 240 | SUBUDS |
| Impreza | 2019 | FB20 | MT | USA | **XH3N601A** | MPC574xR, 1.5 MB | 1154 | 240 | SUBUDS |
| Impreza | 2019 | FB20 | MT | USA | **XH3N601C** | MPC574xR, 1.5 MB | 1136 | 240 | SUBUDS |
| Impreza | 2020 | FB20 | CVT | not confirmed | **XE1M111L00G** | MPC574xR, 4 MB | 1335 | 270 | SUBUDS |
| Impreza | 2020 | FB20 | CVT | not confirmed | **XE1M400N00G** | MPC574xR, 4 MB | 1352 | 270 | SUBUDS |
| Impreza | 2020 | FB20 | CVT | not confirmed | **XE1M400P00G** | MPC574xR, 4 MB | 1352 | 270 | SUBUDS |
| Impreza | 2020 | FB20 | CVT | not confirmed | **XHVN051L00G** | MPC574xR, 4 MB | 1198 | 316 | SUBUDS |
| Impreza | 2020 | FB20 | CVT | USA | **XE1M400B00G** | MPC574xR, 4 MB | 1322 | 315 | SUBUDS |
| Impreza | 2020 | FB20 | CVT | USA | **XE1M400D00G** | MPC574xR, 4 MB | 1322 | 315 | SUBUDS |
| Impreza | 2020 | FB20 | MT | USA | **XE1M301A00G** | MPC574xR, 4 MB | 1295 | 315 | SUBUDS |
| Impreza | 2020 | FB20 | MT | USA | **XE1M301C00G** | MPC574xR, 4 MB | 1295 | 315 | SUBUDS |
| Impreza | 2021 | FB20 | CVT | not confirmed | **XHVR201F00G** | MPC574xR, 4 MB | 1194 | 341 | SUBUDS |
| Impreza | 2021 | FB20 | CVT | USA | **XE1P400B00G** | MPC574xR, 4 MB | 1313 | 341 | SUBUDS |
| Impreza | 2021 | FB20 | CVT | USA | **XE1P400D00G** | MPC574xR, 4 MB | 1313 | 341 | SUBUDS |
| Impreza | 2021 | FB20 | MT | USA | **XE1P101A00G** | MPC574xR, 4 MB | 1286 | 341 | SUBUDS |
| Impreza | 2021 | FB20 | MT | USA | **XE1P101C00G** | MPC574xR, 4 MB | 1286 | 341 | SUBUDS |

</details>

<details>
<summary><b>XV / Crosstrek</b>: 131 ROMs, 2012–2021</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Entries | DTCs | Logging |
|---|---|---|---|---|---|---|---|---|---|
| Crosstrek | 2016 | FB20 | CVT | USA | **EA1U300B** | SH72531, 1.25 MB | 848 | 186 | SUBUDS |
| Crosstrek | 2016 | FB20 | CVT | USA | **EM2J100E** | SH72531, 1.25 MB | 761 | 192 | SUBUDS |
| Crosstrek | 2016 | FB20 | MT | USA | **EA1U300D** | SH72531, 1.25 MB | 848 | 186 | SUBUDS |
| Crosstrek | 2017 | FB20 | CVT | USA | **EA1Y200B** | SH72531, 1.25 MB | 825 | 186 | SUBUDS |
| Crosstrek | 2017 | FB20 | MT | USA | **EA1Y200D** | SH72531, 1.25 MB | 825 | 186 | SUBUDS |
| Crosstrek | 2018 | FB20 | CVT | USA | **XH3J2E0F** | MPC574xR, 1.5 MB | 1156 | 229 | SUBUDS |
| Crosstrek | 2018 | FB20 | MT | USA | **XH3J2C1E** | MPC574xR, 1.5 MB | 1155 | 229 | SUBUDS |
| Crosstrek | 2019 | FB20 | CVT | USA | **XH3N800F** | MPC574xR, 1.5 MB | 1155 | 240 | SUBUDS |
| Crosstrek | 2019 | FB20 | CVT | USA | **XHVK402A** | MPC574xR, 4 MB | 799 | 277 | SUBUDS |
| Crosstrek | 2019 | FB20 | MT | USA | **XH3N601E** | MPC574xR, 1.5 MB | 1154 | 240 | SUBUDS |
| Crosstrek | 2020 | FB20 | CVT | USA | **XE1M300F00G** | MPC574xR, 4 MB | 1318 | 315 | SUBUDS |
| Crosstrek | 2020 | FB20 | CVT | USA | **XHVN103A00G** | MPC574xR, 4 MB | 798 | 316 | SUBUDS |
| Crosstrek | 2020 | FB20 | MT | USA | **XE1M301E00G** | MPC574xR, 4 MB | 1314 | 315 | SUBUDS |
| Crosstrek | 2021 | FB20 | CVT | USA | **XE1P101F00G** | MPC574xR, 4 MB | 1309 | 341 | SUBUDS |
| Crosstrek | 2021 | FB20 | MT | USA | **XE1P101E00G** | MPC574xR, 4 MB | 1305 | 341 | SUBUDS |
| XV | 2012 | FB16 | 5MT | not confirmed | **EP5GH00e** | SH7058, 1 MB | 604 | 246 | — |
| XV | 2012 | FB16 | 5MT | not confirmed | **EP5GH00o** | SH7058, 1 MB | 595 | 246 | — |
| XV | 2012 | FB16 | CVT | not confirmed | **EP5GH00f** | SH7058, 1 MB | 602 | 246 | — |
| XV | 2012 | FB16 | CVT | not confirmed | **EP5GH00p** | SH7058, 1 MB | 602 | 246 | — |
| XV | 2012 | FB20 | 6MT | not confirmed | **EP5F301s** | SH7058, 1 MB | 466 | 246 | — |
| XV | 2012 | FB20 | 6MT | not confirmed | **EP5F302q** | SH7058, 1 MB | 599 | 246 | — |
| XV | 2012 | FB20 | CVT | not confirmed | **EP5GD01y** | SH7058, 1 MB | 594 | 246 | — |
| XV | 2012 | FB20 | CVT | not confirmed | **EP5GG00r** | SH7058, 1 MB | 602 | 246 | — |
| XV | 2012 | FB20 | CVT | not confirmed | **EP5GG00v** | SH7058, 1 MB | 453 | 246 | — |
| XV | 2012 | FB20 | CVT | not confirmed | **EP5GG01t** | SH7058, 1 MB | 466 | 246 | — |
| XV | 2012 | FB20 | CVT | not confirmed | **EP5L301T** | SH7058, 1 MB | 608 | 215 | — |
| XV | 2012 | FB20 | CVT | USA | **EP5F300t** | SH7058, 1 MB | 466 | 246 | — |
| XV | 2013 | not confirmed | not confirmed | Japan | **EP5I200M** | SH7058, 1 MB | 617 | 215 | — |
| XV | 2013 | FB16 | 5MT | not confirmed | **EP5ID00o** | SH7058, 1 MB | 614 | 215 | — |
| XV | 2013 | FB16 | CVT | not confirmed | **EP5ID00p** | SH7058, 1 MB | 608 | 215 | — |
| XV | 2013 | FB20 | 6MT | not confirmed | **EP5I012q** | SH7058, 1 MB | 604 | 215 | — |
| XV | 2013 | FB20 | CVT | not confirmed | **EP5GG00x** | SH7058, 1 MB | 446 | 246 | — |
| XV | 2013 | FB20 | CVT | not confirmed | **EP5GG00z** | SH7058, 1 MB | 466 | 246 | — |
| XV | 2013 | FB20 | CVT | not confirmed | **EP5IC00r** | SH7058, 1 MB | 621 | 215 | — |
| XV | 2013 | FB20 | CVT | not confirmed | **EP5L301X** | SH7058, 1 MB | 617 | 215 | — |
| XV | 2013 | FB20 | CVT | not confirmed | **EP5L301Y** | SH7058, 1 MB | 610 | 215 | — |
| XV | 2013 | FB20 | CVT | Europe | **EP5G401z** | SH7058, 1 MB | 466 | 246 | — |
| XV | 2014 | FB16 | 5MT | not confirmed | **EP5L700g** | SH7058, 1 MB | 616 | 215 | — |
| XV | 2014 | FB16 | CVT | not confirmed | **EP5L700h** | SH7058, 1 MB | 625 | 215 | — |
| XV | 2014 | FB16 | CVT | not confirmed | **EP5L700j** | SH7058, 1 MB | 605 | 246 | — |
| XV | 2014 | FB20 | 6MT | not confirmed | **EP5L001o** | SH7058, 1 MB | 467 | 246 | — |
| XV | 2014 | FB20 | 6MT | not confirmed | **EP5L001q** | SH7058, 1 MB | 624 | 215 | — |
| XV | 2014 | FB20 | CVT | not confirmed | **EP5L600n** | SH7058, 1 MB | 629 | 215 | — |
| XV | 2014 | FB20 | CVT | not confirmed | **EP5L601p** | SH7058, 1 MB | 467 | 246 | — |
| XV | 2014 | FB20 | CVT | not confirmed | **EP5L601r** | SH7058, 1 MB | 621 | 215 | — |
| XV | 2014 | FB20 | CVT | USA | **EM2F401E** | SH72531, 1.25 MB | 742 | 229 | SUBUDS |
| XV | 2014 | FB20 | MT | not confirmed | **EP5L001m** | SH7058, 1 MB | 612 | 215 | — |
| XV | 2014 | FB20 | MT | Europe | **EP5L000p** | SH7058, 1 MB | 467 | 246 | — |
| XV | 2015 | FB16 | 5MT | not confirmed | **EP5M001g** | SH7058, 1 MB | 616 | 215 | — |
| XV | 2015 | FB16 | CVT | not confirmed | **EP5L600l** | SH7058, 1 MB | 625 | 215 | — |
| XV | 2015 | FB16 | CVT | not confirmed | **EP5M101h** | SH7058, 1 MB | 625 | 215 | — |
| XV | 2015 | FB20 | 6MT | not confirmed | **EA1T301O** | SH72531, 1.25 MB | 819 | 186 | SUBUDS |
| XV | 2015 | FB20 | CVT | not confirmed | **EA1T300G** | SH72531, 1.25 MB | 822 | 186 | SUBUDS |
| XV | 2015 | FB20 | CVT | not confirmed | **EA1T301M** | SH72531, 1.25 MB | 819 | 186 | SUBUDS |
| XV | 2015 | FB20 | CVT | not confirmed | **EP5F700v** | SH7058, 1 MB | 453 | 246 | — |
| XV | 2015 | FB20 | CVT | Japan | **EA1T001K** | SH72531, 1.25 MB | 834 | 186 | SUBUDS |
| XV | 2015 | FB20 | CVT | USA | **EM2H200E** | SH72531, 1.25 MB | 736 | 192 | SUBUDS |
| XV | 2015 | FB20 | MT | not confirmed | **EA1T300I** | SH72531, 1.25 MB | 822 | 186 | SUBUDS |
| XV | 2016 | FB16 | 5MT | not confirmed | **EP5Q210i** | SH7058, 1 MB | 624 | 215 | — |
| XV | 2016 | FB16 | CVT | not confirmed | **EP5Q500n** | SH7058, 1 MB | 618 | 215 | — |
| XV | 2016 | FB16 | CVT | not confirmed | **EP5Q501j** | SH7058, 1 MB | 618 | 215 | — |
| XV | 2016 | FB16 | CVT | not confirmed | **EP5Q501l** | SH7058, 1 MB | 605 | 246 | — |
| XV | 2016 | FB20 | 6MT | not confirmed | **EP5Q201u** | SH7058, 1 MB | 468 | 246 | — |
| XV | 2016 | FB20 | CVT | not confirmed | **EA1U230P** | SH72531, 1.25 MB | 812 | 186 | SUBUDS |
| XV | 2016 | FB20 | CVT | not confirmed | **EP5Q201v** | SH7058, 1 MB | 464 | 246 | — |
| XV | 2016 | FB20 | CVT | not confirmed | **EP5Q500z** | SH7058, 1 MB | 450 | 246 | — |
| XV | 2017 | FB20 | 6MT | not confirmed | **EA1Y001O** | SH72531, 1.25 MB | 817 | 186 | SUBUDS |
| XV | 2017 | FB20 | CVT | not confirmed | **EA1Y001M** | SH72531, 1.25 MB | 822 | 186 | SUBUDS |
| XV | 2018 | FB16 | CVT | not confirmed | **EH3J280k** | MPC574xR, 1.5 MB | 951 | 229 | SUBUDS |
| XV | 2018 | FB16 | CVT | not confirmed | **EH3J2B0k** | MPC574xR, 1.5 MB | 950 | 229 | SUBUDS |
| XV | 2018 | FB16 | CVT | not confirmed | **EH3J2B0l** | MPC574xR, 1.5 MB | 950 | 229 | SUBUDS |
| XV | 2018 | FB16 | CVT | not confirmed | **EH3J2B0m** | MPC574xR, 1.5 MB | 950 | 229 | SUBUDS |
| XV | 2018 | FB16 | CVT | not confirmed | **EH3J700w** | MPC574xR, 1.5 MB | 935 | 234 | SUBUDS |
| XV | 2018 | FB16 | CVT | not confirmed | **EH3J900w** | MPC574xR, 1.5 MB | 935 | 234 | SUBUDS |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2B0S** | MPC574xR, 1.5 MB | 1300 | 229 | SUBUDS |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2B0W** | MPC574xR, 1.5 MB | 1278 | 234 | SUBUDS |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2B0Y** | MPC574xR, 1.5 MB | 1295 | 234 | SUBUDS |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2B1R** | MPC574xR, 1.5 MB | 1300 | 229 | SUBUDS |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2B2X** | MPC574xR, 1.5 MB | 1209 | 266 | SUBUDS |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2E0T** | MPC574xR, 1.5 MB | 1301 | 229 | SUBUDS |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2E0U** | MPC574xR, 1.5 MB | 1301 | 229 | SUBUDS |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2E0V** | MPC574xR, 1.5 MB | 1301 | 229 | SUBUDS |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J901Z** | MPC574xR, 1.5 MB | 1301 | 234 | SUBUDS |
| XV | 2019 | FB16 | CVT | not confirmed | **EH3N400k** | MPC574xR, 1.5 MB | 945 | 240 | SUBUDS |
| XV | 2019 | FB16 | CVT | not confirmed | **EH3N500k** | MPC574xR, 1.5 MB | 945 | 240 | SUBUDS |
| XV | 2019 | FB16 | CVT | not confirmed | **EH3N500l** | MPC574xR, 1.5 MB | 960 | 240 | SUBUDS |
| XV | 2019 | FB16 | CVT | not confirmed | **EH3N500m** | MPC574xR, 1.5 MB | 960 | 240 | SUBUDS |
| XV | 2019 | FB16 | CVT | not confirmed | **EH3N500q** | MPC574xR, 1.5 MB | 960 | 240 | SUBUDS |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N500S** | MPC574xR, 1.5 MB | 1307 | 240 | SUBUDS |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N500Y** | MPC574xR, 1.5 MB | 1302 | 240 | SUBUDS |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N501R** | MPC574xR, 1.5 MB | 1291 | 240 | SUBUDS |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N502X** | MPC574xR, 1.5 MB | 1219 | 240 | SUBUDS |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N800T** | MPC574xR, 1.5 MB | 1308 | 240 | SUBUDS |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N800U** | MPC574xR, 1.5 MB | 1308 | 240 | SUBUDS |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N800V** | MPC574xR, 1.5 MB | 1308 | 240 | SUBUDS |
| XV | 2019 | FB20 | CVT | not confirmed | **XHVK702I** | MPC574xR, 4 MB | 1256 | 272 | SUBUDS |
| XV | 2019 | FB20 | CVT | not confirmed | **XHVK702J** | MPC574xR, 4 MB | 1260 | 272 | SUBUDS |
| XV | 2019 | FB20 | CVT | not confirmed | **XHVN051M00G** | MPC574xR, 4 MB | 1198 | 316 | SUBUDS |
| XV | 2020 | FB20 | CVT | not confirmed | **XE1M111R00G** | MPC574xR, 4 MB | 1335 | 270 | SUBUDS |
| XV | 2020 | FB20 | CVT | not confirmed | **XE1M112X00G** | MPC574xR, 4 MB | 1319 | 270 | SUBUDS |
| XV | 2020 | FB20 | CVT | not confirmed | **XE1M400T00G** | MPC574xR, 4 MB | 1352 | 270 | SUBUDS |
| XV | 2020 | FB20 | CVT | not confirmed | **XE1M400V00G** | MPC574xR, 4 MB | 1358 | 270 | SUBUDS |
| XV | 2020 | FB20 | CVT | not confirmed | **XE1N100k00G** | MPC574xR, 4 MB | 1210 | 338 | SUBUDS |
| XV | 2020 | FB20 | CVT | not confirmed | **XHVK702E** | MPC574xR, 4 MB | 1265 | 272 | SUBUDS |
| XV | 2020 | FB20 | CVT | not confirmed | **XHVK702F** | MPC574xR, 4 MB | 1260 | 272 | SUBUDS |
| XV | 2020 | FB20 | CVT | not confirmed | **XHVN042K00G** | MPC574xR, 4 MB | 1257 | 309 | SUBUDS |
| XV | 2020 | FB20 | CVT | not confirmed | **XHVN051D00G** | MPC574xR, 4 MB | 1198 | 316 | SUBUDS |
| XV | 2020 | FB20 | CVT | not confirmed | **XHVQ200N00G** | MPC574xR, 4 MB | 1194 | 341 | SUBUDS |
| XV | 2021 | FB20 | CVT | not confirmed | **XE1P101R00G** | MPC574xR, 4 MB | 1326 | 329 | SUBUDS |
| XV | 2021 | FB20 | CVT | not confirmed | **XE1P400T00G** | MPC574xR, 4 MB | 1343 | 329 | SUBUDS |
| XV | 2021 | FB20 | CVT | not confirmed | **XE1P400V00G** | MPC574xR, 4 MB | 1343 | 329 | SUBUDS |
| XV | 2021 | FB20 | CVT | not confirmed | **XHVQ201N00G** | MPC574xR, 4 MB | 1194 | 341 | SUBUDS |
| XV | 2021 | FB20 | CVT | not confirmed | **XHVR103K00G** | MPC574xR, 4 MB | 1253 | 332 | SUBUDS |
| XV | 2021 | FB20 | CVT | not confirmed | **XHVR103N00G** | MPC574xR, 4 MB | 1249 | 332 | SUBUDS |
| XV | 2021 | FB20 | CVT | not confirmed | **XHVR201H00G** | MPC574xR, 4 MB | 1194 | 341 | SUBUDS |
| XV | 2021 | FB20 | CVT | not confirmed | **XHVR201P00G** | MPC574xR, 4 MB | 1194 | 341 | SUBUDS |
| XV (GT7) / Impreza Sport | 2018 | FB20 | CVT | Malaysia | **XH3J900Z** | MPC574xR, 1.5 MB | 1323 | 234 | SUBUDS |
| XV / Crosstrek | 2013 | FB20 | CVT | USA | **EP5I200B** | SH7058, 1 MB | 630 | 215 | — |
| XV / Crosstrek | 2013 | FB20 | CVT | USA | **EP5IA00B** | SH7058, 1 MB | 616 | 215 | — |
| XV / Crosstrek | 2013 | FB20 | CVT | USA | **EP5IA00D** | SH7058, 1 MB | 614 | 215 | — |
| XV / Crosstrek | 2013 | FB20 | MT | USA | **EP5I800A** | SH7058, 1 MB | 609 | 215 | — |
| XV / Crosstrek | 2013 | FB20 | MT | USA | **EP5I800C** | SH7058, 1 MB | 607 | 215 | — |
| XV / Crosstrek | 2014 | FB20 | CVT | USA | **EP5L000B** | SH7058, 1 MB | 611 | 215 | — |
| XV / Crosstrek | 2014 | FB20 | CVT | USA | **EP5L001B** | SH7058, 1 MB | 611 | 215 | — |
| XV / Crosstrek | 2014 | FB20 | CVT | USA | **EP5L301B** | SH7058, 1 MB | 618 | 215 | — |
| XV / Crosstrek | 2014 | FB20 | CVT | USA | **EP5L301D** | SH7058, 1 MB | 616 | 215 | — |
| XV / Crosstrek | 2014 | FB20 | MT | USA | **EP5L300A** | SH7058, 1 MB | 619 | 215 | — |
| XV / Crosstrek | 2014 | FB20 | MT | USA | **EP5L300C** | SH7058, 1 MB | 617 | 215 | — |
| XV / Crosstrek | 2015 | FB20 | CVT | USA | **EA1T600B** | SH72531, 1.25 MB | 836 | 186 | SUBUDS |
| XV / Crosstrek | 2015 | FB20 | MT | USA | **EA1T300D** | SH72531, 1.25 MB | 830 | 186 | SUBUDS |
| XV / Crosstrek | 2015 | FB20 | MT | USA | **EA1T600D** | SH72531, 1.25 MB | 835 | 186 | SUBUDS |

</details>

<details>
<summary><b>Forester</b>: 118 ROMs, 2011–2021</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Entries | DTCs | Logging |
|---|---|---|---|---|---|---|---|---|---|
| Forester | 2011 | not confirmed | not confirmed | not confirmed | **EP5D202X** | SH7058, 1 MB | 423 | 240 | — |
| Forester | 2011 | FB20 | 4AT | not confirmed | **EP5D700T** | SH7058, 1 MB | 424 | 240 | — |
| Forester | 2011 | FB20 | 4AT | not confirmed | **EP5D700V** | SH7058, 1 MB | 423 | 240 | — |
| Forester | 2011 | FB20 | 4AT | not confirmed | **EP5DB00J** | SH7058, 1 MB | 429 | 240 | — |
| Forester | 2011 | FB20 | AT | Europe | **EP5F400c** | SH7058, 1 MB | 524 | 242 | — |
| Forester | 2011 | FB20 | MT | Japan | **EP5D003Q** | SH7058, 1 MB | 519 | 240 | — |
| Forester | 2011 | FB20 | MT | USA | **EP5D202A** | SH7058, 1 MB | 516 | 240 | — |
| Forester | 2011 | FB25 | 4AT | not confirmed | **EP5DB00H** | SH7058, 1 MB | 416 | 240 | — |
| Forester | 2011 | FB25 | AT | USA | **EP5D201D** | SH7058, 1 MB | 510 | 240 | — |
| Forester | 2011 | FB25 | AT | USA | **EP5D202B** | SH7058, 1 MB | 516 | 240 | — |
| Forester | 2011 | FB25 | AT | USA | **EP5D402D** | SH7058, 1 MB | 540 | 240 | — |
| Forester | 2011 | FB25 | AT | USA | **EP5D600B** | SH7058, 1 MB | 528 | 240 | — |
| Forester | 2011 | FB25 | AT | USA | **EP5DB00B** | SH7058, 1 MB | 522 | 240 | — |
| Forester | 2011 | FB25 | AT | USA | **EP5DB00D** | SH7058, 1 MB | 526 | 240 | — |
| Forester | 2011 | FB25 | MT | USA | **EP5D400C** | SH7058, 1 MB | 534 | 240 | — |
| Forester | 2011 | FB25 | MT | USA | **EP5DA00A** | SH7058, 1 MB | 534 | 240 | — |
| Forester | 2011 | FB25 | MT | USA | **EP5DA00C** | SH7058, 1 MB | 534 | 240 | — |
| Forester | 2012 | FB20 | 4AT | not confirmed | **EP5GC00j** | SH7058, 1 MB | 582 | 242 | — |
| Forester | 2012 | FB20 | 4AT | not confirmed | **EP5GC00n** | SH7058, 1 MB | 584 | 242 | — |
| Forester | 2012 | FB25 | not confirmed | not confirmed | **EP5F101h** | SH7058, 1 MB | 525 | 242 | — |
| Forester | 2012 | FB25 | 4AT | not confirmed | **EP5GC00h** | SH7058, 1 MB | 522 | 242 | — |
| Forester | 2012 | FB25 | 4AT | not confirmed | **EP5GC00k** | SH7058, 1 MB | 522 | 242 | — |
| Forester | 2012 | FB25 | 4AT | not confirmed | **EP5GC00l** | SH7058, 1 MB | 522 | 242 | — |
| Forester | 2012 | FB25 | AT | USA | **EP5G211b** | SH7058, 1 MB | 541 | 242 | — |
| Forester | 2012 | FB25 | AT | USA | **EP5G300b** | SH7058, 1 MB | 534 | 242 | — |
| Forester | 2012 | FB25 | AT | USA | **EP5GC00b** | SH7058, 1 MB | 523 | 242 | — |
| Forester | 2012 | FB25 | AT | USA | **EP5GC00d** | SH7058, 1 MB | 538 | 242 | — |
| Forester | 2012 | FB25 | MT | Australia | **EP5D202N** | SH7058, 1 MB | 414 | 240 | — |
| Forester | 2012 | FB25 | MT | USA | **EP5G211a** | SH7058, 1 MB | 535 | 242 | — |
| Forester | 2012 | FB25 | MT | USA | **EP5G900a** | SH7058, 1 MB | 535 | 242 | — |
| Forester | 2012 | FB25 | MT | USA | **EP5G900c** | SH7058, 1 MB | 526 | 242 | — |
| Forester | 2013 | FB20 | 6MT | not confirmed | **EA1M201V** | SH72531, 1.25 MB | 794 | 205 | SUBUDS |
| Forester | 2013 | FB20 | 6MT | not confirmed | **EA1M202G** | SH72531, 1.25 MB | 794 | 205 | SUBUDS |
| Forester | 2013 | FB20 | 6MT | not confirmed | **EA1M203I** | SH72531, 1.25 MB | 794 | 205 | SUBUDS |
| Forester | 2013 | FB20 | 6MT | not confirmed | **EA1M220K** | SH72531, 1.25 MB | 809 | 205 | SUBUDS |
| Forester | 2013 | FB20 | 6MT | not confirmed | **EA1M220X** | SH72531, 1.25 MB | 801 | 205 | SUBUDS |
| Forester | 2013 | FB20 | AT | Europe | **EP5D700X** | SH7058, 1 MB | 487 | 240 | — |
| Forester | 2013 | FB20 | CVT | not confirmed | **EA1M202H** | SH72531, 1.25 MB | 797 | 205 | SUBUDS |
| Forester | 2013 | FB20 | CVT | not confirmed | **EA1M202L** | SH72531, 1.25 MB | 797 | 205 | SUBUDS |
| Forester | 2013 | FB20 | CVT | not confirmed | **EA1M220Z** | SH72531, 1.25 MB | 805 | 205 | SUBUDS |
| Forester | 2013 | FB20 | CVT | not confirmed | **EA1M221J** | SH72531, 1.25 MB | 806 | 205 | SUBUDS |
| Forester | 2013 | FB20 | CVT | not confirmed | **EA1M230W** | SH72531, 1.25 MB | 792 | 205 | SUBUDS |
| Forester | 2013 | FB20 | CVT | not confirmed | **EA1M230Y** | SH72531, 1.25 MB | 803 | 205 | SUBUDS |
| Forester | 2013 | FB25 | AT | USA | **EP5H200b** | SH7058, 1 MB | 542 | 208 | — |
| Forester | 2013 | FB25 | AT | USA | **EP5H500b** | SH7058, 1 MB | 541 | 208 | — |
| Forester | 2013 | FB25 | AT | USA | **EP5H500d** | SH7058, 1 MB | 529 | 208 | — |
| Forester | 2013 | FB25 | CVT | not confirmed | **EA1M230T** | SH72531, 1.25 MB | 792 | 205 | SUBUDS |
| Forester | 2013 | FB25 | CVT | not confirmed | **EA1M230U** | SH72531, 1.25 MB | 804 | 205 | SUBUDS |
| Forester | 2013 | FB25 | MT | USA | **EP5H200a** | SH7058, 1 MB | 540 | 208 | — |
| Forester | 2013 | FB25 | MT | USA | **EP5H500a** | SH7058, 1 MB | 524 | 208 | — |
| Forester | 2013 | FB25 | MT | USA | **EP5H500c** | SH7058, 1 MB | 523 | 208 | — |
| Forester | 2014 | FB20 | 6MT | not confirmed | **EA1M801I** | SH72531, 1.25 MB | 807 | 213 | SUBUDS |
| Forester | 2014 | FB20 | CVT | not confirmed | **EA1M801J** | SH72531, 1.25 MB | 807 | 213 | SUBUDS |
| Forester | 2014 | FB20 | CVT | not confirmed | **EA1M810W** | SH72531, 1.25 MB | 808 | 213 | SUBUDS |
| Forester | 2014 | FB25 | CVT | not confirmed | **EA1M220F** | SH72531, 1.25 MB | 809 | 205 | SUBUDS |
| Forester | 2014 | FB25 | CVT | not confirmed | **EA1M220N** | SH72531, 1.25 MB | 808 | 205 | SUBUDS |
| Forester | 2014 | FB25 | CVT | not confirmed | **EA1M220P** | SH72531, 1.25 MB | 793 | 205 | SUBUDS |
| Forester | 2014 | FB25 | CVT | not confirmed | **EA1M810T** | SH72531, 1.25 MB | 807 | 213 | SUBUDS |
| Forester | 2014 | FB25 | CVT | USA | **EA1M500B** | SH72531, 1.25 MB | 813 | 205 | SUBUDS |
| Forester | 2014 | FB25 | CVT | USA | **EA1M511B** | SH72531, 1.25 MB | 808 | 205 | SUBUDS |
| Forester | 2014 | FB25 | CVT | USA | **EA1M511D** | SH72531, 1.25 MB | 808 | 205 | SUBUDS |
| Forester | 2014 | FB25 | MT | USA | **EA1M511A** | SH72531, 1.25 MB | 813 | 205 | SUBUDS |
| Forester | 2014 | FB25 | MT | USA | **EA1M511C** | SH72531, 1.25 MB | 808 | 205 | SUBUDS |
| Forester | 2015 | FB20 | CVT | not confirmed | **EA1M910Z** | SH72531, 1.25 MB | 806 | 213 | SUBUDS |
| Forester | 2015 | FB25 | CVT | USA | **EA1M701B** | SH72531, 1.25 MB | 823 | 213 | SUBUDS |
| Forester | 2015 | FB25 | CVT | USA | **EA1M811B** | SH72531, 1.25 MB | 799 | 213 | SUBUDS |
| Forester | 2015 | FB25 | CVT | USA | **EA1M811D** | SH72531, 1.25 MB | 799 | 213 | SUBUDS |
| Forester | 2015 | FB25 | MT | USA | **EA1M701A** | SH72531, 1.25 MB | 823 | 213 | SUBUDS |
| Forester | 2015 | FB25 | MT | USA | **EA1M702A** | SH72531, 1.25 MB | 823 | 213 | SUBUDS |
| Forester | 2015 | FB25 | MT | USA | **EA1M811A** | SH72531, 1.25 MB | 799 | 213 | SUBUDS |
| Forester | 2015 | FB25 | MT | USA | **EA1M811C** | SH72531, 1.25 MB | 799 | 213 | SUBUDS |
| Forester | 2016 | FB20 | 6MT | not confirmed | **EA1W401p** | SH72531, 1.25 MB | 833 | 213 | SUBUDS |
| Forester | 2016 | FB20 | CVT | not confirmed | **EA1W401q** | SH72531, 1.25 MB | 725 | 213 | SUBUDS |
| Forester | 2016 | FB20 | CVT | Malaysia | **EA1W310j** | SH72531, 1.25 MB | 831 | 205 | SUBUDS |
| Forester | 2016 | FB25 | CVT | not confirmed | **EB4J400U** | SH72531, 1.25 MB | 854 | 244 | SUBUDS |
| Forester | 2016 | FB25 | CVT | not confirmed | **EB4J500U** | SH72531, 1.25 MB | 854 | 244 | SUBUDS |
| Forester | 2016 | FB25 | CVT | USA | **EA1T500V** | SH72531, 1.25 MB | 824 | 186 | SUBUDS |
| Forester | 2016 | FB25 | CVT | USA | **EA1T500X** | SH72531, 1.25 MB | 835 | 186 | SUBUDS |
| Forester | 2016 | FB25 | MT | USA | **EA1T500U** | SH72531, 1.25 MB | 824 | 186 | SUBUDS |
| Forester | 2016 | FB25 | MT | USA | **EA1T500W** | SH72531, 1.25 MB | 855 | 186 | SUBUDS |
| Forester | 2017 | FB25 | CVT | Canada | **EB4J340S** | SH72531, 1.25 MB | 830 | 244 | SUBUDS |
| Forester | 2017 | FB25 | CVT | USA | **EB4J321R** | SH72531, 1.25 MB | 828 | 244 | SUBUDS |
| Forester | 2017 | FB25 | CVT | USA | **EB4J340R** | SH72531, 1.25 MB | 830 | 244 | SUBUDS |
| Forester | 2017 | FB25 | MT | Canada | **EB4L100X** | SH72531, 1.25 MB | 823 | 244 | SUBUDS |
| Forester | 2017 | FB25 | MT | USA | **EB4L100W** | SH72531, 1.25 MB | 823 | 244 | SUBUDS |
| Forester | 2018 | FB20 | 6MT | not confirmed | **EA1W601d** | SH72531, 1.25 MB | 836 | 213 | SUBUDS |
| Forester | 2018 | FB20 | CVT | not confirmed | **EA1W601e** | SH72531, 1.25 MB | 836 | 213 | SUBUDS |
| Forester | 2018 | FB25 | CVT | not confirmed | **EB4P030U** | SH72531, 1.25 MB | 855 | 244 | SUBUDS |
| Forester | 2018 | FB25 | CVT | USA | **EB4S200R** | SH72531, 1.25 MB | 835 | 244 | SUBUDS |
| Forester | 2018 | FB25 | MT | USA | **EB4P020W** | SH72531, 1.25 MB | 822 | 244 | SUBUDS |
| Forester | 2019 | FB20 | CVT | not confirmed | **XH3M302t** | MPC574xR, 1.5 MB | 1211 | 234 | SUBUDS |
| Forester | 2019 | FB20 | CVT | not confirmed | **XH3M400u** | MPC574xR, 1.5 MB | 1211 | 234 | SUBUDS |
| Forester | 2019 | FB20 | CVT | not confirmed | **XH3M400v** | MPC574xR, 1.5 MB | 1205 | 234 | SUBUDS |
| Forester | 2019 | FB20 | CVT | not confirmed | **XHVK702S** | MPC574xR, 4 MB | 1256 | 272 | SUBUDS |
| Forester | 2019 | FB20 | CVT | not confirmed | **XHVK702T** | MPC574xR, 4 MB | 1260 | 272 | SUBUDS |
| Forester | 2019 | FB20 | CVT | not confirmed | **XS1L300A** | MPC574xR, 1.5 MB | 701 | 232 | SUBUDS |
| Forester | 2019 | FB20 | CVT | not confirmed | **XS1L300B** | MPC574xR, 1.5 MB | 701 | 232 | SUBUDS |
| Forester | 2019 | FB20 | CVT | not confirmed | **XS1L300D** | MPC574xR, 1.5 MB | 702 | 232 | SUBUDS |
| Forester | 2019 | FB20 | CVT | not confirmed | **XS1L301E** | MPC574xR, 1.5 MB | 702 | 232 | SUBUDS |
| Forester | 2019 | FB20 | CVT | not confirmed | **XS1L301F** | MPC574xR, 1.5 MB | 701 | 232 | SUBUDS |
| Forester | 2019 | FB20 | CVT | not confirmed | **XS1L400C** | MPC574xR, 1.5 MB | 700 | 232 | SUBUDS |
| Forester | 2019 | FB25 | CVT | GDM | **XE1F500D** | MPC574xR, 4 MB | 1295 | 263 | SUBUDS |
| Forester | 2019 | FB25 | CVT | GDM | **XE1F500E** | MPC574xR, 4 MB | 1294 | 263 | SUBUDS |
| Forester | 2019 | FB25 | CVT | GDM | **XE1F600B** | MPC574xR, 4 MB | 1299 | 263 | SUBUDS |
| Forester | 2019 | FB25 | CVT | GDM | **XE1F700G** | MPC574xR, 4 MB | 1293 | 263 | SUBUDS |
| Forester | 2019 | FB25 | CVT | USA | **XE1F501A** | MPC574xR, 4 MB | 1261 | 263 | SUBUDS |
| Forester | 2020 | FB20 | CVT | not confirmed | **XHVN042U00G** | MPC574xR, 4 MB | 1257 | 309 | SUBUDS |
| Forester | 2020 | FB20 | CVT | not confirmed | **XHVN051X00G** | MPC574xR, 4 MB | 1198 | 316 | SUBUDS |
| Forester | 2020 | FB25 | CVT | USA | **XE1M301a00G** | MPC574xR, 4 MB | 1270 | 315 | SUBUDS |
| Forester | 2020 | FB25 | CVT | USA | **XE1M501a00G** | MPC574xR, 4 MB | 1270 | 315 | SUBUDS |
| Forester | 2021 | FB20 | CVT | not confirmed | **XE1N100h00G** | MPC574xR, 4 MB | 1206 | 338 | SUBUDS |
| Forester | 2021 | FB20 | CVT | not confirmed | **XH3S002t00G** | MPC574xR, 1.5 MB | 1205 | 330 | SUBUDS |
| Forester | 2021 | FB20 | CVT | not confirmed | **XHVQ201S00G** | MPC574xR, 4 MB | 1194 | 341 | SUBUDS |
| Forester | 2021 | FB20 | CVT | not confirmed | **XHVR103U00G** | MPC574xR, 4 MB | 1253 | 332 | SUBUDS |
| Forester | 2021 | FB20 | CVT | not confirmed | **XHVR103V00G** | MPC574xR, 4 MB | 1253 | 332 | SUBUDS |
| Forester | 2021 | FB20 | CVT | not confirmed | **XHVR201R00G** | MPC574xR, 4 MB | 1194 | 341 | SUBUDS |
| Forester | 2021 | FB25 | CVT | USA | **XE1P101a00G** | MPC574xR, 4 MB | 1256 | 341 | SUBUDS |
| Forester | not confirmed | FB25 | CVT | Europe | **EB4J320T** | SH72531, 1.25 MB | 849 | 244 | SUBUDS |

</details>

<details>
<summary><b>Legacy and Outback</b>: 43 ROMs, 2013–2020</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Entries | DTCs | Logging |
|---|---|---|---|---|---|---|---|---|---|
| Legacy | 2013 | FB20 | CVT | not confirmed | **EA1L202l** | SH72531, 1.25 MB | 772 | 203 | SUBUDS |
| Legacy | 2013 | FB25 | CVT | not confirmed | **EA1L202j** | SH72531, 1.25 MB | 737 | 203 | SUBUDS |
| Legacy | 2013 | FB25 | CVT | not confirmed | **EA1L203k** | SH72531, 1.25 MB | 737 | 203 | SUBUDS |
| Legacy | 2013 | FB25 | CVT | USA | **EA1P100d** | SH72531, 1.25 MB | 763 | 0 | SUBUDS |
| Legacy | 2013 | FB25 | CVT | USA | **EA1P101d** | SH72531, 1.25 MB | 763 | 203 | SUBUDS |
| Legacy | 2013 | FB25 | CVT | USA | **EA1P300d** | SH72531, 1.25 MB | 754 | 203 | SUBUDS |
| Legacy | 2013 | FB25 | CVT | USA | **EA1P300f** | SH72531, 1.25 MB | 760 | 203 | SUBUDS |
| Legacy | 2013 | FB25 | MT | USA | **EA1P300e** | SH72531, 1.25 MB | 759 | 203 | SUBUDS |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GA01F** | SH72531, 1.25 MB | 839 | 244 | SUBUDS |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GA01I** | SH72531, 1.25 MB | 838 | 244 | SUBUDS |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GA01J** | SH72531, 1.25 MB | 816 | 244 | SUBUDS |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GB02G** | SH72531, 1.25 MB | 838 | 244 | SUBUDS |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GB02H** | SH72531, 1.25 MB | 822 | 244 | SUBUDS |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GF00E** | SH72531, 1.25 MB | 822 | 244 | SUBUDS |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GF00e** | SH72531, 1.25 MB | 822 | 244 | SUBUDS |
| Legacy | 2015 | FB25 | CVT | USA | **EB4G400C** | SH72531, 1.25 MB | 809 | 244 | SUBUDS |
| Legacy | 2015 | FB25 | CVT | USA | **EB4G401C** | SH72531, 1.25 MB | 809 | 244 | SUBUDS |
| Legacy | 2015 | FB25 | CVT | USA | **EB4GE00B** | SH72531, 1.25 MB | 810 | 244 | SUBUDS |
| Legacy | 2015 | FB25 | CVT | USA | **EB4GE00C** | SH72531, 1.25 MB | 827 | 244 | SUBUDS |
| Legacy | 2015 | FB25 | CVT | USA | **EB4GE00c** | SH72531, 1.25 MB | 826 | 244 | SUBUDS |
| Legacy | 2015 | FB25 | MT | Canada | **EB4GE00A** | SH72531, 1.25 MB | 812 | 244 | SUBUDS |
| Legacy | 2016 | FB25 | CVT | USA | **EB4I330B** | SH72531, 1.25 MB | 802 | 244 | SUBUDS |
| Legacy | 2016 | FB25 | CVT | USA | **EB4I330C** | SH72531, 1.25 MB | 819 | 244 | SUBUDS |
| Legacy | 2016 | FB25 | MT | Canada | **EB4I330A** | SH72531, 1.25 MB | 804 | 244 | SUBUDS |
| Legacy | 2017 | FB25 | CVT | not confirmed | **EB4GB02E** | SH72531, 1.25 MB | 822 | 244 | SUBUDS |
| Legacy | 2017 | FB25 | CVT | not confirmed | **EB4I501F** | SH72531, 1.25 MB | 819 | 244 | SUBUDS |
| Legacy | 2017 | FB25 | CVT | not confirmed | **EB4I512H** | SH72531, 1.25 MB | 823 | 244 | SUBUDS |
| Legacy | 2017 | FB25 | CVT | not confirmed | **EB4I600H** | SH72531, 1.25 MB | 825 | 244 | SUBUDS |
| Legacy | 2017 | FB25 | CVT | USA | **EB4I530B** | SH72531, 1.25 MB | 787 | 244 | SUBUDS |
| Legacy | 2017 | FB25 | CVT | USA | **EB4I530C** | SH72531, 1.25 MB | 790 | 244 | SUBUDS |
| Legacy | 2017 | FB25 | MT | Canada | **EB4I530A** | SH72531, 1.25 MB | 790 | 244 | SUBUDS |
| Legacy | 2018 | FB25 | CVT | not confirmed | **EB4T500E** | SH72531, 1.25 MB | 840 | 245 | SUBUDS |
| Legacy | 2018 | FB25 | CVT | USA | **EB4S100C** | SH72531, 1.25 MB | 781 | 244 | SUBUDS |
| Legacy | 2018 | FB25 | CVT | USA | **EB4T400C** | SH72531, 1.25 MB | 784 | 244 | SUBUDS |
| Legacy | 2019 | FB25 | CVT | not confirmed | **EB4V400H** | SH72531, 1.25 MB | 841 | 245 | SUBUDS |
| Legacy | 2019 | FB25 | CVT | not confirmed | **EB4V400Q** | SH72531, 1.25 MB | 815 | 245 | SUBUDS |
| Legacy | 2019 | FB25 | CVT | not confirmed | **EB4V700E** | SH72531, 1.25 MB | 842 | 245 | SUBUDS |
| Legacy | 2019 | FB25 | CVT | USA | **EB4V600C** | SH72531, 1.25 MB | 781 | 246 | SUBUDS |
| Legacy | 2020 | FB25 | CVT | not confirmed | **EB4X100E** | SH72531, 1.25 MB | 867 | 245 | SUBUDS |
| Legacy | 2020 | FB25 | CVT | USA | **XE1J301m00G** | MPC574xR, 4 MB | 1268 | 277 | SUBUDS |
| Legacy | 2020 | FB25 | CVT | USA | **XE1J301n00G** | MPC574xR, 4 MB | 1268 | 277 | SUBUDS |
| Outback | 2013 | FB25 | MT | USA | **EA1P102c** | SH72531, 1.25 MB | 763 | 203 | SUBUDS |
| Outback | 2013 | FB25 | MT | USA | **EA1P300c** | SH72531, 1.25 MB | 760 | 203 | SUBUDS |

</details>

<details>
<summary><b>BRZ (2013–2020)</b>: 55 ROMs, 2013–2020</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Entries | DTCs | Logging |
|---|---|---|---|---|---|---|---|---|---|
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1J700B** | SH72531, 1.25 MB | 421 | 195 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1J700K** | SH72531, 1.25 MB | 434 | 195 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA00C** | SH72531, 1.25 MB | 439 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA00K** | SH72531, 1.25 MB | 435 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA01C** | SH72531, 1.25 MB | 439 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA01D** | SH72531, 1.25 MB | 439 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA01O** | SH72531, 1.25 MB | 439 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA01P** | SH72531, 1.25 MB | 437 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA02A** | SH72531, 1.25 MB | 438 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA02B** | SH72531, 1.25 MB | 438 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA02P** | SH72531, 1.25 MB | 438 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JD00C** | SH72531, 1.25 MB | 439 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JE00I** | SH72531, 1.25 MB | 439 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JF00A** | SH72531, 1.25 MB | 437 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JF00D** | SH72531, 1.25 MB | 439 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JF10I** | SH72531, 1.25 MB | 433 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JF20Q** | SH72531, 1.25 MB | 433 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JF40C** | SH72531, 1.25 MB | 439 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JF40D** | SH72531, 1.25 MB | 439 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JK00A** | SH72531, 1.25 MB | 407 | 198 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JK00C** | SH72531, 1.25 MB | 429 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JK00D** | SH72531, 1.25 MB | 429 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JK00G** | SH72531, 1.25 MB | 406 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JK00P** | SH72531, 1.25 MB | 394 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JK01I** | SH72531, 1.25 MB | 406 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JN00B** | SH72531, 1.25 MB | 397 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JN00K** | SH72531, 1.25 MB | 384 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JN01A** | SH72531, 1.25 MB | 397 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JN10C** | SH72531, 1.25 MB | 416 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **ZA1JA00G** | SH72531, 1.25 MB | 438 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **ZA1JA01G** | SH72531, 1.25 MB | 438 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **ZA1JA01J** | SH72531, 1.25 MB | 435 | 197 | SUBUDS |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **ZA1JK00N** | SH72531, 1.25 MB | 409 | 198 | SUBUDS |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **ZA1JU01A** | SH72531, 1.25 MB | 394 | 199 | SUBUDS |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **ZA1JV00C** | SH72531, 1.25 MB | 416 | 186 | SUBUDS |
| BRZ | 2013 | FA20 | 6AT | not confirmed | **ZA1JA00F** | SH72531, 1.25 MB | 439 | 197 | SUBUDS |
| BRZ | 2013 | FA20 | 6AT | not confirmed | **ZA1JA02I** | SH72531, 1.25 MB | 439 | 197 | SUBUDS |
| BRZ | 2013 | FA20 | 6AT | not confirmed | **ZA1JA02K** | SH72531, 1.25 MB | 435 | 197 | SUBUDS |
| BRZ | 2013 | FA20 | 6AT | not confirmed | **ZA1JA02O** | SH72531, 1.25 MB | 439 | 197 | SUBUDS |
| BRZ | 2013 | FA20 | 6MT | not confirmed | **ZA1JA00E** | SH72531, 1.25 MB | 439 | 197 | SUBUDS |
| BRZ | 2013 | FA20 | 6MT | not confirmed | **ZA1JA02G** | SH72531, 1.25 MB | 438 | 197 | SUBUDS |
| BRZ | 2013 | FA20 | 6MT | not confirmed | **ZA1JA02H** | SH72531, 1.25 MB | 438 | 197 | SUBUDS |
| BRZ | 2013 | FA20 | 6MT | not confirmed | **ZA1JA02J** | SH72531, 1.25 MB | 435 | 197 | SUBUDS |
| BRZ | 2013 | FA20 | 6MT | not confirmed | **ZA1JA02N** | SH72531, 1.25 MB | 439 | 197 | SUBUDS |
| BRZ | 2013 | FA20 | AT | USA | **ZA1JB01D** | SH72531, 1.25 MB | 439 | 197 | SUBUDS |
| BRZ | 2013 | FA20 | MT | USA | **ZA1J700C** | SH72531, 1.25 MB | 433 | 195 | SUBUDS |
| BRZ | 2013 | FA20 | MT | USA | **ZA1JB01C** | SH72531, 1.25 MB | 439 | 197 | SUBUDS |
| BRZ | 2014 | FA20 | MT | USA | **ZA1JB00C** | SH72531, 1.25 MB | 439 | 197 | SUBUDS |
| BRZ | 2017 | FA20 | AT | USA | **ZA1JK01D** | SH72531, 1.25 MB | 429 | 186 | SUBUDS |
| BRZ | 2017 | FA20 | MT | USA | **ZA1JK10C** | SH72531, 1.25 MB | 430 | 186 | SUBUDS |
| BRZ | 2018 | FA20 | AT | USA | **ZA1JN11D** | SH72531, 1.25 MB | 416 | 186 | SUBUDS |
| BRZ | 2018 | FA20 | MT | USA | **ZA1JN20C** | SH72531, 1.25 MB | 416 | 186 | SUBUDS |
| BRZ | 2019 | FA20 | AT | USA | **ZA1JS01D** | SH72531, 1.25 MB | 416 | 186 | SUBUDS |
| BRZ | 2019 | FA20 | MT | USA | **ZA1JS10C** | SH72531, 1.25 MB | 416 | 186 | SUBUDS |
| BRZ | 2020 | FA20 | AT | USA | **ZA1JV01D** | SH72531, 1.25 MB | 416 | 186 | SUBUDS |

</details>

<details>
<summary><b>BRZ and GR86 (2022+)</b>: 30 ROMs</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Entries | DTCs | Logging |
|---|---|---|---|---|---|---|---|---|---|
| BRZ / GR86 | not confirmed | FA24 | not confirmed | not confirmed | **XF2L710e00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | not confirmed | not confirmed | **XF2L710g00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | not confirmed | not confirmed | **XF2P510e00G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L100B00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L100D00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L100H00G** | MPC574xR, 4 MB | 359 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L100T00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L101Z00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L300B00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L300T00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2P100B00G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2P100T00G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2P300B00G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2P300T00G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2L100A00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2L100X00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2L101b00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2L300A00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2L300X00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2L500A00G** | MPC574xR, 4 MB | 347 | 363 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2M300C00G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2P100A00G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2P100X00G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2P300A00G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2P300X00G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2Q200EA0G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2Q200HA0G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2T050AC0G** | MPC574xR, 4 MB | 347 | 447 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2T050CC0G** | MPC574xR, 4 MB | 347 | 447 | SUBUDS |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZSUB000fz0G** | MPC574xR, 4 MB | 347 | 442 | SUBUDS |

These ROMs carry no model year or model; their copyright years are 2021–2025. Each base calibration comes as a set of four (manual and automatic, two builds each); which builds are the BRZ and which the GR86 isn't confirmed. Transmission is from each ROM's own descriptor; the XF2… ROMs' descriptor isn't decoded yet.

</details>

<details>
<summary><b>Model not confirmed</b>: 47 ROMs</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Entries | DTCs | Logging |
|---|---|---|---|---|---|---|---|---|---|
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5D003R** | SH7058, 1 MB | 532 | 240 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5D004K** | SH7058, 1 MB | 526 | 240 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5D004L** | SH7058, 1 MB | 529 | 240 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5D202V** | SH7058, 1 MB | 416 | 240 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5F300W** | SH7058, 1 MB | 605 | 246 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5F300o** | SH7058, 1 MB | 599 | 246 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5F300r** | SH7058, 1 MB | 587 | 246 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5F300s** | SH7058, 1 MB | 466 | 246 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5F300v** | SH7058, 1 MB | 456 | 246 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5I500U** | SH7058, 1 MB | 604 | 215 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5L000j** | SH7058, 1 MB | 614 | 246 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5Q200U** | SH7058, 1 MB | 609 | 215 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5Q200v** | SH7058, 1 MB | 464 | 246 | — |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1F500A** | MPC574xR, 4 MB | 1261 | 263 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1M300A00G** | MPC574xR, 4 MB | 1295 | 315 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1M300B00G** | MPC574xR, 4 MB | 1322 | 315 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1M300C00G** | MPC574xR, 4 MB | 1295 | 315 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1M300D00G** | MPC574xR, 4 MB | 1322 | 315 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1M300E00G** | MPC574xR, 4 MB | 1314 | 315 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1M300a00G** | MPC574xR, 4 MB | 1270 | 315 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3J2B0J** | MPC574xR, 1.5 MB | 1296 | 229 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3J2C0A** | MPC574xR, 1.5 MB | 1155 | 229 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3J2C0C** | MPC574xR, 1.5 MB | 1137 | 229 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3J2C0D** | MPC574xR, 1.5 MB | 1138 | 229 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3J2C0E** | MPC574xR, 1.5 MB | 1155 | 229 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3J2C0F** | MPC574xR, 1.5 MB | 1156 | 229 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3JA00D** | MPC574xR, 1.5 MB | 1138 | 234 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3N600A** | MPC574xR, 1.5 MB | 1154 | 240 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3N600B** | MPC574xR, 1.5 MB | 1155 | 240 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3N600C** | MPC574xR, 1.5 MB | 1136 | 240 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3N600D** | MPC574xR, 1.5 MB | 1137 | 240 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3N600E** | MPC574xR, 1.5 MB | 1154 | 240 | SUBUDS |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3N600F** | MPC574xR, 1.5 MB | 1155 | 240 | SUBUDS |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EA1L201l** | SH72531, 1.25 MB | 772 | 203 | SUBUDS |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EA1M201F** | SH72531, 1.25 MB | 797 | 205 | SUBUDS |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EA1M202U** | SH72531, 1.25 MB | 793 | 205 | SUBUDS |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EA1M800J** | SH72531, 1.25 MB | 807 | 213 | SUBUDS |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EA1W310e** | SH72531, 1.25 MB | 831 | 213 | SUBUDS |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EB4G500E** | SH72531, 1.25 MB | 821 | 244 | SUBUDS |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EB4G801E** | SH72531, 1.25 MB | 821 | 244 | SUBUDS |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EB4GA00e** | SH72531, 1.25 MB | 822 | 244 | SUBUDS |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EB4K010V** | SH72531, 1.25 MB | 845 | 244 | SUBUDS |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EB4P000T** | SH72531, 1.25 MB | 825 | 244 | SUBUDS |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EB4R001E** | SH72531, 1.25 MB | 840 | 245 | SUBUDS |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EM2E102N** | SH72531, 1.25 MB | 743 | 229 | SUBUDS |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **EA1T000I** | SH72531, 1.25 MB | 822 | 186 | SUBUDS |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **EA1W400p** | SH72531, 1.25 MB | 833 | 213 | SUBUDS |

</details>


Calibration IDs that differ only in a letter or a digit are different calibrations, even for the same car and model
year: use the definition for your exact ID, since flashing with a definition for another ID will corrupt the
calibration.

## Units

Every table whose unit depends on the system has both an imperial and a metric scale.

- **RomRaider:** one file with both. Tables open in: temperatures in **°F** (°C), pressures in **psia** for absolute
  and **psi** for relative pressures (kPa, and mmHg as the ECU stores them), fuel rail pressure in **psi** (MPa),
  torque in **ft-lb** (Nm), vehicle speed in **km/h** as stored (mph). Switch scales from the table's View menu.
- **EcuFlash:** has one scale per table, so there are two sets. **Imperial**: °F, psi, ft-lb, mph. **Metric**: °C,
  kPa (MPa for rail pressure), Nm, km/h.
- Units both systems use (g/rev, g/s, RPM, %, degrees, lambda, multipliers) are the same everywhere; engine load is
  in g/rev.
- **Logger:** every parameter with a unit-specific value offers both, and its first unit is the RomRaider default, so
  RomRaider's live marker on table axes lines up without changing anything.

## Known issues

- **Keep a stock read.** Start from a known good stock read, change little at a time and log everything.
- **Not tested on a car.** No edited ROM from these definitions has been flashed yet, with any tool.
- **Checksum.** A ROM with a bad checksum won't run. RomRaider corrects it on save for every supported ROM, and
  EcuFlash for the SH7058 and 2013–2020 BRZ ROMs. Run `tools/checksum.py verify` on every file before you flash it,
  and `fix` if it fails.
- **Images from dealer software.** Most supported ROMs come from Subaru's dealer software, which leaves out the boot
  block; a read from a car has it. The definitions only use the calibration and code areas, which are the same.
- **Trouble codes without a name.** Some maker-specific codes (and a few newer standard ones) show the code alone,
  for example `(P1C00)`.
- **2022+ BRZ / GR86:** model years and the BRZ / GR86 split aren't in these ROMs; the list shows transmission only.
- **Logging:** SUBUDS isn't in a RomRaider release yet and hasn't been run on a car (see [Logging](#logging)).

## Reading your ECU

Read your ECU and keep that stock file somewhere safe before you change anything. A complete read is exactly the size
below; a smaller file stopped partway and isn't usable. If the reading tool doesn't show a calibration ID, that's
fine: the ID is inside the file (open it with these definitions, or [submit it](#submitting-a-rom) and I'll identify
it).

| ECU | Cars | Complete read |
|---|---|---|
| SH7058, 1 MB | 2011–2016 Impreza, XV / Crosstrek, Forester | 1,048,576 bytes |
| SH72531, 1.25 MB | 2013–2020 Impreza, XV / Crosstrek, Forester, Legacy, Outback; 2013–2020 BRZ | 1,310,720 bytes |
| MPC574xR, 1.5 MB | 2017–2021 Impreza, XV / Crosstrek, Forester (EH3…, XH3…, XS1…) | 1,589,248 bytes |
| MPC574xR, 4 MB | 2019–2021 Impreza, XV / Crosstrek, Forester, Legacy (XE1…, XHV…); 2022+ BRZ and GR86 | 4,079,616 bytes |

FastECU lists read protocols for the SH72531 ECU ("Denso SH72531") and the MPC574xR ECUs (Denso "1N83M", 1.5 MB and
4 MB), and its reads give the layout these definitions use. EcuFlash reads and flashes the SH7058 ECU and the 2013–2020
BRZ. I haven't tested reading with these tools on these ECUs myself.

## Submitting a ROM

Have a ROM that isn't supported? Open a [ROM submission](../../issues/new?template=rom_submission.yml) issue. Please
send a **raw `.bin` read of a stock ECU**, not a modified tune and not a container format from a flashing tool (those
can contain your VIN). Issue attachments are public, so don't include anything you wouldn't post publicly.

## Reporting a problem

If a table looks wrong, a scaling doesn't match what you log, or something behaves differently on the car, open a
[bug report](../../issues/new?template=bug_report.yml) with the ROM ID, the table name and, ideally, a log.

## Support the project

These definitions are free and take a lot of time to build, check and maintain across every ROM. If they saved you
time or helped your tune, you can chip in by [donating through PayPal](https://paypal.me/jengacat). It's entirely
optional, and it helps cover tools, hardware and the time that goes into new platforms.

## License

Copyright (C) 2026 Jengacat.

The definitions, logger files, documentation and tools in this repository are free software: you can redistribute
them and/or modify them under the terms of the GNU General Public License, version 3, as published by the Free
Software Foundation. See [LICENSE](LICENSE) for the full text. They are distributed in the hope that they will be
useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR
PURPOSE.

## Disclaimer

Modifying an engine ECU can damage the engine, void warranties, and may not be legal for road use (including
emissions rules) where you live.
These files are provided as-is, without warranty of any kind. You are responsible for what you flash to a car.
Subaru, Impreza, XV, Crosstrek, Forester, Legacy, Outback, BRZ and other Subaru model, trim and feature names are
trademarks of Subaru Corporation or its affiliates; GR86 is a trademark of Toyota Motor Corporation. Other product and
company names (including Tactrix, OpenPort, EcuFlash, RomRaider, FastECU, Denso, Renesas and NXP) are trademarks of
their respective owners. This project is not affiliated with or endorsed by any of them.

Generative AI tools were used in creating and maintaining this repository, including the analysis behind the
definitions, the documentation and the tooling. Check it against your own logs before relying on it.
