"""A pen with a slightly unsteady hand."""


def num(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def points(s):
    """'0,0 10,5' -> [(0, 0), (10, 5)]. Repeating a point makes a sharp corner there."""
    return [tuple(map(float, p.split(","))) for p in s.split()]


def shake(pts, rng, amount):
    """Nudge every point a little, keeping repeated points together so corners stay sharp."""
    out = []
    for i, p in enumerate(pts):
        if i and p == pts[i - 1]:
            out.append(out[-1])
        else:
            out.append((p[0] + rng.uniform(-amount, amount), p[1] + rng.uniform(-amount, amount)))
    return out


def stroke(pts):
    """Path data for one smooth pen stroke through the points."""
    p = [pts[0], *pts, pts[-1]]
    d = f"M{num(pts[0][0])} {num(pts[0][1])}"
    for a, b, c, e in zip(p, p[1:], p[2:], p[3:]):
        if b != c:
            d += "C" + " ".join(num(v) for v in (b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6,
                                                 c[0] - (e[0] - b[0]) / 6, c[1] - (e[1] - b[1]) / 6, *c))
    return d


def sketch(strokes, rng, x=0, y=0, turn=0, flip=False, colour="ink", width=2.2, wobble=.9):
    """A doodle, drawn three times. Flicking between the drawings makes the line feel alive,
    the way hand-drawn animation does."""
    frames = ""
    for i in range(3):
        d = "".join(stroke(shake(points(s) if isinstance(s, str) else s, rng, wobble)) for s in strokes)
        frames += f'<path class="f{i}" d="{d}"/>'
    return (f'<g class="{colour}" stroke-width="{num(width)}" '
            f'transform="translate({num(x)} {num(y)}) rotate({num(turn)}) scale({-1 if flip else 1} 1)">{frames}</g>')
