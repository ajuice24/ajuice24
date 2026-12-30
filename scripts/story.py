import json, os, urllib.request
from datetime import datetime, timedelta, timezone

USER = os.getenv("GH_USER", "ajuice24")
NOW = datetime.now(timezone(timedelta(hours=5)))
INK, RED, PAPER = "#2b2a28", "#d9483b", "#f6efdf"

def pushes_this_week():
    req = urllib.request.Request(f"https://api.github.com/users/{USER}/events/public?per_page=100",
                                 headers={"User-Agent": "story", "Authorization": f"Bearer {os.getenv('GH_TOKEN')}"} if os.getenv("GH_TOKEN") else {"User-Agent": "story"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            events = json.load(r)
    except Exception as e:
        print("fetch failed:", e)
        return 0
    week = datetime.now(timezone.utc) - timedelta(days=7)
    return sum(e["type"] == "PushEvent" and datetime.fromisoformat(e["created_at"].replace("Z", "+00:00")) > week for e in events)

def hero(x, y):  # the little character
    return (f'<g transform="translate({x} {y})"><g class="bob"><circle cy="-52" r="14" fill="{PAPER}"/>'
            '<path d="M-13 -58 q6 -18 26 -4 q-12 -2 -26 4z" fill="#2b2a28"/>'
            '<path d="M0 -38 V-8 M0 -30 l-17 14 M0 -30 l19 8 M0 -8 l-11 24 M0 -8 l13 24"/>'
            f'<path d="M-6 -38 h13 M5 -37 q16 3 25 -4" stroke="{RED}" stroke-width="5"/></g></g>')

def chapter(i, title, line, art):
    y = 170 + i * 215
    side = 40 if i % 2 == 0 else 320
    art_x = 330 if i % 2 == 0 else 30
    return (f'<g class="page" style="animation-delay:{0.5 + i * 0.9}s">'
            f'<text x="{side}" y="{y+40}" class="small" fill="{RED}">chapter {i+1}</text>'
            f'<text x="{side}" y="{y+75}" class="head">{title}</text>'
            + "".join(f'<text x="{side}" y="{y+108+n*24}" class="body">{t}</text>' for n, t in enumerate(line))
            + f'<g transform="translate({art_x} {y})" class="ink"><g filter="url(#sketch)">{art}</g></g></g>')

desk = ('<path d="M30 130 H220 M45 130 V170 M205 130 V170 M130 128 l10 -45 h55 l-10 45z"/>'
        + hero(75, 140) + '<path d="M150 45 q0 -30 25 -30 t15 35 l-4 10 h-18z" fill="#ffd66b"/><path d="M158 70 h16"/>')
blocks = ('<rect x="125" y="125" width="50" height="40"/><rect x="180" y="125" width="50" height="40"/>'
          '<rect x="152" y="80" width="50" height="40"/><rect x="100" y="45" width="50" height="35" transform="rotate(-12 125 62)"/>'
          + hero(55, 148) + '<text x="177" y="60" class="head">15+</text>')
robot = ('<rect x="125" y="90" width="70" height="55" rx="8"/><circle cx="142" cy="155" r="11"/><circle cx="180" cy="155" r="11"/>'
         '<path d="M160 90 V70 M195 115 h20 v-12 m0 12 v12"/><circle cx="160" cy="65" r="5"/><rect x="216" y="104" width="22" height="22"/>'
         f'<circle cx="145" cy="112" r="5"/><circle cx="175" cy="112" r="5"/><circle cx="90" cy="45" r="19" fill="#ffd66b"/><path d="M80 10 l10 17 l10 -17" stroke="{RED}"/>'
         + hero(55, 148))
city = ('<path d="M10 165 H260 M100 165 V75 h55 V165 M165 165 V40 h55 V165"/>'
        '<path d="M113 92 h10 M135 92 h10 M113 115 h10 M135 115 h10 M178 58 h10 M198 58 h10 M178 85 h10 M198 85 h10 M178 112 h10 M198 112 h10"/>'
        f'<path d="M192 40 V8 l30 9 l-30 9" fill="{RED}"/>' + hero(50, 148))

months = max(1, (NOW.year - 2026) * 12 + NOW.month - 8 + 1)
n = pushes_this_week()
today = f"{n} new public push{'es' if n != 1 else ''} this week" if n else "quietly at work this week"

pages = "".join([
    chapter(0, "A curious start", ["2023. Computer Science", "at Maldives National", "University."], desk),
    chapter(1, "Learning to build", ["Intern, then developer", "at Loopcraft, block", "by block."], blocks),
    chapter(2, "The robot wins", ["2025. A cube-collecting", "robot takes gold at the", "MNU hackathon."], robot),
    chapter(3, "Bigger things", ["Graduated in 2026.", "Now building government", "platforms at MindCo."], city),
])

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 1140" width="600" height="1140">
<style>
text{{font-family:'Comic Sans MS','Chalkboard SE','Comic Neue',cursive;fill:{INK};stroke:none}}
.head{{font-size:25px;font-weight:bold}} .body{{font-size:17px}} .small{{font-size:15px;fill:{RED}}}
.ink{{fill:none;stroke:{INK};stroke-width:3;stroke-linecap:round;stroke-linejoin:round}}
.page{{opacity:0;animation:in .8s forwards}} @keyframes in{{to{{opacity:1}}}}
.bob{{animation:bob 1.6s ease-in-out infinite}} @keyframes bob{{50%{{transform:translateY(-4px)}}}}
.trail{{animation:walk 1.5s linear infinite}} @keyframes walk{{to{{stroke-dashoffset:-36}}}}
</style>
<defs><filter id="sketch" x="-5%" y="-5%" width="110%" height="110%">
<feTurbulence baseFrequency=".03" numOctaves="2" seed="1"><animate attributeName="seed" values="1;5;9" dur=".6s" calcMode="discrete" repeatCount="indefinite"/></feTurbulence>
<feDisplacementMap in="SourceGraphic" scale="3.5"/></filter></defs>
<rect width="600" height="1140" rx="14" fill="{PAPER}"/>
<rect x="14" y="14" width="572" height="1112" rx="8" class="ink" filter="url(#sketch)"/>
<text x="300" y="80" text-anchor="middle" style="font-size:40px;font-weight:bold">The Story of Ajmal</text>
<text x="300" y="115" text-anchor="middle" class="body">a developer from the Maldives</text>
<path class="trail" d="M300 140 C330 260 270 330 300 455 S270 650 300 770 S330 950 300 1035" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round" opacity=".45"/>
{pages}
<text x="300" y="1070" text-anchor="middle" class="head">to be continued...</text>
<text x="300" y="1102" text-anchor="middle" class="small">month {months} at MindCo · {today}</text>
</svg>'''

os.makedirs("dist", exist_ok=True)
with open("dist/story.svg", "w", encoding="utf-8") as f:
    f.write(svg)
