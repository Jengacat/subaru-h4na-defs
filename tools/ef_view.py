#!/usr/bin/env python3
"""EcuFlash view copies for the MPC574xR images (2017-2021 FB, 2022+ BRZ and GR86).

EcuFlash opens an image only through a built-in memory model of the same size, and it has none of 1552 KB or 3984 KB
(tested 2026-12-02, EcuFlash 1.44.4870 under Wine: any other size gives its "Setup ROM" dialog). The H4NA EcuFlash
definitions for these ECUs use Generic2048K (1.5 MB images) and Generic4096K (4 MB images), and EcuFlash opens a
VIEW COPY: the image padded with FF to 2 MB / 4 MB. Every table sits at the same address in both. After editing the
view copy in EcuFlash, merge it back: the real image's length is taken from the view, and the checksum is corrected.
Never flash a view copy.

  ef_view.py view  IMAGE.bin VIEW.bin               make the padded copy to open in EcuFlash
  ef_view.py merge IMAGE.bin VIEW.bin OUT.bin       the edited view's bytes, cut to the image's length, sum fixed
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import checksum  # noqa: E402

VIEW = {0x184000: 0x200000, 0x3E4000: 0x400000}


def main():
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == 'view':
        d = open(a[1], 'rb').read()
        if len(d) not in VIEW:
            sys.exit('%s: %d bytes; view copies are for the 1.5 MB and 4 MB MPC574xR images only' % (a[1], len(d)))
        open(a[2], 'wb').write(d + b'\xff' * (VIEW[len(d)] - len(d)))
        print('%s -> %s (%d bytes): open this in EcuFlash, then merge it back' % (a[1], a[2], VIEW[len(d)]))
    elif len(a) == 4 and a[0] == 'merge':
        d, v = open(a[1], 'rb').read(), open(a[2], 'rb').read()
        if len(d) not in VIEW or len(v) != VIEW[len(d)]:
            sys.exit('sizes do not fit: image %d, view %d' % (len(d), len(v)))
        if any(b != 0xFF for b in v[len(d):]):
            sys.exit('the view has data past the end of the image: not merged')
        new, n = checksum.fix(v[:len(d)])
        open(a[3], 'wb').write(new)
        changed = sum(1 for x, y in zip(d, new) if x != y)
        print('%s: %d bytes differ from %s; %d checksum value(s) corrected; %s'
              % (a[3], changed, a[1], n, 'checksum OK' if not checksum.verify(new) else 'CHECKSUM STILL BAD'))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
