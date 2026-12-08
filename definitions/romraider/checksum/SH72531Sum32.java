// SH72531 (Subaru H4 NA, 1.25 MB) checksum for RomRaider (GPLv2+ like RomRaider, whose interface it implements).
// Tables of 12-byte entries (start, end, value), big-endian; for each enabled entry the 32-bit word sum over
// [start, end] (end = last byte) plus value is 0x5AA5A55A; (0, 0, 0x5AA5A55A) is disabled. Entries are fixed in the
// order the tables are listed, so table A (0x13F500, 17 entries) comes before table B (0x13F5E8, 2 entries), whose
// first entry covers table A. Nothing else in the image is written. Same rule as tools/checksum.py.
// Loaded by RomRaider 1.1.1 or later as a custom checksum:
//   <checksum type="SH72531Sum32" path="/checksum/" tables="13F500:17,13F5E8:2"/>
// with the class file at <definition dir>/checksum/com/romraider/maps/checksum/SH72531Sum32.class.
package com.romraider.maps.checksum;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

public final class SH72531Sum32 implements ChecksumManager {
    private static final int MAGIC = 0x5AA5A55A;
    private final List<int[]> tables = new ArrayList<int[]>();   // {address, entries}

    private static int hex(String s) {
        s = s.trim().toLowerCase();
        return (int) Long.parseLong(s.startsWith("0x") ? s.substring(2) : s, 16);
    }

    @Override
    public void configure(Map<String, String> vars) {
        String t = vars.get("tables");
        if (t == null) t = "13F500:17,13F5E8:2";
        for (String part : t.split(",")) {
            String[] p = part.split(":");
            tables.add(new int[] {hex(p[0]), Integer.parseInt(p[1].trim())});
        }
    }

    @Override
    public int getNumberOfChecksums() {
        int n = 0;
        for (int[] t : tables) n += t[1];
        return n;
    }

    private static int u32(byte[] d, int a) {
        return ((d[a] & 0xFF) << 24) | ((d[a + 1] & 0xFF) << 16) | ((d[a + 2] & 0xFF) << 8) | (d[a + 3] & 0xFF);
    }

    private static void put32(byte[] d, int a, int v) {
        d[a] = (byte) (v >>> 24);
        d[a + 1] = (byte) (v >>> 16);
        d[a + 2] = (byte) (v >>> 8);
        d[a + 3] = (byte) v;
    }

    private static int sum(byte[] d, int start, int end) {
        int s = 0;
        for (int a = start; a + 3 <= end; a += 4) s += u32(d, a);
        return s;
    }

    /** -1 disabled, 0 malformed, else 1 */
    private static int kind(byte[] d, int st, int en, int val) {
        if (st == 0 && en == 0 && val == MAGIC) return -1;
        if (st <= 0 || en < st || en >= d.length || ((en - st + 1) & 3) != 0) return 0;
        return 1;
    }

    @Override
    public int validate(byte[] d) {
        if (d == null) return 0;
        int good = 0;
        for (int[] t : tables) {
            for (int i = 0; i < t[1]; i++) {
                int a = t[0] + 12 * i;
                int st = u32(d, a), en = u32(d, a + 4), val = u32(d, a + 8);
                int k = kind(d, st, en, val);
                if (k < 0) { good++; continue; }
                if (k == 0) continue;
                if (sum(d, st, en) + val == MAGIC) good++;
            }
        }
        return good;
    }

    @Override
    public int update(byte[] d) {
        if (d == null) return 0;
        int changed = 0;
        for (int[] t : tables) {
            for (int i = 0; i < t[1]; i++) {
                int a = t[0] + 12 * i;
                int st = u32(d, a), en = u32(d, a + 4), val = u32(d, a + 8);
                if (kind(d, st, en, val) != 1) continue;
                int v = MAGIC - sum(d, st, en);
                if (v != val) {
                    put32(d, a + 8, v);
                    changed++;
                }
            }
        }
        return changed;
    }
}
