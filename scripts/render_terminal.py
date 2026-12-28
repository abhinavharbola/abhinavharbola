"""Render the profile graphics with Python 3.10+, Pillow 10+ and DejaVu fonts."""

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


def point(x, y):
    return round(x*SCALE), round(y*SCALE)


def line(d, points, color, width=3):
    d.line([point(x, y) for x, y in points], fill=color,
           width=round(width*SCALE), joint="curve")


def centered(d, x, y, value, size, color, face="DejaVuSansMono"):
    font = ImageFont.truetype(str(FONTS / (face + ".ttf")), size*SCALE)
    d.text(point(x, y), value, font=font, anchor="mm", fill=color)


def symbol(d, x, y, index, color):
    def path(*points):
        line(d, [(x+a, y+b) for a, b in points], color, 3.6)

    def node(a, b, radius, solid=False):
        d.ellipse([point(x+a-radius, y+b-radius), point(x+a+radius, y+b+radius)],
                  fill=color if solid else PAPER, outline=color, width=3*SCALE)

    if index == 0:
        for a, b in ((0, -26), (-26, 23), (26, 23)):
            path((0, 0), (a, b))
            node(a, b, 7)
        node(0, 0, 7, True)
    elif index == 1:
        path((-32, -13), (0, -28), (32, -13), (0, 2), (-32, -13))
        for offset in (0, 13):
            path((-32, offset), (0, offset+15), (32, offset))
    elif index == 2:
        path((-36, 23), (36, 23))
        path(*[(a, 23-52*math.exp(-a*a/225)) for a in range(-35, 36)])
        for b in range(-19, 20, 10):
            path((0, b), (0, b+5))
    else:
        corners = [(0, -26), (26, 0), (0, 26), (-26, 0)]
        path(*corners, corners[0])
        for a, b in corners:
            d.rectangle([point(x+a-6, y+b-6), point(x+a+6, y+b+6)],
                        fill=PAPER, outline=color, width=3*SCALE)


def toolkit(mobile, active=None):
    w, h = (760, 502) if mobile else (1440, 280)
    page = Image.new("RGB", point(w, h), PAPER)
    d = ImageDraw.Draw(page)
    rule = "#CEC8BC"
    d.rectangle([(0, 0), point(w, 60)], fill="#EAE5DB")
    for i, color in enumerate((ACCENT, "#908F85", "#BCB8AC")):
        x = 34 + i*24
        d.ellipse([point(x-6, 24), point(x+6, 36)], fill=color)
    title(d, 115, 38, "abhinavharbola@github ~/stack", 22, "DejaVuSansMono", MUTED)
    centered(d, w-86, 30, "TOOLKIT", 23, INK, "DejaVuSansMono-Bold")
    line(d, [(0, 60), (w, 60)], rule, 1.5)
    if mobile:
        line(d, [(28, 280), (w-28, 280)], rule, 2)
    groups = [("AGENTS", "LangGraph / MCP"), ("MODELS", "PyTorch / FAISS"),
              ("INFERENCE", "A/B testing"), ("MLOPS", "MLflow / DVC")]
    cols = 2 if mobile else 4
    for i, (label, detail) in enumerate(groups):
        x = (i % cols + .5) * w / cols
        y = 124 + 220*(i // cols)
        if i % cols:
            left = x - w / (2*cols)
            line(d, [(left, y-32), (left, y+118)], rule, 2)
        color = ACCENT if active is None or active == i else MUTED
        symbol(d, x, y, i, color)
        centered(d, x, y+65, label, 31, ACCENT if active == i else INK,
                 "DejaVuSansMono-Bold")
        centered(d, x, y+112, detail, 25 if mobile else 24, MUTED)
    return page.resize((w, h), Image.Resampling.LANCZOS)


def render_toolkit(mobile):
    name = "toolkit-mobile" if mobile else "toolkit"
    still = toolkit(mobile)
    still.save(OUT / f"{name}.png", optimize=True)
    panels = [toolkit(mobile, i) for i in range(4)]
    palette = still.quantize(colors=64)
    frames = []
    for i in range(FRAMES):
        frame = panels[i*4//FRAMES].copy()
        w, h = frame.size
        ImageDraw.Draw(frame).rectangle((0, h-5, w*(i+1)//FRAMES, h-1), fill=ACCENT)
        frames.append(frame.quantize(palette=palette, dither=Image.Dither.NONE))
    frames[0].save(OUT / f"{name}.gif", save_all=True, append_images=frames[1:],
                   loop=0, duration=130, optimize=True)


def button(label):
    w, h = 130, 38
    page = Image.new("RGB", point(w, h), "#B63F24" if label == "Portfolio" else INK)
    d = ImageDraw.Draw(page)
    f = ImageFont.truetype(str(FONTS / "DejaVuSans-Bold.ttf"), 14*SCALE)
    x = (w - f.getlength(label)/SCALE - 10)/2
    d.text(point(x+19, 19), label, font=f, anchor="lm", fill=PAPER)

    def path(*points):
        line(d, [(x+a, 19+b) for a, b in points], PAPER, 1.7)

    if label == "Portfolio":
        for r in (8, 3.5):
            d.ellipse([point(x-r, 11), point(x+r, 27)], outline=PAPER, width=4)
        path((-8, 0), (8, 0))
    elif label == "Resume":
        path((0, -8), (0, 3))
        path((-5, -2), (0, 3), (5, -2))
        path((-8, 3), (-8, 7), (8, 7), (8, 3))
    elif label == "Email":
        path((-9, -6), (9, -6), (9, 6), (-9, 6), (-9, -6))
        path((-9, -6), (0, 1), (9, -6))
    elif label == "LinkedIn":
        d.rounded_rectangle([point(x-8, 11), point(x+8, 27)], radius=2*SCALE, fill=PAPER)
        centered(d, x, 19, "in", 13, INK, "DejaVuSans-Bold")
    badge = Image.new("RGBA", (w*2, (h+4)*2))
    badge.paste(page.resize((w*2, h*2), Image.Resampling.LANCZOS), (0, 4))
    badge.save(OUT / f"{label.lower()}.png")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for mobile in (False, True):
        render(mobile)
        render_toolkit(mobile)
    for label in ("Portfolio", "Resume", "LinkedIn", "Email"):
        button(label)
