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
    f'<line class="drop" style="animation-delay:-{random.random():.2f}s" x1="{px}" y1="0" x2="{px-4}" y2="14" stroke="#dceeff" opacity=".6"/>'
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

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 320" width="900" height="320">
<style>
text{{font:14px ui-monospace,Menlo,Consolas,monospace}}
.line{{opacity:0;animation:show .4s forwards}} @keyframes show{{to{{opacity:1}}}}
.star{{animation:blink 3s infinite}} @keyframes blink{{50%{{opacity:.2}}}}
.drop{{animation:fall 1s linear infinite}} @keyframes fall{{to{{transform:translateY(230px)}}}}
.boat{{animation:bob 3s ease-in-out infinite}} @keyframes bob{{50%{{transform:translateY(4px)}}}}
</style>
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>
<clipPath id="c"><rect width="900" height="320" rx="16"/></clipPath></defs>
<g clip-path="url(#c)">
<rect width="900" height="320" fill="url(#sky)"/>{stars}{orb}
<ellipse cx="760" cy="224" rx="95" ry="18" fill="#e9d29b"/>
<path d="M755 215 q14 -45 4 -82" stroke="#6b4a2b" stroke-width="7" fill="none"/>
<path d="M759 133 q-35 -20 -55 8 q28 -12 55 -8 q-18 -35 -50 -28 q32 3 50 28 q10 -38 45 -34 q-30 10 -45 34 q35 -20 55 10 q-28 -16 -55 -10z" fill="#1f7a4d"/>
{wave(222, 9, sea, 9)}
<g transform="translate(470 222)"><g class="boat">
<path d="M-48 0 Q0 24 52 -2 L60 -18 L44 -4 L-40 -2 L-52 -12Z" fill="#3a2415"/>
<path d="M0 -3 V-58 L32 -10Z" fill="#f4efe2"/></g></g>
{wave(236, 7, sea, 6)}
<rect y="250" width="900" height="70" fill="{sea}"/>{fish}{drops}
<rect x="24" y="24" width="360" height="172" rx="10" fill="#08121f" opacity=".82"/>{text}
<text x="884" y="310" text-anchor="end" fill="#fff" opacity=".6" style="font-size:11px">tide updated {NOW:%d %b, %H:%M} MVT</text>
</g></svg>'''

os.makedirs("dist", exist_ok=True)
with open("dist/island.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print("wrote dist/island.svg")
