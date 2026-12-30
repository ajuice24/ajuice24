"""Corals, grown to a given height from a random seed."""
import math

from .draw import g, line, mix, n, path, taper

COLOURS = ["#ff5f8f", "#ffb03b", "#54f0b4", "#b48cff", "#45dcff", "#ff7a55", "#f4e04d"]


def _branches(rng, x, y, angle, length, level, out, tips, spread):
    x2, y2 = x + math.cos(angle) * length, y + math.sin(angle) * length
    bend = rng.uniform(-.18, .18) * length
    out.setdefault(level, []).append(f"M{n(x)} {n(y)}Q{n((x + x2) / 2 + bend)} {n((y + y2) / 2)} {n(x2)} {n(y2)}")
    if level == 0:
        tips.append((x2, y2))
        return
    for side in (-1, 1) if rng.random() < .72 else (-1, 0, 1):
        _branches(rng, x2, y2, angle + side * rng.uniform(.6, 1.2) * spread, length * rng.uniform(.68, .86), level - 1, out, tips, spread)


def branching(rng, h, c):
    levels = 2 if h < 70 else 3 if h < 130 else 4
    out, tips = {}, []
    trunk = h / sum(.8 ** i for i in range(levels + 1)) * 1.08
    for a in (-.32, .3) if h > 60 else (0,):
        _branches(rng, 0, 4, -math.pi / 2 + a, trunk, levels, out, tips, .5)
    base = h * .032 + 2.6
    draw = lambda colour, k: "".join(line("".join(d), colour, n(base * (1 + lv * .55) * k)) for lv, d in sorted(out.items(), reverse=True))
    glow = "".join(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(base * .55)}"/>' for x, y in tips)
    return draw(mix(c, "#1a0a3c", .42), 1.25) + g(draw(c, .8), "translate(-1.500 -1)") + g(glow, style=f"fill:{mix(c, '#ffffff', .7)}")


def fan(rng, h, c):
    out, r = "", h * .52
    for i in range(13):
        a = -math.pi / 2 + (i - 6) * .19
        reach = r * (1.75 - abs(i - 6) * .07) * rng.uniform(.93, 1.05)
        out += f"M0 0Q{n(math.cos(a) * reach * .35)} {n(-reach * .55)} {n(math.cos(a) * reach)} {n(math.sin(a) * reach)}"
    rings = "".join(f"M{n(-math.sin(1.05) * r * k)} {n(-math.cos(1.05) * r * k)}A{n(r * k)} {n(r * k)} 0 0 1 {n(math.sin(1.05) * r * k)} {n(-math.cos(1.05) * r * k)}"
                    for k in (.6, .85, 1.1, 1.35))
    return g(line(rings, mix(c, "#1a0a3c", .25), 1.8, opacity=.7) + line(out, c, 3.2) + line("M0 6V-10", mix(c, "#1a0a3c", .4), 9), cls="sway",
             style=f"transform-origin:0px 4px;animation-delay:{-rng.random() * 6:.1f}s")


def tubes(rng, h, c):
    out = ""
    count = 3 if h < 80 else 5
    for i in sorted(range(count), key=lambda i: abs(i - count // 2), reverse=True):
        u = i - count // 2
        tall, w = h * (1 - abs(u) * .2) * rng.uniform(.9, 1), 11 + h * .07
        x = u * w * .82
        out += path(taper([(x * .6, 6), (x * .9, -tall * .5), (x * 1.25, -tall)], w * .8, w * 1.12, 6), mix(c, "#1a0a3c", .12 + abs(u) * .16)) \
            + line(f"M{n(x * .6 - w * .2)} 0Q{n(x * .9 - w * .3)} {n(-tall * .5)} {n(x * 1.25 - w * .32)} {n(-tall + 6)}", "#ffffff", 2.6, opacity=.35) \
            + f'<ellipse cx="{n(x * 1.25)}" cy="{n(-tall)}" rx="{n(w * .56)}" ry="{n(w * .24)}" fill="{mix(c, "#ffffff", .45)}"/>' \
            + f'<ellipse cx="{n(x * 1.25)}" cy="{n(-tall + 1)}" rx="{n(w * .38)}" ry="{n(w * .14)}" fill="{mix(c, "#0a0420", .75)}"/>'
    return out


def brain(rng, h, c):
    w = h * .95
    out = path(f"M{n(-w)} 8C{n(-w * 1.05)} {n(-h * 1.3)} {n(w * 1.05)} {n(-h * 1.3)} {n(w)} 8Z", mix(c, "#1a0a3c", .22))
    grooves = ""
    for k in (.86, .62, .38):
        pts = [(math.cos(math.pi - math.pi * i / 14) * w * k * .93, 2 - math.sin(math.pi * i / 14) * h * k * .92 + (3.5 if i % 2 else -2.500)) for i in range(15)]
        grooves += "M" + "L".join(f"{n(x)} {n(y)}" for x, y in pts)
    return out + line(grooves, mix(c, "#ffffff", .3), max(h * .07, 2.400))


def seedling(rng):
    """A quiet week: a small starfish waiting on the sand."""
    c = rng.choice(COLOURS)
    pts = [(math.cos(-math.pi / 2 + i * math.pi / 5) * (10 if i % 2 == 0 else 4), math.sin(-math.pi / 2 + i * math.pi / 5) * (10 if i % 2 == 0 else 4) * .7) for i in range(10)]
    d = "M" + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + "Z"
    return path(d, c, stroke=c, stroke_width=4, stroke_linejoin="round")


def grow(rng, h, c):
    kinds = [brain, tubes, branching, fan] if h < 45 else [branching, tubes, fan] if h < 100 else [branching, tubes, branching]
    return rng.choice(kinds)(rng, h, c)
