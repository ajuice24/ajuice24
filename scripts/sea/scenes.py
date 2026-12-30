"""The dive, cut into horizontal slices.

GitHub allows one link per image, so the page is a stack of images. Everything that crosses
a slice (water, reef wall, anchor line) is computed from its position on the whole page,
which is why the edges meet.
"""
import math
import random

from . import coral, creatures as zoo
from .draw import g, gradient, line, mix, n, path
from .letters import text, width, wrap
from .water import MOODS, WATERLINE, colour, stops

W = 900
ROPE = 84       # x of the anchor line
LEFT = 134      # x where text starts
ACCENT = "#ffd95c"

CSS = """
@keyframes bob{50%{transform:translateY(-9px)}}
@keyframes swim{50%{transform:translate(16px,-10px)}}
@keyframes tail{0%,100%{transform:scaleX(1) skewY(-4deg)}50%{transform:scaleX(.66) skewY(5deg)}}
@keyframes fin{50%{transform:rotate(14deg)}}
@keyframes wing{0%,100%{transform:scaleX(1) skewY(-5deg)}50%{transform:scaleX(.8) skewY(9deg)}}
@keyframes paddleA{0%,100%{transform:rotate(-16deg)}45%{transform:rotate(-58deg)}}
@keyframes paddleB{0%,100%{transform:rotate(16deg)}45%{transform:rotate(58deg)}}
@keyframes arm{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(5deg)}}
@keyframes sway{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}}
@keyframes breathe{50%{transform:scale(1.035,.98)}}
@keyframes pulse{0%,100%{transform:scale(1)}40%{transform:scale(.86,1.1)}}
@keyframes trail{0%,100%{transform:scaleY(1)}45%{transform:scaleY(1.14)}}
@keyframes twinkle{0%,100%{opacity:.15}50%{opacity:1}}
@keyframes ray{0%,100%{opacity:.35}50%{opacity:1}}
@keyframes rise{0%{transform:translateY(0);opacity:0}12%,80%{opacity:.8}100%{transform:translateY(-190px);opacity:0}}
@keyframes wave{to{transform:translateX(-300px)}}
@keyframes cross{from{transform:translateX(-260px)}to{transform:translateX(1160px)}}
@keyframes crossback{from{transform:translateX(1160px)}to{transform:translateX(-260px)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes flag{50%{transform:skewY(7deg)}}
.bob{animation:bob 7s ease-in-out infinite}.swim{animation:swim 9s ease-in-out infinite}
.tail{animation:tail 1.5s ease-in-out infinite}.fin{animation:fin 2.2s ease-in-out infinite}
.wing{animation:wing 5s ease-in-out infinite}
.paddle-a{animation:paddleA 4.6s ease-in-out infinite}.paddle-b{animation:paddleB 4.6s ease-in-out infinite}
.arm{animation:arm 6s ease-in-out infinite}.sway{animation:sway 6s ease-in-out infinite}
.breathe{animation:breathe 4s ease-in-out infinite}.pulse{animation:pulse 3.6s ease-in-out infinite}
.trail{animation:trail 3.6s ease-in-out infinite}.twinkle{animation:twinkle 4.5s ease-in-out infinite}
.ray{animation:ray 9s ease-in-out infinite}.rise{animation:rise 8s linear infinite}
.wave{animation:wave 11s linear infinite}.wave.slow{animation-duration:17s}
.cross{animation:cross 46s linear infinite}.crossback{animation:crossback 58s linear infinite}
.spin{animation:spin 1.6s linear infinite}.flag{animation:flag 2.4s ease-in-out infinite}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def smooth(t):
    t = min(max(t, 0), 1)
    return t * t * (3 - 2 * t)


def wall_x(y, near):
    """Left edge of the reef wall at page position y."""
    if near:
        w = 62 + 22 * math.sin(y / 97) + 13 * math.sin(y / 41 + 1) + 7 * math.sin(y / 17)
        return W - w * smooth((y - 520) / 420)
    w = 118 + 26 * math.sin(y / 133 + 2) + 14 * math.sin(y / 59) + 5 * math.sin(y / 23)
    return W - w * smooth((y - 430) / 420)


class Slice:
    def __init__(self, name, y0, h, mood, x0=0, w=W, corners=""):
        self.name, self.y0, self.h, self.mood, self.x0, self.w, self.corners = name, y0, h, mood, x0, w, corners
        self.rng = random.Random(name)
        self.defs, self.body = [], []
        self.link = self.alt = ""

    def add(self, *parts):
        self.body += parts

    def water(self, top=None):
        s, m, y0, y1 = self, self.mood, self.y0, self.y0 + self.h
        s.defs.append(gradient("water", stops(m, y0, y1), y1=0, y2=s.h, user=True))
        s.add(f'<rect x="{s.x0 - 10}" y="-10" width="{s.w + 20}" height="{s.h + 20}" fill="url(#water)"/>' if top is None
              else top)

    def wall(self):
        s = self
        for near, tint, amount in ((False, "#04102c", .26), (True, "#020617", .6)):
            id_ = "near" if near else "far"
            s.defs.append(gradient(id_, stops(s.mood, s.y0, s.y0 + s.h, tint, amount), y1=0, y2=s.h, user=True))
            edge = "L".join(f"{n(wall_x(s.y0 + y, near))} {y}" for y in range(-10, s.h + 11, 10))
            s.add(path(f"M{edge}L{W + 20} {s.h + 10}L{W + 20} -10Z", f"url(#{id_})"))
        if s.y0 < 560:
            return
        for k in range(max(s.h // 90, 1)):      # soft corals rooted in the near rock
            y = (k + .75) * 82 + s.rng.uniform(-12, 12)
            if y > s.h - 28:
                break
            c = mix(s.rng.choice(coral.COLOURS), colour(s.mood, s.y0 + y), .28)
            s.add(g(s.rng.choice((coral.fan, coral.branching, coral.tubes))(s.rng, s.rng.uniform(24, 40), c),
                    f"translate({n(wall_x(s.y0 + y, True) + 6)} {n(y)}) rotate(-42)"))

    def rope(self, y0=-10, y1=None, depth=None):
        s = self
        y1 = s.h + 10 if y1 is None else y1
        s.add(f'<path d="M{ROPE} {y0}V{y1}" stroke="#eaf8ff" stroke-width="3.200" opacity=".55"/>'
              f'<path d="M{ROPE} {y0}V{y1}" stroke="#0a2a4a" stroke-width="3.200" stroke-dasharray="2 8" stroke-dashoffset="{(s.y0 + y0) % 10}" opacity=".5"/>')
        if depth is not None:
            label = f"{depth} m"
            w = width(label, 13, 10) + 24
            s.add(f'<rect x="{n(ROPE - w / 2)}" y="33" width="{n(w)}" height="29" rx="14.500" fill="{ACCENT}"/>',
                  text(label, ROPE, 54, 13, "#10233f", 11, "middle"))

    def plankton(self, count=16, top=8):
        s, night = self, self.mood == "night"
        tint = "#5ff6ff" if night else "#e8fbff"
        s.add(g("".join(
            f'<circle class="twinkle" style="animation-delay:{-s.rng.random() * 5:.1f}s" cx="{s.rng.uniform(s.x0 + 8, s.x0 + s.w - 60):.0f}" '
            f'cy="{s.rng.uniform(top, s.h - 8):.0f}" r="{s.rng.uniform(1, 2.8):.1f}"/>' for _ in range(count)),
            style=f"fill:{tint};opacity:{.85 if night else .5}"))

    def bubbles(self, x, y, count=5):
        self.add("".join(
            f'<g class="rise" style="animation-delay:{-i * 1.7 - self.rng.random():.1f}s"><circle cx="{n(x + self.rng.uniform(-14, 14))}" cy="{y}" r="{(r := self.rng.uniform(3, 7)):.1f}" '
            f'fill="#fff" fill-opacity=".14" stroke="#e9fbff" stroke-width="1.500"/></g>' for i in range(count)))

    def svg(self):
        s = self
        clip = ""
        if s.corners:
            r, a, b = 26, s.x0, s.x0 + s.w
            shape = {"top": f"M{a} {s.h}V{r}Q{a} 0 {a + r} 0H{b - r}Q{b} 0 {b} {r}V{s.h}Z",
                     "left": f"M{a} 0V{s.h - r}Q{a} {s.h} {a + r} {s.h}H{b}V0Z",
                     "right": f"M{a} 0V{s.h}H{b - r}Q{b} {s.h} {b} {s.h - r}V0Z",
                     "bottom": f"M{a} 0V{s.h - r}Q{a} {s.h} {a + r} {s.h}H{b - r}Q{b} {s.h} {b} {s.h - r}V0Z"}[s.corners]
            s.defs.append(zoo.clip("frame", shape))
            clip = ' clip-path="url(#frame)"'
        # preserveAspectRatio=none lets a slice stretch by a fraction of a pixel instead of leaving a hairline gap.
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{s.x0} 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" preserveAspectRatio="none">'
                f"<style>{CSS}</style><defs>{''.join(s.defs)}</defs><g{clip}>{''.join(s.body)}</g></svg>")


def waves(amp, y, x0=-20):
    """A wave line that repeats every 300px, so sliding it by 300 loops cleanly."""
    d = f"M{x0} {y}"
    for i in range(9):
        x = x0 + i * 150
        lift = -amp if i % 2 else amp
        d += f"C{x + 50} {n(y + lift)} {x + 100} {n(y + lift)} {x + 150} {y}"
    return d


def school(rng, count, tint, size):
    fish = path("M14 0C8 -7 -4 -7 -10 -1L-18 -7V7L-10 1C-4 7 8 7 14 0Z", tint)
    return "".join(g(g(fish, cls="bob", style=f"animation-duration:{rng.uniform(2, 4):.1f}s"),
                     f"translate({rng.uniform(-90, 90):.0f} {rng.uniform(-34, 34):.0f}) scale({size * rng.uniform(.7, 1.1):.2f})") for _ in range(count))


def surface(cfg, y0, mood, sea):
    s = Slice("surface", y0, 680, mood, corners="top")
    m, rng, wl = MOODS[mood], s.rng, WATERLINE
    night = mood == "night"
    s.defs += [gradient("sky", list(zip((0, .6, 1), m["sky"])), y1=0, y2=wl + 10, user=True),
               f'<radialGradient id="glow"><stop offset="0" stop-color="{m["glow"]}" stop-opacity=".95"/><stop offset=".25" stop-color="{m["glow"]}" stop-opacity=".4"/><stop offset="1" stop-color="{m["glow"]}" stop-opacity="0"/></radialGradient>']
    sx, sy = 520, {"dawn": 128, "day": 74, "dusk": 146, "night": 76}[mood]
    s.add(f'<rect width="{W}" height="{wl + 40}" fill="url(#sky)"/>')
    if night:
        s.add("".join(f'<circle class="{"twinkle" if i % 3 == 0 else ""}" style="animation-delay:{-i * .3:.1f}s" cx="{rng.uniform(10, 890):.0f}" cy="{rng.uniform(8, 160):.0f}" r="{rng.uniform(.7, 1.9):.1f}" fill="#fff" opacity=".85"/>' for i in range(60)))
    s.add(f'<circle cx="{sx}" cy="{sy}" r="150" fill="url(#glow)"/><circle cx="{sx}" cy="{sy}" r="34" fill="{m["sun"]}"/>')
    if night:
        s.add("".join(f'<circle cx="{sx + dx}" cy="{sy + dy}" r="{r}" fill="#c9d6f2"/>' for dx, dy, r in ((-10, -8, 7), (9, 5, 9), (-6, 14, 4))))
    else:
        cloud = "M0 0C2 -14 22 -18 30 -9C38 -26 66 -24 70 -7C84 -12 98 -6 98 0Z"
        s.add(g(g(path(cloud, "#ffffff", opacity=.7), "translate(322 78)")
                + g(path(cloud, "#ffffff", opacity=.5), "translate(610 128) scale(.8)"), cls="swim", style="animation-duration:30s"))
    # An island on the horizon
    land = m["land"]
    s.add(g(path("M-120 6C-80 -12 60 -16 130 6Z", mix(land, m["sky"][2], .35)) + "".join(
        g(zoo.palm(h, lean, land), f"translate({x} -4)") for x, h, lean in ((-52, 40, -10), (-24, 56, 12), (6, 46, -8), (34, 60, 14), (62, 38, 10)))
        + path("M-96 4C-60 -8 50 -10 104 4Z", land), f"translate(770 {wl - 3})"))

    amp = min(max(5 + sea["wave"] * 7, 7), 22)
    s.add(g(path(waves(amp * .8, wl - 5) + f"V{wl + 60}H-20Z", mix(m["water"][0], m["sky"][2], .45)), cls="wave slow"))
    s.add(g(zoo.dhoni(), f"translate(158 {wl - 2}) scale(.86)"))
    # The gradient must stay still while the wave slides, so the body of water is a rect below the crest.
    crest = path(waves(amp, wl) + f"V{wl + 40}H-20Z", m["water"][0])
    s.water(g(crest, cls="wave") + f'<rect x="-10" y="{wl + 24}" width="{W + 20}" height="{s.h}" fill="url(#water)"/>')
    s.defs.append(gradient("veil", [(0, m["water"][0], 1), (1, m["water"][0], 0)]))
    s.add(f'<rect x="-10" y="{wl + 23}" width="{W + 20}" height="46" fill="url(#veil)" opacity=".8"/>')
    s.add(g(line(waves(amp, wl), "#7dfcff" if night else "#ffffff", 4 if night else 3, opacity=.9)
            + line(waves(amp, wl + 11), "#7dfcff" if night else "#ffffff", 1.6, opacity=.4), cls="wave"))

    # Sunbeams
    s.defs.append(gradient("beam", [(0, m["glow"], m["rays"]), (1, m["glow"], 0)], y1=wl, y2=600, user=True))
    for i, (a, b) in enumerate(((-420, -330), (-250, -190), (-120, -20), (40, 90), (160, 280), (330, 390))):
        s.add(f'<path class="ray" style="animation-delay:{-i * 2.3:.1f}s" fill="url(#beam)" d="M{sx + a * .18:.0f} {wl + 16}L{sx + b * .18:.0f} {wl + 16}L{sx + b} 610L{sx + a} 610Z"/>')
    if night:   # bioluminescence
        s.add("".join(f'<circle class="twinkle" style="animation-delay:{-rng.random() * 5:.1f}s" cx="{rng.uniform(0, 900):.0f}" cy="{wl + 14 + abs(rng.gauss(0, 60)):.0f}" r="{rng.uniform(1, 3.4):.1f}" fill="#6dfbff"/>' for _ in range(80)))

    s.wall()
    s.rope(wl - 4)
    s.add(g(g(school(rng, 12, mix(m["water"][0], "#ffffff", .35), .9), "translate(0 352)"), cls="crossback", style="animation-delay:-24s;opacity:.75"))
    s.add(g(g(zoo.manta(), "translate(668 356) rotate(-38) scale(.74)"), cls="swim", style="animation-duration:13s"))

    s.defs.append(gradient("name", [(0, "#ffffff"), (.55, "#ffffff"), (1, mix(m["water"][0], "#ffffff", .35))], y1=-80, y2=26, user=True))
    size = min(150, 150 * 620 / width(cfg["name"], 150, 17))
    s.add(text(cfg["name"], LEFT + 18, 521, size, mix(m["water"][4], "#000820", .3), 17, opacity=.4),
          text(cfg["name"], LEFT + 14, 512, size, "url(#name)", 17))
    s.add(text(cfg["line"], LEFT, 616, 18, "#fff", 10), text(cfg["role"], LEFT, 650, 16, mix(m["water"][0], "#ffffff", .55), 9))
    s.bubbles(ROPE + 6, 660)
    s.plankton(20, WATERLINE + 40)

    ink = "#ffffff" if mood in ("night", "dusk") else "#0b3a55"
    s.add(text(f"{m['name']} in {cfg['sea']['place']}", 872, 42, 17, ink, 10, "end"))
    if sea["temp"] is not None:
        s.add(text(f"Water {sea['temp']:.0f}°, waves {sea['wave']:.1f} m", 872, 68, 13, ink, 9, "end"))
    s.alt = f"{cfg['line']}, {cfg['role']}. A manta ray glides under a dhoni in the Maldives."
    return s


def project(p, i, y0, mood):
    s = Slice(f"project-{i + 1}", y0, 236, mood)
    s.water(), s.wall(), s.rope(depth=p["depth"]), s.plankton()
    left = i % 2 == 0           # creature on the left, words on the right
    kind = p["creature"]
    scale = dict(tuna=.8, turtle=.6, surgeonfish=.92, whaleshark=.74, octopus=.66)[kind]
    cx, cy = (292 if left else 606), 122
    if kind == "whaleshark":
        cx += -14 if left else 14
    art = zoo.BY_NAME[kind]()
    if kind == "tuna":
        art = g(zoo.tuna(.5, "ta"), "translate(-96 -92)") + g(zoo.tuna(.42, "tb"), "translate(84 86)") + art
    face = "" if left else " scale(-1 1)"
    tilt = {"turtle": -20, "whaleshark": -5, "surgeonfish": -4}.get(kind, 0)
    if kind == "octopus":
        cy -= 6
    x = 478 if left else LEFT
    if kind == "surgeonfish":
        s.add(g(g(school(s.rng, 9, "#ffd95c", .7), "translate(0 200)"), cls="cross", style="animation-delay:-9s;opacity:.6"))
    s.add(g(g(g(art, cls="swim", style=f"animation-delay:{-i * 2}s"), f"rotate({tilt}) scale({scale})"), f"translate({cx} {cy}){face}"))
    title, body = wrap(p["title"], 312, 27, 12), wrap(p["text"], 296, 14.5)
    link = p.get("url", "")
    total = len(title) * 38 + len(body) * 27 + (32 if link else 0)
    y = (s.h - total) / 2 + 27
    for row in title:
        s.add(text(row, x, y, 27, "#fff", 12))
        y += 38
    y -= 4
    for row in body:
        s.add(text(row, x, y, 14.5, "#e4f5fb"))
        y += 27
    if link:
        host = link.split("//")[1].strip("/").removeprefix("www.")
        y += 6
        end = x + width(host, 13.5, 10) + 14
        s.add(text(host, x, y, 13.5, ACCENT, 10), line(f"M{n(end)} {n(y - 1)}l10 -10M{n(end + 2)} {n(y - 11)}h8v8", ACCENT, 2.2))
    s.bubbles(cx - 128 if left else cx + 128, 222, 3)
    s.link, s.alt = link, f"{p['title']}: {p['text']}"
    return s


def skills(cfg, y0, mood):
    k = cfg["skills"]
    per = 5
    rows = math.ceil(len(k["items"]) / per)
    s = Slice("skills", y0, 112 + rows * 214, mood)
    s.water(), s.wall(), s.rope(depth=k["depth"]), s.plankton(34)
    s.add(text(k["title"], LEFT, 62, 27, "#fff", 12))
    tints = ["#5fd8ff", "#ff7ad9", "#8f9bff", "#4ff0c0", "#ffb35c", "#ff7d7d", "#6fb4ff", "#e58bff", "#53e4f0", "#ffe066"]
    for i, name in enumerate(k["items"]):
        x, y = 184 + i % per * 137, 148 + i // per * 214 + (0 if i % 2 else 18)
        s.add(g(g(g(zoo.jellyfish(tints[i % 10], i), "scale(.94)"), cls="bob", style=f"animation-delay:{-i * 1.1:.1f}s"), f"translate({x} {y})"),
              text(name, x, y + 116, 14, "#fff", 10, "middle"))
    s.alt = f"{k['title']}: {', '.join(k['items'])}."
    return s


def award(cfg, y0, mood):
    a = cfg["award"]
    s = Slice("award", y0, 270, mood)
    s.water(), s.wall(), s.rope(depth=a["depth"]), s.plankton()
    s.defs.append(gradient("lamp", [(0, "#fff6c9", .5), (1, "#fff6c9", 0)], x1=0, y1=0, x2=1, y2=0))
    s.add(g(path("M318 122L800 -6V262L318 134Z", "url(#lamp)") + g(zoo.rov(), "translate(240 134) scale(.86)"), cls="bob"))
    y = 104
    for row in wrap(a["title"], 345, 24, 12):
        s.add(text(row, 448, y, 24, ACCENT, 12))
        y += 36
    for row in wrap(a["text"], 320, 14.5):
        s.add(text(row, 448, y, 14.5, "#fff"))
        y += 27
    s.bubbles(186, 230, 4)
    s.alt = f"{a['title']}. {a['text']}"
    return s


def sand(mood, y, k=0.0):
    """Pale sand under deep blue light."""
    return mix("#8fa2e6", colour(mood, y), .38 + k)


def reef(cfg, y0, mood, weeks, total):
    r = cfg["reef"]
    s = Slice("reef", y0, 440, mood)
    s.water(), s.wall(), s.rope(y1=372, depth=r["depth"]), s.plankton(26)
    s.defs.append(gradient("sand", [(0, sand(mood, y0 + 350)), (1, sand(mood, y0 + 440, .16))], y1=350, y2=440, user=True))
    s.add(path("M-10 362C120 338 260 352 400 362S700 384 910 340V460H-10Z", mix(sand(mood, y0 + 350, .2), "#0a1440", .2)))
    s.add(line(f"M{ROPE} 330V372M{ROPE - 24} 354C{ROPE - 20} 384 {ROPE + 20} 384 {ROPE + 24} 354M{ROPE - 13} 338H{ROPE + 13}", "#c4d3df", 7))

    top = max(max(c for _, c in weeks), 1)
    step = 590 / max(len(weeks) - 1, 1)
    plants, marks, month = [], [], None
    for i, (start, count) in enumerate(weeks):
        rng = random.Random(start.isoformat())      # the same week always grows the same coral
        x = 142 + i * step
        base = 366 + rng.uniform(-6, 10)
        h = 22 + 172 * math.sqrt(count / top)
        plants.append((h if count else 0, g(coral.grow(rng, h, coral.COLOURS[rng.randrange(7)]) if count else coral.seedling(rng), f"translate({n(x)} {n(base if count else base + 8)})")))
        if start.strftime("%b") != month:
            month = start.strftime("%b")
            if not marks or x - marks[-1][0] > 60:
                marks.append((x, month))
    s.add(*[art for _, art in sorted(plants, key=lambda p: -p[0])])
    s.add(path("M-10 386C90 372 220 390 380 384S690 376 910 388V460H-10Z", "url(#sand)"))
    s.add(*[text(name, x, 422, 13, "#f0f4ff", 10, "middle", .9) for x, name in marks])
    s.add(text(r["title"], LEFT, 62, 27, "#fff", 12),
          text("One coral for every week. Busier weeks grow taller.", LEFT, 94, 14.5, "#e4f5fb"),
          text(f"{total} contributions in the past year", LEFT, 122, 14.5, ACCENT, 10))
    s.add(g(g(school(s.rng, 10, "#ffcf5a", .8), "translate(0 206)"), cls="cross", style="animation-delay:-20s;opacity:.85"))
    s.alt = f"{r['title']}. The past weeks of GitHub contributions, drawn as a coral reef."
    return s


def contact(cfg, i, count, y0, mood):
    c = cfg["contact"][i]
    w = W // count
    corner = "bottom" if count == 1 else "left" if i == 0 else "right" if i == count - 1 else ""
    s = Slice(f"contact-{i + 1}", y0, 216, mood, x0=i * w, w=w, corners=corner)
    a, b = sand(mood, y0, .16), mix(sand(mood, y0 + 216, .2), "#0a1440", .3)
    s.defs.append(gradient("floor", [(0, a), (1, b)], y1=0, y2=s.h, user=True))
    s.add(f'<rect x="{s.x0 - 10}" y="-10" width="{w + 20}" height="{s.h + 20}" fill="url(#floor)"/>')
    for y in (26, 66, 112, 160, 198):    # ripples continue across both halves
        s.add(line("M-10 %d" % y + "".join(f"q37 {-9 if k % 2 else 9} 75 0" for k in range(13)), mix(a, "#ffffff", .5), 2.4, opacity=.28))
    x = s.x0 + w / 2
    if c["drawing"] == "bottle":
        s.add(f'<ellipse cx="{x}" cy="112" rx="126" ry="17" fill="#0a1440" opacity=".28"/>', g(zoo.bottle(), f"translate({x - 6} 82) rotate(-9)"),
              path(f"M{x - 130} 122C{x - 100} 94 {x - 70} 106 {x - 30} 114S{x + 40} 118 {x + 70} 124Z", mix(a, b, .5)))
    else:
        s.add(f'<ellipse cx="{x}" cy="118" rx="104" ry="15" fill="#0a1440" opacity=".28"/>', g(zoo.anemone(), f"translate({x} 104)"),
              g(g(zoo.clownfish(), "scale(.82)"), f"translate({x - 8} 56)", ""))
        s.body[-1] = g(s.body[-1], cls="bob", style="animation-duration:4s")
        s.add(g(zoo.anemone(170, 34, "#ff9ad5"), f"translate({x} 112)"))
    lw = width(c["title"], 18, 11)
    s.add(f'<rect x="{n(x - lw / 2 - 30)}" y="146" width="{n(lw + 60)}" height="46" rx="23" fill="{ACCENT}"/>', text(c["title"], x, 178, 18, "#10233f", 11, "middle"))
    s.link, s.alt = c["url"], c["title"]
    return s


def dive(cfg, mood, sea, weeks, total):
    """Every slice from the surface to the seafloor."""
    out, y = [], 0

    scenes = [lambda y: surface(cfg, y, mood, sea),
              *(lambda y, i=i, p=p: project(p, i, y, mood) for i, p in enumerate(cfg["projects"])),
              lambda y: skills(cfg, y, mood), lambda y: award(cfg, y, mood), lambda y: reef(cfg, y, mood, weeks, total)]
    for scene in scenes:
        out.append(scene(y))
        y += out[-1].h
    count = len(cfg["contact"])
    out += [contact(cfg, i, count, y, mood) for i in range(count)]
    return out
