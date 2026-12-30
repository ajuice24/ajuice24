"""The sketch: a waterline, someone fishing, a fish, a turtle, a few notes and a reef.

GitHub allows one link per image, so the two links at the bottom are small images of their own.
"""
import math
import random

from .handwriting import width, write
from .pen import sketch
from .reef import grow, ring

W, H, STRIP = 900, 562, 56
SEA, SAND = 88, 524
PAPER, INK, BLUE, RED = "#fcfbf7", "#2b3137", "#1c6ea4", "#cf4f3a"

DHONI = ["-62,-15 -30,-7 12,-6 44,-14 57,-36 60,-56", "60,-56 66,-32 58,-5 40,9 -40,10 -57,1 -62,-15",
         "-30,-36 24,-37", "-25,-36 -25,-9", "19,-37 19,-8"]
FISHER = ["-46,-49 -41,-47 -39,-42 -41,-37 -46,-35 -51,-37 -53,-42 -51,-47 -46,-49", "-46,-35 -46,-12", "-46,-29 -58,-25 -62,-29",
          "-56,-24 -80,-42 -98,-54"]
FISH = ["42,0 24,-15 -4,-17 -32,-3 -32,-3 -50,-17 -50,-17 -45,0 -50,17 -50,17 -32,3 -32,3 -4,16 24,14 42,0",
        "4,-17 -8,-34 -16,-15", "4,16 -8,32 -16,13", "17,-11 13,0 17,11", "28,-5 29,-4", "40,3 33,5"]
TURTLE = ["38,0 27,-21 0,-29 -28,-20 -39,0 -27,20 1,28 28,20 38,0", "14,-11 -12,-11 -21,0 -12,11 14,11 23,0 14,-11",
          "14,-11 20,-24", "-12,-11 -17,-25", "-21,0 -38,0", "-12,11 -17,24", "14,11 20,24",
          "38,-6 50,-11 60,-2 52,8 38,6", "51,-4 52,-3", "24,-23 36,-45 18,-60 7,-29", "24,22 36,44 18,59 7,28",
          "-30,-17 -46,-28 -51,-17 -37,-7", "-30,17 -46,28 -51,17 -37,7"]
CHICKEN_SUB = ["-50,2 -42,-14 -12,-20 14,-20 22,-30 34,-35 46,-28 49,-14 46,4 34,17 8,22 -22,20 -42,13 -50,2",     # body and head
               "-26,-19 -24,-30 -8,-30 -6,-20", "-16,-30 -16,-42 -16,-42 -6,-42",                    # tower, periscope
               "-50,2 -57,2", "-57,2 -63,-9 -57,-10 -57,2 -57,2 -63,13 -57,14 -57,2",                # propeller
               "49,-20 62,-14 62,-14 48,-9"]                                                        # beak
CHICKEN_REDS = ["23,-31 20,-42 28,-37 28,-37 33,-47 37,-37 37,-37 46,-42 44,-30", "49,-8 54,1 47,2 46,-6"]      # comb, wattle
CHICKEN_ROUNDS = [(-26, 0, 5.5), (-6, 1, 5.5), (14, 2, 5.5), (37, -20, 4.5), (38, -20, .8)]          # three portholes and an eye
SMALL_FISH = ["12,0 2,-6 -8,0 -16,-6 -16,-6 -15,6 -15,6 -8,0 2,6 12,0"]

CSS = f"""
path{{fill:none;stroke-linecap:round;stroke-linejoin:round}}.ink{{stroke:{INK}}}.blue{{stroke:{BLUE}}}.red{{stroke:{RED}}}
.f1,.f2{{visibility:hidden}}
@media(prefers-reduced-motion:no-preference){{
@keyframes flick{{0%{{visibility:visible}}33.3%,100%{{visibility:hidden}}}}
.f0,.f1,.f2{{visibility:hidden;animation:flick 1.2s step-end infinite}}.f1{{animation-delay:-.8s}}.f2{{animation-delay:-.4s}}
@keyframes drift{{50%{{transform:translateX(14px)}}}}.drift{{animation:drift 9s ease-in-out infinite}}
@keyframes bob{{50%{{transform:translateY(3px)}}}}.bob{{animation:bob 5s ease-in-out infinite}}
@keyframes cruise{{50%{{transform:translate(100px,2px)}}}}.cruise{{animation:cruise 26s ease-in-out infinite}}}}
"""


BUBBLES = [(-76, -6, 3.5), (-86, -18, 2.5)]


class Drawing:
    def __init__(self, name, x, w, h, parts, alt, link=""):
        self.name, self.x, self.w, self.h, self.parts, self.alt, self.link = name, x, w, h, parts, alt, link

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{self.x} 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
                f'preserveAspectRatio="none"><style>{CSS}</style><rect x="{self.x - 9}" y="-9" width="{self.w + 18}" height="{self.h + 18}" '
                f'fill="{PAPER}"/>{"".join(self.parts)}</svg>')


def wavy(rng, x0, x1, y, lift, step):
    pts, x, up = [], x0, 1
    while x < x1:
        pts.append((x, y + up * lift * rng.uniform(.4, 1)))
        x, up = x + step * rng.uniform(.8, 1.2), -up
    return [*pts, (x1, y)]


def sky(mood, rng):
    x, y = 452, 42
    if mood == "night":
        moon = ["6,-17 -9,-12 -14,3 -5,16 11,16 11,16 0,9 -3,-3 6,-17"]
        stars = [[(sx - 4, sy), (sx + 4, sy)] for sx, sy in STARS] + [[(sx, sy - 4), (sx, sy + 4)] for sx, sy in STARS]
        return sketch(moon, rng, x, y) + sketch(stars, rng, width=1.6, wobble=.4)
    low = mood in ("dawn", "dusk")
    cy = SEA - 6 if low else y
    arc = [(math.cos(a) * 15, math.sin(a) * 15) for a in ([math.pi * (1 + i / 8) for i in range(9)] if low else [math.pi * i / 6 for i in range(13)])]
    rays = [[(math.cos(a) * 22, math.sin(a) * 22), (math.cos(a) * 30, math.sin(a) * 30)]
            for a in ([math.pi * (1 + i / 6) for i in range(1, 6)] if low else [math.pi * i / 4 for i in range(8)])]
    return sketch([arc, *rays], rng, x, cy)


STARS = [(330, 30), (394, 58), (520, 26), (560, 54), (240, 44)]


def rows(words, size, limit):
    """Break a comma list into lines that fit."""
    out = [""]
    for i, word in enumerate(words):
        word += "," if i < len(words) - 1 else ""
        if out[-1] and width(f"{out[-1]} {word}", size) > limit:
            out.append(word)
        else:
            out[-1] = f"{out[-1]} {word}".strip()
    return out


def page(cfg, mood, sea, weeks, total):
    rng = random.Random(24)         # the same steady hand every day
    lift = min(max(1.5 + sea["wave"] * 2, 2), 7)
    boat = 758
    parts = [
        sky(mood, rng),
        sketch([wavy(rng, 0, 688, SEA, lift, 46), wavy(rng, 832, 900, SEA, lift, 34)], rng, colour="blue"),
        sketch([wavy(rng, 344, 412, SEA + 16, 2.5, 22), wavy(rng, 556, 618, SEA + 13, 2.5, 22), wavy(rng, 806, 862, SEA + 17, 2.5, 22)],
               rng, colour="blue", width=1.7),
        f'<g class="bob">{sketch(DHONI, rng, boat, SEA)}{sketch(FISHER, rng, boat, SEA)}'
        + sketch([[(660, SEA - 54), (660, 70), (660, 172)], [(660, 172), (660, 180), (654, 184), (649, 178)]], rng, width=1.4, wobble=.4) + "</g>",
        f'<g class="drift">{sketch(FISH, rng, 566, 190)}</g>',
        sketch(TURTLE, rng, 786, 196, turn=-14, flip=True),
        *(sketch(SMALL_FISH, rng, x, y, colour="blue", width=1.8, wobble=.5) for x, y in ((452, 142), (486, 128), (490, 154))),
        write(cfg["name"], 34, 203, 88, rng, pen=5.5),
        write(cfg["line"], 36, 260, 16, rng),
    ]

    size, award = 13.5, cfg["award"]
    column = 36 + max(width(s["title"], size) for s in cfg["skills"]) + 20
    y = 302
    for group in cfg["skills"]:
        parts.append(write(group["title"], 36, y, size, rng, "blue"))
        for row in rows(group["items"], size, 868 - column):
            parts.append(write(row, column, y, size, rng))
            y += 27
    parts += [write("Also", 36, y, size, rng, "blue"), write(award["title"], column, y, size, rng)]

    sub = [sketch(CHICKEN_SUB, rng, 520, 438), sketch([ring(*c) for c in CHICKEN_ROUNDS], rng, 520, 438, width=1.9, wobble=.3),
           sketch(CHICKEN_REDS, rng, 520, 438, colour="red"), sketch([ring(*c) for c in BUBBLES], rng, 520, 438, colour="blue", width=1.5, wobble=.4)]
    parts.append(f'<g class="cruise">{"".join(sub)}</g>')

    top = max(max(c for _, c in weeks), 1)
    gap = 820 / max(len(weeks) - 1, 1)
    parts.append(sketch([wavy(rng, 0, 900, SAND, 2, 70)], rng))
    for i, (day, count) in enumerate(weeks):
        r = random.Random(day.isoformat())      # the same week always looks the same
        strokes, pen = grow(day, count / top, r)
        parts.append(sketch(strokes, r, 40 + i * gap, SAND, colour=pen, width=2, wobble=.6))
    parts.append(write("one coral for every week on GitHub, busy weeks grow bigger", 36, 551, 10.5, rng))

    skills = " ".join(f"{s['title']}: {', '.join(s['items'])}." for s in cfg["skills"])
    return Drawing("surface", 0, W, H, parts, f"{cfg['line']}. {skills} {award['title']}.")


def link(c, i, count):
    rng, w = random.Random(c["title"]), W // count
    tw = width(c["title"], 17)
    x = i * w + (w - tw) / 2
    return Drawing(f"contact-{i + 1}", i * w, w, STRIP,
                   [write(c["title"], x, 30, 17, rng, "blue"), sketch([wavy(rng, x - 3, x + tw + 4, 41, 1.2, 30)], rng, colour="blue", width=1.8)],
                   c["title"], c["url"])


def dive(cfg, mood, sea, weeks, total):
    links = cfg["contact"]
    return [page(cfg, mood, sea, weeks, total), *(link(c, i, len(links)) for i, c in enumerate(links))]
