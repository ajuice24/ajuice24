import json, os
from datetime import datetime, timedelta, timezone

NOW = datetime.now(timezone(timedelta(hours=5)))
SKILLS = [  # name, colour, what it means
    ("React", "#48cae4", "Reusable UI components and responsive apps."),
    ("Next.js", "#adb5bd", "Websites and platforms, including CMS-driven ones."),
    ("TypeScript", "#4d7cfe", "Typed code for web apps."),
    ("Tailwind", "#2ec4b6", "Clean, responsive interfaces."),
    ("Expo", "#b388ff", "Mobile apps with React Native."),
    ("Hono", "#ff8c42", "Backends, alongside TanStack Start."),
    ("Postgres", "#5c8ad6", "Databases. Also comfortable with Laravel on top."),
    ("Payload", "#ff6b9d", "Content editors can manage. Strapi too."),
    ("Docker", "#3a9bdc", "Containers for government web platforms."),
    ("Three.js", "#8ac926", "Interactive 3D in the browser, plus Blender."),
    ("CCNA", "#ffbe0b", "Networking: VLANs, routing, ACLs."),
    ("Robotics", "#ff595e", "Hackathon gold: led mechanical design and control logic."),
]
INK = "#22223b"

def can(name, colour):
    return (f'<rect x="-42" y="-34" width="84" height="68" rx="12" fill="{colour}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M-32 -34 h64 M-32 34 h64" stroke="#fff" stroke-width="5" opacity=".7"/>'
            f'<rect x="-30" y="-25" width="8" height="50" rx="4" fill="#fff" opacity=".35"/>'
            f'<text y="5" text-anchor="middle">{name}</text>')

shelf, demo, css = "", "", ""
T = len(SKILLS) * 2.5
for i, (name, colour, desc) in enumerate(SKILLS):
    code = "ABC"[i // 4] + str(i % 4 + 1)
    x, y = 100 + (i % 4) * 140, 82 + (i // 4) * 92
    shelf += (f'<g class="item" data-i="{i}" tabindex="0" role="button" aria-label="{name}" transform="translate({x} {y})">{can(name, colour)}'
              f'<text y="50" text-anchor="middle" style="fill:#fff;font-size:11px">{code}</text></g>')
    demo += (f'<g class="auto" style="animation-delay:{i*2.5}s">'
             f'<g class="fall" style="animation-delay:{i*2.5}s;--x:{x}px;--y:{y}px">{can(name, colour)}</g>'
             f'<text x="742" y="112" text-anchor="middle" style="fill:#7CFFB2;font-size:22px">{code} {name}</text></g>')

share = 100 / len(SKILLS)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 430" width="900" height="430">
<style>
text{{font:bold 15px ui-rounded,'Trebuchet MS',Verdana,sans-serif;fill:{INK}}}
.auto{{opacity:0;animation:show {T}s steps(1) infinite}} @keyframes show{{0%{{opacity:1}}{share:.2f}%,100%{{opacity:0}}}}
.fall{{animation:fall {T}s cubic-bezier(.5,0,.8,.6) infinite;transform:translate(310px,378px)}}
@keyframes fall{{0%{{transform:translate(var(--x),var(--y))}}{share*.35:.2f}%,100%{{transform:translate(310px,378px) rotate(8deg)}}}}
</style>
<rect x="4" y="4" width="892" height="422" rx="26" fill="#ef476f" stroke="{INK}" stroke-width="6"/>
<rect x="28" y="28" width="564" height="290" rx="14" fill="#2b2d5c" stroke="{INK}" stroke-width="5"/>
<path d="M40 138 H580 M40 230 H580" stroke="#8d8fc4" stroke-width="4"/>
<rect x="28" y="336" width="564" height="76" rx="14" fill="{INK}"/>
<rect x="618" y="28" width="254" height="384" rx="16" fill="#ffd166" stroke="{INK}" stroke-width="5"/>
<text x="745" y="62" text-anchor="middle" style="font-size:24px">AJMAL'S</text>
<text x="745" y="84" text-anchor="middle">SKILL-O-MATIC</text>
<rect x="636" y="94" width="218" height="70" rx="10" fill="{INK}"/>
<text x="745" y="145" text-anchor="middle" id="screen" style="fill:#fff;font-size:12px">NOW DISPENSING</text>
<text x="745" y="220" text-anchor="middle">Full-stack developer</text>
<text x="745" y="243" text-anchor="middle">Maldives</text>
<rect x="715" y="272" width="60" height="12" rx="6" fill="{INK}"/>
<text x="745" y="320" text-anchor="middle">TAP TO ORDER</text>
<text x="745" y="392" text-anchor="middle" style="font-size:11px">restocked {NOW:%d %b %Y}</text>
{shelf}{demo}
</svg>'''

page = """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ajmal's Skill-O-Matic</title>
<style>body{margin:0;background:#fff4e0;color:#22223b;font:16px 'Trebuchet MS',Verdana,sans-serif;text-align:center}
main{max-width:900px;margin:auto;padding:12px}svg{width:100%;height:auto}.auto{display:none}.item{cursor:pointer}.item:hover,.item:focus{filter:brightness(1.15);outline:none}
.drop{animation:d .7s cubic-bezier(.5,0,.6,1.3) forwards!important}@keyframes d{from{transform:translate(var(--x),var(--y))}to{transform:translate(var(--tx),378px) rotate(8deg)}}
#info{min-height:3em;font-size:18px}a,#clear{display:inline-block;margin:6px;padding:12px 18px;border:3px solid #22223b;border-radius:12px;background:#ffd166;color:#22223b;font:bold 15px sans-serif;text-decoration:none;cursor:pointer}</style>
<main>SVG<p id="info">Tap the cans you need. Each one drops into the tray.</p><p id="order"></p>
<a id="mail" hidden>Email my order to Ajmal</a><button id="clear" hidden>Empty tray</button></main>
<script>
const skills=DATA,svg=document.querySelector('svg'),info=document.getElementById('info'),mail=document.getElementById('mail'),clear=document.getElementById('clear'),order=document.getElementById('order');
let picked=[],cans=[];
function update(){
 order.textContent=picked.length?'Your order: '+picked.join(', '):'';
 mail.hidden=clear.hidden=!picked.length;
 mail.href='mailto:ajmalpomp124@gmail.com?subject='+encodeURIComponent('Skill order')+'&body='+encodeURIComponent('Hi Ajmal, we are looking for: '+picked.join(', '));
}
function pick(el){
 const [name,,desc]=skills[el.dataset.i];
 info.textContent=name+': '+desc;document.getElementById('screen').textContent=name;
 if(picked.includes(name))return;
 const c=el.cloneNode(true),[x,y]=el.getAttribute('transform').match(/\\d+/g);
 c.removeAttribute('transform');c.removeAttribute('tabindex');c.querySelector('text:last-of-type').remove();
 c.style.cssText='--x:'+x+'px;--y:'+y+'px;--tx:'+(80+(picked.length%6)*92+(picked.length>5?30:0))+'px';
 c.setAttribute('class','drop');svg.appendChild(c);cans.push(c);picked.push(name);update();
}
document.querySelectorAll('.item').forEach(el=>{el.onclick=()=>pick(el);el.onkeydown=e=>{if(e.key==='Enter')pick(el)}});
clear.onclick=()=>{cans.forEach(c=>c.remove());cans=[];picked=[];update();info.textContent='Tray emptied.'};
</script>""".replace("DATA", json.dumps(SKILLS)).replace("SVG", svg, 1)

os.makedirs("dist", exist_ok=True)
for file, content in (("vend.svg", svg), ("index.html", page)):
    with open(f"dist/{file}", "w", encoding="utf-8") as f:
        f.write(content)
