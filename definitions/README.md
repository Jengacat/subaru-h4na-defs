# Definitions

Table definitions for the supported ROMs (see the [ROM lists](../README.md#rom-lists)).

| Folder | For | Files |
|---|---|---|
| [`romraider/`](romraider/) | RomRaider | One file per ECU platform: `H4NA_SH7058_RomRaider.xml`, `H4NA_SH72531_RomRaider.xml`, `H4NA_MPC574xR_RomRaider.xml`, `H4NA_BRZ_SH72531_RomRaider.xml` and `H4NA_BRZ_GR86_MPC574xR_RomRaider.xml`. The SH72531 files correct the checksum on save, with the `checksum/` folder (RomRaider 1.1.1 or later). |
| [`ecuflash/`](ecuflash/) | EcuFlash, FastECU | Imperial and Metric sets; in each, one folder per platform: a base file per software family plus one file per ROM, named by calibration ID. |

Both carry the same tables, scalings and descriptions. Tables are grouped by purpose in tuning order, and most have a
short description of what the ECU does with them. The descriptions don't say what a particular car's calibration holds:
values differ between markets, models and engines.

**What's in a definition.** Every table is placed from that ROM's own code: the ECU's lookups give each table's
address, size, data type and axes. Names and descriptions come from reading what the code does with the table. Tables
the analysis found but whose purpose isn't known yet are left out, so a ROM's definition doesn't list every table in
the ROM. Where a description says "inferred", it fits the evidence but isn't proven from the code.

**User levels.** Tables are tiered per ROM: the core tuning tables at Beginner, their compensations at Intermediate,
models, filters and control loops at Advanced and Highest, and at Debug the tables that ROM's calibration doesn't use
and tables of code paths it doesn't take (the same table can be at Advanced in another ROM).

**Software families.** Each platform's ROMs fall into a few families of code that share their tables; each family has
its own base (`H4NA_EA1_BASE`, `H4NA_XH3_BASE` and so on), and each ROM's section lists only its own addresses and
differences. Tables are named from each family's own code: a name is shared between families only where the code
does the same thing.

**Trouble codes.** One switch per code, named with the code and its description. Maker-specific codes without a
known description (and a few newer standard codes) show the code alone.

**Case.** A few calibration IDs differ from another only in letter case (for example `EP5GH00o` and `EP5GH00O`).
RomRaider matches IDs without regard to case, so in RomRaider those pairs share one definition: check that the
calibration ID shown when you open the ROM is yours. EcuFlash keeps them apart (the second file of a pair ends in
`_lc`).

**Checksum.** RomRaider corrects it on save for the SH72531 ROMs; EcuFlash for the SH7058 and SH72531 ROMs; and the
view-copy tool for MPC574xR ROMs edited in EcuFlash. Run [`tools/checksum.py`](../tools/) on everything else, and
`verify` before every flash.
