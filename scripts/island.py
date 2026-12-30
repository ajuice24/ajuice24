import json, math, os, random, urllib.request
from datetime import datetime, timedelta, timezone

USER = os.getenv("GH_USER", "ajuice24")
NOW = datetime.now(timezone(timedelta(hours=5)))  # Maldives time

def get(url, token=None):
    headers = {"User-Agent": "island-readme"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=20) as r:
            return json.load(r)
    except Exception as e:
        print("fetch failed:", url, e)
        return None

w = get("https://api.open-meteo.com/v1/forecast?latitude=4.1755&longitude=73.5093&current=temperature_2m,weather_code")
temp = f"{w['current']['temperature_2m']:.0f}°C" if w else "warm"
code = w["current"]["weather_code"] if w else 0
rain = code >= 51
sky_word = "rainy" if rain else "cloudy" if code >= 2 else "clear"

events = get(f"https://api.github.com/users/{USER}/events/public?per_page=100", os.getenv("GH_TOKEN")) or []
week = datetime.now(timezone.utc) - timedelta(days=7)
pushes = sum(1 for e in events if e["type"] == "PushEvent"
             and datetime.fromisoformat(e["created_at"].replace("Z", "+00:00")) > week)

h = NOW.hour + NOW.minute / 60
night = h < 5.5 or h >= 18.75
if night:               top, bottom, sea = "#050b1f", "#1b2a4a", "#0a2540"
elif h < 7.5:           top, bottom, sea = "#3b4a7a", "#f6a97a", "#1f5c78"
elif h >= 17:           top, bottom, sea = "#43286b", "#ff8c5a", "#1d4e6e"
else:                   top, bottom, sea = "#2a8fd6", "#bfe9f5", "#0e8fa8"
if rain and not night:  top, bottom = "#4a5a6a", "#9aabb5"

# sun or moon travels across the sky
t = ((h - 6) % 12) / 12
x, y = 470 + 370 * t, 165 - 115 * math.sin(math.pi * t)
orb = f'<circle cx="{x:.0f}" cy="{y:.0f}" r="24" fill="{"#e8edf7" if night else "#ffd66b"}"/>'
if night:
    orb += f'<circle cx="{x+10:.0f}" cy="{y-6:.0f}" r="21" fill="{top}"/>'

random.seed(NOW.toordinal())
stars = "".join(
    f'<circle class="star" style="animation-delay:{random.random()*3:.1f}s" cx="{random.randint(10,890)}" cy="{random.randint(8,150)}" r="1.3" fill="#fff"/>'
    for _ in range(50)) if night and not rain else ""
drops = "".join(
    f'<line class="drop" style="animation-delay:-{random.random():.2f}s" x1="{px}" y1="0" x2="{px-4}" y2="20" stroke="#dceeff" opacity=".6"/>'
    for px in range(15, 900, 28)) if rain else ""

def wave(level, height, colour, secs):
    d = f"M-200 {level}" + f" q50 -{height} 100 0 t100 0" * 7 + " V320 H-200Z"
    return (f'<path d="{d}" fill="{colour}"><animateTransform attributeName="transform" type="translate" '
            f'from="0 0" to="200 0" dur="{secs}s" repeatCount="indefinite"/></path>')

# one fish per push this week (max 12)
fish = "".join(
    f'<g transform="translate(0 {random.randint(255,300)})"><g>'
    f'<path d="M0 0 q9 -8 18 0 q-9 8 -18 0 l-7 -5 v10z" fill="{random.choice(["#ffb347","#ff7e79","#ffe66d","#9ef0e0"])}"/>'
    f'<animateTransform attributeName="transform" type="translate" from="-30 0" to="930 0" '
    f'dur="{random.randint(14,28)}s" begin="-{random.randint(0,28)}s" repeatCount="indefinite"/></g></g>'
    for _ in range(min(pushes, 12)))

reef = f"{pushes} public push{'es' if pushes != 1 else ''} this week" if pushes else "quiet reef this week"
lines = [
    ("$ whoami", "#8ff0d8"),
    ("Mohamed Ajmal Ahmed, full-stack dev", "#fff"),
    ("$ cat now.txt", "#8ff0d8"),
    ("building gov web platforms @ MindCo", "#fff"),
    ("$ island --status", "#8ff0d8"),
    (f"Malé {temp}, {sky_word} · {reef}", "#fff"),
]
text = "".join(
    f'<text class="line" style="animation-delay:{i*0.6}s" x="42" y="{54+i*24}" fill="{c}">{s}</text>'
    for i, (s, c) in enumerate(lines))

# headline, seaplane with banner, shooting stars
sky_show = (
    '<text class="title" x="450" y="-62" text-anchor="middle">AJMAL AHMED</text>'
    '<text x="450" y="-30" text-anchor="middle" fill="#fff" style="font-size:15px;letter-spacing:7px">FULL-STACK DEVELOPER · MALDIVES</text>'
    '<g><g transform="translate(0 2)">'
    '<path d="M-205 6 H-48" stroke="#fff" opacity=".7"/><rect x="-245" y="-7" width="180" height="24" rx="4" fill="#ff5d73"/>'
    '<text x="-155" y="10" text-anchor="middle" fill="#fff" style="font-size:12px">LET\'S BUILD SOMETHING</text>'
    '<path d="M-48 2 Q-20 -10 24 0 Q30 8 18 11 H-30Z M-48 2 l-6 -16 h9 l13 14Z" fill="#f4f6fb"/>'
    '<path d="M-20 -10 H14 L6 -4 H-14Z" fill="#d7263d"/><path d="M-22 18 H22 M-8 11 v7 M10 11 v7" stroke="#d7dbe6" stroke-width="3"/>'
    '</g><animateTransform attributeName="transform" type="translate" from="-60 0" to="1160 0" dur="18s" repeatCount="indefinite"/></g>'
)
if night and not rain:
    sky_show += "".join(
        f'<line class="shoot" style="animation-delay:{d}s" x1="{px}" y1="{py}" x2="{px+50}" y2="{py-22}" stroke="#fff" stroke-width="2"/>'
        for px, py, d in ((200, -90, 1), (620, -40, 4), (780, -100, 7)))

dolphins = "".join(
    f'<g transform="translate({px} 270)"><g class="leap" style="animation-delay:{d}s">'
    '<path d="M-30 6 Q-8 -20 26 -2 L36 3 L24 4 Q0 0 -22 8 L-34 16 L-31 7 L-40 2Z M-4 -10 l2 -12 l11 13Z" fill="#8fb8d8"/></g></g>'
    for px, d in ((130, 0), (185, .35), (650, 3)))

os.makedirs("dist", exist_ok=True)

# second scene: the dive
random.seed(7)
rays = "".join(f'<path class="ray" style="animation-delay:-{i}s" d="M{x0} 0 h50 L{x0-60} 340 h-110Z" fill="#8ff0d8"/>'
               for i, x0 in enumerate((180, 420, 660, 880)))
specks = "".join(f'<circle class="rise" style="animation-delay:-{random.random()*9:.1f}s" cx="{random.randint(10,890)}" cy="350" r="{random.randint(2,5)}" fill="none" stroke="#bff" opacity=".5"/>' for _ in range(30))
stack = ["TanStack", "Hono", "Next.js", "React Native", "Postgres", "Payload", "Docker"]
bubbles = "".join(
    f'<g transform="translate({80+i*123} {110 if i%2 else 185})"><g class="float" style="animation-delay:-{i*.7}s">'
    f'<circle r="52" fill="#8ff0d8" fill-opacity=".12" stroke="#8ff0d8" stroke-width="1.5"/><circle cx="-22" cy="-27" r="7" fill="#fff" opacity=".5"/>'
    f'<text y="5" text-anchor="middle" fill="#fff">{n}</text></g></g>' for i, n in enumerate(stack))
manta = ('<g><path d="M0 0 Q30 -12 45 -45 Q60 -12 100 -5 Q115 0 100 5 Q60 12 45 45 Q30 12 0 0Z M0 0 L-55 4" '
         'fill="#04101c" stroke="#04101c" stroke-width="2" opacity=".75"/>'
         '<animateTransform attributeName="transform" type="translate" from="-130 60" to="960 120" dur="20s" repeatCount="indefinite"/></g>')
dive = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 340" width="900" height="340">
<style>text{{font:bold 14px ui-monospace,Menlo,Consolas,monospace}}
.ray{{opacity:.05;animation:glow 6s ease-in-out infinite}} @keyframes glow{{50%{{opacity:.16}}}}
.rise{{animation:up 9s linear infinite}} @keyframes up{{to{{transform:translateY(-370px)}}}}
.float{{animation:f 4s ease-in-out infinite}} @keyframes f{{50%{{transform:translateY(-14px)}}}}</style>
<defs><linearGradient id="d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e7490"/><stop offset="1" stop-color="#020817"/></linearGradient>
<clipPath id="k"><rect width="900" height="340" rx="16"/></clipPath></defs>
<g clip-path="url(#k)"><rect width="900" height="340" fill="url(#d)"/>{rays}{manta}{specks}
<text x="450" y="38" text-anchor="middle" fill="#8ff0d8" style="letter-spacing:6px">DIVE INTO MY STACK</text>{bubbles}
<path d="M0 340 V300 Q150 270 300 305 T600 300 T900 290 V340Z" fill="#06111f"/>
<text x="450" y="325" text-anchor="middle" fill="#ffd66b">★ TREASURE: GOLD, MNU ROBOTICS HACKATHON 2025 ★</text></g></svg>'''
with open("dist/dive.svg", "w", encoding="utf-8") as f:
    f.write(dive)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -130 900 450" width="900" height="450">
<style>
text{{font:14px ui-monospace,Menlo,Consolas,monospace}}
.line{{opacity:0;animation:show .4s forwards}} @keyframes show{{to{{opacity:1}}}}
.title{{font:900 58px system-ui,Arial,sans-serif;letter-spacing:8px;fill:#fff;animation:neon 3s ease-in-out infinite}}
@keyframes neon{{0%,100%{{filter:drop-shadow(0 0 4px #8ff0d8)}}50%{{filter:drop-shadow(0 0 18px #8ff0d8)}}}}
.shoot{{opacity:0;animation:shoot 9s infinite}} @keyframes shoot{{3%{{opacity:1}}8%{{opacity:0;transform:translate(-160px,70px)}}}}
.leap{{opacity:0;animation:leap 7s infinite}} @keyframes leap{{0%{{opacity:1;transform:translate(-50px,10px) rotate(-40deg)}}10%{{opacity:1;transform:translate(0,-55px)}}20%{{opacity:1;transform:translate(50px,10px) rotate(45deg)}}21%,100%{{opacity:0}}}}
.star{{animation:blink 3s infinite}} @keyframes blink{{50%{{opacity:.2}}}}
.drop{{animation:fall 1s linear infinite}} @keyframes fall{{to{{transform:translateY(230px)}}}}
.boat{{animation:bob 3s ease-in-out infinite}} @keyframes bob{{50%{{transform:translateY(4px)}}}}
</style>
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>
<clipPath id="c"><rect y="-130" width="900" height="450" rx="16"/></clipPath></defs>
<g clip-path="url(#c)">
<rect y="-130" width="900" height="450" fill="url(#sky)"/>{stars}{sky_show}{orb}
<ellipse cx="760" cy="224" rx="95" ry="18" fill="#e9d29b"/>
<path d="M755 215 q14 -45 4 -82" stroke="#6b4a2b" stroke-width="7" fill="none"/>
<path d="M759 133 q-35 -20 -55 8 q28 -12 55 -8 q-18 -35 -50 -28 q32 3 50 28 q10 -38 45 -34 q-30 10 -45 34 q35 -20 55 10 q-28 -16 -55 -10z" fill="#1f7a4d"/>
{wave(222, 9, sea, 9)}
<g transform="translate(470 222)"><g class="boat">
<path d="M-48 0 Q0 24 52 -2 L60 -18 L44 -4 L-40 -2 L-52 -12Z" fill="#3a2415"/>
<path d="M0 -3 V-58 L32 -10Z" fill="#f4efe2"/></g></g>
{wave(236, 7, sea, 6)}
<rect y="250" width="900" height="70" fill="{sea}"/>{fish}{dolphins}{drops}
<rect x="24" y="24" width="360" height="172" rx="10" fill="#08121f" opacity=".82"/>{text}
<text x="884" y="310" text-anchor="end" fill="#fff" opacity=".6" style="font-size:11px">tide updated {NOW:%d %b, %H:%M} MVT</text>
</g></svg>'''

with open("dist/island.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print("wrote dist/island.svg")
