"""The animals. Each function returns SVG centred on 0,0 and facing right.

Ids are safe to repeat between files, because every scene is its own image.
"""
import math

from .draw import g, gradient, line, mix, n, path, taper


def clip(id_, d):
    return f'<clipPath id="{id_}"><path d="{d}"/></clipPath>'


def flip(d):
    """Mirror path data written only with absolute M, C, L and Z across the x axis."""
    out, y = [], False
    for tok in d.replace("M", " M ").replace("C", " C ").replace("L", " L ").replace("Z", " Z ").split():
        if tok.isalpha():
            out.append(tok)
        else:
            out.append(n(-float(tok)) if y else tok)
            y = not y
    return " ".join(out)


def surgeonfish():
    """Powder blue surgeonfish, also called a doctorfish: the hospital's fish."""
    body = "M114 8C104 -30 62 -68 2 -68C-50 -68 -88 -34 -106 -9L-106 11C-88 38 -50 68 4 68C62 68 104 38 114 8Z"
    dorsal = "M70 -50C40 -94 -40 -104 -98 -48L-90 -20C-50 -60 10 -66 70 -50Z"
    anal = "M42 54C12 96 -60 92 -96 44L-88 20C-50 60 0 64 42 54Z"
    tail = "M-98 -9C-118 -16 -140 -46 -160 -58C-148 -22 -148 22 -160 60C-140 48 -118 18 -98 11Z"
    defs = gradient("sfb", [(0, "#7fd0ff"), (.5, "#3f9df0"), (1, "#2467c4")]) + clip("sfc", body) \
        + gradient("sfd", [(0, "#ffe45c"), (1, "#f5b521")])
    return f"<defs>{defs}</defs>" + g(
        path(tail, "#eef7ff") + line("M-160 -58C-148 -22 -148 22 -160 60", "#10203f", 5)
        + line("M-104 -9C-120 -18 -140 -46 -156 -54M-104 11C-120 20 -140 48 -156 56", "#10203f", 3),
        cls="tail", style="transform-origin:-98px 0px") \
        + path(dorsal, "url(#sfd)") + line("M70 -50C40 -94 -40 -104 -98 -48", "#10203f", 3.5) \
        + path(anal, "#f4fbff") + line("M42 54C12 96 -60 92 -96 44", "#10203f", 3) \
        + path(body, "url(#sfb)") \
        + g(path("M72 -90C54 -40 52 -4 66 22C80 36 100 26 130 16V-90Z", "#111a33")
            + path("M66 22C62 44 72 60 96 60L126 14C104 30 80 36 66 22Z", "#f7fcff")
            + path("M-70 -20C-90 -12 -110 -14 -120 -12V14C-108 14 -90 14 -70 20C-80 8 -80 -8 -70 -20Z", "#ffd84a")
            + path("M-110 30C-40 60 40 58 114 20V90H-110Z", "#0d2f7a", opacity=.28)
            + path("M-70 -46C-30 -66 20 -64 50 -48C20 -56 -30 -54 -70 -46Z", "#fff", opacity=.4), "", "",
            "clip-path:url(#sfc)") \
        + g(path("M34 2C16 -8 -10 6 -18 34C6 38 28 26 34 2Z", "url(#sfd)")
            + line("M28 8C14 8 0 18 -8 28M30 12C20 16 10 24 4 31", "#c98a10", 1.6),
            cls="fin", style="transform-origin:34px 2px") \
        + '<circle cx="84" cy="-14" r="9" fill="#ffd84a"/><circle cx="85" cy="-14" r="6" fill="#05070f"/>' \
        + '<circle cx="87" cy="-16.500" r="2" fill="#fff"/>' + line("M113 8C108 12 103 13 98 12", "#111a33", 2.4)


def tuna(scale=1, id_="t"):
    body = "M152 2C122 -28 60 -44 0 -39C-60 -34 -108 -11 -142 -4L-142 4C-110 14 -60 38 0 41C60 43 122 28 152 2Z"
    defs = gradient(id_ + "b", [(0, "#10264f"), (.36, "#235a9c"), (.5, "#9cc9e2"), (.66, "#eef7fb"), (1, "#a9c4d6")]) \
        + clip(id_ + "c", body)
    fins = "".join(f'<path d="M{x} {-y}l-12 -9l-1 11Z M{x} {y}l-12 9l-1 -11Z" fill="#ffd23f"/>'
                   for x, y in ((-66, 27), (-82, 22), (-98, 16), (-113, 11)))
    art = f"<defs>{defs}</defs>" + g(
        path("M-134 0C-152 -14 -170 -52 -184 -70C-172 -32 -162 -12 -160 0C-162 12 -172 34 -184 72C-170 54 -152 16 -134 0Z", "#183a70"),
        cls="tail", style="transform-origin:-134px 0px") \
        + path("M56 -36L30 -68C20 -54 6 -46 -6 -36Z", "#1b4584") \
        + path("M-14 -36C-28 -66 -58 -96 -92 -106C-70 -80 -54 -54 -50 -30Z", "#ffd23f") \
        + path("M-14 38C-28 68 -58 98 -92 108C-70 82 -54 56 -50 32Z", "#ffd23f") + fins \
        + path(body, f"url(#{id_}b)") \
        + g(line("M150 -4C90 -18 0 -16 -142 -1", "#ffd23f", 4, opacity=.75)
            + path("M-80 -22C-20 -40 60 -40 110 -20C60 -32 -20 -32 -80 -22Z", "#fff", opacity=.22), "", "",
            f"clip-path:url(#{id_}c)") \
        + path("M74 6C44 6 4 16 -20 30C12 30 54 26 74 6Z", "#1b4584") \
        + line("M90 -24C80 -8 80 12 92 26", "#0f2850", 2, opacity=.5) + line("M150 4C142 8 134 9 126 8", "#0f2850", 2) \
        + '<circle cx="120" cy="-6" r="7" fill="#e9f6fb"/><circle cx="121" cy="-6" r="4.500" fill="#060a16"/>'
    return g(art, f"scale({scale})")


def turtle():
    shell = "M96 0C88 -46 32 -76 -28 -68C-76 -60 -114 -28 -124 0C-114 28 -76 60 -28 68C32 76 88 46 96 0Z"
    front = "M66 -42C92 -76 80 -142 26 -184C8 -196 -8 -184 6 -166C32 -130 26 -88 30 -60Z"
    rear = "M-94 -26C-120 -52 -152 -58 -164 -44C-152 -26 -126 -12 -106 -8Z"
    skin, spot = "#4e8f6d", "#24543f"
    defs = gradient("tus", [(0, "#f0b45c"), (.55, "#c07a34"), (1, "#7d4320")]) + clip("tuc", shell)

    def flipper(mirror):
        f = flip if mirror else (lambda d: d)
        s = 1 if mirror else -1
        spots = "".join(f'<ellipse cx="{x}" cy="{s * y}" rx="{r}" ry="{r * .7}" fill="{spot}"/>'
                        for x, y, r in ((56, 76, 8), (62, 98, 9), (50, 116, 8), (56, 136, 8), (38, 146, 7), (30, 166, 7), (40, 92, 6)))
        return g(path(f(front), skin) + spots + line(f("M66 -42C92 -76 80 -142 26 -184"), "#a8d8ae", 3, opacity=.7),
                 cls="paddle-b" if mirror else "paddle-a", style=f"transform-origin:50px {s * 50}px")

    centre = [(66, 24), (30, 30), (-10, 32), (-50, 30), (-88, 22)]
    lines = "M96 0L70 0"
    xs = [70, 36, -4, -44, -82, -112]
    plates = ""
    for (cx, h), a, b in zip(centre, xs, xs[1:]):
        m = (a + b) / 2
        plates += path(f"M{a} 0L{a - 7} {-h}L{b + 7} {-h}L{b} 0L{b + 7} {h}L{a - 7} {h}Z", "#7a4320", opacity=.35)
        lines += f"M{a} 0L{a - 7} {-h}H{b + 7}L{b} 0L{b + 7} {h}H{a - 7}ZM{n(m)} {-h}L{n(m * 1.12)} -74M{n(m)} {h}L{n(m * 1.12)} 74"
    return f"<defs>{defs}</defs>" + path(rear, skin) + path(flip(rear), skin) + flipper(False) + flipper(True) \
        + path("M86 -20C104 -28 138 -28 150 -8C154 0 154 4 150 10C138 28 104 28 86 20Z", skin) \
        + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .75}" fill="{spot}"/>' for x, y, r in
                  ((108, 0, 7), (124, -9, 6), (124, 9, 6), (138, 0, 5), (102, -15, 5), (102, 15, 5))) \
        + '<circle cx="135" cy="-17" r="4.500" fill="#07120d"/><circle cx="135" cy="17" r="4.500" fill="#07120d"/>' \
        + path(shell, "url(#tus)") + g(
            plates + line(lines, "#5b2d14", 3) + path("M-124 0C-114 28 -76 60 -28 68C32 76 88 46 96 0C70 30 20 50 -28 46C-70 42 -104 24 -124 0Z", "#3b1a0b", opacity=.32)
            + path("M80 -30C50 -58 0 -64 -50 -54C0 -54 44 -46 80 -30Z", "#fff", opacity=.35), "", "", "clip-path:url(#tuc)") \
        + line(shell, "#ffd894", 3.5, opacity=.8)


def whaleshark():
    """Researchers match whale shark spots with star-mapping software, so this one wears constellations."""
    body = "M214 -4C212 -30 172 -48 112 -54C30 -62 -60 -42 -150 -13L-200 -5L-200 7C-150 16 -80 38 -10 46C70 56 150 52 194 32C210 24 215 12 214 -4Z"
    defs = gradient("wsb", [(0, "#5fa6cf"), (.35, "#2d6a9d"), (.75, "#1c4777"), (1, "#173a66")]) + clip("wsc", body)
    dots, stars = "", []
    for i in range(24):
        x = 186 - i * 15.5
        top = -50 + (i - 5) ** 2 * .12 if i > 5 else -48 + (5 - i) * 3
        for j in range(4):
            y = top + 9 + j * 13 + (3 if i % 2 else -2)
            r = 2.9 - i * .055
            dots += f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}"/>'
            stars.append((x, y))
    pick = [stars[k] for k in (18, 25, 32, 41, 46, 55)]
    pick2 = [stars[k] for k in (60, 65, 74, 81)]
    constel = "".join(line("M" + "L".join(f"{n(x)} {n(y)}" for x, y in p), "#ffe9a3", 1.6, opacity=.85) for p in (pick, pick2))
    twinkle = "".join(f'<circle class="twinkle" style="animation-delay:{-i * .7:.1f}s" cx="{n(x)}" cy="{n(y)}" r="4.600" fill="#fff3c4"/>'
                      for i, (x, y) in enumerate(pick + pick2))
    return f"<defs>{defs}</defs>" + g(
        path("M-188 0C-208 -30 -232 -88 -268 -112C-262 -64 -240 -22 -226 2C-236 22 -246 44 -260 62C-230 54 -202 26 -188 7Z", "#255a8c")
        + line("M-196 -8C-216 -40 -236 -84 -262 -106", "#7fbfe0", 3, opacity=.5), cls="tail", style="transform-origin:-190px 0px") \
        + path("M-14 -48C-32 -84 -54 -100 -76 -100C-68 -78 -68 -58 -66 -38Z", "#255a8c") \
        + path("M-116 -24C-126 -40 -138 -46 -150 -46C-146 -34 -146 -26 -146 -15Z", "#255a8c") \
        + path("M-100 26C-110 40 -122 46 -134 46C-130 36 -130 26 -130 18Z", "#1c4777") \
        + path(body, "url(#wsb)") \
        + g(path("M216 14C160 30 60 34 -10 26C-80 18 -150 8 -206 3V90H216Z", "#d5edf2")
            + line("M170 -40C90 -46 -30 -36 -160 -9M196 -26C100 -32 -30 -24 -170 -5M120 6C40 6 -60 6 -180 0", "#8cc8e4", 2, opacity=.4)
            + g(dots, style="fill:#e8fbff;opacity:.8") + constel, "", "", "clip-path:url(#wsc)") + twinkle \
        + line("M112 -8C107 4 107 16 112 26M122 -8C117 4 117 16 122 26M132 -7C128 4 128 15 132 25", "#0f2c50", 2.4, opacity=.7) \
        + line("M214 4C204 9 190 11 176 10", "#0f2c50", 3) \
        + '<circle cx="172" cy="-2" r="5" fill="#06101f"/><circle cx="173.500" cy="-3.500" r="1.500" fill="#fff"/>' \
        + g(path("M92 36C70 66 24 104 -22 112C-10 82 14 52 46 42Z", "#255a8c")
            + line("M92 36C70 66 24 104 -22 112", "#7fbfe0", 2.500, opacity=.5), cls="fin", style="transform-origin:76px 38px")


ARMS = [  # back pair first, so the front arms overlap them
    [(-30, 14), (-84, 46), (-142, 34), (-170, -4), (-150, -32), (-130, -14), (-142, 0)],
    [(36, 12), (92, 40), (144, 22), (166, -20), (146, -46), (126, -28), (138, -12)],
    [(-22, 24), (-72, 84), (-134, 98), (-178, 80), (-184, 52), (-162, 50)],
    [(30, 22), (90, 74), (144, 88), (188, 60), (184, 32), (162, 38)],
    [(-12, 30), (-42, 100), (-88, 138), (-134, 142), (-148, 118), (-126, 112)],
    [(22, 30), (66, 94), (92, 134), (138, 140), (152, 114), (132, 106)],
    [(-2, 32), (-10, 106), (-24, 148), (-60, 168), (-76, 150), (-58, 142)],
    [(12, 32), (30, 98), (32, 148), (64, 170), (84, 152), (68, 140)],
]


def octopus():
    """Eight arms, one brain: the emergency coordination app."""
    base, dark, light = "#ef6a45", "#a83732", "#ffb48c"
    mantle = "M-24 14C-64 -14 -94 -66 -72 -112C-50 -156 24 -160 54 -118C80 -80 64 -22 38 12C22 30 -8 30 -24 14Z"
    defs = f'<radialGradient id="ocm" cx=".4" cy=".25" r=".85"><stop offset="0" stop-color="#ffa277"/><stop offset=".55" stop-color="{base}"/><stop offset="1" stop-color="#b43f37"/></radialGradient>' + clip("occ", mantle)
    arms = ""
    for i, p in enumerate(ARMS):
        c = mix(dark, base, i / 7)
        suckers = ""
        for k in range(1, len(p) - 1):
            for t in (0, .5):
                x, y = (p[k][q] + (p[k + 1][q] - p[k][q]) * t for q in (0, 1))
                suckers += f'<circle cx="{n(x)}" cy="{n(y + 4)}" r="{n(4.4 - k * .55)}"/>'
        arms += g(path(taper(p, 36, 3), c) + g(suckers, style=f"fill:{light};opacity:{.35 + i * .06:.2f}"),
                  cls="arm", style=f"transform-origin:{p[0][0]}px {p[0][1]}px;animation-delay:{-i * 1.3:.1f}s")
    spots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in
                    ((-40, -100, 9), (-10, -124, 7), (22, -104, 10), (-22, -76, 6), (38, -72, 7), (-54, -66, 6), (6, -86, 5), (0, -54, 6)))
    eyes = "".join(f'<circle cx="{x}" cy="-14" r="17" fill="#d9573f"/><circle cx="{x}" cy="-15" r="12" fill="#ffe9b0"/>'
                   f'<rect x="{x - 8}" y="-18" width="16" height="6" rx="3" fill="#220c14"/>'
                   for x in (-26, 34))
    return f"<defs>{defs}</defs>" + f'<ellipse cx="6" cy="18" rx="44" ry="24" fill="{mix(dark, base, .5)}"/>' + arms + g(
        path(mantle, "url(#ocm)") + g(g(spots, style="fill:#ffc49c;opacity:.5")
            + path("M60 -110C90 -70 60 0 30 30C60 0 50 -60 30 -140Z", "#7f2530", opacity=.35), "", "", "clip-path:url(#occ)")
        + line("M-62 -108C-46 -138 -8 -146 18 -136", "#ffe0c8", 5, opacity=.6) + eyes, cls="breathe", style="transform-origin:4px 20px")


def manta():
    """Seen from above, swimming up. Wingspan is about 420."""
    body = "M-36 -64C-20 -72 20 -72 36 -64C50 -20 42 52 13 96C7 106 -7 106 -13 96C-42 52 -50 -20 -36 -64Z"
    wing = "M30 -64C84 -70 156 -34 208 38C214 48 206 53 196 48C146 24 84 44 8 100L-4 0Z"
    defs = gradient("mw", [(0, "#0c2340"), (.6, "#163f66"), (1, "#2d709b")], x2=1, y2=0) \
        + gradient("mb", [(0, "#1d4d76"), (1, "#0a1d37")])
    side = path(wing, "url(#mw)") + path("M34 -50C76 -50 118 -30 150 2C110 -18 70 -20 40 -24Z", "#d9f1f7", opacity=.8) \
        + line("M30 -64C84 -70 156 -34 208 38", "#8fd0e8", 3, opacity=.6)
    lobe = "M18 -64C24 -84 26 -104 38 -116C52 -104 50 -80 38 -60Z"
    return f"<defs>{defs}</defs>" + path(taper([(0, 90), (4, 150), (-6, 210), (4, 262)], 8, 1), "#0c2340") \
        + g(g(side, cls="wing") + path(lobe, "#163f66")) + g(g(side, cls="wing") + path(lobe, "#163f66"), "scale(-1 1)") \
        + path(body, "url(#mb)") + line("M-14 -40C-18 0 -14 50 0 80M14 -40C18 0 14 50 0 80", "#4d93b8", 2, opacity=.4) \
        + '<circle cx="-40" cy="-58" r="4" fill="#030a14"/><circle cx="40" cy="-58" r="4" fill="#030a14"/>'


def jellyfish(tint, i):
    pale = mix(tint, "#ffffff", .65)
    defs = gradient(f"j{i}", [(0, pale, .95), (.6, tint, .75), (1, tint, .35)])
    halo = f'<radialGradient id="h{i}"><stop offset="0" stop-color="{tint}" stop-opacity=".5"/><stop offset="1" stop-color="{tint}" stop-opacity="0"/></radialGradient>'
    threads = "".join(line(f"M{x} 2C{x - 8} 24 {x + 9} 40 {x} 62S{x + 6} 84 {x - 2} {92 - abs(x) * .4:.0f}", tint, 1.6, opacity=.75)
                      for x in (-34, -22, 22, 34))
    arms = "".join(path(taper([(x, 0), (x - 7, 20), (x + 7, 40), (x - 4, 62), (x + 2, 78)], 11, 2, 5), pale, opacity=.55) for x in (-9, 0, 9))
    return f'<defs>{defs}{halo}</defs><circle cy="-8" r="84" fill="url(#h{i})"/>' + g(threads + arms, cls="trail") + g(
        path("M-45 2C-50 -60 50 -60 45 2C36 11 26 0 15 8C6 13 -6 13 -15 8C-26 0 -36 11 -45 2Z", f"url(#j{i})")
        + line("M-15 -14A8 8 0 1 1 -1 -14M1 -14A8 8 0 1 1 15 -14", pale, 2.600, opacity=.9)
        + line("M-32 -16C-28 -34 -14 -42 2 -42", "#fff", 3.500, opacity=.75), cls="pulse")


def rov():
    """An underwater robot carrying the gold cube."""
    defs = gradient("rf", [(0, "#ffd84a"), (1, "#f08c1e")]) + gradient("gc", [(0, "#fff2a8"), (1, "#f2b01e")]) \
        + '<radialGradient id="rd" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#d8fbff"/><stop offset=".5" stop-color="#3fa4c9"/><stop offset="1" stop-color="#0b2a4c"/></radialGradient>'
    rail = "#4d74a3"
    arm = line("M44 44L84 70L122 52", "#c9d9e6", 9) + line("M44 44L84 70L122 52", "#7f97ad", 3) \
        + '<circle cx="84" cy="70" r="7" fill="#0d1d38"/>' + line("M120 52L134 38L150 40M120 52L136 72L150 68", "#c9d9e6", 6)
    cube = path("M138 42L160 32L182 42L160 53Z", "#fff6c2") + path("M138 42L160 53V80L138 68Z", "url(#gc)") + path("M182 42L160 53V80L182 68Z", "#c97f12")
    prop = g('<ellipse rx="6" ry="19" fill="#dff3fb" opacity=".85"/><ellipse rx="19" ry="6" fill="#dff3fb" opacity=".5"/>', cls="spin")
    return f"<defs>{defs}</defs>" + path("M-84 -10H84V62H70V4H-70V62H-84Z", rail) + line("M-96 62H96", rail, 11) \
        + '<rect x="-58" y="-8" width="96" height="52" rx="12" fill="#26486f"/>' + "".join(
            f'<rect x="{x}" y="4" width="8" height="28" rx="4" fill="#33608c"/>' for x in (-46, -32, -18)) \
        + '<rect x="-98" y="-58" width="196" height="54" rx="25" fill="url(#rf)"/><rect x="-80" y="-51" width="150" height="9" rx="4.500" fill="#fff" opacity=".5"/>' \
        + path("M-98 -26C-98 -10 -84 -4 -72 -4H72C86 -4 98 -10 98 -26C80 -16 -80 -16 -98 -26Z", "#b85a0c", opacity=.45) \
        + g(f'<circle r="25" fill="{rail}"/><circle r="20" fill="#16304f"/>' + prop, "translate(-62 34)") \
        + '<circle cx="42" cy="20" r="27" fill="#0d1d38"/><circle cx="42" cy="20" r="22" fill="url(#rd)"/><circle cx="35" cy="12" r="5" fill="#fff" opacity=".85"/>' \
        + arm + cube + '<circle cx="94" cy="-6" r="10" fill="#0d1d38"/><circle cx="97" cy="-6" r="7" fill="#fffbe0"/>'


def clownfish():
    body = "M58 2C48 -24 16 -34 -14 -28C-36 -24 -52 -12 -60 -6V8C-52 14 -36 28 -14 32C16 38 48 28 58 2Z"
    defs = gradient("cfb", [(0, "#ffa03c"), (1, "#ee5a1c")]) + clip("cfc", body)
    ink = "#1c1420"
    fin = lambda d: path(d, "#ff8a2b") + line(d, ink, 3.2)
    band = lambda d: line(d, ink, 19) + line(d, "#fff", 12.500)
    return f"<defs>{defs}</defs>" + g(fin("M-56 -5C-72 -22 -88 -24 -92 -16C-88 -6 -88 8 -92 18C-86 26 -70 22 -56 7Z"),
                                     cls="tail", style="transform-origin:-56px 0px") \
        + fin("M30 -28C20 -48 0 -46 -4 -34C-14 -46 -34 -42 -38 -18Z") + fin("M8 32C0 50 -20 48 -28 28Z") \
        + path(body, "url(#cfb)") + g(band("M27 -40C19 -14 19 14 27 42") + band("M-12 -40C-2 -12 -2 14 -12 42") + band("M-50 -20C-46 -6 -46 8 -50 22"),
                                      "", "", "clip-path:url(#cfc)") + line(body, ink, 2.400, opacity=.55) \
        + g(fin("M8 6C-4 0 -18 8 -18 20C-6 26 6 20 8 6Z"), cls="fin", style="transform-origin:8px 6px") \
        + '<circle cx="41" cy="-5" r="6.500" fill="#fff"/><circle cx="42" cy="-5" r="4.400" fill="#0a0710"/><circle cx="43.500" cy="-6.500" r="1.400" fill="#fff"/>' \
        + line("M56 6C52 10 47 11 43 9", ink, 2)


def anemone(w=190, h=74, tint="#b98cff"):
    """Tentacles in two rows, tips glowing."""
    out = path(f"M{-w * .36:.0f} 14C{-w * .4:.0f} -10 {w * .4:.0f} -10 {w * .36:.0f} 14Z", mix(tint, "#200a3a", .55))
    for row, (count, k, c) in enumerate(((13, 1, mix(tint, "#24104a", .35)), (12, .74, tint))):
        for i in range(count):
            u = i / (count - 1) * 2 - 1
            x, tall = u * w * .34, h * k * (1 - .38 * u * u)
            tip = (x + u * 34, -tall)
            out += g(path(taper([(x, 8), (x + u * 8, -tall * .5), tip], 13, 9, 5), c)
                     + f'<circle cx="{n(tip[0])}" cy="{n(tip[1])}" r="6.500" fill="{mix(tint, "#ffffff", .55)}"/>',
                     cls="sway", style=f"transform-origin:{n(x)}px 8px;animation-delay:{-(i * .5 + row):.1f}s")
    return out


def bottle():
    defs = gradient("bg", [(0, "#d6fff0", .9), (.5, "#5fd0b0", .55), (1, "#1f7f74", .75)])
    glass = "M-92 -30C-100 -30 -106 -22 -106 0C-106 22 -100 30 -92 30H22C46 30 52 13 70 13H98V-13H70C52 -13 46 -30 22 -30Z"
    return f"<defs>{defs}</defs>" + '<rect x="-74" y="-17" width="92" height="34" rx="6" fill="#fff1c9"/>' \
        + path("M18 -17C30 -17 30 17 18 17C10 17 10 -17 18 -17Z", "#e0c48c") + line("M-60 -6H-4M-60 5H-16", "#b99a62", 3) \
        + '<rect x="-34" y="-17" width="10" height="34" fill="#e4524a"/>' \
        + path(glass, "url(#bg)", opacity=.62) + line(glass, "#d9fff2", 3, opacity=.85) \
        + line("M-88 -19H14", "#fff", 5, opacity=.8) + '<rect x="94" y="-11" width="26" height="22" rx="5" fill="#b98048"/><rect x="94" y="-11" width="26" height="8" rx="4" fill="#dca66c"/>'


def dhoni():
    """The Maldivian boat with its tall curved prow. Waterline at y=0."""
    hull = "M-116 -20C-70 -2 40 -2 88 -22C104 -44 110 -78 100 -112C124 -82 130 -34 108 4C84 32 -74 32 -108 8Z"
    defs = gradient("dh", [(0, "#ffffff"), (.62, "#eaf6f4"), (.64, "#17a398"), (1, "#0d6b73")])
    flag = '<rect x="-112" y="-78" width="36" height="24" rx="2" fill="#e0344a"/><rect x="-104" y="-72" width="20" height="12" fill="#0f8a4c"/>' \
        + path("M-92 -70.500A4.600 4.600 0 1 0 -92 -61.500A5.400 5.400 0 0 1 -92 -70.500Z", "#fff")
    return f"<defs>{defs}</defs>" + line("M-112 -80V-14", "#7b5636", 4) + g(flag, cls="flag", style="transform-origin:-112px -66px") \
        + line("M-62 -54V-10M-18 -54V-6M28 -54V-8", "#8a5f3a", 5) + '<rect x="-78" y="-64" width="124" height="13" rx="6" fill="#fff6e3"/><rect x="-78" y="-56" width="124" height="5" fill="#d9b98a"/>' \
        + path(hull, "url(#dh)") + line("M-116 -20C-70 -2 40 -2 88 -22C104 -44 110 -78 100 -112", "#8a5f3a", 5)


def palm(h, lean, colour):
    top = (lean, -h)
    fronds = "".join(path(taper([top, (lean + math.cos(a) * 20, -h + math.sin(a) * 18 - 6), (lean + math.cos(a) * 38, -h + math.sin(a) * 22 + 12)], 9, 1, 5), colour)
                     for a in (-2.9, -2.4, -1.9, -1.2, -.7, -.2, .25, 2.9))
    return path(taper([(0, 0), (lean * .3, -h * .5), top], 6, 3.500, 5), colour) + fronds


BY_NAME = dict(tuna=tuna, turtle=turtle, surgeonfish=surgeonfish, whaleshark=whaleshark, octopus=octopus)
