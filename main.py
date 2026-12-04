#!/usr/bin/env python3
"""
FIRST NOTE — Badge Presentation (make.fun §400)

Renders a single 1024x1024 presentation image of the FIRST NOTE badge
to /output/entry.png.

Stdlib only: no third-party dependencies. The PNG is encoded by hand
(zlib + struct) and all drawing (including the 5x7 bitmap font below)
is done with primitives written in this file, so the program runs in a
sandbox with no network and no installed packages.

Rendered presentation, not a photo of a real account: the badge, the
name "Jinan", the Prelude Pass number and the 8-note melody are drawn
from scratch. The pass number (00486) and the melody below are
illustrative values chosen for this presentation, used consistently
throughout the image.
"""

import os
import struct
import sys
import zlib

W, H = 1024, 1024
OUT_DEFAULT = "/output/entry.png"

# Palette — dark elegant background, gold accents, high contrast.
BG_TOP = (13, 14, 28)
BG_BOT = (24, 25, 48)
PANEL = (19, 20, 38)
PANEL_LINE = (212, 175, 55)
GOLD = (212, 175, 55)
GOLD_BRIGHT = (245, 214, 110)
GOLD_DEEP = (160, 125, 32)
GOLD_DARK = (120, 92, 22)
INK = (16, 16, 30)          # dark text on gold
CREAM = (244, 238, 214)
MUTED = (178, 168, 140)
WHITE = (255, 255, 255)

# ---------------------------------------------------------------- font ----
# 5x7 bitmap font. Each glyph is 7 rows of 5 "0"/"1" characters.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "*": ("00000", "00100", "10101", "01110", "10101", "00100", "00000"),
    "•": ("00000", "00100", "01110", "01110", "01110", "00100", "00000"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
}

# Normalise look-alike characters to glyphs we have.
ALIASES = {"–": "-", "—": "-", "’": "'", "‘": "'"}
FONT["'"] = ("00100", "00100", "01000", "00000", "00000", "00000", "00000")


def glyph(ch):
    ch = ALIASES.get(ch, ch)
    if ch == "№":
        return None  # handled specially in draw_char
    return FONT.get(ch.upper(), FONT["?"])


# -------------------------------------------------------------- canvas ----
class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.px = bytearray(w * h * 3)

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = c

    def fill_rect(self, x, y, w, h, c):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i], self.px[i + 1], self.px[i + 2] = c

    def fill_circle(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            dy = yy - cy
            dx = int((r * r - dy * dy) ** 0.5) if abs(dy) <= r else -1
            if dx >= 0:
                self.fill_rect(cx - dx, yy, 2 * dx + 1, 1, c)

    def ring(self, cx, cy, r_outer, r_inner, c):
        for yy in range(cy - r_outer, cy + r_outer + 1):
            for xx in range(cx - r_outer, cx + r_outer + 1):
                d2 = (xx - cx) ** 2 + (yy - cy) ** 2
                if r_inner * r_inner <= d2 <= r_outer * r_outer:
                    self.set(xx, yy, c)

    def fill_ellipse(self, cx, cy, rx, ry, c):
        for yy in range(cy - ry, cy + ry + 1):
            dy = (yy - cy) / ry
            dx = int(rx * (max(0.0, 1 - dy * dy)) ** 0.5)
            self.fill_rect(cx - dx, yy, 2 * dx + 1, 1, c)

    def line(self, x0, y0, x1, y1, c, thick=1):
        dx, dy = x1 - x0, y1 - y0
        steps = max(abs(dx), abs(dy), 1)
        r = thick // 2
        for i in range(steps + 1):
            x = round(x0 + dx * i / steps)
            y = round(y0 + dy * i / steps)
            if thick <= 1:
                self.set(x, y, c)
            else:
                self.fill_circle(x, y, r, c)

    def border(self, x, y, w, h, c, t=2):
        self.fill_rect(x, y, w, t, c)
        self.fill_rect(x, y + h - t, w, t, c)
        self.fill_rect(x, y, t, h, c)
        self.fill_rect(x + w - t, y, t, h, c)

    # -- text ------------------------------------------------------
    def draw_char(self, ch, x, y, scale, c):
        if ch == "№":
            # "N" with a small raised "o" — the Numero sign.
            self.draw_char("N", x, y, scale, c)
            small = max(1, scale // 2)
            ox = x + 5 * scale + 1
            oy = y
            for r, row in enumerate(FONT["O"]):
                for col, bit in enumerate(row):
                    if bit == "1":
                        self.fill_rect(ox + col * small, oy + r * small,
                                       small, small, c)
            return 6 * scale
        g = glyph(ch)
        if g is None:
            return 6 * scale
        for r, row in enumerate(g):
            for col, bit in enumerate(row):
                if bit == "1":
                    self.fill_rect(x + col * scale, y + r * scale,
                                   scale, scale, c)
        return 6 * scale

    def text_w(self, s, scale):
        return len(s) * 6 * scale - scale

    def draw_text(self, s, x, y, scale, c):
        for ch in s:
            x += self.draw_char(ch, x, y, scale, c)

    def draw_text_center(self, s, cx, y, scale, c):
        self.draw_text(s, cx - self.text_w(s, scale) // 2, y, scale, c)


# ----------------------------------------------------------- music note ----
def draw_note(cv, cx, cy, rx, ry, stem_len, c, stem_up=True):
    """A quaver: filled elliptical head + stem + flag."""
    cv.fill_ellipse(cx, cy, rx, ry, c)
    sx = cx + rx - 2
    if stem_up:
        cv.line(sx, cy - 2, sx, cy - stem_len, c, thick=4)
        # flag: small filled triangle curving right from stem top
        for i in range(14):
            cv.line(sx, cy - stem_len + i, sx + 14 - i, cy - stem_len + i,
                    c, thick=2)
    else:
        cv.line(sx, cy + 2, sx, cy + stem_len, c, thick=4)


def draw():
    cv = Canvas(W, H)

    # Background: vertical gradient + faint gold dust dots.
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3))
        cv.fill_rect(0, y, W, 1, c)
    dots = [(90, 130), (930, 110), (60, 500), (960, 470), (150, 980),
            (880, 990), (40, 260), (985, 300), (200, 60), (820, 55)]
    for (x, y) in dots:
        cv.fill_circle(x, y, 3, GOLD_DEEP)

    # Outer double border.
    cv.border(22, 22, W - 44, H - 44, GOLD, t=5)
    cv.border(38, 38, W - 76, H - 76, GOLD_DEEP, t=2)

    # Header.
    cv.draw_text_center("SYMPHONY PRELUDE  •  DETAIL PASSPORT",
                        W // 2, 56, 4, GOLD_BRIGHT)
    cv.line(180, 104, W - 180, 104, GOLD_DEEP, thick=2)
    cv.fill_circle(W // 2, 104, 4, GOLD)

    # ---- The badge: large gold medal, the undisputed subject. ----
    cx, cy, r = W // 2, 330, 192
    cv.fill_circle(cx, cy, r, GOLD_DEEP)          # outer rim shadow
    cv.fill_circle(cx, cy, r - 8, GOLD)           # gold rim
    cv.fill_circle(cx, cy, r - 22, GOLD_BRIGHT)   # bright face
    cv.fill_circle(cx, cy, r - 30, (232, 197, 71))  # face
    cv.ring(cx, cy, r - 34, r - 38, GOLD_DEEP)    # inner engraved ring
    # small studs around the face
    for k in range(12):
        import math
        a = math.pi * 2 * k / 12
        cv.fill_circle(int(cx + (r - 52) * math.cos(a)),
                       int(cy + (r - 52) * math.sin(a)), 3, GOLD_DEEP)

    # Big music note at the top of the medal.
    draw_note(cv, cx - 6, 232, 26, 18, 62, INK)
    # FIRST / NOTE in large dark type on the gold face.
    cv.draw_text_center("FIRST", cx, 272, 8, INK)
    cv.draw_text_center("NOTE", cx, 336, 8, INK)
    cv.draw_text_center("*  PRELUDE  *", cx, 408, 3, INK)

    # Ribbon tails under the medal.
    for i in range(52):
        y = 514 + i
        x0 = cx - 108 + i // 3
        cv.fill_rect(x0, y, 66 - i // 2, 1, GOLD_DEEP if i % 2 else GOLD)
    for i in range(52):
        y = 514 + i
        x0 = cx + 42 - i // 3
        cv.fill_rect(x0, y, 66 - i // 2, 1, GOLD if i % 2 else GOLD_DEEP)
    cv.fill_circle(cx, 522, 10, GOLD_BRIGHT)
    cv.ring(cx, 522, 10, 7, GOLD_DEEP)

    # ---- Detail Passport panel. ----
    px, py, pw, ph = 64, 588, W - 128, 382
    cv.fill_rect(px, py, pw, ph, PANEL)
    cv.border(px, py, pw, ph, PANEL_LINE, t=3)
    cv.border(px + 8, py + 8, pw - 16, ph - 16, GOLD_DEEP, t=1)

    # Annotation ticks on the left edge of each row.
    def tick(y):
        cv.fill_circle(px + 26, y, 5, GOLD_BRIGHT)
        cv.line(px + 26, y, px + 44, y, GOLD, thick=2)

    # Row 1 — name.
    tick(648)
    cv.draw_text("NAME", px + 56, 632, 3, GOLD)
    cv.draw_text("JINAN", px + 56, 658, 7, CREAM)
    cv.draw_text("HOLDER", px + 620, 668, 3, MUTED)
    cv.line(px + 24, 712, px + pw - 24, 712, GOLD_DEEP, thick=1)

    # Row 2 — Prelude Pass number.
    tick(756)
    cv.draw_text("PRELUDE PASS", px + 56, 736, 3, GOLD)
    cv.draw_text("№ 00486", px + 56, 762, 7, CREAM)
    cv.draw_text("PASS No.", px + 620, 772, 3, MUTED)
    cv.line(px + 24, 820, px + pw - 24, 820, GOLD_DEEP, thick=1)

    # Row 3 — the 8-note melody: text + staff with notes.
    tick(844)
    cv.draw_text("MELODY  —  8 NOTES", px + 56, 834, 3, GOLD)
    cv.draw_text_center("C4 - E4 - G4 - A4 - G4 - E4 - D4 - C4",
                        W // 2, 858, 3, CREAM)

    staff_top, staff_gap = 900, 9
    staff_x0, staff_x1 = 150, W - 150
    for i in range(5):
        y = staff_top + i * staff_gap
        cv.line(staff_x0, y, staff_x1, y, MUTED, thick=2)
    # Small hand-drawn note at the left of the staff (clef mark).
    draw_note(cv, staff_x0 - 18, staff_top + 18, 9, 6, 22, GOLD_BRIGHT)

    melody = [("C4", 936), ("E4", 918), ("G4", 906), ("A4", 898),
              ("G4", 906), ("E4", 918), ("D4", 927), ("C4", 936)]
    step = (staff_x1 - staff_x0 - 60) // 7
    for i, (name, ny) in enumerate(melody):
        nx = staff_x0 + 30 + i * step
        draw_note(cv, nx, ny, 13, 9, 16, GOLD_BRIGHT)
        cv.draw_text_center(name, nx, 944, 2, CREAM)

    return cv


# -------------------------------------------------------------- PNG out ----
def chunk(typ, data):
    c = struct.pack(">I", len(data)) + typ + data
    return c + struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)


def save_png(cv, path):
    raw = bytearray()
    for y in range(cv.h):
        raw.append(0)  # filter: none
        raw += cv.px[y * cv.w * 3:(y + 1) * cv.w * 3]
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


def main(argv):
    out = argv[1] if len(argv) > 1 else OUT_DEFAULT
    cv = draw()
    try:
        size = save_png(cv, out)
    except OSError:
        out = os.path.join(os.getcwd(), "entry.png")
        size = save_png(cv, out)
    print(f"wrote {out}  {cv.w}x{cv.h}  {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
