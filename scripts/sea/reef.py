"""The reef: one doodle per week, bigger when the week was busier on GitHub.

Every drawing stands on 0,0 and grows upwards. Templates are in fractions of width and height.
"""
import math

from .pen import points


def fit(template, w, h):
    return [[(x * w, y * h) for x, y in points(s)] for s in template]


def ring(x, y, rx, ry=None):
    ry = ry or rx
    return [(x + math.cos(a * math.pi / 4) * rx, y + math.sin(a * math.pi / 4) * ry) for a in range(9)]


def staghorn(rng, h):
    return fit(["-.11,0 -.09,-.34 -.36,-.45 -.47,-.72 -.39,-.79 -.28,-.57 -.09,-.51 -.12,-.93 -.02,-1 .07,-.93 "
                ".06,-.62 .25,-.70 .29,-.88 .39,-.90 .39,-.62 .11,-.43 .11,0"], min(h * .95, 40), h)


def fan(rng, h):
    return fit(["0,0 .01,-.22", "0,-.22 -.36,-.36 -.5,-.64 -.36,-.9 0,-1 .36,-.9 .5,-.64 .36,-.36 0,-.22",
                "0,-.22 -.12,-.55 -.27,-.8", "0,-.22 .01,-.6 0,-.87", "0,-.22 .13,-.55 .28,-.8",
                "-.1,-.48 -.36,-.6", ".1,-.48 .37,-.6"], min(h * .85, 38), h)


def tubes(rng, h):
    out = []
    for x, k in ((-11, .62), (0, 1), (11, .78)):
        r, top = 4.6, -h * k
        out += [[(x * .55 - r * .7, 0), (x - r, top)], [(x * .55 + r * .7, 0), (x + r, top)], ring(x, top, r, 2)]
    return out


def brain(rng, h):
    w, t = min(h * 1.5, 38), min(h, 30)
    return fit(["-.5,0 -.47,-.55 -.22,-.95 .1,-1 .38,-.75 .5,0", "-.32,-.12 -.28,-.45 -.14,-.3 -.06,-.68 .06,-.5",
                ".0,-.12 .1,-.3 .2,-.18 .24,-.5 .34,-.3"], w, t)


def anemone(rng, h):
    t = min(h, 40)
    base = [[(-9, 0), (-8, -t * .3), (8, -t * .3), (9, 0)]]
    return base + [[(u * 7, -t * .3), (u * 10 + 3, -t * .6), (u * 15 - 2, -t * (1 - abs(u) * .2))] for u in (-1, -.5, 0, .5, 1)]


def weed(rng, h):
    side, out = rng.choice((-1, 1)), []
    for k in range(1 if h < 24 else 2 if h < 44 else 3):
        tall, x = h * (1 - k * .27), (0, -9, 9)[k]
        count = max(round(tall / 8), 3)
        out.append([(x + (side * (-1) ** i * 2.6 if i else 0), -tall * i / count) for i in range(count + 1)])
    return out


def starfish(rng, h):
    pts = []
    for i in range(11):
        r, a = (8.5 if i % 2 == 0 else 3.6), -math.pi / 2 + i * math.pi / 5
        pts.append((math.cos(a) * r, -6.5 + math.sin(a) * r * .8))
    return [pts]


def shell(rng, h):
    return fit(["-.5,0 -.42,-.7 0,-1 .42,-.7 .5,0 0,.12 -.5,0", "0,0 -.2,-.75", "0,0 0,-.85", "0,0 .2,-.75"], 15, 11)


def pebbles(rng, h):
    return [[(-7, 0), (-5, -6), (2, -6), (4, 0)], [(5, 0), (7, -3.5), (11, -3), (12, 0)]]


QUIET = [(shell, "red"), (pebbles, "ink"), (starfish, "red")]
SMALL = [(brain, "red"), (weed, "blue"), (anemone, "red"), (tubes, "blue")]
BIG = [(tubes, "blue"), (fan, "red"), (staghorn, "red"), (weed, "blue")]


def grow(day, busy, rng):
    """(strokes, pen) for the week starting on `day`. `busy` runs from 0 to 1.
    The kind follows the calendar, so the reef stays varied and each week keeps its place in the pattern."""
    turn = day.toordinal() // 7
    if not busy:
        kind, pen = QUIET[turn % len(QUIET)]
        return kind(rng, 0), pen
    h = 15 + 43 * math.sqrt(busy)
    kind, pen = (SMALL if h < 29 else BIG)[turn % 4]
    return kind(rng, h), pen
