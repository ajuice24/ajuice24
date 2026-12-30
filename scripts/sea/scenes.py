"""The ocean as one wide scene, with a strip of links on the sand below it.

GitHub allows one link per image, so the two contact buttons are images of their own.
Water and sand are coloured by position on the whole page, which is why the edges meet.
"""
import math
import random

from . import coral, creatures as zoo
from .draw import g, gradient, line, mix, n, path
from .letters import text, width
from .water import MOODS, WATERLINE, colour, stops

W, SCENE, STRIP = 900, 620, 84      # page width, height of the scene, height of the link strip
FLOOR = 584                         # where the sand starts
ROPE = 52                           # x of the anchor line
LEFT = 92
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
@keyframes twinkle{0%,100%{opacity:.15}50%{opacity:1}}
@keyframes ray{0%,100%{opacity:.35}50%{opacity:1}}
@keyframes rise{0%{transform:translateY(0);opacity:0}12%,80%{opacity:.8}100%{transform:translateY(-190px);opacity:0}}
@keyframes wave{to{transform:translateX(-300px)}}
@keyframes tow{to{transform:translateX(var(--loop))}}
@keyframes cross{from{transform:translateX(-260px)}to{transform:translateX(1160px)}}
@keyframes crossback{from{transform:translateX(1160px)}to{transform:translateX(-260px)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes flag{50%{transform:skewY(7deg)}}
.bob{animation:bob 7s ease-in-out infinite}.swim{animation:swim 9s ease-in-out infinite}
.tail{animation:tail 1.5s ease-in-out infinite}.fin{animation:fin 2.2s ease-in-out infinite}
.wing{animation:wing 5s ease-in-out infinite}
.paddle-a{animation:paddleA 4.6s ease-in-out infinite}.paddle-b{animation:paddleB 4.6s ease-in-out infinite}
.arm{animation:arm 6s ease-in-out infinite}.sway{animation:sway 6s ease-in-out infinite}
.breathe{animation:breathe 4s ease-in-out infinite}
.twinkle{animation:twinkle 4.5s ease-in-out infinite}
.ray{animation:ray 9s ease-in-out infinite}.rise{animation:rise 8s linear infinite}
.wave{animation:wave 11s linear infinite}.wave.slow{animation-duration:17s}
.cross{animation:cross 46s linear infinite}.crossback{animation:crossback 58s linear infinite}
.tow{animation:tow linear infinite}
.spin{animation:spin 1.6s linear infinite}.flag{animation:flag 2.4s ease-in-out infinite}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
"""


class Slice:
    def __init__(self, name, y0, h, mood, x0=0, w=W, corners=""):
        self.name, self.y0, self.h, self.mood, self.x0, self.w, self.corners = name, y0, h, mood, x0, w, corners
        self.rng = random.Random(name)
        self.defs, self.body = [], []
        self.link = self.alt = ""

    def add(self, *parts):
        self.body += parts

    def plankton(self, count, top, bottom):
        s, night = self, self.mood == "night"
        s.add(g("".join(
            f'<circle class="twinkle" style="animation-delay:{-s.rng.random() * 5:.1f}s" cx="{s.rng.uniform(8, W - 8):.0f}" '
            f'cy="{s.rng.uniform(top, bottom):.0f}" r="{s.rng.uniform(.9, 2.4):.1f}"/>' for _ in range(count)),
            style=f"fill:{'#5ff6ff' if night else '#e8fbff'};opacity:{.85 if night else .5}"))

    def bubbles(self, x, y, count=5):
        self.add("".join(
            f'<g class="rise" style="animation-delay:{-i * 1.7 - self.rng.random():.1f}s"><circle cx="{n(x + self.rng.uniform(-12, 12))}" cy="{y}" r="{self.rng.uniform(2.5, 5.5):.1f}" '
            f'fill="#fff" fill-opacity=".14" stroke="#e9fbff" stroke-width="1.400"/></g>' for i in range(count)))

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


def sand(mood, y, k=0.0):
    """Pale sand under deep blue light."""
    return mix("#8fa2e6", colour(mood, y), .38 + k)


def sky(s, sea):
    """Everything above the water, and the light falling through it."""
    m, rng, wl, night = MOODS[s.mood], s.rng, WATERLINE, s.mood == "night"
    s.defs += [gradient("sky", list(zip((0, .55, 1), m["sky"])), y1=0, y2=wl + 6, user=True),
               gradient("water", stops(s.mood, 0, s.h), y1=0, y2=s.h, user=True),
               f'<radialGradient id="glow"><stop offset="0" stop-color="{m["glow"]}" stop-opacity=".95"/><stop offset=".25" stop-color="{m["glow"]}" stop-opacity=".4"/><stop offset="1" stop-color="{m["glow"]}" stop-opacity="0"/></radialGradient>']
    sx, sy = 420, {"dawn": 62, "day": 42, "dusk": 70, "night": 42}[s.mood]
    s.add(f'<rect x="-10" y="-10" width="{W + 20}" height="{wl + 50}" fill="url(#sky)"/>')
    if night:
        s.add("".join(f'<circle class="{"twinkle" if i % 3 == 0 else ""}" style="animation-delay:{-i * .3:.1f}s" cx="{rng.uniform(10, 890):.0f}" cy="{rng.uniform(6, 80):.0f}" r="{rng.uniform(.6, 1.6):.1f}" fill="#fff" opacity=".85"/>' for i in range(46)))
    s.add(f'<circle cx="{sx}" cy="{sy}" r="120" fill="url(#glow)"/><circle cx="{sx}" cy="{sy}" r="24" fill="{m["sun"]}"/>')
    if night:
        s.add("".join(f'<circle cx="{sx + dx}" cy="{sy + dy}" r="{r}" fill="#c9d6f2"/>' for dx, dy, r in ((-7, -6, 5), (6, 4, 6), (-4, 10, 3))))
    else:
        cloud = "M0 0C2 -14 22 -18 30 -9C38 -26 66 -24 70 -7C84 -12 98 -6 98 0Z"
        s.add(g(g(path(cloud, "#ffffff", opacity=.7), "translate(236 44) scale(.8)")
                + g(path(cloud, "#ffffff", opacity=.5), "translate(322 64) scale(.5)"), cls="swim", style="animation-duration:30s"))
    land = m["land"]
    s.add(g(path("M-120 6C-80 -12 60 -16 130 6Z", mix(land, m["sky"][2], .35)) + "".join(
        g(zoo.palm(h, lean, land), f"translate({x} -4)") for x, h, lean in ((-52, 40, -10), (-24, 56, 12), (6, 46, -8), (34, 60, 14), (62, 38, 10)))
        + path("M-96 4C-60 -8 50 -10 104 4Z", land), f"translate(572 {wl - 2}) scale(.72)"))

    amp = min(max(4 + sea["wave"] * 5, 5), 15)
    foam = "#7dfcff" if night else "#ffffff"
    s.add(g(path(waves(amp * .8, wl - 4) + f"V{wl + 40}H-20Z", mix(m["water"][0], m["sky"][2], .45)), cls="wave slow"))
    s.add(g(zoo.dhoni(), f"translate(116 {wl - 1}) scale(.62)"))
    s.defs.append(gradient("veil", [(0, m["water"][0], 1), (1, m["water"][0], 0)]))
    s.add(g(path(waves(amp, wl) + f"V{wl + 30}H-20Z", m["water"][0]), cls="wave"),
          f'<rect x="-10" y="{wl + 17}" width="{W + 20}" height="{s.h}" fill="url(#water)"/>',
          f'<rect x="-10" y="{wl + 16.5}" width="{W + 20}" height="34" fill="url(#veil)" opacity=".8"/>',
          g(line(waves(amp, wl), foam, 3.4 if night else 2.6, opacity=.9) + line(waves(amp, wl + 9), foam, 1.4, opacity=.4), cls="wave"))

    s.defs.append(gradient("beam", [(0, m["glow"], m["rays"]), (1, m["glow"], 0)], y1=wl, y2=430, user=True))
    for i, (a, b) in enumerate(((-400, -310), (-230, -170), (-110, -20), (40, 90), (160, 270), (330, 420))):
        s.add(f'<path class="ray" style="animation-delay:{-i * 2.3:.1f}s" fill="url(#beam)" d="M{sx + a * .18:.0f} {wl + 12}L{sx + b * .18:.0f} {wl + 12}L{sx + b} 440L{sx + a} 440Z"/>')
    if night:   # bioluminescence
        s.add("".join(f'<circle class="twinkle" style="animation-delay:{-rng.random() * 5:.1f}s" cx="{rng.uniform(0, 900):.0f}" cy="{wl + 14 + abs(rng.gauss(0, 45)):.0f}" r="{rng.uniform(1, 3):.1f}" fill="#6dfbff"/>' for _ in range(80)))


TOWED = dict(whaleshark=(.40, 250, 196), turtle=(.33, 158, 122), tuna=(.40, 152, 178), surgeonfish=(.5, 112, 160), octopus=(.34, 184, 184))
LANES = ["#1fb6d9", "#22b58a", "#8a78f0"]


def train(group, i, y, mood):
    """An animal towing its skills, repeated so the line never ends. Every other lane swims left.
    Returns (animals, tags): all animals go behind all tags, so a fin never covers a skill."""
    scale, nose, tail = TOWED[group["animal"]]
    size, tint = 14.5, LANES[i % len(LANES)]
    front, back = nose * scale, tail * scale
    # Laid out to the left of the animal: it faces right and pulls the tags behind it.
    x, tags, rope_end = -back - 20, "", 0
    for k, name in enumerate([group["title"], *group["items"]]):
        w = width(name, size, 10) + 32
        x -= w
        fill, ink = (ACCENT, "#10233f") if k == 0 else (mix(tint, colour(mood, y), .42), "#ffffff")
        edge = "" if k == 0 else f' stroke="{mix(tint, "#ffffff", .35)}" stroke-width="1.600"'
        label = (x + 16) if i % 2 == 0 else -(x + w - 16)
        tags += f'<rect x="{n(x if i % 2 == 0 else -x - w)}" y="-18" width="{n(w)}" height="36" rx="18" fill="{fill}"{edge}/>' \
            + text(name, label, size / 2, size, ink, 10)
        rope_end = x + w / 2
        x -= 12
    loop = -x + front + 34
    facing = 1 if i % 2 == 0 else -1
    animal = g(g(zoo.BY_NAME[group["animal"]](), cls="bob", style="animation-duration:5s"), f"scale({scale * facing} {scale})")
    tags = line(f"M{n(-back * facing * .9)} 0H{n(rope_end * facing)}", "#eaf8ff", 2, opacity=.55) + tags
    start = (610, 230, 830)[i % 3]
    lo = start - loop if facing > 0 else start
    # The lane slides by exactly one train length, so draw every copy that is ever on the page.
    first, last = math.ceil(-(lo + loop) / loop), math.floor((W - lo + loop) / loop)
    style = f"--loop:{-loop:.1f}px;animation-duration:{loop / 26:.0f}s" + (";animation-direction:reverse" if facing > 0 else "")
    return [g(g("".join(g(part, f"translate({n(k * loop)} 0)") for k in range(first, last + 1)), cls="tow", style=style),
              f"translate({start} {y})") for part in (animal, tags)]


def scene(cfg, mood, sea, weeks, total):
    s = Slice("surface", 0, SCENE, mood, corners="top")
    m, night = MOODS[mood], mood == "night"
    sky(s, sea)
    s.plankton(46, WATERLINE + 36, FLOOR - 10)
    s.add(f'<path d="M{ROPE} {WATERLINE - 2}V{FLOOR - 4}" stroke="#eaf8ff" stroke-width="2.600" opacity=".5"/>')

    s.add(g(g(school(s.rng, 12, mix(m["water"][0], "#ffffff", .35), .8), "translate(0 160)"), cls="crossback", style="animation-delay:-14s;opacity:.75"))
    s.add(g(g(zoo.manta(), "translate(650 208) rotate(-52) scale(.6)"), cls="swim", style="animation-duration:13s"))
    s.defs.append(gradient("name", [(0, "#ffffff"), (.55, "#ffffff"), (1, mix(m["water"][0], "#ffffff", .35))], y1=-80, y2=26, user=True))
    size = min(106, 106 * 470 / width(cfg["name"], 106, 17))
    s.add(text(cfg["name"], LEFT + 14, 243, size, mix(m["water"][4], "#000820", .3), 17, opacity=.4),
          text(cfg["name"], LEFT + 11, 237, size, "url(#name)", 17),
          text(cfg["line"], LEFT, 304, min(15.5, 15.5 * 780 / width(cfg["line"], 15.5, 10)), "#ffffff", 10))

    ink = "#ffffff" if mood in ("night", "dusk") else "#0b3a55"
    s.add(text(f"{m['name']} in {cfg['sea']['place']}", 876, 30, 14, ink, 10, "end"))
    if sea["temp"] is not None:
        s.add(text(f"Water {sea['temp']:.0f}°, waves {sea['wave']:.1f} m", 876, 53, 11.5, ink, 9, "end"))

    lanes = cfg["skills"]
    gap = min(60, 180 / len(lanes))
    s.bubbles(ROPE + 4, 560, 4)
    trains = [train(group, i, 350 + i * gap, mood) for i, group in enumerate(lanes)]
    s.add(*[animals for animals, _ in trains], *[tags for _, tags in trains])
    s.add(*seafloor(s, cfg, weeks, total))
    skills = " ".join(f"{group['title']}: {', '.join(group['items'])}." for group in lanes)
    s.alt = f"{cfg['line']}. {skills} {cfg['award']['title']}. {cfg['award']['text']}."
    return s


def seafloor(s, cfg, weeks, total):
    mood = s.mood
    s.defs.append(gradient("sand", [(0, sand(mood, FLOOR)), (1, sand(mood, SCENE, .1))], y1=FLOOR, y2=SCENE, user=True))
    yield path(f"M-10 {FLOOR - 2}C120 {FLOOR - 16} 260 {FLOOR - 6} 400 {FLOOR - 2}S700 {FLOOR + 4} 910 {FLOOR - 20}V{SCENE + 10}H-10Z", mix(sand(mood, FLOOR, .2), "#0a1440", .2))
    yield line(f"M{ROPE} {FLOOR - 26}V{FLOOR + 2}M{ROPE - 16} {FLOOR - 10}C{ROPE - 13} {FLOOR + 10} {ROPE + 13} {FLOOR + 10} {ROPE + 16} {FLOOR - 10}M{ROPE - 9} {FLOOR - 21}H{ROPE + 9}", "#c4d3df", 5)

    top = max(max(c for _, c in weeks), 1)
    step = 390 / max(len(weeks) - 1, 1)
    plants = []
    for i, (start, count) in enumerate(weeks):
        rng = random.Random(start.isoformat())      # the same week always grows the same coral
        h = 14 + 74 * math.sqrt(count / top)
        art = coral.grow(rng, h, coral.COLOURS[rng.randrange(7)]) if count else g(coral.seedling(rng), "scale(.7)")
        plants.append((h if count else 0, g(art, f"translate({n(446 + i * step)} {n(FLOOR + rng.uniform(-3, 5))})")))
    yield from (art for _, art in sorted(plants, key=lambda p: -p[0]))

    yield g(g(g(zoo.rov(), "scale(.4)"), cls="bob"), "translate(128 540)")
    a = cfg["award"]
    yield text(a["title"], 218, 541, 13, ACCENT, 11)
    yield text(a["text"], 218, 563, 11.5, "#e4f5fb", 9)
    yield path(f"M-10 {FLOOR + 6}C90 {FLOOR - 2} 220 {FLOOR + 8} 380 {FLOOR + 5}S690 {FLOOR} 910 {FLOOR + 7}V{SCENE + 10}H-10Z", "url(#sand)")
    yield text(f"{total} contributions in the past year, one coral a week", 876, 612, 11.5, "#f4f7ff", 9, "end")


def contact(cfg, i, count, mood):
    c, w = cfg["contact"][i], W // count
    corner = "bottom" if count == 1 else "left" if i == 0 else "right" if i == count - 1 else ""
    s = Slice(f"contact-{i + 1}", SCENE, STRIP, mood, x0=i * w, w=w, corners=corner)
    a, b = sand(mood, SCENE, .1), mix(sand(mood, SCENE + STRIP, .14), "#0a1440", .25)
    s.defs.append(gradient("floor", [(0, a), (1, b)], y1=0, y2=s.h, user=True))
    s.add(f'<rect x="{s.x0 - 10}" y="-10" width="{w + 20}" height="{s.h + 20}" fill="url(#floor)"/>')
    for y in (12, 44, 74):      # ripples continue across both halves
        s.add(line(f"M-10 {y}" + "".join(f"q37 {-7 if k % 2 else 7} 75 0" for k in range(13)), mix(a, "#ffffff", .5), 2, opacity=.25))
    lw = width(c["title"], 16, 11) + 52
    left = s.x0 + (w - lw - 150) / 2
    x, y = left + 62, 42
    if c["drawing"] == "bottle":
        s.add(f'<ellipse cx="{n(x)}" cy="{y + 18}" rx="76" ry="9" fill="#0a1440" opacity=".28"/>', g(zoo.bottle(), f"translate({n(x)} {y}) rotate(-9) scale(.58)"))
    else:
        s.add(f'<ellipse cx="{n(x)}" cy="{y + 28}" rx="58" ry="8" fill="#0a1440" opacity=".28"/>', g(zoo.anemone(), f"translate({n(x)} {y + 22}) scale(.54)"),
              g(g(zoo.clownfish(), f"translate({n(x - 3)} {y - 5}) scale(.46)"), cls="bob", style="animation-duration:4s"),
              g(zoo.anemone(170, 34, "#ff9ad5"), f"translate({n(x)} {y + 26}) scale(.54)"))
    bx = left + 150
    s.add(f'<rect x="{n(bx)}" y="{y - 21}" width="{n(lw)}" height="42" rx="21" fill="{ACCENT}"/>', text(c["title"], bx + lw / 2, y + 8, 16, "#10233f", 11, "middle"))
    s.link, s.alt = c["url"], c["title"]
    return s


def dive(cfg, mood, sea, weeks, total):
    count = len(cfg["contact"])
    return [scene(cfg, mood, sea, weeks, total), *(contact(cfg, i, count, mood) for i in range(count))]
