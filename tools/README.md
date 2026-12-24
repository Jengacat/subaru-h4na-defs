# Tools

| Tool | What it does |
|---|---|
| `checksum.py` | Verify or fix the ROM checksum, for 1 MB (SH7058: 2011–2016), 1.25 MB (SH72531: 2013–2020, BRZ included), 1.5 MB and 4 MB (MPC574xR: 2017–2021, and the 2022+ BRZ and GR86) ROMs. Python 3, no extra packages. |

## Checksum

All four layouts use the classic Subaru rule: a table of entries (start, end, value), and for each entry the 32-bit sum
of the big-endian words from start to end, plus the value, must be 0x5AA5A55A. The tool picks the table by the file
size. On the SH72531 and MPC574xR ROMs there are two tables, and the second covers the first, so `fix` corrects them in
order.

```
python3 checksum.py fix  edited.bin  --out edited_fixed.bin
python3 checksum.py verify  edited_fixed.bin
```

Without `--out`, `fix` overwrites the input. Every line of `verify` must say OK before you flash.

When to use it:

- **Edited in RomRaider** (1.1.1 or later, any ROM), **in EcuFlash** (SH7058 and 2013–2020 BRZ ROMs) **or in FastECU**
  (0.1.0-beta.9 or later, any ROM but the 1.5 MB MPC574xR ones): the editor corrects the checksum when it saves; run `verify`
  anyway.
- **1.5 MB MPC574xR ROMs (EH3…, XH3…, XS1…) edited in FastECU:** FastECU saves these without correcting the checksum, so run
  `fix`, then `verify`.
