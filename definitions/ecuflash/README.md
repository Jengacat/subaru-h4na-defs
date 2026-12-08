# EcuFlash definitions

EcuFlash shows each table in one unit, so the definitions come in two sets with the same tables. Install only one: the
ROM files in both have the same IDs, and EcuFlash would load whichever it finds first.

| Set | Units | Base files |
|---|---|---|
| `Imperial/` | °F, psi (psia for absolute pressures), ft-lb, mph | `H4NA_<family>_BASE_EcuFlash.xml` |
| `Metric/` | °C, kPa (MPa for rail pressure), Nm, km/h | `H4NA_<family>_BASE_METRIC_EcuFlash.xml` |

Units both systems use (g/rev, g/s, RPM, %, degrees, lambda) are the same in both.

In each set, one folder per ECU platform. In each, a base file per software family defines every table once
(`H4NA_EP5_BASE_EcuFlash.xml`, `H4NA_EA1_BASE_EcuFlash.xml` and so on), and each ROM has a small file named by
calibration ID (`H4NA_<calibration ID>_EcuFlash.xml`) that gives that ROM's addresses and whatever differs. EcuFlash
picks the ROM file by the ID inside your ROM, and the ROM file pulls in its base: copy the whole platform folder into
one folder under your EcuFlash metadata folder (for example `rommetadata/subaru/H4NA/`) and restart EcuFlash.

| Folder | ROMs | EcuFlash memory model | Checksum on save |
|---|---|---|---|
| `SH7058/` | EP5… | SH7058 (1 MB) | yes (subarudbw) |
| `SH72531/` | EA1…, EB4…, EM2… | SH72531 (1.25 MB) | yes (subarudbw, both tables) |
| `BRZ_SH72531/` | ZA1… | SH72531 (1.25 MB) | yes (subarudbw, both tables; same layout as SH72531, not yet opened in EcuFlash) |
| `MPC574xR/` | EH3…, XH3…, XS1… (1.5 MB); XE1…, XHV… (4 MB) | generic 2 MB / 4 MB, through a view copy | no: `ef_view.py merge` fixes it |
| `BRZ_GR86_MPC574xR/` | ZF2…, XF2…, ZSUB… (4 MB) | generic 4 MB, through a view copy (not yet opened in EcuFlash) | no: `ef_view.py merge` fixes it |

**MPC574xR ROMs:** EcuFlash has no memory model of their size, so open a view copy made with
[`tools/ef_view.py`](../../tools/README.md#ecuflash-view-copies-mpc574xr), then merge the edited copy back into the
ROM's own size; the merge fixes the checksum. Never flash a view copy.

**User levels** work as in RomRaider: Beginner shows the core tables and Developer shows everything; tables above your
level are greyed out (options, gear icon → User Level). Table folders are numbered in tuning order.

**Trouble codes:** one switch per code (enabled or disabled).

**FastECU** reads EcuFlash-format definitions too (Edit → Settings, "EcuFlash Definition Files Directory"; subfolders
are searched). I haven't tested these files in FastECU yet.

Flashing with EcuFlash hasn't been tested on any of these ECUs.
