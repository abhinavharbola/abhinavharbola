"""Render the profile header with Python 3.10+, Pillow 10+ and DejaVu fonts."""

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / "assets" / "terminal"
FONTS = Path(os.environ.get("DEJAVU_DIR", "/usr/share/fonts/truetype/dejavu"))
PAPER = "#F5F1E8"
INK = "#212522"
MUTED = "#545852"
ACCENT = "#C84628"
SCALE = 3
FRAMES = 48


def title(draw, x, y, value, size, face, color, tracking=0):
    font = ImageFont.truetype(str(FONTS / (face + ".ttf")), size * SCALE)
    left = x * SCALE
    for letter in value:
        draw.text((left, y * SCALE), letter, font=font, fill=color, anchor="ls")
        left += font.getlength(letter) + tracking * SCALE


def heading(mobile):
    w, h = (760, 288) if mobile else (1440, 336)
    page = Image.new("RGB", (w * SCALE, h * SCALE), PAPER)
    d = ImageDraw.Draw(page)
    x = 37 if mobile else 62
    y = 66 if mobile else 85
    title(d, x, y, ">_", 25, "DejaVuSansMono-Bold", ACCENT, -1)
    title(d, x+46, y, "abhinavharbola", 23, "DejaVuSansMono", MUTED)
    title(d, x-4, y+88 if mobile else y+102, "Abhinav Harbola",
          54 if mobile else 76, "DejaVuSans-Bold", INK, -2.4 if mobile else -3.6)
    title(d, x, y+148 if mobile else y+170, "AI/ML Engineer & Data Scientist",
          28 if mobile else 37, "DejaVuSans", INK, -0.65)
    return page.resize((w, h), Image.Resampling.LANCZOS)


def density(x, row, phase):
    a = .39 + .16 * math.cos(4.2 * row + phase)
    b = .67 + .09 * math.sin(5 * row - phase)
    spread = .092 + .025 * math.sin(row * 4 + phase)
    first = math.exp(-.5 * ((x-a)/spread)**2)
    second = math.exp(-.5 * ((x-b)/.084)**2)
    return (.75 * first + .49 * second) * math.sin(math.pi * x)**.65


def ridges(width, height, rows, t):
    w, h = width*SCALE, height*SCALE
    chart = Image.new("RGB", (w, h), PAPER)
    d = ImageDraw.Draw(chart)
    phase = math.tau * t
    for i in range(rows):
        r = i / (rows-1)
        base = round(h * (.4 + .56 * r))
        curve = [(x, base-round(h * .30 * density(x/w, r, phase)))
                 for x in range(0, w+1, SCALE)]
        active = i == rows - 4
        d.polygon(curve, fill=ACCENT if active else PAPER)
        d.line(curve, fill=ACCENT if active else INK, width=5, joint="curve")
    return chart.resize((width, height), Image.Resampling.LANCZOS)


def render(mobile):
    page = heading(mobile)
    chart = (184, 226, 10) if mobile else (590, 300, 16)
    pos = (551, 20) if mobile else (804, 7)
    name = "identity-mobile" if mobile else "identity"
    frames = []
    for i in range(FRAMES):
        frame = page.copy()
        frame.paste(ridges(*chart, i/FRAMES), pos)
        if i == 0:
            frame.save(OUT / f"{name}.png", optimize=True)
            palette = frame.quantize(colors=32, method=Image.Quantize.MEDIANCUT)
        frames.append(frame.quantize(palette=palette, dither=Image.Dither.NONE))
    frames[0].save(OUT / f"{name}.gif", save_all=True, append_images=frames[1:],
                   loop=0, duration=130, optimize=True)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for mobile in (False, True):
        render(mobile)
