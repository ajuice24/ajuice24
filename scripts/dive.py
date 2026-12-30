"""Paint the ocean.

    GITHUB_TOKEN=$(gh auth token) python3 scripts/dive.py            # light as it is in Malé now
    GITHUB_TOKEN=$(gh auth token) python3 scripts/dive.py --mood night

Reads ocean.yml, writes the images to dist/ and the page to README.md.
"""
import argparse
import json
import os
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone
from html import escape
from pathlib import Path

import yaml

from sea.scenes import dive
from sea.water import MOODS, mood_at

ROOT = Path(__file__).resolve().parent.parent


def fetch(url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers={"User-Agent": "ocean-readme", **(headers or {})})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def contributions(login):
    """[(first day of week, count)] for the past year, plus the total. Fails loudly:
    a failed run leaves the last good ocean online."""
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("Set GITHUB_TOKEN to read the contribution calendar.")
    query = ("query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{"
             "totalContributions weeks{contributionDays{date contributionCount}}}}}}")
    res = fetch("https://api.github.com/graphql", json.dumps({"query": query, "variables": {"login": login}}).encode(),
                {"Authorization": f"Bearer {token}"})
    if res.get("errors") or not res["data"]["user"]:
        sys.exit(f"GitHub did not return a calendar for {login}: {res.get('errors')}")
    cal = res["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = [(date.fromisoformat(w["contributionDays"][0]["date"]), sum(d["contributionCount"] for d in w["contributionDays"]))
             for w in cal["weeks"]]
    return weeks, cal["totalContributions"]


def conditions(sea):
    """Live waves and water temperature. Optional: calm water if the service is down."""
    now = datetime.now(timezone(timedelta(hours=sea["utc_offset"])))
    out = dict(hour=now.hour + now.minute / 60, wave=.8, temp=None)
    try:
        c = fetch("https://marine-api.open-meteo.com/v1/marine?latitude={latitude}&longitude={longitude}"
                  "&current=wave_height,sea_surface_temperature".format(**sea))["current"]
        out.update(wave=float(c["wave_height"]), temp=float(c["sea_surface_temperature"]))
    except (OSError, KeyError, TypeError, ValueError) as e:
        print(f"No live sea data ({e}), painting calm water.")
    return out


def readme(cfg, slices):
    base = f"https://raw.githubusercontent.com/{cfg['github']}/{cfg['github']}/ocean/"
    halves = len(cfg["contact"])
    rows = []
    for s in slices:
        size = f"{100 // halves}%" if s.name.startswith("contact") else "100%"
        # align="top" removes the text gap under each image, so the slices touch.
        img = f'<img src="{base}{s.name}.svg" width="{size}" align="top" alt="{escape(s.alt)}">'
        rows.append(f'<a href="{escape(s.link or base + s.name + ".svg")}">{img}</a>')
    split = len(rows) - halves
    body = "\n".join(rows[:split]) + "\n" + "".join(rows[split:])
    return ("<!-- Painted by scripts/dive.py. Change ocean.yml instead of this file. -->\n"
            f'<p align="center">\n{body}\n</p>\n\n'
            f'<p align="center"><sub>The light follows the time of day in {escape(cfg["sea"]["place"])}, and the waves follow the real sea. '
            'Sea data by <a href="https://open-meteo.com/">Open-Meteo</a>.</sub></p>\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mood", choices=MOODS, help="ignore the clock and use this light")
    ap.add_argument("--out", default=ROOT / "dist", type=Path)
    args = ap.parse_args()

    cfg = yaml.safe_load((ROOT / "ocean.yml").read_text("utf-8"))
    sea = conditions(cfg["sea"])
    mood = args.mood or mood_at(sea["hour"])
    weeks, total = contributions(cfg["github"])

    slices = dive(cfg, mood, sea, weeks[-cfg["reef"]["weeks"]:], total)
    args.out.mkdir(parents=True, exist_ok=True)
    for s in slices:
        (args.out / f"{s.name}.svg").write_text(s.svg(), "utf-8")
    (ROOT / "README.md").write_text(readme(cfg, slices), "utf-8")
    print(f"Painted {mood}. {len(slices)} images in {args.out}")


if __name__ == "__main__":
    main()
