"""A rounded one-stroke alphabet drawn for this page.

GitHub will not load web fonts for images, and system fonts differ per device.
Drawing the letters as strokes makes the page look the same everywhere.
Units: baseline 0, x-height -50, cap height -74.
"""
import unicodedata

from .draw import n

BOWL = "M50 -25A25 25 0 1 0 0 -25A25 25 0 1 0 50 -25"
ROUND = "M74 -37A37 37 0 1 0 0 -37A37 37 0 1 0 74 -37"

GLYPHS = {  # character: (width, path)
    "a": (50, BOWL + "M50 -50V0"),
    "b": (50, BOWL + "M0 -78V0"),
    "c": (43, "M43 -43A25 25 0 1 0 43 -7"),
    "d": (50, BOWL + "M50 -78V0"),
    "e": (50, "M0 -25H50A25 25 0 1 0 42 -7"),
    "f": (28, "M30 -78H28A16 16 0 0 0 12 -62V0M-2 -48H27"),
    "g": (50, BOWL + "M50 -50V0A24 24 0 0 1 6 12"),
    "h": (44, "M0 -78V0M0 -28A22 22 0 0 1 44 -28V0"),
    "i": (0, "M0 -50V0M0 -73v.1"),
    "j": (6, "M6 -50V8A16 16 0 0 1 -10 24M6 -73v.1"),
    "k": (38, "M0 -78V0M36 -50L0 -20M13 -31L38 0"),
    "l": (0, "M0 -78V0"),
    "m": (76, "M0 -50V0M0 -31A19 19 0 0 1 38 -31V0M38 -31A19 19 0 0 1 76 -31V0"),
    "n": (44, "M0 -50V0M0 -28A22 22 0 0 1 44 -28V0"),
    "o": (50, BOWL),
    "p": (50, BOWL + "M0 -50V24"),
    "q": (50, BOWL + "M50 -50V24"),
    "r": (24, "M0 -50V0M0 -28A22 22 0 0 1 24 -50"),
    "s": (36, "M34 -42C28 -53 2 -54 2 -38C2 -22 36 -30 36 -13C36 4 6 3 0 -9"),
    "t": (28, "M12 -70V-14A14 14 0 0 0 28 0M-2 -48H27"),
    "u": (44, "M0 -50V-22A22 22 0 0 0 44 -22V-50M44 -50V0"),
    "v": (42, "M0 -50L21 0L42 -50"),
    "w": (68, "M0 -50L17 0L34 -46L51 0L68 -50"),
    "x": (38, "M0 -50L38 0M38 -50L0 0"),
    "y": (44, "M0 -50L22 -2M44 -50L20 10A16 16 0 0 1 4 22"),
    "z": (38, "M0 -50H37L0 0H38"),
    "A": (60, "M0 0L30 -74L60 0M11 -26H49"),
    "B": (47, "M0 -74V0H28A20 20 0 0 0 28 -40H0M28 -40A17 17 0 0 0 28 -74H0"),
    "C": (62, "M62 -64A37 37 0 1 0 62 -10"),
    "D": (57, "M0 -74V0H20A37 37 0 0 0 20 -74Z"),
    "E": (44, "M44 -74H0V0H44M0 -38H38"),
    "F": (42, "M42 -74H0V0M0 -38H36"),
    "G": (72, "M62 -64A37 37 0 1 0 74 -37H46"),
    "H": (54, "M0 -74V0M54 -74V0M0 -38H54"),
    "I": (0, "M0 -74V0"),
    "J": (36, "M36 -74V-18A18 18 0 0 1 0 -18"),
    "K": (50, "M0 -74V0M48 -74L0 -30M17 -45L50 0"),
    "L": (40, "M0 -74V0H40"),
    "M": (70, "M0 0V-74L35 -22L70 -74V0"),
    "N": (54, "M0 0V-74L54 0V-74"),
    "O": (74, ROUND),
    "P": (49, "M0 0V-74H28A21 21 0 0 1 28 -32H0"),
    "Q": (74, ROUND + "M48 -20L70 2"),
    "R": (50, "M0 0V-74H28A21 21 0 0 1 28 -32H0M26 -32L50 0"),
    "S": (52, "M49 -60C41 -80 3 -80 3 -56C3 -32 52 -44 52 -19C52 6 8 6 0 -15"),
    "T": (56, "M0 -74H56M28 -74V0"),
    "U": (54, "M0 -74V-27A27 27 0 0 0 54 -27V-74"),
    "V": (60, "M0 -74L30 0L60 -74"),
    "W": (88, "M0 -74L22 0L44 -66L66 0L88 -74"),
    "X": (52, "M0 -74L52 0M52 -74L0 0"),
    "Y": (56, "M0 -74L28 -36L56 -74M28 -36V0"),
    "Z": (52, "M0 -74H50L0 0H52"),
    "0": (48, "M0 -50A24 24 0 0 1 48 -50V-24A24 24 0 0 1 0 -24Z"),
    "1": (18, "M0 -60L18 -74V0"),
    "2": (46, "M2 -54A22 20 0 1 1 39 -39L0 0H46"),
    "3": (48, "M4 -64C12 -78 44 -78 44 -57C44 -42 30 -40 20 -40C32 -40 48 -36 48 -19C48 4 10 6 0 -12"),
    "4": (50, "M36 0V-74L0 -20H50"),
    "5": (46, "M42 -74H8L4 -42C16 -50 46 -50 46 -24C46 4 8 6 0 -12"),
    "6": (46, "M36 -74C18 -62 0 -44 0 -23A23 23 0 1 0 46 -23A23 23 0 0 0 4 -36"),
    "7": (46, "M0 -74H46L16 0"),
    "8": (46, "M23 -40A18 17 0 1 1 23 -74A18 17 0 1 1 23 -40A23 20 0 1 0 23 0A23 20 0 1 0 23 -40"),
    "9": (46, "M10 0C28 -12 46 -30 46 -51A23 23 0 1 0 0 -51A23 23 0 0 0 42 -38"),
    ".": (0, "M0 0v.1"),
    ",": (4, "M4 0L0 13"),
    ":": (0, "M0 0v.1M0 -40v.1"),
    "-": (22, "M0 -27H22"),
    "+": (36, "M0 -32H36M18 -50V-14"),
    "/": (30, "M0 8L30 -80"),
    "'": (0, "M0 -78V-64"),
    "!": (0, "M0 -74V-24M0 0v.1"),
    "?": (40, "M0 -58C4 -80 40 -80 40 -56C40 -40 20 -40 20 -22M20 0v.1"),
    "°": (18, "M18 -66A9 9 0 1 0 0 -66A9 9 0 1 0 18 -66"),
    "&": (58, "M58 0L13 -50C2 -64 14 -75 25 -75C40 -75 42 -58 27 -49C-8 -30 -4 0 24 0C42 0 52 -14 56 -32"),
    "(": (12, "M12 -84C-4 -60 -4 -14 12 10"),
    ")": (12, "M0 -84C16 -60 16 -14 0 10"),
}
ACCENTS = {"\u0301": "M{0} -66L{1} -80", "\u0300": "M{1} -66L{0} -80"}


def _layout(s, weight):
    x, out = 0, []
    for ch in unicodedata.normalize("NFD", s.replace("’", "'").replace("–", "-")):
        if ch in " \u00a0":
            x += 24
        elif ch in ACCENTS and out:
            px, (w, d) = out[-1]
            out[-1] = (px, (w, d + ACCENTS[ch].format(w / 2 - 3, w / 2 + 8)))
        elif ch in GLYPHS:
            out.append((x, GLYPHS[ch]))
            x += GLYPHS[ch][0] + weight + 10
    return out, max(x - weight - 10, 0)


def width(s, size, weight=9):
    """Width in pixels when capitals are `size` pixels tall."""
    return _layout(s, weight)[1] * size / 74


def text(s, x, y, size, fill="#fff", weight=9, anchor="start", opacity=1):
    glyphs, w = _layout(s, weight)
    k = size / 74
    x -= {"start": 0, "middle": w * k / 2, "end": w * k}[anchor]
    body = "".join(f'<path d="{d}"' + (f' transform="translate({n(gx)})"' if gx else "") + "/>" for gx, (_, d) in glyphs)
    return (f'<g transform="translate({n(x)} {n(y)}) scale({k:.4f})" fill="none" stroke="{fill}" stroke-width="{weight}" '
            f'stroke-linecap="round" stroke-linejoin="round"' + (f' opacity="{opacity}"' if opacity != 1 else "")
            + f">{body}</g>")


def wrap(s, limit, size, weight=9):
    rows = [""]
    for word in s.replace(" & ", "\u00a0&\u00a0").split(" "):     # keep "Grand & Spa" together
        trial = f"{rows[-1]} {word}".strip()
        if rows[-1] and width(trial, size, weight) > limit:
            rows.append(word)
        else:
            rows[-1] = trial
    return rows
