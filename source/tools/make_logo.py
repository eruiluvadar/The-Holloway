# The Holloway
# Copyright (C) 2026 Ilúvatar
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

import math
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
N = 2048; GOLD, PALE, INK = (214, 170, 96), (246, 226, 180), (17, 23, 29); im = Image.new("RGBA", (N, N)); d = ImageDraw.Draw(im); c = N / 2
d.ellipse([40, 40, N - 40, N - 40], fill=INK); d.ellipse([40, 40, N - 40, N - 40], outline=GOLD, width=34); d.ellipse([108, 108, N - 108, N - 108], outline=GOLD, width=8)
h = 1090; d.pieslice([c - 210, h - 210, c + 210, h + 210], 180, 360, fill=PALE); d.rectangle([c - 470, h - 12, c + 470, h + 12], fill=GOLD)
d.polygon([(c - 34, h + 12), (c + 34, h + 12), (c + 250, 1660), (c - 250, 1660)], fill=GOLD)
for i in range(5): a, b = i / 5 + .05, i / 5 + .13; y = lambda t: h + 40 + t ** 1.5 * 540; d.polygon([(c - 4 - 16 * a, y(a)), (c + 4 + 16 * a, y(a)), (c + 4 + 16 * b, y(b)), (c - 4 - 16 * b, y(b))], fill=INK)
for s in (-1, 1):
    x = c + s * 440; d.polygon([(x - 46, 700), (x + 46, 700), (x + 66, 1500), (x + 130, 1660), (x - 130, 1660), (x - 66, 1500)], fill=GOLD)
    for t, l, w, y in ((.62, 300, 34, 880), (-.62, 300, 34, 800), (.3, 330, 30, 760), (-.3, 330, 30, 740)): d.line([(x, y), (x + math.sin(t) * l, y - math.cos(t) * l)], fill=GOLD, width=w)
    for px, py, r in ((0, 470, 178), (-165, 580, 140), (165, 580, 140), (-85, 400, 120), (85, 400, 120)): d.ellipse([x + px - r, py - r, x + px + r, py + r], fill=GOLD)
    for px, py, r in ((-60, 520, 46), (74, 590, 40), (20, 410, 34)): d.ellipse([x + px - r, py - r, x + px + r, py + r], fill=INK)
mark = im; G = Path("game"); mark.resize((214, 214), Image.LANCZOS).save(G / "logo.png")
F = "/System/Library/Fonts/Supplemental/Baskerville.ttc"; W, H = 192 * 8, 100 * 8; b = Image.new("RGBA", (W, H)); e = ImageDraw.Draw(b); m = mark.resize((520, 520), Image.LANCZOS); b.alpha_composite(m, ((W - 520) // 2, 6)); f = ImageFont.truetype(F, 196); t = "The Holloway"; bw = e.textlength(t, font=f); e.text(((W - bw) / 2, 548), t, font=f, fill=PALE)
for z in ("H", "XH", "XXH", "XXXH", "XXXXH"): b.resize((192, 100), Image.LANCZOS).save(G / f"UI/{z}/game_logo.png")
for s in (16, 32, 128, 256): mark.resize((s, s), Image.LANCZOS).save(G / f"ic_{s}x{s}.png")
p = Image.new("RGB", (1500, 800), (70, 78, 88)); q = mark.resize((700, 700), Image.LANCZOS); p.paste(q, (30, 50), q); q = b.resize((720, 375), Image.LANCZOS); p.paste(q, (760, 60), q); [p.paste(z, (780 + i * 180, 560), z) for i, z in enumerate((mark.resize((150, 150), Image.LANCZOS), mark.resize((64, 64), Image.LANCZOS), mark.resize((32, 32), Image.LANCZOS)))]; p.save("work/logo_preview.png")
