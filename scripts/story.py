import json, os, urllib.request
from datetime import datetime, timedelta, timezone

USER = os.getenv("GH_USER", "ajuice24")
NOW = datetime.now(timezone(timedelta(hours=5)))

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

C = {"k":"#1a1433","s":"#f2b98b","r":"#ff4d6d","b":"#3fb8ff","w":"#ffffff","y":"#ffd23f","g":"#8a93b8","d":"#4a4e7a","t":"#2ee6a6"}

def px(rows, x, y, z):  # pixel sprite from text rows
    return "".join(f'<rect x="{x+i*z}" y="{y+j*z}" width="{z}" height="{z}" fill="{C[c]}"/>'
                   for j, row in enumerate(rows) for i, c in enumerate(row) if c in C)

top = ["..kkkk..", ".kkkkkk.", ".kssssk.", ".sskssk.", "..ssss..", ".rrrrr..", "rr.bbbb.", "..sbbbbs", "...bbbb."]
hero = ('<g class="f1">' + px(top + ["...k..k.", "..k....k", ".kk....kk"], 180, 188, 6) + '</g>'
        '<g class="f2">' + px(top + ["....kk..", "....kk..", "....kkk."], 180, 188, 6) + '</g>')

computer = px(["kkkkkkkkkk","kttttttttk","ktwwtttttk","kttttwwwtk","ktwwwttttk","kkkkkkkkkk","....gg....","..gggggg.."], 690, 196, 8)
tower = px(["....yy....","....yy....","..rrrbbb..","..rrrbbb..","tttyyyrrrr","tttyyyrrrr"], 685, 212, 8)
robot = px(["....y.....","....g.....",".gggggggg.",".gkwggkwg.",".gggggggg.",".gddddddgyy",".gggggggg.yy","..kk..kk.."], 680, 196, 8) + px([".yyy.","yywyy","yyyyy",".yyy."], 720, 130, 7)
office = px(["....krrr....","....krr.....","....k.......","dddddddddddd","dyyddyyddyyd","dddddddddddd","dyyddwwddyyd","dddddddddddd","dyyddyyddwwd","dddddddddddd","dwwddkkddyyd","dddddkkddddd"], 680, 164, 8)

months = max(1, (NOW.year - 2026) * 12 + NOW.month - 8 + 1)
n = pushes_this_week()
today = f"{n} public push{'es' if n != 1 else ''} this week" if n else "quietly shipping"

chapters = [
    ("2023 · THE SPARK", "Computer Science at", "Maldives National University", computer),
    ("2024 · THE BUILDER", "Intern, then developer", "at Loopcraft. 15+ projects", tower),
    ("2025 · THE ROBOT", "A cube-collecting robot", "wins hackathon GOLD", robot),
    ("NOW · THE QUEST", f"MindCo, month {months}", today, office),
]
W = 900
world = "".join(
    f'<g transform="translate({i*W} 0)"><rect x="290" y="62" width="350" height="100" fill="#1a1433" stroke="#fff" stroke-width="4"/>'
    f'<text x="308" y="94" fill="#ffd23f" style="font-size:22px">{t}</text><text x="308" y="124">{a}</text><text x="308" y="147">{b}</text>{art}</g>'
    for i, (t, a, b, art) in enumerate(chapters))

stars = "".join(f'<rect x="{(i*137)%900}" y="{(i*53)%130}" width="3" height="3" fill="#fff" opacity=".7"/>' for i in range(40))
def hills(y, colour, cls):
    blocks = "".join(f'<rect x="{x}" y="{y - (0, 24, 48, 24)[(x//60)%4]}" width="60" height="120" fill="{colour}"/>' for x in range(0, 1200, 60))
    return f'<g class="{cls}">{blocks}</g>'
ground = "".join(f'<rect x="{x}" y="260" width="30" height="8" fill="#2ee6a6"/><rect x="{x+10}" y="282" width="12" height="8" fill="#7a4b6a"/>' for x in range(0, 960, 30))

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 300" width="100%" shape-rendering="crispEdges">
<style>
text{{font:bold 17px ui-monospace,Menlo,Consolas,monospace;fill:#fff}}
#world{{animation:tour 24s ease-in-out infinite}}
@keyframes tour{{0%,19%{{transform:translateX(0)}}25%,44%{{transform:translateX(-900px)}}50%,69%{{transform:translateX(-1800px)}}75%,95%{{transform:translateX(-2700px)}}100%{{transform:translateX(0)}}}}
.f1,.f2{{animation:step .4s steps(1) infinite}} .f2{{animation-delay:-.2s}} @keyframes step{{50%{{opacity:0}}}}
.far{{animation:far 30s linear infinite}} .near{{animation:far 12s linear infinite}} @keyframes far{{to{{transform:translateX(-240px)}}}}
.floor{{animation:floor .4s linear infinite}} @keyframes floor{{to{{transform:translateX(-30px)}}}}
</style>
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1145"/><stop offset=".6" stop-color="#7b2d8e"/><stop offset="1" stop-color="#ff8a5c"/></linearGradient></defs>
<rect width="900" height="300" fill="url(#sky)"/>{stars}
{hills(210, "#4b2470", "far")}{hills(248, "#33195a", "near")}
<rect y="260" width="900" height="40" fill="#4a2545"/><g class="floor">{ground}</g>
<g id="world">{world}</g>{hero}
<text x="24" y="34" style="font-size:20px">THE STORY OF AJMAL</text>
</svg>"""

page = """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Story of Ajmal</title>
<style>body{margin:0;background:#1a1433;color:#fff;font:bold 15px monospace;text-align:center;touch-action:manipulation;user-select:none;-webkit-user-select:none}
main{max-width:1100px;margin:auto;padding:12px}button{font:inherit;margin:6px;padding:14px 20px;background:#ffd23f;border:0;border-bottom:4px solid #b8860b;cursor:pointer}
#world{animation:none!important}.idle .f1,.idle .f2,.idle .far,.idle .near,.idle .floor{animation-play-state:paused}.idle .f2{opacity:0}</style>
<main><div id="game" class="idle">SVG</div>
<p>Hold ← → or the buttons to walk</p>
<button data-d="-1">◀ BACK</button><button data-d="1">WALK ▶</button>
<div><button data-c="0">2023</button><button data-c="1">2024</button><button data-c="2">2025</button><button data-c="3">NOW</button></div></main>
<script>
const game=document.getElementById('game'),world=document.getElementById('world');
let x=0,dir=0,goal=null;
addEventListener('keydown',e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d){dir=d;goal=null;e.preventDefault()}});
addEventListener('keyup',()=>dir=0);
document.querySelectorAll('[data-d]').forEach(b=>{b.onpointerdown=()=>{dir=+b.dataset.d;goal=null};b.onpointerup=b.onpointerleave=b.onpointercancel=()=>dir=0});
document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>goal=b.dataset.c*900);
(function loop(){
 let d=dir;
 if(goal!==null){d=Math.sign(goal-x);if(Math.abs(goal-x)<15){x=goal;goal=null;d=0}}
 x=Math.min(2700,Math.max(0,x+d*(goal===null?7:15)));
 world.setAttribute('transform','translate('+(-x)+' 0)');
 game.classList.toggle('idle',!d);
 requestAnimationFrame(loop)
})();
</script>""".replace("SVG", svg, 1)

os.makedirs("dist", exist_ok=True)
for name, content in (("story.svg", svg.replace('width="100%"', 'width="900" height="300"')), ("index.html", page)):
    with open(f"dist/{name}", "w", encoding="utf-8") as f:
        f.write(content)
