#!/usr/bin/env python3
"""Verify or fix the checksums of a Subaru H4NA ECU image (subaru-h4na-defs).

  checksum.py verify IMAGE [IMAGE ...]
  checksum.py fix IMAGE [--out OUT]          (writes OUT, default IMAGE in place)

The rule is the classic Subaru one on all three processors: a table of 12-byte entries (start, end, value); for each
entry the 32-bit big-endian word sum over start..end (end is the last byte) plus value is 0x5AA5A55A, and
(0, 0, 0x5AA5A55A) is a disabled entry. Where the tables are, by image size:

  1 MB     SH7058  (2011-2016 FB, EP5x)          one table at 0xFFB80 (17 entries); addresses are file offsets
  1.25 MB  SH72531 (2013-2020 FB and BRZ, EA1x / EB4x / ZA1x)  table A at 0x13F500 (17), then table B at 0x13F5E8 (2, B covers A)
  1.5 MB   MPC5743R (2017+ XH3x / XS1x / EH3x)   table A at 0x183E00 (17), then B at 0x183EE0 (2); addresses are CPU
  4 MB     MPC5746R (2017+ XE1x / XHVx, BRZ / GR86 ZF2x)  table A at 0x3E3E00 (17), then B at 0x3E3EE0 (2)   addresses (file + 0x08F9C000)

Images in the FastECU read layout (the layout the definitions use). Tables are fixed in order (A before B, since B's
sum covers A). Run "verify" on an edited image before flashing it.
"""
import argparse
import struct
import sys

MAGIC = 0x5AA5A55A
LAYOUTS = {   # size: (name, [(table address, entries)], CPU base of the addresses in the entries)
    0x100000: ('SH7058', [(0xFFB80, 17)], 0),
    0x140000: ('SH72531', [(0x13F500, 17), (0x13F5E8, 2)], 0),
    0x184000: ('MPC5743R', [(0x183E00, 17), (0x183EE0, 2)], 0x08F9C000),
    0x3E4000: ('MPC5746R', [(0x3E3E00, 17), (0x3E3EE0, 2)], 0x08F9C000),
}


def layout(d):
    if len(d) not in LAYOUTS:
        raise SystemExit('unknown image size %#x (expected one of %s)' % (len(d), ', '.join('%#x' % k for k in LAYOUTS)))
    return LAYOUTS[len(d)]


def word_sum(d, lo, hi):
    n = (hi - lo + 1) // 4
    return sum(struct.unpack_from('>%dI' % n, d, lo)) & 0xFFFFFFFF


def entries(d):
    name, tables, base = layout(d)
    for at, n in tables:
        for i in range(n):
            a = at + 12 * i
            st, en, val = struct.unpack_from('>III', d, a)
            yield a, st, en, val, base


def state(d, st, en, val, base):
    if st == 0 and en == 0 and val == MAGIC:
        return 'disabled'
    if st == 0xFFFFFFFF and en == 0xFFFFFFFF:
        return 'blank'
    lo, hi = st - base, en - base
    if not (0 <= lo <= hi < len(d)) or (hi - lo + 1) % 4:
        return 'malformed'
    return 'ok' if (word_sum(d, lo, hi) + val) & 0xFFFFFFFF == MAGIC else 'bad'


def verify(d):
    return [(a, s) for a, st, en, val, base in entries(d) if (s := state(d, st, en, val, base)) in ('bad', 'malformed')]


def fix(d):
    d = bytearray(d)
    changed = 0
    for a, st, en, val, base in list(entries(d)):
        s = state(d, st, en, val, base)
        if s in ('disabled', 'blank'):
            continue
        if s == 'malformed':
            raise SystemExit('malformed checksum entry at %06X' % a)
        new = (MAGIC - word_sum(d, st - base, en - base)) & 0xFFFFFFFF
        if new != val:
            struct.pack_into('>I', d, a + 8, new)
            changed += 1
    return bytes(d), changed


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('cmd', choices=('verify', 'fix'))
    ap.add_argument('images', nargs='+')
    ap.add_argument('--out')
    a = ap.parse_args()
    rc = 0
    for p in a.images:
        d = open(p, 'rb').read()
        name = layout(d)[0]
        if a.cmd == 'verify':
            bad = verify(d)
            print('%s (%s): %s' % (p, name, 'OK' if not bad else 'BAD ' + ', '.join('%06X %s' % x for x in bad)))
            rc |= bool(bad)
        else:
            new, n = fix(d)
            out = a.out or p
            open(out, 'wb').write(new)
            print('%s (%s): %d value(s) corrected -> %s; %s' % (p, name, n, out, 'OK' if not verify(new) else 'STILL BAD'))
    return rc


if __name__ == '__main__':
    sys.exit(main())
