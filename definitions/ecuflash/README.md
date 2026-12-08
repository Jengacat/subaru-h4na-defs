# EcuFlash-format definitions

These files are for **FastECU**, and for **EcuFlash on SH7058 and 2013–2020 BRZ ROMs**. Among these, EcuFlash reads
and flashes the SH7058 ECU and the 2013–2020 BRZ's SH72531 ECU. For the SH72531 ECU of the Impreza, XV / Crosstrek,
Forester, Legacy and Outback, and the MPC574xR ECUs (2022+ BRZ / GR86 included), edit in RomRaider or FastECU and read
and flash with FastECU. EcuFlash can't open the MPC574xR ROMs at all: it has no
memory model of their size.

The format shows each table in one unit, so the definitions come in two sets with the same tables. Install only one:
the ROM files in both have the same IDs, and the editor would load whichever it finds first.

| Set | Units | Base files |
|---|---|---|
| `Imperial/` | °F, psi (psia for absolute pressures), ft-lb, mph | `H4NA_<family>_BASE_EcuFlash.xml` |
| `Metric/` | °C, kPa (MPa for rail pressure), Nm, km/h | `H4NA_<family>_BASE_METRIC_EcuFlash.xml` |

Units both systems use (g/rev, g/s, RPM, %, degrees, lambda) are the same in both.

In each set, one folder per ECU platform. In each, a base file per software family defines every table once
(`H4NA_EP5_BASE_EcuFlash.xml`, `H4NA_EA1_BASE_EcuFlash.xml` and so on), and each ROM has a small file named by
calibration ID (`H4NA_<calibration ID>_EcuFlash.xml`) that gives that ROM's addresses and whatever differs. The editor
picks the ROM file by the ID inside your ROM, and the ROM file pulls in its base, so keep each platform folder whole.

| Folder | ROMs | Use with |
|---|---|---|
| `SH7058/` | EP5… | FastECU, or EcuFlash (memory model SH7058; corrects the checksum on save) |
| `SH72531/` | EA1…, EB4…, EM2… | FastECU |
| `BRZ_SH72531/` | ZA1… | FastECU, or EcuFlash (memory model SH72531, flash method subarubrz; corrects both checksum tables on save) |
| `MPC574xR/` | EH3…, XH3…, XS1… (1.5 MB); XE1…, XHV… (4 MB) | FastECU |
| `BRZ_GR86_MPC574xR/` | ZF2…, XF2…, ZSUB… (4 MB) | FastECU |

**FastECU:** Edit → Settings, "EcuFlash Definition Files Directory" (subfolders are searched). I haven't tested these
files in FastECU yet.

**EcuFlash (SH7058 and 2013–2020 BRZ ROMs):** copy the `SH7058` or `BRZ_SH72531` folder into one folder under your
EcuFlash metadata folder (for example `rommetadata/subaru/H4NA/`) and restart EcuFlash.

**User levels** work as in RomRaider: Beginner shows the core tables and Developer shows everything; tables above your
level are greyed out. Table folders are numbered in tuning order.

**Trouble codes:** one switch per code (enabled or disabled).

**Checksum:** run [`tools/checksum.py`](../../tools/README.md#checksum) `verify` on every file before you flash it.

Flashing with these definitions hasn't been tested on any of these ECUs.
