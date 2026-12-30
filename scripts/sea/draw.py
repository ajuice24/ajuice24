"""Small drawing helpers shared by every scene."""
import math


def rgb(h):
    return [int(h[i:i + 2], 16) for i in (1, 3, 5)]


def mix(a, b, t):
    """Blend two hex colours; t=0 is a, t=1 is b."""
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(rgb(a), rgb(b)))


def n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def spline(pts, steps=7):
    """Catmull-Rom curve through the given points."""
    p = [pts[0], *pts, pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for s in range(steps):
            t = s / steps
            out.append(tuple(
                .5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t
                      + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return out + [tuple(pts[-1])]


def taper(pts, w0, w1, steps=7):
    """A limb: a curve whose width shrinks from w0 to w1. Returns path data."""
    c = spline(pts, steps)
    left, right = [], []
    for i, (x, y) in enumerate(c):
        ax, ay = c[max(i - 1, 0)]
        bx, by = c[min(i + 1, len(c) - 1)]
        length = math.hypot(bx - ax, by - ay) or 1
        w = (w0 + (w1 - w0) * i / (len(c) - 1)) / 2
        nx, ny = -(by - ay) / length * w, (bx - ax) / length * w
        left.append((x + nx, y + ny))
        right.append((x - nx, y - ny))
    return "M" + "L".join(f"{n(x)} {n(y)}" for x, y in left + right[::-1]) + "Z"


def path(d, fill="none", **attrs):
    extra = "".join(f' {k.rstrip("_").replace("_", "-")}="{v}"' for k, v in attrs.items())
    return f'<path d="{d}" fill="{fill}"{extra}/>'


def line(d, stroke, width, **attrs):
    return path(d, stroke=stroke, stroke_width=width, stroke_linecap="round", stroke_linejoin="round", **attrs)


def g(body, transform="", cls="", style=""):
    a = (f' transform="{transform}"' if transform else "") + (f' class="{cls}"' if cls else "") \
        + (f' style="{style}"' if style else "")
    return f"<g{a}>{body}</g>"


def gradient(id_, stops, x1=0, y1=0, x2=0, y2=1, user=False):
    units = ' gradientUnits="userSpaceOnUse"' if user else ""
    inner = "".join(f'<stop offset="{o:.4f}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a != 1 else "") + "/>"
                    for o, c, a in ((*s, 1)[:3] for s in stops))
    return f'<linearGradient id="{id_}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{units}>{inner}</linearGradient>'
