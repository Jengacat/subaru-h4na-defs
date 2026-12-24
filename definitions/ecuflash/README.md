# EcuFlash definitions

EcuFlash shows each table in one unit, so the definitions come in two sets with the same tables:

| Folder | Base files | Units |
|---|---|---|
| `Imperial/` | `H4NA_<family>_BASE_EcuFlash.xml` | psi (psia for absolute pressures), °F, ft-lb, mph |
| `Metric/` | `H4NA_<family>_BASE_METRIC_EcuFlash.xml` | kPa, MPa (rail pressure), °C, Nm, km/h |

Units both systems use (g/rev, RPM, %, lambda, degrees, g/s) are the same in both. **Install one set only:** the ROM
files in both have the same IDs, and the editor would load whichever it finds first.

In each set there is one folder per ECU. In it, a base file per software family defines every table once
(`H4NA_EP5_BASE_EcuFlash.xml`, `H4NA_EA1_BASE_EcuFlash.xml` and so on), and each ROM has a small file named by calibration ID
(`H4NA_<calibration ID>_EcuFlash.xml`) that gives that ROM's addresses and whatever differs. The editor picks the ROM
file by the ID inside your ROM, and the ROM file pulls in its base.

| Folder | ROMs | Use with | Checksum on save |
|---|---|---|---|
| `SH7058/` | 2011–2016 Impreza, XV / Crosstrek, Forester (EP5…) | EcuFlash or FastECU | EcuFlash and FastECU correct it |
| `BRZ_SH72531/` | 2013–2020 BRZ (ZA1…) | EcuFlash or FastECU | EcuFlash and FastECU correct it |
| `SH72531/` | 2013–2020 Impreza, XV / Crosstrek, Forester, Legacy, Outback (EA1…, EB4…, EM2…) | FastECU only | FastECU corrects it |
| `MPC574xR/` | 2017–2021 Impreza, XV / Crosstrek, Forester, Legacy (EH3…, XH3…, XS1…, XE1…, XHV…) | FastECU only | FastECU corrects it on the 4 MB ROMs (XE1…, XHV…); the 1.5 MB ones (EH3…, XH3…, XS1…) need the checksum tool |
| `BRZ_GR86_MPC574xR/` | 2022+ BRZ and GR86 (ZF2…, XF2…, ZSUB…) | FastECU only | FastECU corrects it |

**Install (EcuFlash, SH7058 and 2013–2020 BRZ ROMs):** from the set you chose, copy the whole `SH7058` or `BRZ_SH72531`
folder into a folder under your EcuFlash metadata folder (for example `rommetadata\subaru\H4NA\`), then restart EcuFlash.
Without the base file, the ROM files don't load. To switch sets later, delete the old files first.

**Install (FastECU, every ROM):** Edit → Settings, "EcuFlash Definition Files Directory": choose `Imperial/` or `Metric/`
(subfolders are searched) and make sure EcuFlash definitions are enabled.

**Using it:**

- Table folders are numbered in tuning order.
- User level (EcuFlash), under the options (gear icon) → User Level: **Beginner** shows the core tables, **Intermediate**
  and **Advanced** add more, and **Developer** shows everything, including the debug-level tables. Tables above your level
  are greyed out. FastECU has no user levels.
- **DTCs:** one table per code (enabled or disabled).
- **Checksum:** use FastECU 0.1.0-beta.9 or later: older releases correct only one of the SH72531's two checksum tables. On
  the 1.5 MB MPC574xR ROMs FastECU says the ROM size doesn't match its checksum protocol and asks whether to save without
  correcting it: say yes, then run [`tools/checksum.py`](../../tools/README.md#checksum) `fix`. Either way, run `verify` on
  the file you're about to flash.
- **Flash method:** each ROM's file names the protocol for its ECU, so FastECU selects it when you open the ROM. EcuFlash
  shows that name under ROM Info; on the `SH72531` files it is FastECU's and means nothing to EcuFlash.

EcuFlash can't read or flash the other SH72531 ECUs or the MPC574xR ECUs, and it can't open the MPC574xR ROMs at all: it
only opens a ROM through one of its built-in memory models, and none is the size of these images.

Writing to the ECU with these definitions has not been tested with either tool yet.
