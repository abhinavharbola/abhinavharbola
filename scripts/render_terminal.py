"""Regenerate the profile graphics with Python 3.10+, Pillow and DejaVu Sans Mono."""

import math
import os
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / "assets" / "terminal"
FONTS = Path(os.environ.get("DEJAVU_DIR", "/usr/share/fonts/truetype/dejavu"))
BG, BAR, GRID, LINE = "#080c0b", "#101812", "#1b281e", "#2d4332"
LIME, WHITE, MUTED, LEAF = "#b9ff35", "#f2f7ea", "#adc0b0", "#65805c"
FRAMES = 60
PI = math.pi


@lru_cache(None)
def font(size, bold):
    name = "DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf"
    return ImageFont.truetype(str(FONTS / name), size)


def label(d, x, y, s, size, color=WHITE, bold=False, anchor="lm"):
    face = font(size, bold)
    box = d.textbbox((x, y), s, font=face, anchor=anchor)
    if box[0] < 0 or box[2] > d.im.size[0] or box[1] < 0 or box[3] > d.im.size[1]:
        raise ValueError((s, box))
    d.text((x, y), s, font=face, fill=color, anchor=anchor)


def dot(d, x, y, r, color):
    d.ellipse((x-r, y-r, x+r, y+r), fill=color)


def panel(height, command, name, width=1200):
    im = Image.new("RGB", (width, height), BG)
    d = ImageDraw.Draw(im)
    for y in range(74, height-6, 24):
        for x in range(20, width, 24):
            d.point((x, y), fill=LINE)
    d.rectangle((0, 0, width, 51), fill=BAR)
    d.line((0, 51, width, 51), fill=LINE)
    d.rectangle((0, 0, width-1, height-1), outline=LINE, width=2)
    for i, color in enumerate((LIME, LEAF, LINE)):
        dot(d, 27+22*i, 26, 5, color)
    label(d, 102, 26, command, 19, MUTED)
    label(d, width-30, 26, name, 17, LIME, True, "rm")
    return im, d


def surface(d, t):
    for row in range(33):
        v = row / 32
        pts = []
        for col in range(45):
            u = col / 44
            x = 736 + 324*u + 114*v
            y = 176 - 54*u + 161*v
            ridge = math.sin(9*u - 5*v + 2*PI*t)
            z = (93 + 46*ridge) * math.sin(PI*u)**1.2 * math.sin(PI*v)
            z += 13*math.sin(7*u+7*v+2*PI*t)
            pts.append((round(x), round(y-z)))
        if row:
            for i, (a, b) in enumerate(zip(pts, pts[1:])):
                d.polygon([a, b, prev[i+1], prev[i]], fill=BG)
                d.line((a, prev[i]), fill="#598740")
            d.line((pts[-1], prev[-1]), fill=LEAF)
        strength = 0.5 + 0.5*math.cos(2*PI*(v-t))
        col = (int(82+103*strength), int(138+110*strength), int(54+9*strength))
        if row:
            d.line(prev, fill=prev_col, width=2 if (row-1) % 4 == 0 else 1)
        d.line(pts, fill=col, width=2 if row % 4 == 0 else 1)
        prev_col = col
        if row % 4 == 0:
            for x, y in pts[::4]:
                dot(d, x, y, 1, LIME)
        prev = pts


def identity(t, compact):
    if compact:
        im, d = panel(310, "abhinavharbola@github ~", "PROFILE", 720)
        label(d, 32, 97, "$ whoami", 26, LIME, True)
        label(d, 29, 157, "ABHINAV HARBOLA", 66, WHITE, True)
        if t is None or (t*4) % 1 < .62:
            d.rectangle((639, 134, 663, 182), fill=LIME)
        label(d, 32, 222, "AI/ML Engineer & Data Scientist", 33, LIME, True)
        label(d, 33, 269, "Varanasi, India  /  @abhinavharbola", 25, MUTED)
        return im
    im, d = panel(366, "abhinavharbola@github ~", "PROFILE")
    label(d, 45, 101, "$ whoami", 24, LIME, True)
    label(d, 41, 167, "ABHINAV HARBOLA", 68, WHITE, True)
    if t is None or (t*4) % 1 < .62:
        d.rectangle((665, 143, 687, 193), fill=LIME)
    label(d, 46, 237, "AI/ML Engineer & Data Scientist", 31, LIME, True)
    label(d, 47, 296, "Varanasi, India  /  @abhinavharbola", 22, MUTED)
    surface(d, t or 0)
    return im


def reelbench(t, compact):
    if compact:
        im, d = panel(380, "~/projects/reelbench", "FEATURED", 720)
        label(d, 30, 107, "ReelBench", 42, WHITE, True)
        label(d, 684, 108, "RECALL@10", 26, LIME, True, "rm")
        left, start, span, right, size = 36, 319, 259, 689, 24
    else:
        im, d = panel(316, "~/projects/reelbench", "FEATURED")
        label(d, 42, 115, "ReelBench", 51, WHITE, True)
        label(d, 45, 171, "MovieLens 25M", 25, MUTED)
        label(d, 45, 228, "2.0x", 38, LIME, True)
        label(d, 151, 230, "vs. popularity", 23, WHITE)
        label(d, 46, 272, "SASRec + LightGBM", 21, MUTED)
        d.line((442, 86, 442, 283), fill=LINE, width=2)
        label(d, 482, 92, "RECALL@10", 21, LIME, True)
        left, start, span, right, size = 482, 720, 335, 1158, 20
    data = [("Popularity", .0243), ("Item-item CF", .0336), ("ALS", .0376),
            ("Two-Tower + ranker", .0329), ("SASRec + ranker", .0485)]
    for i, (model, score) in enumerate(data):
        y = 165 + i*45 if compact else 133 + i*36
        color = LIME if i == 4 else MUTED
        label(d, left, y, model, size, WHITE, i == 4)
        length = round(span*score/.05)
        if t is not None and int(t*5) == i:
            color = LIME if i == 4 else WHITE
            d.rectangle((left-18, y-3, left-12, y+3), fill=LIME)
        d.rectangle((start, y-6, start+span, y+6), fill=GRID)
        d.rectangle((start, y-6, start+length, y+6), fill=color)
        label(d, right, y, f"{score:.4f}", size+1, color, True, "rm")
    return im


def glyph(d, x, y, i, color):
    def stroke(*pts):
        d.line([(x+a, y+b) for a, b in pts], fill=color, width=3, joint="curve")

    if i == 0:
        for a, b in ((0,-20),(-23,17),(23,17)):
            stroke((0, 1), (a,b))
            dot(d, x+a, y+b, 6, color)
            dot(d, x+a, y+b, 3, BG)
        dot(d, x, y+1, 5, color)
    elif i == 1:
        for shift in (-12, 0, 12):
            stroke((-26, shift), (0, shift+12), (26, shift))
        stroke((-26,-12), (0,-24), (26,-12))
    elif i == 2:
        stroke((-30,19), (30,19))
        stroke(*[(a, 18-42*math.exp(-a*a/175)) for a in range(-29,30)])
        for b in range(-15,16,8):
            stroke((0,b), (0,b+3))
    else:
        stroke((-22,0), (0,-21), (22,0), (0,21), (-22,0))
        for a, b in ((-22,0),(0,-21),(22,0),(0,21)):
            d.rectangle((x+a-5,y+b-5,x+a+5,y+b+5), fill=BG, outline=color, width=3)


def toolkit(t, compact):
    width, height = (720, 436) if compact else (1200, 241)
    im, d = panel(height, "abhinavharbola@github ~/stack", "TOOLKIT", width)
    groups = [("AGENTS", "LangGraph / MCP"), ("MODELS", "PyTorch / FAISS"),
              ("INFERENCE", "A/B testing"), ("MLOPS", "MLflow / DVC")]
    for i, (title, tools) in enumerate(groups):
        x = 180+360*(i%2) if compact else 165+290*i
        y = 112+185*(i//2) if compact else 112
        focus = t is None or int(t*4) == i
        if compact and i%2:
            d.line((360, y-30, 360, y+100), fill=LINE, width=2)
        elif not compact and i:
            d.line((x-145, 84, x-145, 208), fill=LINE, width=2)
        glyph(d, x, y, i, LIME if focus else LEAF)
        label(d, x, y+54, title, 30 if compact else 26, LIME if focus else WHITE, True, "mm")
        label(d, x, y+94, tools, 24 if compact else 20, MUTED, False, "mm")
    if t is not None:
        x = 19+round((width-40)*t)
        d.line((20, height-4, x, height-4), fill=LIME, width=3)
    return im


def evaluation(t, compact):
    if compact:
        im, d = panel(360, "~/experiments/free-shipping", "SIMULATED A/B TEST", 720)
        label(d, 28, 105, "Free shipping", 40, WHITE, True)
        label(d, 688, 106, "NO ROLLOUT", 30, LIME, True, "rm")
        left, right, offset, extra = 30, 690, 73, 4
    else:
        im, d = panel(288, "~/experiments/free-shipping", "SIMULATED A/B TEST")
        label(d, 42, 117, "Free shipping", 43, WHITE, True)
        label(d, 44, 176, "NO ROLLOUT", 30, LIME, True)
        label(d, 44, 228, "Complaint risk unresolved", 21, MUTED)
        d.line((425, 85, 425, 251), fill=LINE, width=2)
        left, right, offset, extra = 468, 1152, 0, 0
    label(d, left, 94+offset, "COMPLAINT RATE CHANGE (pp)", 22+extra, WHITE, True)
    label(d, right, 94+offset, "95% CI", 20+extra, MUTED, False, "rm")

    def pos(v):
        return round(left + 15 + 420*(v-1))

    for val in (1, 1.5, 2, 2.5):
        x = pos(val)
        d.line((x, 134+offset, x, 206+offset), fill=LINE, width=2)
        label(d, x, 233+offset, f"+{val:.1f}", 19+extra, LIME if val == 2 else MUTED, False, "mm")
    label(d, pos(2)+10, 133+offset, "LIMIT", 17+extra, LIME, True)
    d.line((pos(2), 123+offset, pos(2), 209+offset), fill=LIME, width=3)
    for val in (1.18, 2.27):
        d.line((pos(val), 159+offset, pos(val), 187+offset), fill=WHITE, width=3)
    d.line((pos(1.18), 173+offset, pos(2.27), 173+offset), fill=WHITE, width=4)
    x = pos(1.73)
    label(d, x, 136+offset, "+1.73", 22+extra, WHITE, True, "mm")
    if t is not None:
        radius = 13+round(7*(1-math.cos(PI*4*t))/2)
        d.ellipse((x-radius,173+offset-radius,x+radius,173+offset+radius), outline=LEAF, width=2)
    dot(d, x, 173+offset, 11, BG)
    dot(d, x, 173+offset, 8, LIME)
    return im


def badges():
    for name in ("Portfolio", "LinkedIn", "Email", "Resume"):
        bg, fg = (LIME, BG) if name == "Portfolio" else (BAR, WHITE)
        w = 108+len(name)*18
        im = Image.new("RGB", (w, 68), bg)
        d = ImageDraw.Draw(im)
        d.rectangle((0,0,w-1,67), outline=LIME if bg == LIME else LINE, width=2)
        label(d, 24, 33, name.upper(), 29, fg, True)
        c = BG if bg == LIME else LIME
        d.line((w-47, 44, w-26, 23), fill=c, width=4)
        d.line((w-44, 23, w-26, 23, w-26, 41), fill=c, width=4)
        im.save(OUT / f"{name.lower()}.png")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for render in (identity, reelbench, toolkit, evaluation):
        for compact in (False, True):
            name = render.__name__ + ("-mobile" if compact else "")
            render(None, compact).save(OUT / f"{name}.png")
            frames = [render(i/FRAMES, compact) for i in range(FRAMES)]
            frames[0].save(OUT / f"{name}.gif", save_all=True,
                           append_images=frames[1:], duration=80, loop=0, optimize=True)
    badges()


if __name__ == "__main__":
    main()
