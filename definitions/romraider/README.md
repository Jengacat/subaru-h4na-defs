# RomRaider definitions

One file per ECU; RomRaider picks the right section from the ROM's calibration ID, and the files can all be
installed together.

| File | ROMs |
|---|---|
| `H4NA_SH7058_RomRaider.xml` | 2011–2016 Impreza, XV / Crosstrek and Forester (1 MB ECU, EP5…) |
| `H4NA_SH72531_RomRaider.xml` | 2013–2020 Impreza, XV / Crosstrek, Forester, Legacy and Outback (1.25 MB ECU, EA1…, EB4…, EM2…) |
| `H4NA_MPC574xR_RomRaider.xml` | 2017–2021 Impreza, XV / Crosstrek, Forester and Legacy (1.5 MB and 4 MB ECUs, EH3…, XH3…, XS1…, XE1…, XHV…) |
| `H4NA_BRZ_SH72531_RomRaider.xml` | 2013–2020 BRZ (ZA1…) |
| `H4NA_BRZ_GR86_MPC574xR_RomRaider.xml` | 2022+ BRZ and GR86 (ZF2…, XF2…, ZSUB…) |

Each file uses RomRaider's inheritance to stay small (`H4NA_MPC574xR_RomRaider.xml` is about 52 MB with its 165 ROMs,
`H4NA_SH72531_RomRaider.xml` about 33 MB): the tables common to a family of ROMs are in a shared
`H4NA_…_BASE` section, which never matches a ROM, and each ROM's section lists only its own addresses, user levels
and tables. If you see a `…_BASE` entry in the Definition Manager, that's expected.

**Install:** RomRaider → ECU Definitions → ECU Definition Manager → Add, select your ECU's file, then open your ROM.
This needs [RomRaider 1.1.1](https://github.com/RomRaider/RomRaider/releases) or later. Keep the `checksum/` folder in the
same folder as the XML files.

**User levels:** tables are tiered from Beginner to Debug. Set Settings → User Level to choose what you see:

| Level | Shows |
|---|---|
| Beginner | The core tuning tables (fuel, timing, airflow and load, torque, limits). |
| Intermediate | Their compensations and the tables that have to move with them. |
| Advanced / Highest | Model, filter and control-loop tables. |
| Debug | Tables this ROM's calibration doesn't use, and tables of code paths it doesn't take. The same table can be at Advanced in another ROM. |

To hide tables above your level instead of showing them greyed out, untick "List tables that are above my userlevel"
in the settings.

**Units:** load in g/rev, temperatures in °F, pressures in psia / psi, rail pressure in psi, torque in ft-lb and vehicle
speed in km/h by default. Other scales (°C, kPa, MPa, mmHg, Nm, mph) are available from each table's View menu.

**Live values on axes:** each table axis is linked to the logger parameter of the same quantity (engine speed, load,
coolant temperature, manifold pressure and so on), so RomRaider marks the current breakpoint while you log with the
[SUBUDS logger definition](../../logger/) (RomRaider 1.2.0 or later).

**Checksum.** The SH72531 files (`H4NA_SH72531_…` and `H4NA_BRZ_SH72531_…`) correct both checksum tables when you save,
with the `SH72531Sum32` module in `checksum/`: RomRaider loads
`checksum/com/romraider/maps/checksum/SH72531Sum32.class` from there (source: `checksum/SH72531Sum32.java`; to build it
yourself, `javac -cp RomRaider.jar -source 8 -target 8 -d checksum checksum/SH72531Sum32.java`). This needs RomRaider
1.1.1 or later, which can load a checksum module from the definition folder (my change,
[RomRaider pull request #248](https://github.com/RomRaider/RomRaider/pull/248)).

The SH7058 and MPC574xR files (2022+ BRZ / GR86 included) correct the checksum when you save with RomRaider's own
Checksum Fix (the tables in the Checksum Fix folder, Debug level). Where a ROM has a single checksum table (SH7058, BRZ /
GR86), RomRaider also writes its edit date in the four bytes after the table, which are unused in stock ROMs. Run
`tools/checksum.py verify` on every ROM before you flash it.
