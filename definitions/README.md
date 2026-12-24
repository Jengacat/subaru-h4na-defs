# Definitions

Table definitions for the supported FB16, FB20, FB25, FA20 and FA24 (naturally aspirated) ROMs (see the [ROM lists](../README.md#rom-lists)).

| Folder | For | Files |
|---|---|---|
| [`romraider/`](romraider/) | RomRaider | One file per ECU: `H4NA_SH7058_RomRaider.xml`, `H4NA_SH72531_RomRaider.xml`, `H4NA_MPC574xR_RomRaider.xml`, `H4NA_BRZ_SH72531_RomRaider.xml` (2013–2020 BRZ) and `H4NA_BRZ_GR86_MPC574xR_RomRaider.xml` (2022+ BRZ and GR86). All five correct the checksum on save, with the `checksum/` folder (RomRaider 1.1.1 or later). |
| [`ecuflash/`](ecuflash/) | FastECU; EcuFlash for SH7058 and 2013–2020 BRZ ROMs only | Imperial and Metric sets: in each, a folder per ECU with a base file per software family plus one file per ROM, named by calibration ID. |

Both carry the same tables, scalings and descriptions. Tables are grouped by purpose in tuning order, and most have a
short description of what the ECU does with them. The descriptions don't say what a particular car's calibration holds:
stock values differ between markets, models and engines.

RomRaider 1.1.1 or later corrects the checksum on save for every ROM (see the [RomRaider README](romraider/)), EcuFlash does
for SH7058 and 2013–2020 BRZ ROMs, and FastECU (0.1.0-beta.9 or later) for every ROM except the 1.5 MB MPC574xR ones (EH3…,
XH3…, XS1…). For those, edited in FastECU, run [`tools/checksum.py`](../tools/) `fix` before flashing. Run `verify` on
every file before you flash it.

## Notes on individual ROMs

*What's in a definition:* every table is placed from that ROM's own code: the ECU's lookups give each table's
address, size, data type and axes. Names and descriptions come from reading what the code does with the table. Tables
the analysis found but whose purpose isn't known yet are left out, so a ROM's definition doesn't list every table in
the ROM. Where a description says "inferred", it fits the evidence but isn't proven from the code.

*User levels differ between ROMs:* a table that a ROM's own calibration doesn't use, or that belongs to a code path it
doesn't take, is at the Debug level in that ROM, and can be at Advanced in a ROM that uses it.

*Software families:* each ECU's ROMs fall into a few families of code that share their tables; each family has
its own base (`H4NA_EA1_BASE`, `H4NA_XH3_BASE` and so on), and each ROM's section lists only its own addresses and
differences. A name is shared between families only where the code does the same thing.

*Calibration IDs that differ only in letter case* (for example `EP5GH00o` and `EP5GH00O`): RomRaider matches IDs without
regard to case, so in RomRaider those pairs share one definition: check that the calibration ID shown when you open the
ROM is yours. EcuFlash keeps them apart (the second file of a pair ends in `_lc`).

*ROMs from dealer software:* most of the supported ROMs come from Subaru's dealer software, which leaves out the boot
block; a read from a car has it. The definitions only use the calibration and code areas, which are the same.

*"Cruise" and "Non-Cruise" tables:* on the engines with tumble generator valves (TGVs), the ECU uses the Cruise tables
while the TGVs are closed and the Non-Cruise tables while they are open.

*"(Monitor)" tables:* copies read only by the ECU's torque monitor. Keep each copy identical to its main table: change
both together.

*Trouble codes:* one switch per code, named with the code and its description. Maker-specific codes without a known
description (and a few newer standard ones) show the code alone, for example `(P1C00)`. EA1P100d (2013 Legacy) has no
trouble code switches yet.

*2022+ BRZ and GR86:* model years and the BRZ / GR86 split aren't in these ROMs; the list shows the transmission only.

## Credits

- The RomRaider forum, where many of the stock reads were shared.
