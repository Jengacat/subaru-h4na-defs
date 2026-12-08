#!/usr/bin/env python3
"""Release builder for this repository (run by .github/workflows/release.yml; also works locally).
    python3 .github/scripts/release.py version [VERSION]    which version to release, as GitHub Actions outputs
    python3 .github/scripts/release.py build VERSION OUT     the zips and OUT/notes.md
version: with no VERSION, the newest dated heading in CHANGELOG.md ("## v0.1.0-beta (2026-12-08)"; "Unreleased" and
undated headings never release). Prints version=... and release=true, or release=false when that tag already exists.
build: one zip per tool, each with a folder per ECU platform, plus a Universal zip with everything:
    EcuFlash-Imperial, EcuFlash-Metric   the EcuFlash-format definitions (FastECU; EcuFlash for SH7058 and 2013–2020
                                         BRZ ROMs) in each unit system, and the checksum tool
    RomRaider   the RomRaider definitions with their checksum plug-in, and the checksum tool
    Logging     the RomRaider SUBUDS logger definition
    Universal   the whole repository layout (READMEs and the above)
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

PLATFORMS = [
    ('SH7058', '2011–2016 Impreza, XV / Crosstrek and Forester (1 MB SH7058 ECU, calibration IDs EP5…)'),
    ('SH72531', '2013–2020 Impreza, XV / Crosstrek, Forester, Legacy and Outback (1.25 MB SH72531 ECU, EA1…, EB4…, EM2…)'),
    ('MPC574xR', '2017–2021 Impreza, XV / Crosstrek, Forester and Legacy (1.5 MB and 4 MB MPC574xR ECUs, EH3…, XH3…, XS1…, XE1…, XHV…)'),
    ('BRZ_SH72531', '2013–2020 BRZ (1.25 MB SH72531 ECU, ZA1…)'),
    ('BRZ_GR86_MPC574xR', '2022+ BRZ and GR86 (4 MB MPC5746R ECU, ZF2…, XF2…, ZSUB…)'),
]
TOOLS = ['tools/checksum.py', 'tools/README.md']

START = """# subaru-h4na-defs {version}: {kind}

{what} The full repository, with the ROM lists, is at https://github.com/{repo} (or in the Universal zip).

**Status: beta.** Keep a stock read of your ECU, and read "Known issues" in the repository README first.

{body}
Find your ROM's calibration ID in the ROM lists first: a ROM that isn't listed is not supported.
`README.md` here is this tool's own README from the repository; its links point into the repository.
"""
WHAT = {
    'EcuFlash-Imperial': 'EcuFlash-format definitions for FastECU (and EcuFlash on SH7058 and 2013–2020 BRZ ROMs), imperial units (°F, psi, ft-lb, mph), one folder per ECU platform.',
    'EcuFlash-Metric': 'EcuFlash-format definitions for FastECU (and EcuFlash on SH7058 and 2013–2020 BRZ ROMs), metric units (°C, kPa / MPa, Nm, km/h), one folder per ECU platform.',
    'RomRaider': 'RomRaider definitions (RomRaider 1.1.1 or later), one file per ECU platform.',
    'Logging': 'The RomRaider SUBUDS logger definition.',
}
BODY = {
    'EcuFlash': """These files are for FastECU, and for EcuFlash on SH7058 and 2013–2020 BRZ ROMs only. EcuFlash can't
read or flash the other SH72531 ECUs (Impreza, XV / Crosstrek, Forester, Legacy, Outback) or the MPC574xR ECUs (2022+
BRZ / GR86 included): edit those in RomRaider or FastECU, and read and flash them with FastECU.

Pick the folder for your ECU:

{platforms}

Keep the folder whole: the base file and your calibration ID's file must sit together. FastECU: point Edit →
Settings, "EcuFlash Definition Files Directory" at it. EcuFlash (SH7058, 2013–2020 BRZ): copy the SH7058 or BRZ_SH72531
folder under your EcuFlash metadata folder. Install only one unit set (Imperial or Metric): both use the same ROM IDs.

Before every flash, fix and check the checksum with `tools/checksum.py fix edited.bin --out fixed.bin`, then
`tools/checksum.py verify fixed.bin`.
""",
    'RomRaider': """{platforms}

In RomRaider's Definition Manager, add the `H4NA_*_RomRaider.xml` for your ECU, and keep the `checksum` folder next
to it (the SH72531 files use the checksum plug-in in it when RomRaider saves). RomRaider does not correct the SH7058
and MPC574xR checksums: run `tools/checksum.py fix` on those before flashing, and `verify` on every file.
""",
    'Logging': """`H4NA_Logger_SUBUDS.xml` logs the SH72531 and MPC574xR ECUs (BRZ included) over UDS on a stock ROM, with trouble
codes and learned values. It needs a RomRaider build with the SUBUDS protocols (logger protocol SH725XX or
MPC574XR). The SH7058 ECUs log over SSM with RomRaider's own logger definition.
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


def layout(kind, files):
    """[(repo file, path inside the zip)]"""
    out = []
    if kind.startswith('EcuFlash'):
        unit = kind.split('-')[1]
        for p, _ in PLATFORMS:
            out += [(f, p + '/' + os.path.basename(f)) for f in files
                    if fnmatch.fnmatch(f, 'definitions/ecuflash/%s/%s/*' % (unit, p))]
        out += [(f, f) for f in TOOLS]
        out.append(('definitions/ecuflash/README.md', 'README.md'))
    elif kind == 'RomRaider':
        out += [(f, os.path.basename(f)) for f in files if fnmatch.fnmatch(f, 'definitions/romraider/H4NA_*.xml')]
        out += [(f, f[len('definitions/romraider/'):]) for f in files
                if f.startswith('definitions/romraider/checksum/')]
        out += [(f, f) for f in TOOLS]
        out.append(('definitions/romraider/README.md', 'README.md'))
    elif kind == 'Logging':
        out += [(f, os.path.basename(f)) for f in files if fnmatch.fnmatch(f, 'logger/*.xml')]
        out.append(('logger/README.md', 'README.md'))
    return out


def cmd_build(version, out):
    os.makedirs(out, exist_ok=True)
    files = [f for f in git('ls-files').split('\n') if f]
    plats = '\n'.join('- `%s`: %s' % p for p in PLATFORMS)
    rows = []
    for kind in ('EcuFlash-Imperial', 'EcuFlash-Metric', 'RomRaider', 'Logging'):
        top = 'subaru-h4na-defs_%s_%s' % (version, kind)
        zp = os.path.join(out, top + '.zip')
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            z.writestr(top + '/START_HERE.md', START.format(version=version, kind=kind, what=WHAT[kind], repo=REPO,
                                                            body=BODY[kind.split('-')[0]].format(platforms=plats)))
            for src, dst in layout(kind, files):
                z.write(os.path.join(ROOT, src), top + '/' + dst)
        rows.append('| `%s.zip` | %s |' % (top, WHAT[kind]))
    top = 'subaru-h4na-defs_%s_Universal' % version
    with zipfile.ZipFile(os.path.join(out, top + '.zip'), 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in files:
            if not f.startswith('.github/'):
                z.write(os.path.join(ROOT, f), top + '/' + f)
    rows.append('| `%s.zip` | Everything, in this repository\'s layout |' % top)
    notes = '| Zip | Contents |\n|---|---|\n' + '\n'.join(rows) + '\n\n' + section(version) + '\n'
    open(os.path.join(out, 'notes.md'), 'w', encoding='utf-8').write(notes)
    print('\n'.join(rows))


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in ('version', 'build'):
        sys.exit(__doc__)
    if sys.argv[1] == 'version':
        cmd_version(sys.argv[2] if len(sys.argv) > 2 else '')
    else:
        cmd_build(sys.argv[2], sys.argv[3])
