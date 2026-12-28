"""Render the profile graphics with Python 3.10+, Pillow 10+ and DejaVu fonts."""

import math
import os
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / "assets" / "terminal"
FONTS = Path(os.environ.get("DEJAVU_DIR", "/usr/share/fonts/truetype/dejavu"))
SCALE = 3
FRAMES = 48


@dataclass(frozen=True)
class Theme:
    suffix: str
    canvas: str
    text: str
    secondary: str
    accent: str
    curves: str
    bar: str
    rule: str
    dot: str
    button: str
    primary_text: str


LIGHT = Theme(
    suffix="", canvas="#FFFFFF", text="#1F2328", secondary="#57606A",
    accent="#0969DA", curves="#424A53", bar="#F6F8FA", rule="#D1D9E0",
    dot="#8C959F", button="#EAEFF4", primary_text="#FFFFFF",
)
DARK = Theme(
    suffix="-dark", canvas="#0D1117", text="#F0F6FC", secondary="#AAB7C6",
    accent="#58A6FF", curves="#AAB7C6", bar="#161B22", rule="#30363D",
    dot="#6E7681", button="#212830", primary_text="#0D1117",
)


def title(draw, x, y, value, size, face, color, tracking=0):
    font = ImageFont.truetype(str(FONTS / (face + ".ttf")), size * SCALE)
    left = x * SCALE
    for letter in value:
        draw.text((left, y * SCALE), letter, font=font, fill=color, anchor="ls")
        left += font.getlength(letter) + tracking * SCALE


def heading(theme, mobile):
    w, h = (760, 288) if mobile else (1440, 336)
    page = Image.new("RGB", (w * SCALE, h * SCALE), theme.canvas)
    d = ImageDraw.Draw(page)
    x = 37 if mobile else 62
    y = 66 if mobile else 85
    title(d, x, y, ">_", 25, "DejaVuSansMono-Bold", theme.accent, -1)
    title(d, x+46, y, "abhinavharbola", 23, "DejaVuSansMono", theme.secondary)
    title(d, x-4, y+88 if mobile else y+102, "Abhinav Harbola",
          54 if mobile else 76, "DejaVuSans-Bold", theme.text, -2.4 if mobile else -3.6)
    title(d, x, y+148 if mobile else y+170, "AI/ML Engineer & Data Scientist",
          28 if mobile else 37, "DejaVuSans", theme.text, -0.65)
    return page.resize((w, h), Image.Resampling.LANCZOS)


def density(x, row, phase):
    a = .39 + .16 * math.cos(4.2 * row + phase)
    b = .67 + .09 * math.sin(5 * row - phase)
    spread = .092 + .025 * math.sin(row * 4 + phase)
    first = math.exp(-.5 * ((x-a)/spread)**2)
    second = math.exp(-.5 * ((x-b)/.084)**2)
    return (.75 * first + .49 * second) * math.sin(math.pi * x)**.65


def ridges(theme, width, height, rows, t):
    w, h = width*SCALE, height*SCALE
    chart = Image.new("RGB", (w, h), theme.canvas)
    d = ImageDraw.Draw(chart)
    phase = math.tau * t
    for i in range(rows):
        r = i / (rows-1)
        base = round(h * (.4 + .56 * r))
        curve = [(x, base-round(h * .30 * density(x/w, r, phase)))
                 for x in range(0, w+1, SCALE)]
        active = i == rows - 4
        d.polygon(curve, fill=theme.accent if active else theme.canvas)
        d.line(curve, fill=theme.accent if active else theme.curves, width=5, joint="curve")
    return chart.resize((width, height), Image.Resampling.LANCZOS)


def save_animation(frames, name, theme):
    palette = frames[0].getpalette()
    start = frames[0].getpixel((3, 100)) * 3
    palette[start:start+3] = ImageColor.getrgb(theme.canvas)
    for frame in frames:
        frame.putpalette(palette)
    frames[0].save(OUT / f"{name}.gif", save_all=True, append_images=frames[1:],
                   loop=0, duration=130, optimize=True)


def render(theme, mobile):
    page = heading(theme, mobile)
    chart = (184, 226, 10) if mobile else (590, 300, 16)
    pos = (551, 20) if mobile else (804, 7)
    name = ("identity-mobile" if mobile else "identity") + theme.suffix
    frames = []
    for i in range(FRAMES):
        frame = page.copy()
        frame.paste(ridges(theme, *chart, i/FRAMES), pos)
        if i == 0:
            frame.save(OUT / f"{name}.png", optimize=True)
            palette = frame.quantize(colors=32, method=Image.Quantize.MEDIANCUT)
        frames.append(frame.quantize(palette=palette, dither=Image.Dither.NONE))
    save_animation(frames, name, theme)


def point(x, y):
    return round(x*SCALE), round(y*SCALE)


def line(d, points, color, width=3):
    d.line([point(x, y) for x, y in points], fill=color,
           width=round(width*SCALE), joint="curve")


def centered(d, x, y, value, size, color, face="DejaVuSansMono"):
    font = ImageFont.truetype(str(FONTS / (face + ".ttf")), size*SCALE)
    d.text(point(x, y), value, font=font, anchor="mm", fill=color)


def symbol(theme, d, x, y, index, color):
    def path(*points):
        line(d, [(x+a, y+b) for a, b in points], color, 3.6)

    def node(a, b, radius, solid=False):
        d.ellipse([point(x+a-radius, y+b-radius), point(x+a+radius, y+b+radius)],
                  fill=color if solid else theme.canvas, outline=color, width=3*SCALE)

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
                        fill=theme.canvas, outline=color, width=3*SCALE)


def toolkit(theme, mobile, active=None):
    w, h = (760, 502) if mobile else (1440, 280)
    page = Image.new("RGB", point(w, h), theme.canvas)
    d = ImageDraw.Draw(page)
    rule = theme.rule
    d.rectangle([(0, 0), point(w, 60)], fill=theme.bar)
    for i, color in enumerate((theme.accent, theme.dot, theme.rule)):
        x = 34 + i*24
        d.ellipse([point(x-6, 24), point(x+6, 36)], fill=color)
    title(d, 115, 38, "abhinavharbola@github ~/stack", 22, "DejaVuSansMono", theme.secondary)
    centered(d, w-86, 30, "TOOLKIT", 23, theme.text, "DejaVuSansMono-Bold")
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
        color = theme.accent if active is None or active == i else theme.secondary
        symbol(theme, d, x, y, i, color)
        centered(d, x, y+65, label, 31, theme.accent if active == i else theme.text,
                 "DejaVuSansMono-Bold")
        centered(d, x, y+112, detail, 25 if mobile else 24, theme.secondary)
    return page.resize((w, h), Image.Resampling.LANCZOS)


def render_toolkit(theme, mobile):
    name = ("toolkit-mobile" if mobile else "toolkit") + theme.suffix
    still = toolkit(theme, mobile)
    still.save(OUT / f"{name}.png", optimize=True)
    panels = [toolkit(theme, mobile, i) for i in range(4)]
    palette = still.quantize(colors=64)
    frames = []
    for i in range(FRAMES):
        frame = panels[i*4//FRAMES].copy()
        w, h = frame.size
        ImageDraw.Draw(frame).rectangle((0, h-5, w*(i+1)//FRAMES, h-1), fill=theme.accent)
        frames.append(frame.quantize(palette=palette, dither=Image.Dither.NONE))
    save_animation(frames, name, theme)


def button(theme, label):
    w, h = 130, 38
    primary = label == "Portfolio"
    bg = theme.accent if primary else theme.button
    fg = theme.primary_text if primary else theme.text
    page = Image.new("RGB", point(w, h), bg)
    d = ImageDraw.Draw(page)
    f = ImageFont.truetype(str(FONTS / "DejaVuSans-Bold.ttf"), 14*SCALE)
    x = (w - f.getlength(label)/SCALE - 10)/2
    d.text(point(x+19, 19), label, font=f, anchor="lm", fill=fg)

    def path(*points):
        line(d, [(x+a, 19+b) for a, b in points], fg, 1.7)

    if label == "Portfolio":
        for r in (8, 3.5):
            d.ellipse([point(x-r, 11), point(x+r, 27)], outline=fg, width=4)
        path((-8, 0), (8, 0))
    elif label == "Resume":
        path((0, -8), (0, 3))
        path((-5, -2), (0, 3), (5, -2))
        path((-8, 3), (-8, 7), (8, 7), (8, 3))
    elif label == "Email":
        path((-9, -6), (9, -6), (9, 6), (-9, 6), (-9, -6))
        path((-9, -6), (0, 1), (9, -6))
    elif label == "LinkedIn":
        d.rounded_rectangle([point(x-8, 11), point(x+8, 27)], radius=2*SCALE, fill=fg)
        centered(d, x, 19, "in", 13, bg, "DejaVuSans-Bold")
    badge = Image.new("RGBA", (w*2, (h+4)*2))
    badge.paste(page.resize((w*2, h*2), Image.Resampling.LANCZOS), (0, 4))
    badge.save(OUT / f"{label.lower()}{theme.suffix}.png")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in (LIGHT, DARK):
        for mobile in (False, True):
            render(theme, mobile)
            render_toolkit(theme, mobile)
        for label in ("Portfolio", "Resume", "LinkedIn", "Email"):
            button(theme, label)
