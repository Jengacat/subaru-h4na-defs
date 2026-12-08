# Tools

| Tool | What it does |
|---|---|
| `checksum.py` | Verify or fix the ROM checksum of every supported ROM: 1 MB (SH7058), 1.25 MB (SH72531, BRZ 2013–2020 included), 1.5 MB and 4 MB (MPC574xR, BRZ and GR86 2022+ included). Python 3, no extra packages. |

## Checksum

All four layouts use the classic Subaru rule: a table of entries (start, end, value), and for each entry the 32-bit sum
of the big-endian words from start to end, plus the value, must be 0x5AA5A55A. The tool picks the table by the file
size. On the SH72531 and MPC574xR ROMs there are two tables, and the second covers the first, so `fix` corrects them in
order.

```
python3 checksum.py fix  edited.bin  --out edited_fixed.bin
python3 checksum.py verify  edited_fixed.bin
```

Without `--out`, `fix` overwrites the input. `verify` must say OK for every file before you flash it.

When to use it:
- **SH7058 and MPC574xR ROMs edited in RomRaider:** always `fix`, then `verify` (RomRaider doesn't correct these yet).
- **SH72531 ROMs edited in RomRaider, SH7058 and 2013–2020 BRZ ROMs edited in EcuFlash:** the editor corrects the sum when it saves;
  `verify` anyway.
- **ROMs edited in FastECU:** `verify` before flashing, and `fix` if it fails.
