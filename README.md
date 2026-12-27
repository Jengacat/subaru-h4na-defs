# subaru-h4na-defs

RomRaider and EcuFlash definitions and logging tools for Subaru's naturally aspirated boxer-four engine ECUs, covering the FB16, FB20 and FB25 (Impreza, XV / Crosstrek, Forester, Legacy and Outback) and the FA20 and FA24 of the BRZ and GR86. The list of supported ROMs is below.

The definitions were built from my own analysis of stock ROMs. Every table in every ROM's definition is placed from
that ROM's own code, and its name and description come from what the code does with it. Tables whose purpose isn't
known yet are left out.

Across the 558 supported ROMs, each definition averages roughly **940 entries**: about 810 maps and curves and
about 130 single values and switches. On top of that, each has a switch for every trouble code (about 190 to 450,
depending on the ECU). The exact count for each ROM is in the [ROM lists](#rom-lists).

> **Status: beta.** Nothing here has been flashed to a car yet. Read the [known issues](#known-issues) before you use
> them, and always keep a stock read of the ECU.

## Downloads

Download the zip for the tool you use from the [releases](../../releases), or Universal for everything. Each has a
folder per ECU family, plus a `START_HERE.md` with the steps (up to v0.1.7.1-beta, the RomRaider and Logging zips have no
folders: there, the file name says the ECU):

| Zip | Contents |
|---|---|
| `subaru-h4na-defs_<version>_EcuFlash-Imperial.zip` | EcuFlash / FastECU definitions, imperial units |
| `subaru-h4na-defs_<version>_EcuFlash-Metric.zip` | EcuFlash / FastECU definitions, metric units |
| `subaru-h4na-defs_<version>_RomRaider.zip` | RomRaider definitions with their checksum plug-in |
| `subaru-h4na-defs_<version>_Logging.zip` | RomRaider logger definition: SUBUDS (SH72531 and MPC574xR ECUs, stock ROM) |
| `subaru-h4na-defs_<version>_Universal.zip` | All of the above in this repository's layout, with the READMEs |

| Folder | Cars |
|---|---|
| `SH7058/` | 2011–2016 Impreza, XV / Crosstrek and Forester (1 MB ECU; calibration IDs EP5…) |
| `SH72531/` | 2013–2020 Impreza, XV / Crosstrek, Forester, Legacy and Outback (1.25 MB ECU; EA1…, EB4…, EM2…) |
| `MPC574xR/` | 2017–2021 Impreza, XV / Crosstrek, Forester and Legacy (1.5 MB and 4 MB ECUs; EH3…, XH3…, XS1…, XE1…, XHV…) |
| `BRZ_SH72531/` | 2013–2020 BRZ (1.25 MB ECU; ZA1…) |
| `BRZ_GR86_MPC574xR/` | 2022+ BRZ and GR86 (4 MB ECU; ZF2…, XF2…, ZSUB…) |

The zips are as of their release; this repository always has the newest files (the [changelog](CHANGELOG.md) lists
what changed).

## Quick start

Check that your ROM is supported first: find its calibration ID in the [ROM lists](#rom-lists) below. [What's
included](#whats-included) describes every folder.

### Editing with RomRaider
1. Use **[RomRaider 1.1.1](https://github.com/RomRaider/RomRaider/releases)** (or later). It corrects the checksum on save
   for every supported ROM. Keep the `checksum/` folder next to the XML files, since that's where RomRaider loads the
   SH72531 checksum module from. Add your ECU's file from `definitions/romraider/` in RomRaider's Definition Manager:
   `H4NA_SH7058_RomRaider.xml`, `H4NA_SH72531_RomRaider.xml`, `H4NA_MPC574xR_RomRaider.xml`,
   `H4NA_BRZ_SH72531_RomRaider.xml` (2013–2020 BRZ) or `H4NA_BRZ_GR86_MPC574xR_RomRaider.xml` (2022+ BRZ and GR86).
   Having several installed is fine.
2. Open your ROM. Tables are grouped by purpose (Fueling, Ignition Timing, Idle, …) in tuning order.
3. Set the user level (Settings → User Level) to match what you want to see: **Beginner** and **Intermediate** cover
   normal tuning; **Debug** shows tables your ROM's own calibration doesn't use and tables of code paths it doesn't take.
   Also untick "List tables that are above my userlevel" if you want higher-level tables hidden rather than greyed out.

**Trouble codes (DTCs)** are in the Diagnostic Trouble Codes folder, one switch per code: on = the code can
set and report, off = it never sets. Disabling a trouble code is for off-road use only.

### Editing with EcuFlash or FastECU
Both read the EcuFlash-format files in `definitions/ecuflash/`. Pick a unit system: `Imperial/` (psi, °F, ft-lb, mph)
or `Metric/` (kPa / MPa, °C, Nm, km/h). You need your ECU's whole folder: its base files (`H4NA_…_BASE_EcuFlash.xml`, or
`H4NA_…_BASE_METRIC_EcuFlash.xml`) hold the table definitions, and each ROM's file only its addresses. Install only one
of the two sets: both use the same ROM IDs. Table folders are numbered in tuning order.

**Use a tool that can also read and flash your ECU.** EcuFlash does that for the SH7058 ECU and the 2013–2020 BRZ. For the
SH72531 ECU of the Impreza, XV / Crosstrek, Forester, Legacy and Outback, and for the MPC574xR ECUs (2022+ BRZ / GR86
included), use FastECU; don't edit those ROMs in EcuFlash.

- **EcuFlash (SH7058 and 2013–2020 BRZ only):** copy the `SH7058` or `BRZ_SH72531` folder into a folder under your EcuFlash
  metadata folder (for example `rommetadata/subaru/H4NA/`) and restart EcuFlash. Its user level (options, gear icon → User
  Level) works like RomRaider's: Beginner shows the core tables and Developer shows everything; tables above your level
  are greyed out. EcuFlash corrects the checksum on save for these ROMs. It can't open the MPC574xR ROMs at all: it has
  no memory model of their size.
- **FastECU:** in Edit → Settings, under "EcuFlash Definition Files Directory", choose the folder with the files
  (subfolders are searched too) and make sure EcuFlash definitions are enabled. Open your ROM and FastECU finds its
  definition by calibration ID, which also selects the right protocol. FastECU has no user levels, so every table is
  listed. On save it corrects the checksum of every ROM except the 1.5 MB MPC574xR ones (EH3…, XH3…, XS1…); use
  0.1.0-beta.9 or later, since older releases correct only one of the SH72531's two checksum tables. For the 1.5 MB ROMs it
  says the ROM size doesn't match and asks whether to save without correcting the checksum: say yes, then run the
  [checksum tool](tools/README.md#checksum)'s `fix`. I haven't tested these files in FastECU myself; this is from its
  source code.

The [EcuFlash README](definitions/ecuflash/README.md) has the details.

### Logging

Use **[RomRaider 1.2.0](https://github.com/RomRaider/RomRaider/releases)** or later and the file in `logger/`.

**SUBUDS** is the way to log these cars. It's a RomRaider logger protocol (in RomRaider since 1.2.0) that reads values
straight from the ECU's RAM over CAN, using diagnostic services the ECU allows without a security unlock, so it works
on a stock or tuned ROM with no reflash. One logger file, `logger/H4NA_Logger_SUBUDS.xml`, covers 390 ROMs: every
SH72531 and MPC574xR ROM in the [ROM lists](#rom-lists), with one logger protocol per ECU:

- **SH725XX**: the SH72531 ECUs, 2013–2020 BRZ included. 86 parameters across the ROMs.
- **MPC574XR**: the MPC574xR ECUs, 2022+ BRZ and GR86 included. 92 parameters across the ROMs.

Each ROM shows the parameters it has, at its own addresses: engine speed, load, airflow, pressures, temperatures, pedal
and throttle, ignition timing, fuel trims, IAM, feedback and total knock correction, and values standard logging can't
see, such as A/F lambda, requested torque, injector pulse widths, cam targets and errors per bank, gear, misfire counts,
TGV positions, switches and the radiator fan command. While you log, RomRaider's editor marks the live value on the
table axes.

SUBUDS also reads every pending and stored trouble code (Read Codes) and the learned values (Learning Table Values:
fine knock learning, A/F learning and IAM). It hasn't been run on one of these cars yet. If you try it, please
[open an issue](../../issues/new/choose) with how it went. Details: [logger README](logger/README.md#logging-with-subuds).

The logger file doesn't cover the **SH7058 ECU** (2011–2016, calibration IDs EP5…): it has no UDS logging. It answers
RomRaider's standard SSM logging; this repository has no logger file of its own for it yet.

## What's included

| Folder | Contents |
|---|---|
| `definitions/romraider/` | One file per ECU: `H4NA_SH7058_RomRaider.xml`, `H4NA_SH72531_RomRaider.xml`, `H4NA_MPC574xR_RomRaider.xml`, `H4NA_BRZ_SH72531_RomRaider.xml` (2013–2020 BRZ) and `H4NA_BRZ_GR86_MPC574xR_RomRaider.xml` (2022+ BRZ and GR86). Each corrects the checksum when you save, with the `checksum/` folder next to it (RomRaider 1.1.1 or later). |
| `definitions/ecuflash/Imperial/`, `definitions/ecuflash/Metric/` | The same definitions in EcuFlash format, in two unit systems (EcuFlash can't switch units itself); install one of the two. Each has a folder per ECU, with a base file per software family plus one small file per ROM. The `SH72531`, `MPC574xR` and `BRZ_GR86_MPC574xR` files are for FastECU only. |
| `logger/` | `H4NA_Logger_SUBUDS.xml`: SUBUDS logging for every SH72531 and MPC574xR ROM in the lists (RomRaider 1.2.0 or later; protocols SH725XX and MPC574XR), with trouble codes and learned values. |
| `tools/checksum.py` | Check and fix the ROM checksum of every supported ROM: 1 MB (SH7058), 1.25 MB (SH72531), 1.5 MB and 4 MB (MPC574xR). Needed for the 1.5 MB MPC574xR ROMs edited in FastECU; `verify` checks any file before you flash it ([how to use](tools/README.md#checksum)). |
| `docs/` | [Every supported calibration ID](docs/ROM_IDS.md), with its ECU, image size and the ECU ID the logger uses. |

## ROM lists

Open your model for its ROM list. Model years and markets are as the ROMs were supplied to me. For the ROMs I took
from Subaru's dealer software, model, year, market and transmission come from the package names; "not confirmed" marks
the ones I could not check. Every ROM in these lists logs through SUBUDS except the SH7058 ones ([Logging](#logging)).

The ECU column says which files a ROM uses: SH7058, SH72531 or MPC574xR (for the BRZ and GR86, the `BRZ_…` files).

<details>
<summary><b>Impreza</b>: 131 ROMs, 2012–2021</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|---|---|
| Impreza | 2012 | FB16 | 5MT | not confirmed | **EP5GH00O** | SH7058, 1 MB | 679 | 246 |
| Impreza | 2012 | FB16 | 5MT | not confirmed | **EP5GH00Q** | SH7058, 1 MB | 671 | 246 |
| Impreza | 2012 | FB16 | 5MT | not confirmed | **EP5GH00S** | SH7058, 1 MB | 678 | 246 |
| Impreza | 2012 | FB16 | 5MT | not confirmed | **EP5GH00U** | SH7058, 1 MB | 675 | 246 |
| Impreza | 2012 | FB16 | CVT | not confirmed | **EP5GH00P** | SH7058, 1 MB | 674 | 246 |
| Impreza | 2012 | FB16 | CVT | not confirmed | **EP5GH00R** | SH7058, 1 MB | 684 | 246 |
| Impreza | 2012 | FB16 | CVT | not confirmed | **EP5GH00T** | SH7058, 1 MB | 675 | 246 |
| Impreza | 2012 | FB16 | CVT | not confirmed | **EP5GH00V** | SH7058, 1 MB | 685 | 246 |
| Impreza | 2012 | FB20 | 6MT | not confirmed | **EP5F301H** | SH7058, 1 MB | 527 | 246 |
| Impreza | 2012 | FB20 | 6MT | not confirmed | **EP5F302E** | SH7058, 1 MB | 683 | 246 |
| Impreza | 2012 | FB20 | CVT | not confirmed | **EP5GG00F** | SH7058, 1 MB | 677 | 246 |
| Impreza | 2012 | FB20 | CVT | not confirmed | **EP5GG00K** | SH7058, 1 MB | 517 | 246 |
| Impreza | 2012 | FB20 | CVT | not confirmed | **EP5GG00M** | SH7058, 1 MB | 527 | 246 |
| Impreza | 2012 | FB20 | CVT | not confirmed | **EP5GG01I** | SH7058, 1 MB | 527 | 246 |
| Impreza | 2012 | FB20 | CVT | USA | **EP5G500B** | SH7058, 1 MB | 704 | 246 |
| Impreza | 2012 | FB20 | CVT | USA | **EP5G600B** | SH7058, 1 MB | 706 | 246 |
| Impreza | 2012 | FB20 | CVT | USA | **EP5G601B** | SH7058, 1 MB | 715 | 246 |
| Impreza | 2012 | FB20 | CVT | USA | **EP5G602B** | SH7058, 1 MB | 706 | 246 |
| Impreza | 2012 | FB20 | CVT | USA | **EP5GD00B** | SH7058, 1 MB | 701 | 246 |
| Impreza | 2012 | FB20 | CVT | USA | **EP5GD00D** | SH7058, 1 MB | 700 | 246 |
| Impreza | 2012 | FB20 | MT | USA | **EP5G210C** | SH7058, 1 MB | 677 | 246 |
| Impreza | 2012 | FB20 | MT | USA | **EP5G500A** | SH7058, 1 MB | 692 | 246 |
| Impreza | 2012 | FB20 | MT | USA | **EP5G600A** | SH7058, 1 MB | 695 | 246 |
| Impreza | 2012 | FB20 | MT | USA | **EP5GD00A** | SH7058, 1 MB | 690 | 246 |
| Impreza | 2012 | FB20 | MT | USA | **EP5GD00C** | SH7058, 1 MB | 684 | 246 |
| Impreza | 2013 | FB16 | 5MT | not confirmed | **EP5ID00O** | SH7058, 1 MB | 688 | 215 |
| Impreza | 2013 | FB16 | CVT | not confirmed | **EP5ID00P** | SH7058, 1 MB | 667 | 215 |
| Impreza | 2013 | FB20 | 6MT | not confirmed | **EP5I012Q** | SH7058, 1 MB | 698 | 215 |
| Impreza | 2013 | FB20 | CVT | not confirmed | **EP5IC00R** | SH7058, 1 MB | 704 | 215 |
| Impreza | 2013 | FB20 | CVT | Europe | **EP5F301I** | SH7058, 1 MB | 527 | 246 |
| Impreza | 2013 | FB20 | CVT | USA | **EP5IA00G** | SH7058, 1 MB | 690 | 215 |
| Impreza | 2013 | FB20 | CVT | USA | **EP5IA00I** | SH7058, 1 MB | 685 | 215 |
| Impreza | 2013 | FB20 | MT | Europe | **EP5F300H** | SH7058, 1 MB | 527 | 246 |
| Impreza | 2013 | FB20 | MT | USA | **EP5I200F** | SH7058, 1 MB | 693 | 215 |
| Impreza | 2013 | FB20 | MT | USA | **EP5I400F** | SH7058, 1 MB | 704 | 215 |
| Impreza | 2013 | FB20 | MT | USA | **EP5I800F** | SH7058, 1 MB | 690 | 215 |
| Impreza | 2013 | FB20 | MT | USA | **EP5I800H** | SH7058, 1 MB | 685 | 215 |
| Impreza | 2014 | FB16 | 5MT | not confirmed | **EP5L700O** | SH7058, 1 MB | 708 | 215 |
| Impreza | 2014 | FB16 | CVT | not confirmed | **EP5L700P** | SH7058, 1 MB | 712 | 215 |
| Impreza | 2014 | FB16 | CVT | not confirmed | **EP5L700T** | SH7058, 1 MB | 697 | 246 |
| Impreza | 2014 | FB20 | 6MT | not confirmed | **EP5L001c** | SH7058, 1 MB | 544 | 246 |
| Impreza | 2014 | FB20 | 6MT | not confirmed | **EP5L001e** | SH7058, 1 MB | 696 | 215 |
| Impreza | 2014 | FB20 | CVT | not confirmed | **EP5L600R** | SH7058, 1 MB | 715 | 215 |
| Impreza | 2014 | FB20 | CVT | not confirmed | **EP5L601d** | SH7058, 1 MB | 544 | 246 |
| Impreza | 2014 | FB20 | CVT | not confirmed | **EP5L601f** | SH7058, 1 MB | 693 | 215 |
| Impreza | 2014 | FB20 | CVT | USA | **EP5L000G** | SH7058, 1 MB | 702 | 215 |
| Impreza | 2014 | FB20 | CVT | USA | **EP5L001G** | SH7058, 1 MB | 702 | 215 |
| Impreza | 2014 | FB20 | CVT | USA | **EP5L301G** | SH7058, 1 MB | 689 | 215 |
| Impreza | 2014 | FB20 | CVT | USA | **EP5L301I** | SH7058, 1 MB | 692 | 215 |
| Impreza | 2014 | FB20 | MT | not confirmed | **EP5L001Q** | SH7058, 1 MB | 698 | 215 |
| Impreza | 2014 | FB20 | MT | USA | **EP5L000F** | SH7058, 1 MB | 705 | 215 |
| Impreza | 2014 | FB20 | MT | USA | **EP5L001F** | SH7058, 1 MB | 705 | 215 |
| Impreza | 2014 | FB20 | MT | USA | **EP5L300F** | SH7058, 1 MB | 707 | 215 |
| Impreza | 2014 | FB20 | MT | USA | **EP5L300H** | SH7058, 1 MB | 699 | 215 |
| Impreza | 2015 | FB16 | 5MT | not confirmed | **EP5M001O** | SH7058, 1 MB | 708 | 215 |
| Impreza | 2015 | FB16 | CVT | not confirmed | **EP5M101P** | SH7058, 1 MB | 712 | 215 |
| Impreza | 2015 | FB20 | 6MT | not confirmed | **EA1T301N** | SH72531, 1.25 MB | 1017 | 186 |
| Impreza | 2015 | FB20 | CVT | not confirmed | **EA1T300F** | SH72531, 1.25 MB | 1001 | 186 |
| Impreza | 2015 | FB20 | CVT | not confirmed | **EA1T301L** | SH72531, 1.25 MB | 1017 | 186 |
| Impreza | 2015 | FB20 | CVT | not confirmed | **EP5F700M** | SH7058, 1 MB | 527 | 246 |
| Impreza | 2015 | FB20 | CVT | Japan | **EA1T001J** | SH72531, 1.25 MB | 1032 | 186 |
| Impreza | 2015 | FB20 | CVT | USA | **EA1T300A** | SH72531, 1.25 MB | 1041 | 186 |
| Impreza | 2015 | FB20 | CVT | USA | **EA1T600A** | SH72531, 1.25 MB | 1046 | 186 |
| Impreza | 2015 | FB20 | MT | not confirmed | **EA1T300H** | SH72531, 1.25 MB | 1001 | 186 |
| Impreza | 2015 | FB20 | MT | USA | **EA1T600C** | SH72531, 1.25 MB | 1043 | 186 |
| Impreza | 2016 | FB16 | 5MT | not confirmed | **EP5Q210a** | SH7058, 1 MB | 714 | 215 |
| Impreza | 2016 | FB16 | CVT | not confirmed | **EP5Q501b** | SH7058, 1 MB | 705 | 215 |
| Impreza | 2016 | FB16 | CVT | not confirmed | **EP5Q501d** | SH7058, 1 MB | 697 | 246 |
| Impreza | 2016 | FB16 | CVT | not confirmed | **EP5Q501f** | SH7058, 1 MB | 673 | 246 |
| Impreza | 2016 | FB20 | 6MT | not confirmed | **EP5Q201q** | SH7058, 1 MB | 545 | 246 |
| Impreza | 2016 | FB20 | CVT | not confirmed | **EP5Q201r** | SH7058, 1 MB | 540 | 246 |
| Impreza | 2016 | FB20 | CVT | USA | **EA1U300A** | SH72531, 1.25 MB | 1057 | 186 |
| Impreza | 2016 | FB20 | MT | USA | **EA1U210C** | SH72531, 1.25 MB | 1060 | 186 |
| Impreza | 2016 | FB20 | MT | USA | **EA1U300C** | SH72531, 1.25 MB | 1057 | 186 |
| Impreza | 2017 | FB16 | CVT | not confirmed | **EH3J2B0g** | MPC574xR, 1.5 MB | 1064 | 229 |
| Impreza | 2017 | FB16 | CVT | not confirmed | **EH3J2B0h** | MPC574xR, 1.5 MB | 1064 | 229 |
| Impreza | 2017 | FB16 | CVT | not confirmed | **EH3J2B0i** | MPC574xR, 1.5 MB | 1064 | 229 |
| Impreza | 2017 | FB16 | CVT | not confirmed | **EH3J2B0j** | MPC574xR, 1.5 MB | 1064 | 229 |
| Impreza | 2017 | FB20 | CVT | not confirmed | **XH3J2B0M** | MPC574xR, 1.5 MB | 1439 | 229 |
| Impreza | 2017 | FB20 | CVT | not confirmed | **XH3J2B1L** | MPC574xR, 1.5 MB | 1439 | 229 |
| Impreza | 2017 | FB20 | CVT | not confirmed | **XH3J2E0N** | MPC574xR, 1.5 MB | 1440 | 229 |
| Impreza | 2017 | FB20 | CVT | not confirmed | **XH3J2E0O** | MPC574xR, 1.5 MB | 1440 | 229 |
| Impreza | 2017 | FB20 | CVT | not confirmed | **XH3J2E0P** | MPC574xR, 1.5 MB | 1440 | 229 |
| Impreza | 2017 | FB20 | CVT | USA | **XH3J2E0B** | MPC574xR, 1.5 MB | 1312 | 229 |
| Impreza | 2017 | FB20 | CVT | USA | **XH3J2E0D** | MPC574xR, 1.5 MB | 1294 | 229 |
| Impreza | 2017 | FB20 | MT | USA | **XH3J2C1A** | MPC574xR, 1.5 MB | 1311 | 229 |
| Impreza | 2017 | FB20 | MT | USA | **XH3J2C1C** | MPC574xR, 1.5 MB | 1293 | 229 |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J700g** | MPC574xR, 1.5 MB | 1063 | 234 |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J700v** | MPC574xR, 1.5 MB | 1052 | 234 |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J900g** | MPC574xR, 1.5 MB | 1064 | 234 |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J900i** | MPC574xR, 1.5 MB | 1064 | 234 |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J900j** | MPC574xR, 1.5 MB | 1064 | 234 |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J900o** | MPC574xR, 1.5 MB | 1061 | 234 |
| Impreza | 2018 | FB16 | CVT | not confirmed | **EH3J900v** | MPC574xR, 1.5 MB | 1053 | 234 |
| Impreza | 2018 | FB20 | CVT | not confirmed | **XH3J900M** | MPC574xR, 1.5 MB | 1439 | 234 |
| Impreza | 2018 | FB20 | CVT | not confirmed | **XH3J900Q** | MPC574xR, 1.5 MB | 1394 | 234 |
| Impreza | 2018 | FB20 | CVT | not confirmed | **XH3J901L** | MPC574xR, 1.5 MB | 1439 | 234 |
| Impreza | 2018 | FB20 | CVT | not confirmed | **XH3JB00N** | MPC574xR, 1.5 MB | 1440 | 234 |
| Impreza | 2018 | FB20 | CVT | not confirmed | **XH3JB00O** | MPC574xR, 1.5 MB | 1440 | 234 |
| Impreza | 2018 | FB20 | CVT | not confirmed | **XH3JB00P** | MPC574xR, 1.5 MB | 1440 | 234 |
| Impreza | 2018 | FB20 | CVT | USA | **XH3J2C0B** | MPC574xR, 1.5 MB | 1312 | 229 |
| Impreza | 2018 | FB20 | CVT | USA | **XH3JB00D** | MPC574xR, 1.5 MB | 1294 | 234 |
| Impreza | 2019 | FB16 | CVT | not confirmed | **EH3N200g** | MPC574xR, 1.5 MB | 1062 | 240 |
| Impreza | 2019 | FB16 | CVT | not confirmed | **EH3N500g** | MPC574xR, 1.5 MB | 1063 | 240 |
| Impreza | 2019 | FB16 | CVT | not confirmed | **EH3N500i** | MPC574xR, 1.5 MB | 1074 | 240 |
| Impreza | 2019 | FB16 | CVT | not confirmed | **EH3N500j** | MPC574xR, 1.5 MB | 1074 | 240 |
| Impreza | 2019 | FB16 | CVT | not confirmed | **EH3N500o** | MPC574xR, 1.5 MB | 1069 | 240 |
| Impreza | 2019 | FB16 | CVT | not confirmed | **EH3N500p** | MPC574xR, 1.5 MB | 1074 | 240 |
| Impreza | 2019 | FB20 | CVT | not confirmed | **XH3N500Q** | MPC574xR, 1.5 MB | 1443 | 240 |
| Impreza | 2019 | FB20 | CVT | not confirmed | **XH3N500W** | MPC574xR, 1.5 MB | 1437 | 240 |
| Impreza | 2019 | FB20 | CVT | not confirmed | **XH3N501L** | MPC574xR, 1.5 MB | 1429 | 240 |
| Impreza | 2019 | FB20 | CVT | not confirmed | **XH3N800N** | MPC574xR, 1.5 MB | 1447 | 240 |
| Impreza | 2019 | FB20 | CVT | not confirmed | **XH3N800O** | MPC574xR, 1.5 MB | 1447 | 240 |
| Impreza | 2019 | FB20 | CVT | not confirmed | **XH3N800P** | MPC574xR, 1.5 MB | 1447 | 240 |
| Impreza | 2019 | FB20 | CVT | USA | **XH3N800B** | MPC574xR, 1.5 MB | 1310 | 240 |
| Impreza | 2019 | FB20 | CVT | USA | **XH3N800D** | MPC574xR, 1.5 MB | 1292 | 240 |
| Impreza | 2019 | FB20 | MT | USA | **XH3N601A** | MPC574xR, 1.5 MB | 1309 | 240 |
| Impreza | 2019 | FB20 | MT | USA | **XH3N601C** | MPC574xR, 1.5 MB | 1291 | 240 |
| Impreza | 2020 | FB20 | CVT | not confirmed | **XE1M111L00G** | MPC574xR, 4 MB | 1509 | 270 |
| Impreza | 2020 | FB20 | CVT | not confirmed | **XE1M400N00G** | MPC574xR, 4 MB | 1527 | 270 |
| Impreza | 2020 | FB20 | CVT | not confirmed | **XE1M400P00G** | MPC574xR, 4 MB | 1527 | 270 |
| Impreza | 2020 | FB20 | CVT | not confirmed | **XHVN051L00G** | MPC574xR, 4 MB | 1329 | 316 |
| Impreza | 2020 | FB20 | CVT | USA | **XE1M400B00G** | MPC574xR, 4 MB | 1497 | 315 |
| Impreza | 2020 | FB20 | CVT | USA | **XE1M400D00G** | MPC574xR, 4 MB | 1497 | 315 |
| Impreza | 2020 | FB20 | MT | USA | **XE1M301A00G** | MPC574xR, 4 MB | 1478 | 315 |
| Impreza | 2020 | FB20 | MT | USA | **XE1M301C00G** | MPC574xR, 4 MB | 1478 | 315 |
| Impreza | 2021 | FB20 | CVT | not confirmed | **XHVR201F00G** | MPC574xR, 4 MB | 1326 | 341 |
| Impreza | 2021 | FB20 | CVT | USA | **XE1P400B00G** | MPC574xR, 4 MB | 1486 | 341 |
| Impreza | 2021 | FB20 | CVT | USA | **XE1P400D00G** | MPC574xR, 4 MB | 1484 | 341 |
| Impreza | 2021 | FB20 | MT | USA | **XE1P101A00G** | MPC574xR, 4 MB | 1465 | 341 |
| Impreza | 2021 | FB20 | MT | USA | **XE1P101C00G** | MPC574xR, 4 MB | 1465 | 341 |

</details>

<details>
<summary><b>XV / Crosstrek</b>: 131 ROMs, 2012–2021</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|---|---|
| Crosstrek | 2016 | FB20 | CVT | USA | **EA1U300B** | SH72531, 1.25 MB | 1057 | 186 |
| Crosstrek | 2016 | FB20 | CVT | USA | **EM2J100E** | SH72531, 1.25 MB | 956 | 192 |
| Crosstrek | 2016 | FB20 | MT | USA | **EA1U300D** | SH72531, 1.25 MB | 1057 | 186 |
| Crosstrek | 2017 | FB20 | CVT | USA | **EA1Y200B** | SH72531, 1.25 MB | 1027 | 186 |
| Crosstrek | 2017 | FB20 | MT | USA | **EA1Y200D** | SH72531, 1.25 MB | 1027 | 186 |
| Crosstrek | 2018 | FB20 | CVT | USA | **XH3J2E0F** | MPC574xR, 1.5 MB | 1312 | 229 |
| Crosstrek | 2018 | FB20 | MT | USA | **XH3J2C1E** | MPC574xR, 1.5 MB | 1311 | 229 |
| Crosstrek | 2019 | FB20 | CVT | USA | **XH3N800F** | MPC574xR, 1.5 MB | 1310 | 240 |
| Crosstrek | 2019 | FB20 | CVT | USA | **XHVK402A** | MPC574xR, 4 MB | 911 | 277 |
| Crosstrek | 2019 | FB20 | MT | USA | **XH3N601E** | MPC574xR, 1.5 MB | 1309 | 240 |
| Crosstrek | 2020 | FB20 | CVT | USA | **XE1M300F00G** | MPC574xR, 4 MB | 1493 | 315 |
| Crosstrek | 2020 | FB20 | CVT | USA | **XHVN103A00G** | MPC574xR, 4 MB | 910 | 316 |
| Crosstrek | 2020 | FB20 | MT | USA | **XE1M301E00G** | MPC574xR, 4 MB | 1497 | 315 |
| Crosstrek | 2021 | FB20 | CVT | USA | **XE1P101F00G** | MPC574xR, 4 MB | 1480 | 341 |
| Crosstrek | 2021 | FB20 | MT | USA | **XE1P101E00G** | MPC574xR, 4 MB | 1484 | 341 |
| XV | 2012 | FB16 | 5MT | not confirmed | **EP5GH00e** | SH7058, 1 MB | 678 | 246 |
| XV | 2012 | FB16 | 5MT | not confirmed | **EP5GH00o** | SH7058, 1 MB | 669 | 246 |
| XV | 2012 | FB16 | CVT | not confirmed | **EP5GH00f** | SH7058, 1 MB | 678 | 246 |
| XV | 2012 | FB16 | CVT | not confirmed | **EP5GH00p** | SH7058, 1 MB | 676 | 246 |
| XV | 2012 | FB20 | 6MT | not confirmed | **EP5F301s** | SH7058, 1 MB | 540 | 246 |
| XV | 2012 | FB20 | 6MT | not confirmed | **EP5F302q** | SH7058, 1 MB | 675 | 246 |
| XV | 2012 | FB20 | CVT | not confirmed | **EP5GD01y** | SH7058, 1 MB | 670 | 246 |
| XV | 2012 | FB20 | CVT | not confirmed | **EP5GG00r** | SH7058, 1 MB | 677 | 246 |
| XV | 2012 | FB20 | CVT | not confirmed | **EP5GG00v** | SH7058, 1 MB | 527 | 246 |
| XV | 2012 | FB20 | CVT | not confirmed | **EP5GG01t** | SH7058, 1 MB | 540 | 246 |
| XV | 2012 | FB20 | CVT | not confirmed | **EP5L301T** | SH7058, 1 MB | 683 | 215 |
| XV | 2012 | FB20 | CVT | USA | **EP5F300t** | SH7058, 1 MB | 540 | 246 |
| XV | 2013 | not confirmed | not confirmed | Japan | **EP5I200M** | SH7058, 1 MB | 704 | 215 |
| XV | 2013 | FB16 | 5MT | not confirmed | **EP5ID00o** | SH7058, 1 MB | 687 | 215 |
| XV | 2013 | FB16 | CVT | not confirmed | **EP5ID00p** | SH7058, 1 MB | 683 | 215 |
| XV | 2013 | FB20 | 6MT | not confirmed | **EP5I012q** | SH7058, 1 MB | 678 | 215 |
| XV | 2013 | FB20 | CVT | not confirmed | **EP5GG00x** | SH7058, 1 MB | 517 | 246 |
| XV | 2013 | FB20 | CVT | not confirmed | **EP5GG00z** | SH7058, 1 MB | 540 | 246 |
| XV | 2013 | FB20 | CVT | not confirmed | **EP5IC00r** | SH7058, 1 MB | 698 | 215 |
| XV | 2013 | FB20 | CVT | not confirmed | **EP5L301X** | SH7058, 1 MB | 691 | 215 |
| XV | 2013 | FB20 | CVT | not confirmed | **EP5L301Y** | SH7058, 1 MB | 685 | 215 |
| XV | 2013 | FB20 | CVT | Europe | **EP5G401z** | SH7058, 1 MB | 540 | 246 |
| XV | 2014 | FB16 | 5MT | not confirmed | **EP5L700g** | SH7058, 1 MB | 702 | 215 |
| XV | 2014 | FB16 | CVT | not confirmed | **EP5L700h** | SH7058, 1 MB | 711 | 215 |
| XV | 2014 | FB16 | CVT | not confirmed | **EP5L700j** | SH7058, 1 MB | 690 | 246 |
| XV | 2014 | FB20 | 6MT | not confirmed | **EP5L001o** | SH7058, 1 MB | 555 | 246 |
| XV | 2014 | FB20 | 6MT | not confirmed | **EP5L001q** | SH7058, 1 MB | 696 | 215 |
| XV | 2014 | FB20 | CVT | not confirmed | **EP5L600n** | SH7058, 1 MB | 715 | 215 |
| XV | 2014 | FB20 | CVT | not confirmed | **EP5L601p** | SH7058, 1 MB | 555 | 246 |
| XV | 2014 | FB20 | CVT | not confirmed | **EP5L601r** | SH7058, 1 MB | 693 | 215 |
| XV | 2014 | FB20 | CVT | USA | **EM2F401E** | SH72531, 1.25 MB | 939 | 229 |
| XV | 2014 | FB20 | MT | not confirmed | **EP5L001m** | SH7058, 1 MB | 698 | 215 |
| XV | 2014 | FB20 | MT | Europe | **EP5L000p** | SH7058, 1 MB | 555 | 246 |
| XV | 2015 | FB16 | 5MT | not confirmed | **EP5M001g** | SH7058, 1 MB | 702 | 215 |
| XV | 2015 | FB16 | CVT | not confirmed | **EP5L600l** | SH7058, 1 MB | 711 | 215 |
| XV | 2015 | FB16 | CVT | not confirmed | **EP5M101h** | SH7058, 1 MB | 711 | 215 |
| XV | 2015 | FB20 | 6MT | not confirmed | **EA1T301O** | SH72531, 1.25 MB | 1017 | 186 |
| XV | 2015 | FB20 | CVT | not confirmed | **EA1T300G** | SH72531, 1.25 MB | 1001 | 186 |
| XV | 2015 | FB20 | CVT | not confirmed | **EA1T301M** | SH72531, 1.25 MB | 1017 | 186 |
| XV | 2015 | FB20 | CVT | not confirmed | **EP5F700v** | SH7058, 1 MB | 527 | 246 |
| XV | 2015 | FB20 | CVT | Japan | **EA1T001K** | SH72531, 1.25 MB | 1032 | 186 |
| XV | 2015 | FB20 | CVT | USA | **EM2H200E** | SH72531, 1.25 MB | 930 | 192 |
| XV | 2015 | FB20 | MT | not confirmed | **EA1T300I** | SH72531, 1.25 MB | 1001 | 186 |
| XV | 2016 | FB16 | 5MT | not confirmed | **EP5Q210i** | SH7058, 1 MB | 710 | 215 |
| XV | 2016 | FB16 | CVT | not confirmed | **EP5Q500n** | SH7058, 1 MB | 704 | 215 |
| XV | 2016 | FB16 | CVT | not confirmed | **EP5Q501j** | SH7058, 1 MB | 704 | 215 |
| XV | 2016 | FB16 | CVT | not confirmed | **EP5Q501l** | SH7058, 1 MB | 690 | 246 |
| XV | 2016 | FB20 | 6MT | not confirmed | **EP5Q201u** | SH7058, 1 MB | 556 | 246 |
| XV | 2016 | FB20 | CVT | not confirmed | **EA1U230P** | SH72531, 1.25 MB | 1018 | 186 |
| XV | 2016 | FB20 | CVT | not confirmed | **EP5Q201v** | SH7058, 1 MB | 547 | 246 |
| XV | 2016 | FB20 | CVT | not confirmed | **EP5Q500z** | SH7058, 1 MB | 524 | 246 |
| XV | 2017 | FB20 | 6MT | not confirmed | **EA1Y001O** | SH72531, 1.25 MB | 1015 | 186 |
| XV | 2017 | FB20 | CVT | not confirmed | **EA1Y001M** | SH72531, 1.25 MB | 1020 | 186 |
| XV | 2018 | FB16 | CVT | not confirmed | **EH3J280k** | MPC574xR, 1.5 MB | 1082 | 229 |
| XV | 2018 | FB16 | CVT | not confirmed | **EH3J2B0k** | MPC574xR, 1.5 MB | 1082 | 229 |
| XV | 2018 | FB16 | CVT | not confirmed | **EH3J2B0l** | MPC574xR, 1.5 MB | 1082 | 229 |
| XV | 2018 | FB16 | CVT | not confirmed | **EH3J2B0m** | MPC574xR, 1.5 MB | 1082 | 229 |
| XV | 2018 | FB16 | CVT | not confirmed | **EH3J700w** | MPC574xR, 1.5 MB | 1070 | 234 |
| XV | 2018 | FB16 | CVT | not confirmed | **EH3J900w** | MPC574xR, 1.5 MB | 1071 | 234 |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2B0S** | MPC574xR, 1.5 MB | 1457 | 229 |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2B0W** | MPC574xR, 1.5 MB | 1430 | 234 |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2B0Y** | MPC574xR, 1.5 MB | 1454 | 234 |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2B1R** | MPC574xR, 1.5 MB | 1457 | 229 |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2B2X** | MPC574xR, 1.5 MB | 1365 | 266 |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2E0T** | MPC574xR, 1.5 MB | 1458 | 229 |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2E0U** | MPC574xR, 1.5 MB | 1458 | 229 |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J2E0V** | MPC574xR, 1.5 MB | 1458 | 229 |
| XV | 2018 | FB20 | CVT | not confirmed | **XH3J901Z** | MPC574xR, 1.5 MB | 1458 | 234 |
| XV | 2019 | FB16 | CVT | not confirmed | **EH3N400k** | MPC574xR, 1.5 MB | 1080 | 240 |
| XV | 2019 | FB16 | CVT | not confirmed | **EH3N500k** | MPC574xR, 1.5 MB | 1081 | 240 |
| XV | 2019 | FB16 | CVT | not confirmed | **EH3N500l** | MPC574xR, 1.5 MB | 1092 | 240 |
| XV | 2019 | FB16 | CVT | not confirmed | **EH3N500m** | MPC574xR, 1.5 MB | 1092 | 240 |
| XV | 2019 | FB16 | CVT | not confirmed | **EH3N500q** | MPC574xR, 1.5 MB | 1092 | 240 |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N500S** | MPC574xR, 1.5 MB | 1464 | 240 |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N500Y** | MPC574xR, 1.5 MB | 1461 | 240 |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N501R** | MPC574xR, 1.5 MB | 1447 | 240 |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N502X** | MPC574xR, 1.5 MB | 1375 | 240 |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N800T** | MPC574xR, 1.5 MB | 1465 | 240 |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N800U** | MPC574xR, 1.5 MB | 1465 | 240 |
| XV | 2019 | FB20 | CVT | not confirmed | **XH3N800V** | MPC574xR, 1.5 MB | 1465 | 240 |
| XV | 2019 | FB20 | CVT | not confirmed | **XHVK702I** | MPC574xR, 4 MB | 1391 | 272 |
| XV | 2019 | FB20 | CVT | not confirmed | **XHVK702J** | MPC574xR, 4 MB | 1391 | 272 |
| XV | 2019 | FB20 | CVT | not confirmed | **XHVN051M00G** | MPC574xR, 4 MB | 1329 | 316 |
| XV | 2020 | FB20 | CVT | not confirmed | **XE1M111R00G** | MPC574xR, 4 MB | 1509 | 270 |
| XV | 2020 | FB20 | CVT | not confirmed | **XE1M112X00G** | MPC574xR, 4 MB | 1495 | 270 |
| XV | 2020 | FB20 | CVT | not confirmed | **XE1M400T00G** | MPC574xR, 4 MB | 1527 | 270 |
| XV | 2020 | FB20 | CVT | not confirmed | **XE1M400V00G** | MPC574xR, 4 MB | 1533 | 270 |
| XV | 2020 | FB20 | CVT | not confirmed | **XE1N100k00G** | MPC574xR, 4 MB | 1351 | 338 |
| XV | 2020 | FB20 | CVT | not confirmed | **XHVK702E** | MPC574xR, 4 MB | 1400 | 272 |
| XV | 2020 | FB20 | CVT | not confirmed | **XHVK702F** | MPC574xR, 4 MB | 1391 | 272 |
| XV | 2020 | FB20 | CVT | not confirmed | **XHVN042K00G** | MPC574xR, 4 MB | 1387 | 309 |
| XV | 2020 | FB20 | CVT | not confirmed | **XHVN051D00G** | MPC574xR, 4 MB | 1329 | 316 |
| XV | 2020 | FB20 | CVT | not confirmed | **XHVQ200N00G** | MPC574xR, 4 MB | 1330 | 341 |
| XV | 2021 | FB20 | CVT | not confirmed | **XE1P101R00G** | MPC574xR, 4 MB | 1499 | 329 |
| XV | 2021 | FB20 | CVT | not confirmed | **XE1P400T00G** | MPC574xR, 4 MB | 1517 | 329 |
| XV | 2021 | FB20 | CVT | not confirmed | **XE1P400V00G** | MPC574xR, 4 MB | 1517 | 329 |
| XV | 2021 | FB20 | CVT | not confirmed | **XHVQ201N00G** | MPC574xR, 4 MB | 1330 | 341 |
| XV | 2021 | FB20 | CVT | not confirmed | **XHVR103K00G** | MPC574xR, 4 MB | 1382 | 332 |
| XV | 2021 | FB20 | CVT | not confirmed | **XHVR103N00G** | MPC574xR, 4 MB | 1378 | 332 |
| XV | 2021 | FB20 | CVT | not confirmed | **XHVR201H00G** | MPC574xR, 4 MB | 1326 | 341 |
| XV | 2021 | FB20 | CVT | not confirmed | **XHVR201P00G** | MPC574xR, 4 MB | 1330 | 341 |
| XV (GT7) / Impreza Sport | 2018 | FB20 | CVT | Malaysia | **XH3J900Z** | MPC574xR, 1.5 MB | 1480 | 234 |
| XV / Crosstrek | 2013 | FB20 | CVT | USA | **EP5I200B** | SH7058, 1 MB | 704 | 215 |
| XV / Crosstrek | 2013 | FB20 | CVT | USA | **EP5IA00B** | SH7058, 1 MB | 690 | 215 |
| XV / Crosstrek | 2013 | FB20 | CVT | USA | **EP5IA00D** | SH7058, 1 MB | 688 | 215 |
| XV / Crosstrek | 2013 | FB20 | MT | USA | **EP5I800A** | SH7058, 1 MB | 683 | 215 |
| XV / Crosstrek | 2013 | FB20 | MT | USA | **EP5I800C** | SH7058, 1 MB | 681 | 215 |
| XV / Crosstrek | 2014 | FB20 | CVT | USA | **EP5L000B** | SH7058, 1 MB | 696 | 215 |
| XV / Crosstrek | 2014 | FB20 | CVT | USA | **EP5L001B** | SH7058, 1 MB | 696 | 215 |
| XV / Crosstrek | 2014 | FB20 | CVT | USA | **EP5L301B** | SH7058, 1 MB | 699 | 215 |
| XV / Crosstrek | 2014 | FB20 | CVT | USA | **EP5L301D** | SH7058, 1 MB | 697 | 215 |
| XV / Crosstrek | 2014 | FB20 | MT | USA | **EP5L300A** | SH7058, 1 MB | 704 | 215 |
| XV / Crosstrek | 2014 | FB20 | MT | USA | **EP5L300C** | SH7058, 1 MB | 702 | 215 |
| XV / Crosstrek | 2015 | FB20 | CVT | USA | **EA1T600B** | SH72531, 1.25 MB | 1046 | 186 |
| XV / Crosstrek | 2015 | FB20 | MT | USA | **EA1T300D** | SH72531, 1.25 MB | 1039 | 186 |
| XV / Crosstrek | 2015 | FB20 | MT | USA | **EA1T600D** | SH72531, 1.25 MB | 1043 | 186 |

</details>

<details>
<summary><b>Forester</b>: 118 ROMs, 2011–2021</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|---|---|
| Forester | 2011 | not confirmed | not confirmed | not confirmed | **EP5D202X** | SH7058, 1 MB | 494 | 240 |
| Forester | 2011 | FB20 | 4AT | not confirmed | **EP5D700T** | SH7058, 1 MB | 492 | 240 |
| Forester | 2011 | FB20 | 4AT | not confirmed | **EP5D700V** | SH7058, 1 MB | 494 | 240 |
| Forester | 2011 | FB20 | 4AT | not confirmed | **EP5DB00J** | SH7058, 1 MB | 500 | 240 |
| Forester | 2011 | FB20 | AT | Europe | **EP5F400c** | SH7058, 1 MB | 599 | 242 |
| Forester | 2011 | FB20 | MT | Japan | **EP5D003Q** | SH7058, 1 MB | 590 | 240 |
| Forester | 2011 | FB20 | MT | USA | **EP5D202A** | SH7058, 1 MB | 589 | 240 |
| Forester | 2011 | FB25 | 4AT | not confirmed | **EP5DB00H** | SH7058, 1 MB | 487 | 240 |
| Forester | 2011 | FB25 | AT | USA | **EP5D201D** | SH7058, 1 MB | 583 | 240 |
| Forester | 2011 | FB25 | AT | USA | **EP5D202B** | SH7058, 1 MB | 589 | 240 |
| Forester | 2011 | FB25 | AT | USA | **EP5D402D** | SH7058, 1 MB | 613 | 240 |
| Forester | 2011 | FB25 | AT | USA | **EP5D600B** | SH7058, 1 MB | 601 | 240 |
| Forester | 2011 | FB25 | AT | USA | **EP5DB00B** | SH7058, 1 MB | 592 | 240 |
| Forester | 2011 | FB25 | AT | USA | **EP5DB00D** | SH7058, 1 MB | 599 | 240 |
| Forester | 2011 | FB25 | MT | USA | **EP5D400C** | SH7058, 1 MB | 607 | 240 |
| Forester | 2011 | FB25 | MT | USA | **EP5DA00A** | SH7058, 1 MB | 607 | 240 |
| Forester | 2011 | FB25 | MT | USA | **EP5DA00C** | SH7058, 1 MB | 607 | 240 |
| Forester | 2012 | FB20 | 4AT | not confirmed | **EP5GC00j** | SH7058, 1 MB | 655 | 242 |
| Forester | 2012 | FB20 | 4AT | not confirmed | **EP5GC00n** | SH7058, 1 MB | 657 | 242 |
| Forester | 2012 | FB25 | not confirmed | not confirmed | **EP5F101h** | SH7058, 1 MB | 598 | 242 |
| Forester | 2012 | FB25 | 4AT | not confirmed | **EP5GC00h** | SH7058, 1 MB | 595 | 242 |
| Forester | 2012 | FB25 | 4AT | not confirmed | **EP5GC00k** | SH7058, 1 MB | 595 | 242 |
| Forester | 2012 | FB25 | 4AT | not confirmed | **EP5GC00l** | SH7058, 1 MB | 595 | 242 |
| Forester | 2012 | FB25 | AT | USA | **EP5G211b** | SH7058, 1 MB | 609 | 242 |
| Forester | 2012 | FB25 | AT | USA | **EP5G300b** | SH7058, 1 MB | 610 | 242 |
| Forester | 2012 | FB25 | AT | USA | **EP5GC00b** | SH7058, 1 MB | 598 | 242 |
| Forester | 2012 | FB25 | AT | USA | **EP5GC00d** | SH7058, 1 MB | 614 | 242 |
| Forester | 2012 | FB25 | MT | Australia | **EP5D202N** | SH7058, 1 MB | 485 | 240 |
| Forester | 2012 | FB25 | MT | USA | **EP5G211a** | SH7058, 1 MB | 603 | 242 |
| Forester | 2012 | FB25 | MT | USA | **EP5G900a** | SH7058, 1 MB | 611 | 242 |
| Forester | 2012 | FB25 | MT | USA | **EP5G900c** | SH7058, 1 MB | 601 | 242 |
| Forester | 2013 | FB20 | 6MT | not confirmed | **EA1M201V** | SH72531, 1.25 MB | 1001 | 205 |
| Forester | 2013 | FB20 | 6MT | not confirmed | **EA1M202G** | SH72531, 1.25 MB | 1001 | 205 |
| Forester | 2013 | FB20 | 6MT | not confirmed | **EA1M203I** | SH72531, 1.25 MB | 1001 | 205 |
| Forester | 2013 | FB20 | 6MT | not confirmed | **EA1M220K** | SH72531, 1.25 MB | 1017 | 205 |
| Forester | 2013 | FB20 | 6MT | not confirmed | **EA1M220X** | SH72531, 1.25 MB | 1010 | 205 |
| Forester | 2013 | FB20 | AT | Europe | **EP5D700X** | SH7058, 1 MB | 554 | 240 |
| Forester | 2013 | FB20 | CVT | not confirmed | **EA1M202H** | SH72531, 1.25 MB | 1004 | 205 |
| Forester | 2013 | FB20 | CVT | not confirmed | **EA1M202L** | SH72531, 1.25 MB | 1003 | 205 |
| Forester | 2013 | FB20 | CVT | not confirmed | **EA1M220Z** | SH72531, 1.25 MB | 1014 | 205 |
| Forester | 2013 | FB20 | CVT | not confirmed | **EA1M221J** | SH72531, 1.25 MB | 1015 | 205 |
| Forester | 2013 | FB20 | CVT | not confirmed | **EA1M230W** | SH72531, 1.25 MB | 999 | 205 |
| Forester | 2013 | FB20 | CVT | not confirmed | **EA1M230Y** | SH72531, 1.25 MB | 1012 | 205 |
| Forester | 2013 | FB25 | AT | USA | **EP5H200b** | SH7058, 1 MB | 617 | 208 |
| Forester | 2013 | FB25 | AT | USA | **EP5H500b** | SH7058, 1 MB | 617 | 208 |
| Forester | 2013 | FB25 | AT | USA | **EP5H500d** | SH7058, 1 MB | 605 | 208 |
| Forester | 2013 | FB25 | CVT | not confirmed | **EA1M230T** | SH72531, 1.25 MB | 999 | 205 |
| Forester | 2013 | FB25 | CVT | not confirmed | **EA1M230U** | SH72531, 1.25 MB | 1013 | 205 |
| Forester | 2013 | FB25 | MT | USA | **EP5H200a** | SH7058, 1 MB | 615 | 208 |
| Forester | 2013 | FB25 | MT | USA | **EP5H500a** | SH7058, 1 MB | 600 | 208 |
| Forester | 2013 | FB25 | MT | USA | **EP5H500c** | SH7058, 1 MB | 597 | 208 |
| Forester | 2014 | FB20 | 6MT | not confirmed | **EA1M801I** | SH72531, 1.25 MB | 1016 | 213 |
| Forester | 2014 | FB20 | CVT | not confirmed | **EA1M801J** | SH72531, 1.25 MB | 1016 | 213 |
| Forester | 2014 | FB20 | CVT | not confirmed | **EA1M810W** | SH72531, 1.25 MB | 1017 | 213 |
| Forester | 2014 | FB25 | CVT | not confirmed | **EA1M220F** | SH72531, 1.25 MB | 1018 | 205 |
| Forester | 2014 | FB25 | CVT | not confirmed | **EA1M220N** | SH72531, 1.25 MB | 1016 | 205 |
| Forester | 2014 | FB25 | CVT | not confirmed | **EA1M220P** | SH72531, 1.25 MB | 1004 | 205 |
| Forester | 2014 | FB25 | CVT | not confirmed | **EA1M810T** | SH72531, 1.25 MB | 1016 | 213 |
| Forester | 2014 | FB25 | CVT | USA | **EA1M500B** | SH72531, 1.25 MB | 1020 | 205 |
| Forester | 2014 | FB25 | CVT | USA | **EA1M511B** | SH72531, 1.25 MB | 1015 | 205 |
| Forester | 2014 | FB25 | CVT | USA | **EA1M511D** | SH72531, 1.25 MB | 1015 | 205 |
| Forester | 2014 | FB25 | MT | USA | **EA1M511A** | SH72531, 1.25 MB | 1025 | 205 |
| Forester | 2014 | FB25 | MT | USA | **EA1M511C** | SH72531, 1.25 MB | 1020 | 205 |
| Forester | 2015 | FB20 | CVT | not confirmed | **EA1M910Z** | SH72531, 1.25 MB | 1014 | 213 |
| Forester | 2015 | FB25 | CVT | USA | **EA1M701B** | SH72531, 1.25 MB | 1035 | 213 |
| Forester | 2015 | FB25 | CVT | USA | **EA1M811B** | SH72531, 1.25 MB | 1007 | 213 |
| Forester | 2015 | FB25 | CVT | USA | **EA1M811D** | SH72531, 1.25 MB | 1007 | 213 |
| Forester | 2015 | FB25 | MT | USA | **EA1M701A** | SH72531, 1.25 MB | 1040 | 213 |
| Forester | 2015 | FB25 | MT | USA | **EA1M702A** | SH72531, 1.25 MB | 1040 | 213 |
| Forester | 2015 | FB25 | MT | USA | **EA1M811A** | SH72531, 1.25 MB | 1012 | 213 |
| Forester | 2015 | FB25 | MT | USA | **EA1M811C** | SH72531, 1.25 MB | 1012 | 213 |
| Forester | 2016 | FB20 | 6MT | not confirmed | **EA1W401p** | SH72531, 1.25 MB | 1035 | 213 |
| Forester | 2016 | FB20 | CVT | not confirmed | **EA1W401q** | SH72531, 1.25 MB | 954 | 213 |
| Forester | 2016 | FB20 | CVT | Malaysia | **EA1W310j** | SH72531, 1.25 MB | 1031 | 205 |
| Forester | 2016 | FB25 | CVT | not confirmed | **EB4J400U** | SH72531, 1.25 MB | 1045 | 244 |
| Forester | 2016 | FB25 | CVT | not confirmed | **EB4J500U** | SH72531, 1.25 MB | 1045 | 244 |
| Forester | 2016 | FB25 | CVT | USA | **EA1T500V** | SH72531, 1.25 MB | 1035 | 186 |
| Forester | 2016 | FB25 | CVT | USA | **EA1T500X** | SH72531, 1.25 MB | 1045 | 186 |
| Forester | 2016 | FB25 | MT | USA | **EA1T500U** | SH72531, 1.25 MB | 1040 | 186 |
| Forester | 2016 | FB25 | MT | USA | **EA1T500W** | SH72531, 1.25 MB | 1063 | 186 |
| Forester | 2017 | FB25 | CVT | Canada | **EB4J340S** | SH72531, 1.25 MB | 1043 | 244 |
| Forester | 2017 | FB25 | CVT | USA | **EB4J321R** | SH72531, 1.25 MB | 1040 | 244 |
| Forester | 2017 | FB25 | CVT | USA | **EB4J340R** | SH72531, 1.25 MB | 1043 | 244 |
| Forester | 2017 | FB25 | MT | Canada | **EB4L100X** | SH72531, 1.25 MB | 1032 | 244 |
| Forester | 2017 | FB25 | MT | USA | **EB4L100W** | SH72531, 1.25 MB | 1032 | 244 |
| Forester | 2018 | FB20 | 6MT | not confirmed | **EA1W601d** | SH72531, 1.25 MB | 1036 | 213 |
| Forester | 2018 | FB20 | CVT | not confirmed | **EA1W601e** | SH72531, 1.25 MB | 1036 | 213 |
| Forester | 2018 | FB25 | CVT | not confirmed | **EB4P030U** | SH72531, 1.25 MB | 1051 | 244 |
| Forester | 2018 | FB25 | CVT | USA | **EB4S200R** | SH72531, 1.25 MB | 1042 | 244 |
| Forester | 2018 | FB25 | MT | USA | **EB4P020W** | SH72531, 1.25 MB | 1029 | 244 |
| Forester | 2019 | FB20 | CVT | not confirmed | **XH3M302t** | MPC574xR, 1.5 MB | 1377 | 234 |
| Forester | 2019 | FB20 | CVT | not confirmed | **XH3M400u** | MPC574xR, 1.5 MB | 1377 | 234 |
| Forester | 2019 | FB20 | CVT | not confirmed | **XH3M400v** | MPC574xR, 1.5 MB | 1375 | 234 |
| Forester | 2019 | FB20 | CVT | not confirmed | **XHVK702S** | MPC574xR, 4 MB | 1391 | 272 |
| Forester | 2019 | FB20 | CVT | not confirmed | **XHVK702T** | MPC574xR, 4 MB | 1391 | 272 |
| Forester | 2019 | FB20 | CVT | not confirmed | **XS1L300A** | MPC574xR, 1.5 MB | 894 | 232 |
| Forester | 2019 | FB20 | CVT | not confirmed | **XS1L300B** | MPC574xR, 1.5 MB | 894 | 232 |
| Forester | 2019 | FB20 | CVT | not confirmed | **XS1L300D** | MPC574xR, 1.5 MB | 895 | 232 |
| Forester | 2019 | FB20 | CVT | not confirmed | **XS1L301E** | MPC574xR, 1.5 MB | 900 | 232 |
| Forester | 2019 | FB20 | CVT | not confirmed | **XS1L301F** | MPC574xR, 1.5 MB | 894 | 232 |
| Forester | 2019 | FB20 | CVT | not confirmed | **XS1L400C** | MPC574xR, 1.5 MB | 893 | 232 |
| Forester | 2019 | FB25 | CVT | GDM | **XE1F500D** | MPC574xR, 4 MB | 1460 | 263 |
| Forester | 2019 | FB25 | CVT | GDM | **XE1F500E** | MPC574xR, 4 MB | 1459 | 263 |
| Forester | 2019 | FB25 | CVT | GDM | **XE1F600B** | MPC574xR, 4 MB | 1464 | 263 |
| Forester | 2019 | FB25 | CVT | GDM | **XE1F700G** | MPC574xR, 4 MB | 1458 | 263 |
| Forester | 2019 | FB25 | CVT | USA | **XE1F501A** | MPC574xR, 4 MB | 1428 | 263 |
| Forester | 2020 | FB20 | CVT | not confirmed | **XHVN042U00G** | MPC574xR, 4 MB | 1387 | 309 |
| Forester | 2020 | FB20 | CVT | not confirmed | **XHVN051X00G** | MPC574xR, 4 MB | 1329 | 316 |
| Forester | 2020 | FB25 | CVT | USA | **XE1M301a00G** | MPC574xR, 4 MB | 1436 | 315 |
| Forester | 2020 | FB25 | CVT | USA | **XE1M501a00G** | MPC574xR, 4 MB | 1436 | 315 |
| Forester | 2021 | FB20 | CVT | not confirmed | **XE1N100h00G** | MPC574xR, 4 MB | 1347 | 338 |
| Forester | 2021 | FB20 | CVT | not confirmed | **XH3S002t00G** | MPC574xR, 1.5 MB | 1371 | 330 |
| Forester | 2021 | FB20 | CVT | not confirmed | **XHVQ201S00G** | MPC574xR, 4 MB | 1330 | 341 |
| Forester | 2021 | FB20 | CVT | not confirmed | **XHVR103U00G** | MPC574xR, 4 MB | 1382 | 332 |
| Forester | 2021 | FB20 | CVT | not confirmed | **XHVR103V00G** | MPC574xR, 4 MB | 1382 | 332 |
| Forester | 2021 | FB20 | CVT | not confirmed | **XHVR201R00G** | MPC574xR, 4 MB | 1326 | 341 |
| Forester | 2021 | FB25 | CVT | USA | **XE1P101a00G** | MPC574xR, 4 MB | 1422 | 341 |
| Forester | not confirmed | FB25 | CVT | Europe | **EB4J320T** | SH72531, 1.25 MB | 1049 | 244 |

</details>

<details>
<summary><b>Legacy and Outback</b>: 43 ROMs, 2013–2020</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|---|---|
| Legacy | 2013 | FB20 | CVT | not confirmed | **EA1L202l** | SH72531, 1.25 MB | 990 | 203 |
| Legacy | 2013 | FB25 | CVT | not confirmed | **EA1L202j** | SH72531, 1.25 MB | 947 | 203 |
| Legacy | 2013 | FB25 | CVT | not confirmed | **EA1L203k** | SH72531, 1.25 MB | 947 | 203 |
| Legacy | 2013 | FB25 | CVT | USA | **EA1P100d** | SH72531, 1.25 MB | 956 | 0 |
| Legacy | 2013 | FB25 | CVT | USA | **EA1P101d** | SH72531, 1.25 MB | 956 | 203 |
| Legacy | 2013 | FB25 | CVT | USA | **EA1P300d** | SH72531, 1.25 MB | 942 | 203 |
| Legacy | 2013 | FB25 | CVT | USA | **EA1P300f** | SH72531, 1.25 MB | 948 | 203 |
| Legacy | 2013 | FB25 | MT | USA | **EA1P300e** | SH72531, 1.25 MB | 952 | 203 |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GA01F** | SH72531, 1.25 MB | 1049 | 244 |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GA01I** | SH72531, 1.25 MB | 1050 | 244 |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GA01J** | SH72531, 1.25 MB | 1026 | 244 |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GB02G** | SH72531, 1.25 MB | 1027 | 244 |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GB02H** | SH72531, 1.25 MB | 1038 | 244 |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GF00E** | SH72531, 1.25 MB | 1038 | 244 |
| Legacy | 2015 | FB25 | CVT | not confirmed | **EB4GF00e** | SH72531, 1.25 MB | 1038 | 244 |
| Legacy | 2015 | FB25 | CVT | USA | **EB4G400C** | SH72531, 1.25 MB | 1026 | 244 |
| Legacy | 2015 | FB25 | CVT | USA | **EB4G401C** | SH72531, 1.25 MB | 1026 | 244 |
| Legacy | 2015 | FB25 | CVT | USA | **EB4GE00B** | SH72531, 1.25 MB | 1027 | 244 |
| Legacy | 2015 | FB25 | CVT | USA | **EB4GE00C** | SH72531, 1.25 MB | 1041 | 244 |
| Legacy | 2015 | FB25 | CVT | USA | **EB4GE00c** | SH72531, 1.25 MB | 1042 | 244 |
| Legacy | 2015 | FB25 | MT | Canada | **EB4GE00A** | SH72531, 1.25 MB | 1034 | 244 |
| Legacy | 2016 | FB25 | CVT | USA | **EB4I330B** | SH72531, 1.25 MB | 1019 | 244 |
| Legacy | 2016 | FB25 | CVT | USA | **EB4I330C** | SH72531, 1.25 MB | 1035 | 244 |
| Legacy | 2016 | FB25 | MT | Canada | **EB4I330A** | SH72531, 1.25 MB | 1026 | 244 |
| Legacy | 2017 | FB25 | CVT | not confirmed | **EB4GB02E** | SH72531, 1.25 MB | 1038 | 244 |
| Legacy | 2017 | FB25 | CVT | not confirmed | **EB4I501F** | SH72531, 1.25 MB | 1031 | 244 |
| Legacy | 2017 | FB25 | CVT | not confirmed | **EB4I512H** | SH72531, 1.25 MB | 1037 | 244 |
| Legacy | 2017 | FB25 | CVT | not confirmed | **EB4I600H** | SH72531, 1.25 MB | 1038 | 244 |
| Legacy | 2017 | FB25 | CVT | USA | **EB4I530B** | SH72531, 1.25 MB | 1003 | 244 |
| Legacy | 2017 | FB25 | CVT | USA | **EB4I530C** | SH72531, 1.25 MB | 1006 | 244 |
| Legacy | 2017 | FB25 | MT | Canada | **EB4I530A** | SH72531, 1.25 MB | 1011 | 244 |
| Legacy | 2018 | FB25 | CVT | not confirmed | **EB4T500E** | SH72531, 1.25 MB | 1061 | 245 |
| Legacy | 2018 | FB25 | CVT | USA | **EB4S100C** | SH72531, 1.25 MB | 994 | 244 |
| Legacy | 2018 | FB25 | CVT | USA | **EB4T400C** | SH72531, 1.25 MB | 997 | 244 |
| Legacy | 2019 | FB25 | CVT | not confirmed | **EB4V400H** | SH72531, 1.25 MB | 1056 | 245 |
| Legacy | 2019 | FB25 | CVT | not confirmed | **EB4V400Q** | SH72531, 1.25 MB | 1029 | 245 |
| Legacy | 2019 | FB25 | CVT | not confirmed | **EB4V700E** | SH72531, 1.25 MB | 1059 | 245 |
| Legacy | 2019 | FB25 | CVT | USA | **EB4V600C** | SH72531, 1.25 MB | 975 | 246 |
| Legacy | 2020 | FB25 | CVT | not confirmed | **EB4X100E** | SH72531, 1.25 MB | 1077 | 245 |
| Legacy | 2020 | FB25 | CVT | USA | **XE1J301m00G** | MPC574xR, 4 MB | 1398 | 277 |
| Legacy | 2020 | FB25 | CVT | USA | **XE1J301n00G** | MPC574xR, 4 MB | 1398 | 277 |
| Outback | 2013 | FB25 | MT | USA | **EA1P102c** | SH72531, 1.25 MB | 956 | 203 |
| Outback | 2013 | FB25 | MT | USA | **EA1P300c** | SH72531, 1.25 MB | 953 | 203 |

</details>

<details>
<summary><b>BRZ (2013–2020)</b>: 58 ROMs, 2013–2020</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|---|---|
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1J700B** | SH72531, 1.25 MB | 665 | 195 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1J700K** | SH72531, 1.25 MB | 672 | 195 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA00C** | SH72531, 1.25 MB | 690 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA00K** | SH72531, 1.25 MB | 673 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA01C** | SH72531, 1.25 MB | 690 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA01D** | SH72531, 1.25 MB | 691 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA01O** | SH72531, 1.25 MB | 687 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA01P** | SH72531, 1.25 MB | 680 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA02A** | SH72531, 1.25 MB | 681 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA02B** | SH72531, 1.25 MB | 682 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JA02P** | SH72531, 1.25 MB | 681 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JD00C** | SH72531, 1.25 MB | 704 | 186 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JE00I** | SH72531, 1.25 MB | 687 | 186 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JF00A** | SH72531, 1.25 MB | 680 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JF00D** | SH72531, 1.25 MB | 705 | 186 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JF10I** | SH72531, 1.25 MB | 703 | 186 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JF20Q** | SH72531, 1.25 MB | 703 | 186 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JF40C** | SH72531, 1.25 MB | 704 | 186 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JF40D** | SH72531, 1.25 MB | 705 | 186 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JK00A** | SH72531, 1.25 MB | 682 | 198 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JK00C** | SH72531, 1.25 MB | 724 | 186 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JK00D** | SH72531, 1.25 MB | 723 | 186 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JK00G** | SH72531, 1.25 MB | 677 | 186 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JK00P** | SH72531, 1.25 MB | 673 | 186 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JK01I** | SH72531, 1.25 MB | 676 | 186 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JN00B** | SH72531, 1.25 MB | 670 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JN00K** | SH72531, 1.25 MB | 645 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JN01A** | SH72531, 1.25 MB | 671 | 197 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **ZA1JN10C** | SH72531, 1.25 MB | 711 | 186 |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **ZA1JA00G** | SH72531, 1.25 MB | 685 | 197 |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **ZA1JA01G** | SH72531, 1.25 MB | 685 | 197 |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **ZA1JA01J** | SH72531, 1.25 MB | 672 | 197 |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **ZA1JK00N** | SH72531, 1.25 MB | 672 | 198 |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **ZA1JU01A** | SH72531, 1.25 MB | 668 | 199 |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **ZA1JV00C** | SH72531, 1.25 MB | 709 | 186 |
| BRZ | 2013 | FA20 | 6AT | not confirmed | **ZA1JA00F** | SH72531, 1.25 MB | 691 | 197 |
| BRZ | 2013 | FA20 | 6AT | not confirmed | **ZA1JA02I** | SH72531, 1.25 MB | 687 | 197 |
| BRZ | 2013 | FA20 | 6AT | not confirmed | **ZA1JA02K** | SH72531, 1.25 MB | 673 | 197 |
| BRZ | 2013 | FA20 | 6AT | not confirmed | **ZA1JA02O** | SH72531, 1.25 MB | 687 | 197 |
| BRZ | 2013 | FA20 | 6MT | not confirmed | **ZA1JA00E** | SH72531, 1.25 MB | 690 | 197 |
| BRZ | 2013 | FA20 | 6MT | not confirmed | **ZA1JA02G** | SH72531, 1.25 MB | 685 | 197 |
| BRZ | 2013 | FA20 | 6MT | not confirmed | **ZA1JA02H** | SH72531, 1.25 MB | 685 | 197 |
| BRZ | 2013 | FA20 | 6MT | not confirmed | **ZA1JA02J** | SH72531, 1.25 MB | 672 | 197 |
| BRZ | 2013 | FA20 | 6MT | not confirmed | **ZA1JA02N** | SH72531, 1.25 MB | 686 | 197 |
| BRZ | 2013 | FA20 | AT | USA | **ZA1JB01D** | SH72531, 1.25 MB | 691 | 197 |
| BRZ | 2013 | FA20 | MT | USA | **ZA1J700C** | SH72531, 1.25 MB | 684 | 195 |
| BRZ | 2013 | FA20 | MT | USA | **ZA1JB01C** | SH72531, 1.25 MB | 690 | 197 |
| BRZ | 2014 | FA20 | MT | USA | **ZA1JB00C** | SH72531, 1.25 MB | 690 | 197 |
| BRZ | 2015 | FA20 | AT | USA | **ZA1JD00D** | SH72531, 1.25 MB | 705 | 186 |
| BRZ | 2016 | FA20 | MT | USA | **ZA1JF00C** | SH72531, 1.25 MB | 704 | 186 |
| BRZ | 2017 | FA20 | AT | USA | **ZA1JK01D** | SH72531, 1.25 MB | 723 | 186 |
| BRZ | 2017 | FA20 | MT | USA | **ZA1JK10C** | SH72531, 1.25 MB | 725 | 186 |
| BRZ | 2018 | FA20 | AT | USA | **ZA1JN10D** | SH72531, 1.25 MB | 710 | 186 |
| BRZ | 2018 | FA20 | AT | USA | **ZA1JN11D** | SH72531, 1.25 MB | 710 | 186 |
| BRZ | 2018 | FA20 | MT | USA | **ZA1JN20C** | SH72531, 1.25 MB | 711 | 186 |
| BRZ | 2019 | FA20 | AT | USA | **ZA1JS01D** | SH72531, 1.25 MB | 707 | 186 |
| BRZ | 2019 | FA20 | MT | USA | **ZA1JS10C** | SH72531, 1.25 MB | 708 | 186 |
| BRZ | 2020 | FA20 | AT | USA | **ZA1JV01D** | SH72531, 1.25 MB | 708 | 186 |

</details>

<details>
<summary><b>BRZ and GR86 (2022+)</b>: 30 ROMs</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|---|---|
| BRZ / GR86 | not confirmed | FA24 | not confirmed | not confirmed | **XF2L710e00G** | MPC574xR, 4 MB | 709 | 363 |
| BRZ / GR86 | not confirmed | FA24 | not confirmed | not confirmed | **XF2L710g00G** | MPC574xR, 4 MB | 709 | 363 |
| BRZ / GR86 | not confirmed | FA24 | not confirmed | not confirmed | **XF2P510e00G** | MPC574xR, 4 MB | 709 | 442 |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L100B00G** | MPC574xR, 4 MB | 701 | 363 |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L100D00G** | MPC574xR, 4 MB | 703 | 363 |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L100H00G** | MPC574xR, 4 MB | 704 | 363 |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L100T00G** | MPC574xR, 4 MB | 701 | 363 |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L101Z00G** | MPC574xR, 4 MB | 703 | 363 |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L300B00G** | MPC574xR, 4 MB | 701 | 363 |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2L300T00G** | MPC574xR, 4 MB | 701 | 363 |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2P100B00G** | MPC574xR, 4 MB | 701 | 442 |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2P100T00G** | MPC574xR, 4 MB | 701 | 442 |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2P300B00G** | MPC574xR, 4 MB | 709 | 442 |
| BRZ / GR86 | not confirmed | FA24 | AT | not confirmed | **ZF2P300T00G** | MPC574xR, 4 MB | 709 | 442 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2L100A00G** | MPC574xR, 4 MB | 701 | 363 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2L100X00G** | MPC574xR, 4 MB | 701 | 363 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2L101b00G** | MPC574xR, 4 MB | 701 | 363 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2L300A00G** | MPC574xR, 4 MB | 701 | 363 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2L300X00G** | MPC574xR, 4 MB | 701 | 363 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2L500A00G** | MPC574xR, 4 MB | 709 | 363 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2M300C00G** | MPC574xR, 4 MB | 703 | 442 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2P100A00G** | MPC574xR, 4 MB | 701 | 442 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2P100X00G** | MPC574xR, 4 MB | 701 | 442 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2P300A00G** | MPC574xR, 4 MB | 709 | 442 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2P300X00G** | MPC574xR, 4 MB | 709 | 442 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2Q200EA0G** | MPC574xR, 4 MB | 719 | 442 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2Q200HA0G** | MPC574xR, 4 MB | 719 | 442 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2T050AC0G** | MPC574xR, 4 MB | 719 | 447 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZF2T050CC0G** | MPC574xR, 4 MB | 719 | 447 |
| BRZ / GR86 | not confirmed | FA24 | MT | not confirmed | **ZSUB000fz0G** | MPC574xR, 4 MB | 709 | 442 |

These ROMs carry no model year or model; their copyright years are 2021–2025. Each base calibration comes as a set of four (manual and automatic, two builds each); which builds are the BRZ and which the GR86 isn't confirmed. Transmission is from each ROM's own descriptor; the XF2… ROMs' descriptor isn't decoded yet.

</details>

<details>
<summary><b>Model not confirmed</b>: 47 ROMs</summary>

| Model | Model year | Engine | Transmission | Market | ROM (calibration ID) | ECU | Tables, scalars & switches | DTCs |
|---|---|---|---|---|---|---|---|---|
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5D003R** | SH7058, 1 MB | 603 | 240 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5D004K** | SH7058, 1 MB | 597 | 240 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5D004L** | SH7058, 1 MB | 600 | 240 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5D202V** | SH7058, 1 MB | 487 | 240 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5F300W** | SH7058, 1 MB | 690 | 246 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5F300o** | SH7058, 1 MB | 672 | 246 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5F300r** | SH7058, 1 MB | 662 | 246 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5F300s** | SH7058, 1 MB | 540 | 246 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5F300v** | SH7058, 1 MB | 530 | 246 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5I500U** | SH7058, 1 MB | 693 | 215 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5L000j** | SH7058, 1 MB | 699 | 246 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5Q200U** | SH7058, 1 MB | 711 | 215 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **EP5Q200v** | SH7058, 1 MB | 547 | 246 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1F500A** | MPC574xR, 4 MB | 1428 | 263 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1M300A00G** | MPC574xR, 4 MB | 1478 | 315 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1M300B00G** | MPC574xR, 4 MB | 1497 | 315 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1M300C00G** | MPC574xR, 4 MB | 1478 | 315 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1M300D00G** | MPC574xR, 4 MB | 1497 | 315 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1M300E00G** | MPC574xR, 4 MB | 1497 | 315 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XE1M300a00G** | MPC574xR, 4 MB | 1436 | 315 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3J2B0J** | MPC574xR, 1.5 MB | 1453 | 229 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3J2C0A** | MPC574xR, 1.5 MB | 1311 | 229 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3J2C0C** | MPC574xR, 1.5 MB | 1293 | 229 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3J2C0D** | MPC574xR, 1.5 MB | 1294 | 229 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3J2C0E** | MPC574xR, 1.5 MB | 1311 | 229 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3J2C0F** | MPC574xR, 1.5 MB | 1312 | 229 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3JA00D** | MPC574xR, 1.5 MB | 1294 | 234 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3N600A** | MPC574xR, 1.5 MB | 1309 | 240 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3N600B** | MPC574xR, 1.5 MB | 1310 | 240 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3N600C** | MPC574xR, 1.5 MB | 1291 | 240 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3N600D** | MPC574xR, 1.5 MB | 1292 | 240 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3N600E** | MPC574xR, 1.5 MB | 1309 | 240 |
| not confirmed | not confirmed | not confirmed | not confirmed | not confirmed | **XH3N600F** | MPC574xR, 1.5 MB | 1310 | 240 |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EA1L201l** | SH72531, 1.25 MB | 990 | 203 |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EA1M201F** | SH72531, 1.25 MB | 1004 | 205 |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EA1M202U** | SH72531, 1.25 MB | 1000 | 205 |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EA1M800J** | SH72531, 1.25 MB | 1016 | 213 |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EA1W310e** | SH72531, 1.25 MB | 1023 | 213 |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EB4G500E** | SH72531, 1.25 MB | 1039 | 244 |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EB4G801E** | SH72531, 1.25 MB | 1038 | 244 |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EB4GA00e** | SH72531, 1.25 MB | 1038 | 244 |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EB4K010V** | SH72531, 1.25 MB | 1045 | 244 |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EB4P000T** | SH72531, 1.25 MB | 1036 | 244 |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EB4R001E** | SH72531, 1.25 MB | 1061 | 245 |
| not confirmed | not confirmed | not confirmed | CVT | not confirmed | **EM2E102N** | SH72531, 1.25 MB | 948 | 229 |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **EA1T000I** | SH72531, 1.25 MB | 1020 | 186 |
| not confirmed | not confirmed | not confirmed | MT | not confirmed | **EA1W400p** | SH72531, 1.25 MB | 1035 | 213 |

</details>


Notes on individual ROMs and credits are in the [definitions README](definitions/README.md#notes-on-individual-roms).

The calibration ID is the ROM's identifier, stored in the ROM itself; RomRaider/EcuFlash
pick the matching definition from it automatically. A ROM with a different ID is **not supported**, even if it is the
same model year or the ID differs only in a letter or a digit; flashing with a definition for another ID will corrupt
the calibration.

### Missing definitions

<details>
<summary><b>ROMs without a definition yet</b>, and why</summary>

| ROM | Why |
|---|---|
| Other calibrations with the same first three characters as a supported ROM (EP5…, EA1…, EB4…, EM2…, EH3…, XH3…, XS1…, XE1…, XHV…, ZA1…, ZF2…, XF2…, ZSUB…) | I don't have these ROMs. A later calibration of a supported build ports quickly; a different build needs its code read again. [Submit one](#submitting-a-rom) and I can add it. |
| Calibrations with any other first three characters | Software I haven't read yet. A complete read is the first step: [submit one](#submitting-a-rom). |

</details>

Every supported calibration ID, with its ECU ID, is in [docs/ROM_IDS.md](docs/ROM_IDS.md).

## Units

Every table whose unit depends on the system has both an imperial and a metric scale.

- **RomRaider:** one file with both. Tables open in: engine load in **g/rev**, temperatures in **°F** (°C), pressures in **psia** for absolute
  and **psi** for relative pressures (kPa, and mmHg as the ECU stores them), fuel rail pressure in **psi** (MPa),
  torque in **ft-lb** (Nm), vehicle speed in **km/h** as stored (mph). Switch scales from the table's View menu.
- **EcuFlash:** has one scale per table, so there are two sets. **Imperial**: °F, psi, ft-lb, mph. **Metric**: °C,
  kPa (MPa for rail pressure), Nm, km/h. Units that both systems use (g/rev, RPM, %, lambda, degrees, g/s) are the
  same in both.
- **Logger:** every parameter with a unit-specific value already offers both (choose in RomRaider's logger). The first unit
  is the RomRaider definitions' default, so the live marker on table axes lines up without changing anything.

## Known issues

- **Keep a stock read.** Start from a known good stock read, change little at a time and log everything.
- **Not tested on a car.** No edited ROM from these definitions has been flashed yet, with any tool.
- **Checksum.** A ROM with a bad checksum won't run. RomRaider 1.1.1 or later fixes it when you save, for every supported
  ROM. EcuFlash does for the ROMs it supports (SH7058 and 2013–2020 BRZ), and FastECU (0.1.0-beta.9 or later) for every ROM
  except the 1.5 MB MPC574xR ones: run those through the [checksum tool](tools/README.md#checksum). Its `verify` checks any
  file before you flash it.
- **Images from dealer software.** Most supported ROMs come from Subaru's dealer software, which leaves out the boot
  block; a read from a car has it. The definitions only use the calibration and code areas, which are the same.
- **Trouble codes without a name.** Some maker-specific codes (and a few newer standard ones) show the code alone,
  for example `(P1C00)`.
- **Letter case in calibration IDs.** RomRaider ignores it, so a few pairs of ROMs share one definition there (see the
  [definitions README](definitions/README.md#notes-on-individual-roms)).
- **2022+ BRZ / GR86:** model years and the BRZ / GR86 split aren't in these ROMs; the list shows transmission only.
- **Logging:** SUBUDS hasn't been run on one of these cars yet (see [Logging](#logging)). Requested Torque logged on an
  MPC574xR Impreza, XV / Crosstrek, Forester or Legacy with a file from before v0.1.7.1-beta reads about 36 % high: a value
  logged as ft-lb is Nm.
- **Inferred items** are marked "inferred" in their descriptions; everything else is read from the ECU code.

## Reading your ECU

Read your ECU and keep that stock file somewhere safe before you change anything. A complete read is exactly the size
below; a smaller file stopped partway and isn't usable. If the reading tool doesn't show a calibration ID, that's
fine: the ID is inside the file (open it with these definitions, or [submit it](#submitting-a-rom) and I'll identify
it).

| ECU | Cars | Complete read | Read it with |
|---|---|---|---|
| Denso SH7058, 1 MB | 2011–2016 Impreza, XV / Crosstrek, Forester (EP5…) | 1,048,576 bytes | EcuFlash or FastECU |
| Denso SH72531, 1.25 MB | 2013–2020 Impreza, XV / Crosstrek, Forester, Legacy, Outback (EA1…, EB4…, EM2…) | 1,310,720 bytes | FastECU |
| Denso SH72531, 1.25 MB | 2013–2020 BRZ (ZA1…) | 1,310,720 bytes | EcuFlash or FastECU |
| Denso MPC574xR, 1.5 MB | 2017–2021 Impreza, XV / Crosstrek, Forester (EH3…, XH3…, XS1…) | 1,589,248 bytes | FastECU |
| Denso MPC574xR, 4 MB | 2019–2021 Impreza, XV / Crosstrek, Forester, Legacy (XE1…, XHV…); 2022+ BRZ and GR86 | 4,079,616 bytes | FastECU |

**FastECU** (free, open source, works with a Tactrix OpenPort 2.0) has a protocol for each of these ECUs. The names are its
own, so go by the ECU in brackets, not the cars:

- **SH7058:** "Subaru Forester/Impreza/Legacy 32bit DBW Denso 2007+ CAN (SH7058S/1MB)".
- **SH72531:** "Subaru Legacy/Outback 2014-2018 CAN (Denso SH72531R/1.3MB)".
- **MPC574xR, 1.5 MB:** "Subaru Forester/XV 1.6L 2.0L 2018-2021 (Denso 1N83M/1.5MB)".
- **MPC574xR, 4 MB:** "Subaru Forester/XV 2018- (Denso 1N83M/4MB)".

Its reads give the layout these definitions use.

**EcuFlash** reads and flashes the SH7058 ECU and the 2013–2020 BRZ. It has no support for the other SH72531 ECUs or the
MPC574xR ECUs.

**Writing:** FastECU's protocols for these ECUs also write, but 0.1.0-beta.9 has the wrong ROM size for the 1.5 MB MPC574xR
and refuses to write those ROMs. I haven't tested reading or writing with either tool on these
ECUs myself. If you try one, please [let me know](../../issues/new/choose) how it went, with the size of the file you got.

## Submitting a ROM

Have a ROM that isn't supported? Open a [ROM submission](../../issues/new?template=rom_submission.yml) issue. Please
send a **raw `.bin` read of a stock ECU**, made as described in [Reading your ECU](#reading-your-ecu), not a modified tune and not a container format from a flashing tool (those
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
