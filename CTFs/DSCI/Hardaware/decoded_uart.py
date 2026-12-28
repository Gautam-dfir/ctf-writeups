#!/usr/bin/env python3
"""Glitch-tolerant soft UART decoder for edge-list captures.

Input CSV: time_us,rx  (one row per level transition; header optional)
Default framing: 9600 8N1, idle high, LSB first.

Usage: python3 decode_uart.py uart_capture.csv [--baud 9600] [--invert]
"""
import argparse, bisect, csv, re, sys


def load(path, invert):
    ts, lv = [], []
    with open(path, newline="") as f:
        for row in csv.reader(f):
            if len(row) < 2:
                continue
            try:
                t, v = float(row[0]), int(float(row[1]))
            except ValueError:
                continue  # header / junk
            if invert:
                v ^= 1
            if lv and lv[-1] == v:
                continue  # not a real transition
            ts.append(t); lv.append(v)
    return ts, lv


def low_fraction(ts, lv, a, b):
    """Fraction of time the line is low within [a, b] (time-weighted)."""
    i = max(bisect.bisect_right(ts, a) - 1, 0)
    lvl = lv[i] if ts[i] <= a else 1  # before first edge: assume idle
    low, t = 0.0, a
    i += 1 if ts[i] <= a else 0
    while i < len(ts) and ts[i] < b:
        if lvl == 0:
            low += ts[i] - t
        t, lvl = ts[i], lv[i]
        i += 1
    if lvl == 0:
        low += b - t
    return low / (b - a)


def bit(ts, lv, start, k, T):
    # judge middle 60% of bit k by majority time -> short glitches can't flip it
    a = start + (k + 0.2) * T
    b = start + (k + 0.8) * T
    return 0 if low_fraction(ts, lv, a, b) > 0.5 else 1


def decode(ts, lv, baud):
    T = 1e6 / baud
    out, errs, glitches = bytearray(), 0, 0
    i = 0
    while i < len(ts):
        if lv[i] != 0:
            i += 1; continue
        s = ts[i]
        # real start bit: low for (most of) a full bit period
        if low_fraction(ts, lv, s, s + 0.9 * T) < 0.8:
            glitches += 1; i += 1; continue
        val = 0
        for k in range(8):
            val |= bit(ts, lv, s, 1 + k, T) << k  # LSB first
        if bit(ts, lv, s, 9, T) != 1:
            errs += 1  # framing error; still record byte
        out.append(val)
        # resync: next candidate start edge after mid-stop-bit
        nxt = s + 9.5 * T
        i = bisect.bisect_left(ts, nxt)
    return bytes(out), errs, glitches


def estimate_baud(ts):
    widths = sorted(b - a for a, b in zip(ts, ts[1:]))
    if not widths:
        return None
    # ignore glitch-length pulses: take shortest width that recurs a lot
    cand = [w for w in widths if w > 0.3 * widths[len(widths) // 2]]
    return 1e6 / cand[len(cand) // 20] if cand else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--baud", type=float, default=9600)
    ap.add_argument("--invert", action="store_true")
    a = ap.parse_args()
    ts, lv = load(a.csv, a.invert)
    print(f"[i] {len(ts)} transitions, {ts[0]:.1f}..{ts[-1]:.1f} us", file=sys.stderr)
    data, errs, gl = decode(ts, lv, a.baud)
    print(f"[i] {len(data)} bytes, {errs} framing errors, {gl} glitch edges rejected",
          file=sys.stderr)
    text = data.decode("latin-1")
    print(text)
    for m in re.findall(r"ctf7\{[^}]*\}", text):
        print(f"[FLAG] {m}", file=sys.stderr)


if __name__ == "__main__":
    main()
