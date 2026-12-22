#!/usr/bin/env python3
"""Release builder for this repository (run by .github/workflows/release.yml; also works locally).
    python3 .github/scripts/release.py version [VERSION]    which version to release, as GitHub Actions outputs
    python3 .github/scripts/release.py build VERSION OUT     the five zips and OUT/notes.md
version: with no VERSION, the newest dated heading in CHANGELOG.md ("## v0.1.0-beta (2026-12-08)"; "Unreleased" and
undated headings never release). Prints version=... and release=true, or release=false when that tag already exists.
build: one zip per tool, each split into a folder per ECU family, plus a Universal zip with everything:
    EcuFlash-Imperial, EcuFlash-Metric   the EcuFlash / FastECU definitions
    RomRaider                            the RomRaider definitions with their checksum plug-in
    Logging                              the RomRaider logger definition (SUBUDS)
    Universal                            the whole repository layout (READMEs and the above)
  family folders:
    SH7058              2011-2016 Impreza, XV / Crosstrek, Forester
    SH72531             2013-2020 Impreza, XV / Crosstrek, Forester, Legacy, Outback
    MPC574xR            2017-2021 Impreza, XV / Crosstrek, Forester, Legacy
    BRZ_SH72531         2013-2020 BRZ
    BRZ_GR86_MPC574xR   2022+ BRZ and GR86
Only files tracked by git are packed, so nothing local can leak into a zip. notes.md is the zip table followed by the
version's CHANGELOG section.
"""
import fnmatch
import os
import re
import subprocess
import sys
import zipfile

REPO = 'Jengacat/subaru-h4na-defs'
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
HEADING = re.compile(r'^## (v\d+\.\d+\.\d+[\w.-]*) \((\d{4}-\d{2}-\d{2})\)\s*$', re.M)
CALID = re.compile(r'H4NA_(?!\w*_BASE)(\w+)_EcuFlash\.xml$')

FAMILIES = [
    ('SH7058', '2011–2016 Impreza, XV / Crosstrek and Forester (1 MB SH7058 ECU; calibration IDs EP5…)'),
    ('SH72531', '2013–2020 Impreza, XV / Crosstrek, Forester, Legacy and Outback (1.25 MB SH72531 ECU; EA1…, EB4…, EM2…)'),
    ('MPC574xR', '2017–2021 Impreza, XV / Crosstrek, Forester and Legacy (1.5 MB and 4 MB MPC574xR ECUs; EH3…, XH3…, '
                 'XS1…, XE1…, XHV…)'),
    ('BRZ_SH72531', '2013–2020 BRZ (1.25 MB SH72531 ECU; ZA1…)'),
    ('BRZ_GR86_MPC574xR', '2022+ BRZ and GR86 (4 MB MPC574xR ECU; ZF2…, XF2…, ZSUB…)'),
]
LOGGED = ('2013–2020 (SH72531 ECU) and 2017–2021 (MPC574xR ECU) Impreza, XV / Crosstrek, Forester, Legacy and Outback, '
          'and every BRZ and GR86')
CHECKSUM_TOOLS = ['tools/checksum.py']
RR_SUM = ('SH72531', 'BRZ_SH72531')          # the others use RomRaider's own Checksum Fix, inside the definition


def ecuflash(unit):
    """family -> [(repo file, path inside the family folder)]"""
    return {fam: [('definitions/ecuflash/%s/%s/*' % (unit, fam), None)] for fam, _ in FAMILIES}


def romraider():
    r = 'definitions/romraider/'
    return {fam: [(r + 'H4NA_%s_RomRaider.xml' % fam, None)] +
                 ([(r + 'checksum/SH72531Sum32.java', 'checksum/SH72531Sum32.java'),
                   (r + 'checksum/com/*/SH72531Sum32.class', 'KEEP:' + r)] if fam in RR_SUM else [])
            for fam, _ in FAMILIES}


def logging():
    return {'SUBUDS': [('logger/H4NA_Logger_SUBUDS.xml', None)]}


KINDS = {
    'EcuFlash-Imperial': (lambda: ecuflash('Imperial'), 'definitions/ecuflash/README.md'),
    'EcuFlash-Metric': (lambda: ecuflash('Metric'), 'definitions/ecuflash/README.md'),
    'RomRaider': (romraider, 'definitions/romraider/README.md'),
    'Logging': (logging, 'logger/README.md'),
}

START = """# subaru-h4na-defs {version}: {kind}

{what} The full repository, with the ROM lists, is at https://github.com/{repo} (or in the Universal zip).

**Status: beta.** Keep a stock read of your ECU, and read "Known issues" in the repository README first.

Pick the folder for your ECU:

{families}

Find your ROM's calibration ID in the ROM lists first: a ROM that isn't listed is not supported.
{steps}
`README.md` here is this tool's own README from the repository; its links point into the repository.
"""
WHAT = {
    'EcuFlash-Imperial': 'EcuFlash / FastECU definitions, imperial units.',
    'EcuFlash-Metric': 'EcuFlash / FastECU definitions, metric units.',
    'RomRaider': 'RomRaider definitions with their checksum plug-in (RomRaider 1.1.1 or later).',
    'Logging': 'RomRaider logger definition (SUBUDS, RomRaider 1.2.0 or later).',
}
STEPS = {
    'EcuFlash': """
EcuFlash is for the SH7058 and BRZ_SH72531 folders only: copy the whole folder for your ECU into one folder under your
EcuFlash metadata folder. The base file(s) and your calibration ID's file must sit together. Every folder works in
FastECU: point Edit → Settings, "EcuFlash Definition Files Directory" at it. EcuFlash can't read or flash the other ECUs.
Install only one unit set (Imperial or Metric): both use the same ROM IDs.

Before every flash, fix and check the checksum with `checksum/checksum.py fix edited.bin --out fixed.bin`, then
`checksum.py verify fixed.bin`.
""",
    'RomRaider': """
In RomRaider's Definition Manager, add the `*_RomRaider.xml` from your ECU's folder, and keep the `checksum` folder next
to it where there is one (it holds the checksum plug-in RomRaider uses when it saves).

Before every flash, check the checksum with `checksum/checksum.py verify fixed.bin`.
""",
    'Logging': """
- `SUBUDS/H4NA_Logger_SUBUDS.xml`: every SH72531 (logger protocol SH725XX) and MPC574xR (MPC574XR) ECU, BRZ and GR86
  included, on a stock ROM, with trouble codes and learned values. It needs RomRaider 1.2.0 or later.
- SH7058: not covered. These ECUs answer RomRaider's standard SSM logging.
""",
}


def git(*a):
    return subprocess.run(['git', '-C', ROOT] + list(a), check=True, capture_output=True, text=True).stdout


def changelog():
    return open(os.path.join(ROOT, 'CHANGELOG.md'), encoding='utf-8').read()


def section(version):
    text = changelog()
    m = re.search(r'^## ' + re.escape(version) + r' \(.*$', text, re.M)
    if not m:
        sys.exit('CHANGELOG.md has no dated heading for %s' % version)
    rest = text[m.end():]
    n = re.search(r'^## ', rest, re.M)
    return rest[:n.start() if n else len(rest)].strip()


def cmd_version(wanted):
    found = [m.group(1) for m in HEADING.finditer(changelog())]
    version = wanted or (found[0] if found else '')
    if not version:
        print('release=false')
        return
    if version not in found:
        sys.exit('CHANGELOG.md has no dated heading for %s' % version)
    tags = git('tag', '--list', version).split()
    print('version=%s' % version)
    print('release=%s' % ('false' if version in tags else 'true'))


def pick(files, pats):
    out = []
    for pat in pats:
        hit = [f for f in files if fnmatch.fnmatch(f, pat)]
        if not hit:
            sys.exit('nothing matches %s' % pat)
        out += [f for f in hit if f not in out]
    return out


def family_rows(files):
    """family -> number of ROMs (from the Imperial EcuFlash files: one per calibration ID)"""
    n = {}
    for fam, pats in ecuflash('Imperial').items():
        n[fam] = len({CALID.search(f).group(1) for f in pick(files, [p for p, _ in pats]) if CALID.search(f)})
    return n


def cmd_build(version, out):
    os.makedirs(out, exist_ok=True)
    files = git('ls-files').split('\n')[:-1]
    counts = family_rows(files)
    fams = '\n'.join('- `%s/`: %s (%d ROMs)' % (f, cars, counts[f]) for f, cars in FAMILIES)
    rows = []
    for kind, (layout, readme) in KINDS.items():
        top = 'subaru-h4na-defs_%s_%s' % (version, kind)
        zp = os.path.join(out, top + '.zip')
        start = START.format(version=version, kind=kind, what=WHAT[kind], repo=REPO,
                             families=fams if kind != 'Logging' else '- `SUBUDS/`: ' + LOGGED,
                             steps=STEPS[kind.split('-')[0]])
        packed = 0
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            z.writestr(top + '/START_HERE.md', start)
            z.write(os.path.join(ROOT, readme), top + '/README.md')
            if kind != 'Logging':
                for f in CHECKSUM_TOOLS:
                    z.write(os.path.join(ROOT, f), top + '/checksum/' + os.path.basename(f))
            for fam, entries in layout().items():
                for pat, dest in entries:
                    for f in pick(files, [pat]):
                        if dest is None:
                            arc = os.path.basename(f)
                        elif dest.startswith('KEEP:'):
                            arc = f[len(dest) - 5:]          # keep the path below the given prefix
                        else:
                            arc = dest
                        z.write(os.path.join(ROOT, f), '%s/%s/%s' % (top, fam, arc))
                        packed += 1
        rows.append('| %s | `%s.zip` |' % (WHAT[kind], top))
        print('%s: %d files, %.1f MB' % (zp, packed, os.path.getsize(zp) / 1e6))
    top = 'subaru-h4na-defs_%s_Universal' % version
    zp = os.path.join(out, top + '.zip')
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.writestr(top + '/START_HERE.md', START.format(
            version=version, kind='Universal', repo=REPO, families=fams, steps='',
            what='Everything: EcuFlash (imperial and metric), RomRaider and logger definitions, in the repository\'s own '
                 'layout, so every README link works.').replace(
            '`README.md` here is this tool\'s own README from the repository; its links point into the repository.\n',
            'Start with `README.md`.\n'))
        uni = [f for f in files if not f.startswith('.github/')]
        for f in uni:
            z.write(os.path.join(ROOT, f), top + '/' + f)
    rows.append('| Everything above plus the READMEs | `%s.zip` |' % top)
    print('%s: %d files, %.1f MB' % (zp, len(uni), os.path.getsize(zp) / 1e6))
    total = sum(counts.values())
    notes = ['Beta: keep a stock read of your ECU and read the README\'s known issues first.', '',
             'Download the zip for the tool you use, or Universal for everything. Inside each, pick the folder for '
             'your ECU: SH7058 (2011–2016), SH72531 (2013–2020), MPC574xR (2017–2021), BRZ_SH72531 (2013–2020 BRZ) or '
             'BRZ_GR86_MPC574xR (2022+ BRZ and GR86). %d ROMs: find your calibration ID in the '
             '[ROM lists](https://github.com/%s#rom-lists) first; a ROM that isn\'t listed isn\'t supported.'
             % (total, REPO), '', '| Contents | Zip |', '|---|---|'] + rows + \
            ['', '## What\'s new', '', section(version), '',
             'Free and optional: if these definitions helped, you can [donate via PayPal](https://paypal.me/jengacat).', '']
    open(os.path.join(out, 'notes.md'), 'w', encoding='utf-8').write('\n'.join(notes))


def main():
    a = sys.argv[1:]
    if a[:1] == ['version']:
        cmd_version(a[1] if len(a) > 1 else '')
    elif a[:1] == ['build'] and len(a) == 3:
        cmd_build(a[1], a[2])
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
