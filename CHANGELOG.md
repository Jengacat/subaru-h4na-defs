# Changelog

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
