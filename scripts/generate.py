#!/usr/bin/env python3
"""Builds assets/signal-run.svg from your real GitHub contribution grid.
Run locally:  python scripts/generate.py     (the included workflow runs it daily)"""
import json, os, re, sys, urllib.request, datetime as dt
from pathlib import Path

USER = "hananshafay72442"
ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "contributions.json"
FALLBACK = {"repos": 8, "followers": 2}   # used only if the GitHub API is unreachable
ICONS = json.loads((ROOT / "scripts" / "icons.json").read_text())

MONO = "Consolas, 'SFMono-Regular', Menlo, 'Courier New', monospace"
SANS = "'Segoe UI', Helvetica, Arial, sans-serif"


def get(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", **(headers or {})})
    return urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")


def fetch_days():
    html = get(f"https://github.com/users/{USER}/contributions")
    tips = {m[0]: m[1] for m in re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>\s*([^<]*)', html)}
    days = []
    for tag in re.findall(r"<td[^>]*data-date=[^>]*>", html):
        d = re.search(r'data-date="([^"]+)"', tag)
        i = re.search(r'id="([^"]+)"', tag)
        l = re.search(r'data-level="(\d)"', tag)
        if not (d and l):
            continue
        t = tips.get(i.group(1), "") if i else ""
        n = re.match(r"(\d+)", t)
        days.append([d.group(1), int(l.group(1)), int(n.group(1)) if n else 0])
    days.sort()
    if not days:
        raise RuntimeError("no contribution cells found")
    return days


def load_days():
    try:
        days = fetch_days()
        CACHE.parent.mkdir(exist_ok=True)
        CACHE.write_text(json.dumps(days))
        return days
    except Exception as e:
        print("fetch failed:", e, file=sys.stderr)
        if CACHE.exists():
            return json.loads(CACHE.read_text())
        raise


def profile_numbers():
    h = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.environ.get("GITHUB_TOKEN") else {}
    try:
        d = json.loads(get(f"https://api.github.com/users/{USER}", h))
        return {"repos": d["public_repos"], "followers": d["followers"]}
    except Exception as e:
        print("api failed, using fallback:", e, file=sys.stderr)
        return FALLBACK


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def build():
    days = load_days()
    nums = profile_numbers()
    dates = [dt.date.fromisoformat(d[0]) for d in days]
    first_sun = dates[0] - dt.timedelta(days=(dates[0].weekday() + 1) % 7)
    cells = {}
    for (ds, lvl, cnt), d in zip(days, dates):
        cells[((d - first_sun).days // 7, (d.weekday() + 1) % 7)] = (lvl, cnt)
    last_w = max(w for w, _ in cells)
    weeks = list(range(max(0, last_w - 51), last_w + 1))
    total = sum(c for (w, _), (_, c) in cells.items() if w in weeks)

    # current streak (today may still be empty)
    seq = [(d, x[2]) for d, x in zip(dates, days)]
    if seq and seq[-1][1] == 0:
        seq = seq[:-1]
    streak = 0
    for _, c in reversed(seq):
        if c > 0:
            streak += 1
        else:
            break
    year = dates[-1].year

    W, H = 1200, 640
    X0, Y0, CELL, GAP = 80, 118, 17, 3
    STEP = CELL + GAP
    gw = len(weeks) * STEP - GAP
    row_y = Y0 + 3 * STEP + CELL / 2
    colors = ["#171c33", "#0f4d2a", "#17803f", "#22b455", "#4ade80"]
    grid = ""
    for ci, w in enumerate(weeks):
        for r in range(7):
            if (w, r) not in cells:
                continue
            lvl = cells[(w, r)][0]
            grid += f'<rect x="{X0+ci*STEP}" y="{Y0+r*STEP}" width="{CELL}" height="{CELL}" rx="4" fill="{colors[lvl]}"/>'
    DUR = 14

    tiles = [("LEVEL", str(year)), ("STREAK", f"{streak} DAY{'S' if streak != 1 else ''}"),
             ("REPOS", str(nums["repos"])), ("FOLLOWERS", str(nums["followers"]))]
    tw = (gw - 3 * 20) / 4
    tsvg = ""
    for i, (a, b) in enumerate(tiles):
        x = X0 + i * (tw + 20)
        tsvg += (f'<g transform="translate({x:.1f} 300)"><rect width="{tw:.1f}" height="104" rx="18" fill="#0a0f24" stroke="#26305a" stroke-width="1.5"/>'
                 f'<text x="26" y="38" font-family="{MONO}" font-size="16" letter-spacing="3" fill="#7d88b3">{a}</text>'
                 f'<text x="26" y="82" font-family="{SANS}" font-size="42" font-weight="800" fill="#ffffff">{b}</text></g>')

    def icon(k, x, y, color, s=1.2):
        return f'<path transform="translate({x} {y}) scale({s})" d="{ICONS[k]}" fill="{color}"/>'

    def fx(x, y, color):
        return (f'<rect x="{x}" y="{y}" width="26" height="26" rx="6" fill="{color}"/>'
                f'<text x="{x+13}" y="{y+19}" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="800" fill="#0a0f24">FX</text>')

    def pill(x, y, text, ics, color):
        text_w = len(text) * 10.6
        w = 22 + len(ics) * 36 + text_w + 18
        s = f'<g><rect x="{x}" y="{y}" width="{w:.0f}" height="46" rx="23" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-width="1.8"/>'
        cx = x + 20
        for k in ics:
            s += fx(cx, y + 10, color) if k == "fx" else icon(k, cx, y + 9, color)
            cx += 36
        s += f'<text x="{cx+2}" y="{y+30}" font-family="{MONO}" font-size="18" fill="#eef2ff">{esc(text)}</text></g>'
        return s, w

    rows = [("FULL-STACK WEB", [("Python · Flask", ["python", "flask"], "#ffd43b"),
                               ("React", ["react"], "#61dafb"),
                               ("MySQL", ["mysql"], "#4aa3df")]),
            ("DESKTOP APPS", [("C++ · Qt", ["cpp", "qt"], "#41cd52"),
                              ("Java · JavaFX", ["java", "fx"], "#f89820")])]
    psvg = ""
    for ri, (label, items) in enumerate(rows):
        y = 430 + ri * 62
        x = X0 + 215
        psvg += f'<text x="{X0}" y="{y+29}" font-family="{MONO}" font-size="16" letter-spacing="3" fill="#aab3d6">{label}</text>'
        for t, ics, c in items:
            s, w = pill(x, y, t, ics, c)
            psvg += s
            x += w + 16

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<linearGradient id="ac" x1="0" x2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset="1" stop-color="#a78bfa"/></linearGradient>
<radialGradient id="glow" cx=".5" cy="0" r=".7"><stop offset="0" stop-color="#22d3ee" stop-opacity=".22"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></radialGradient>
<clipPath id="card"><rect width="{W}" height="{H}" rx="30"/></clipPath>
<clipPath id="eaten"><rect x="{X0-4}" y="{Y0-6}" height="{7*STEP+8}" width="0"><animate attributeName="width" values="0;{gw+8}" dur="{DUR}s" repeatCount="indefinite"/></rect></clipPath>
</defs>
<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="#050816"/><rect width="{W}" height="260" fill="url(#glow)"/></g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="30" fill="none" stroke="#1e2748" stroke-width="2"/>
<text x="{X0}" y="76" font-family="{MONO}" font-size="24" font-weight="700" letter-spacing="5" fill="#22d3ee">SIGNAL RUN · @{USER.upper()}</text>
<text x="{X0+gw}" y="76" text-anchor="end" font-family="{MONO}" font-size="24" font-weight="700" letter-spacing="2" fill="#facc15">HI-SCORE {total:,}<animate attributeName="opacity" values="1;.55;1" dur="2.4s" repeatCount="indefinite"/></text>
{grid}
<g clip-path="url(#eaten)"><rect x="{X0-4}" y="{Y0-6}" width="{gw+8}" height="{7*STEP+8}" fill="#050816" fill-opacity=".78"/></g>
<g><animateTransform attributeName="transform" type="translate" values="{X0} {row_y};{X0+gw} {row_y}" dur="{DUR}s" repeatCount="indefinite"/>
<g stroke="#22d3ee" stroke-width="3" stroke-linecap="round" opacity=".8"><line x1="-70" y1="-9" x2="-34" y2="-9"/><line x1="-84" y1="0" x2="-34" y2="0"/><line x1="-70" y1="9" x2="-34" y2="9"/></g>
<polygon points="40,0 -6,-22 -6,22" fill="url(#ac)"/>
<circle r="21" fill="#0a0f24" stroke="url(#ac)" stroke-width="3"/>
<text y="6" text-anchor="middle" font-family="{SANS}" font-size="16" font-weight="800" fill="#fff">HS</text></g>
{tsvg}
{psvg}
<text x="{X0}" y="{H-36}" font-family="{MONO}" font-size="17" fill="#6f7aa5">a ship flies my real contribution grid and eats every busy day</text>
<text x="{X0+gw}" y="{H-36}" text-anchor="end" font-family="{SANS}" font-size="17" font-weight="600" fill="#8d97bd">github.com/{USER}</text>
</svg>'''
    (ROOT / "assets").mkdir(exist_ok=True)
    (ROOT / "assets" / "signal-run.svg").write_text(svg, encoding="utf-8")
    print(f"ok: {total} contributions, streak {streak}, {nums}")


if __name__ == "__main__":
    build()
