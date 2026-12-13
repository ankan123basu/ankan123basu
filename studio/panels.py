"""The receipt, the composition label, the logo conveyor, the commit barcode and the buttons."""
import re
import sys
from datetime import date

from kit import *


def receipt():
    W, H, T = 590, 780, 16
    d = Doc(W, H, "Receipt: the journey so far",
            "Internship at Prosperr.io, B.Tech CSE at LPU with 9.04 CGPA, three hackathon wins, a buildathon project "
            "built solo in three hours. Total: one engineer.", "r")
    d.defs.append('<clipPath id="slot"><rect x="0" y="46" width="590" height="734"/></clipPath>')
    zig = "".join(f"L{550 - i * 17 - 8.5:.1f} 762L{550 - i * 17 - 17:.1f} 748" for i in range(30))
    paper = f"M40 -20H550V748{zig}Z"
    stops = [(0, -640), (5, -640), (8, -520), (10, -520), (13, -400), (15, -400), (18, -285), (20, -285),
             (23, -170), (25, -170), (29, 0), (97, 0), (100, -640)]
    d.style("@keyframes feed{" + "".join(f"{p}%{{transform:translateY({y}px)}}" for p, y in stops) + "}"
            f".feed{{animation:feed {T}s linear infinite}}")
    d.add('<g clip-path="url(#slot)"><g class="feed">', f'<path d="{paper}" fill="{ICE}"/>')
    d.add(d.text("Receipt", 70, 128, 62, "d"), d.text("for whoever hires me", 72, 160, 24, "r"))
    items = [("Internship, Prosperr.io", "now", "tax and wealth platform"),
             ("B.Tech CSE, LPU", "9.04", "CGPA"),
             ("Hackathon wins", "x3", "sleep not included"),
             ("Kaizen buildathon, solo", "3 h", "idea to working agent"),
             ("Projects on this page", "x15", "8 of them in Java")]
    for i, (a, b, c) in enumerate(items):
        y = 216 + i * 70
        d.add(d.text(a, 72, y, 29, "b"), d.text(b, 520, y, 31, "d", BLUE, "end"), d.text(c, 72, y + 25, 20, "r"))
    d.add(f'<path d="M72 552H520" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"/>')
    d.add(d.text("Total", 72, 606, 46, "d"), d.text("1 engineer", 520, 606, 46, "d", CORAL, "end"))
    d.add(d.text("No refunds. You won't want one.", 72, 642, 23, "b"), barcode("HIRE ANKAN", 72, 664, 448, 52, INK))
    d.add("</g></g>", rect(10, 14, 570, 42, BLUE, 21), rect(32, 32, 526, 8, INK, 4))
    d.save("receipt.svg")


def composition():
    W, H = 590, 780
    d = Doc(W, H, "Composition label: what the projects are made of",
            "Of 15 projects: TypeScript in 9, Java in 8, Python in 6, JavaScript in 5. Care symbols below.", "m")
    d.add(rect(20, 14, 550, 752, MINT, 6))
    stitch = "".join(f"M{40 + i * 26} 34l13 0" for i in range(20))
    d.add(f'<path d="{stitch}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    d.add(d.text("Made of", 54, 128, 62, "d"), d.text("out of the 15 projects on this page", 56, 160, 24, "r"))
    for i, (name, n, col) in enumerate([("TypeScript", 9, BLUE), ("Java", 8, CORAL), ("Python", 6, INK), ("JavaScript", 5, "#7A4DFF")]):
        y = 212 + i * 66
        d.add(d.text(name, 54, y, 29, "b"), d.text(str(n), 534, y, 31, "d", INK, "end"))
        for k in range(15):
            x = 54 + k * 32
            d.add(rect(x, y + 12, 26, 20, "#FFFFFF", 3, 'fill-opacity=".55"'))
            if k < n:
                at = 4 + (i * 9 + k) * 1.1
                d.style(f"@keyframes c{i}_{k}{{0%,{at:.1f}%{{transform:scaleY(0)}}{at + 2:.1f}%,96%{{transform:scaleY(1)}}100%{{transform:scaleY(0)}}}}"
                        f".c{i}_{k}{{transform-origin:0 {y + 32}px;animation:c{i}_{k} 12s infinite}}")
                d.add(f'<g class="c{i}_{k}">{rect(x, y + 12, 26, 20, col, 3)}</g>')
    d.add(f'<path d="M54 484H536" stroke="{INK}" stroke-width="3"/>')
    d.style("@keyframes wave{to{transform:translateX(-36px)}}.wave{animation:wave 1.6s linear infinite}")
    d.defs.append('<clipPath id="tub"><path d="M62 506H146L136 570H72Z"/></clipPath>')
    ln = f'fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
    wave = "M20 530" + "q9 -12 18 0t18 0" * 5
    care = [
        (f'<g clip-path="url(#tub)"><path class="wave" d="{wave}V580H20Z" fill="{BLUE}"/></g><path d="M58 506L72 570H136L150 506" {ln}/>',
         "Works under", "pressure"),
        (f'<path d="M326 570L364 504L402 570ZM346 512L382 572M382 512L346 572" {ln}/>', "Do not deploy", "on Fridays"),
        (f'<g transform="translate(0 108)"><rect x="66" y="504" width="70" height="66" rx="3" {ln}/>'
         f'<circle cx="101" cy="537" r="22" {ln}/><circle cx="101" cy="537" r="5" fill="{INK}"/></g>', "Dries out", "without coffee"),
        (f'<g transform="translate(0 108)"><path d="M322 568H402L390 524H350Q324 534 322 568M350 524V508H392" {ln}/></g>',
         "Irons out bugs", "on medium heat"),
    ]
    for i, (art, a, b) in enumerate(care):
        x, y = (168, 535) if i % 2 == 0 else (420, 535)
        y += 108 * (i // 2)
        d.add(art, d.text(a, x, y, 23, "b"), d.text(b, x, y + 27, 23, "b"))
    d.add(d.text("Made in India", 54, 734, 24, "r"))
    d.save("composition.svg")


def conveyor(icons):
    """Real logos on two belts. All of them are visible without waiting."""
    raw = Path(icons).read_text(encoding="utf-8")
    inner = raw[raw.index(">") + 1:raw.rindex("</svg>")]
    parts = re.split(r'(?=<g transform="translate\(\d+, ?0\)">)', inner)[1:]
    W, H, n = 1200, 330, len(parts)
    d = Doc(W, H, "Tools I use", "Java, Spring, Hibernate, Kafka, Redis, PostgreSQL, MySQL, MongoDB, Node.js, Express, "
            "FastAPI, TypeScript, JavaScript, Python, React, Next.js, Tailwind, Docker, Jenkins, GitHub Actions, "
            "Nginx, Prometheus, Grafana and Linux ride past on two conveyor belts.", "y")
    for i, p in enumerate(parts):
        p = re.sub(r'^<g transform="[^"]*">', "", p)
        p = p[:p.rindex("</g>")]
        for old in set(re.findall(r'id="([^"]+)"', p)):
            p = p.replace(f'id="{old}"', f'id="i{i}{old}"').replace(f"url(#{old})", f"url(#i{i}{old})").replace(f'"#{old}"', f'"#i{i}{old}"')
        d.defs.append(f'<g id="logo{i}">{p}</g>')
    d.defs.append('<clipPath id="yc"><rect width="1200" height="330" rx="22"/></clipPath>')
    d.add('<g clip-path="url(#yc)">', rect(0, 0, W, H, LILAC))
    half, pitch = n // 2, 112
    run = half * pitch
    d.style(f"@keyframes l{{to{{transform:translateX(-{run}px)}}}}@keyframes rr{{from{{transform:translateX(-{run}px)}}to{{transform:none}}}}"
            ".l{animation:l 36s linear infinite}.rr{animation:rr 36s linear infinite}"
            "@keyframes roll{to{transform:rotate(-360deg)}}.roll{transform-box:fill-box;transform-origin:center;animation:roll 2.2s linear infinite}.rev{animation-direction:reverse}")
    for row in range(2):
        y = 24 + row * 154
        belt = ""
        for k in range(half * 2 + 1):
            idx = row * half + k % half
            belt += f'<use href="#logo{idx}" transform="translate({k * pitch + 10} {y}) scale(.35)"/>'
        d.add(f'<g class="{"rr" if row else "l"}">{belt}</g>', rect(0, y + 94, W, 14, INK))
        wheels = "".join(f'<g class="roll{" rev" if row else ""}"><circle cx="{30 + k * 57}" cy="{y + 122}" r="12" fill="{BLUE}"/>'
                         f'<rect x="{28 + k * 57}" y="{y + 111}" width="4" height="22" fill="{ICE}"/></g>' for k in range(21))
        d.add(wheels)
    d.add("</g>")
    d.save("conveyor.svg")
    print(n, "logos")


def commits(page):
    html = Path(page).read_text(encoding="utf-8")
    days = {}
    ids = dict(re.findall(r'data-date="([\d-]+)" id="(contribution-day-component-\d+-\d+)"', html))
    ids = {v: k for k, v in ids.items()}
    for cid, n in re.findall(r'for="(contribution-day-component-\d+-\d+)"[^>]*>(No|\d+) contribution', html):
        days[ids[cid]] = 0 if n == "No" else int(n)
    days = dict(sorted(days.items()))
    first, last = min(days), max(days)
    total, active, best = sum(days.values()), sum(v > 0 for v in days.values()), max(days, key=days.get)
    print(len(days), first, last, "total", total, "active", active, "best", best, days[best])
    W, H, L, R = 1200, 372, 48, 1152
    d = Doc(W, H, f"{total} contributions in a year, printed as a barcode",
            f"One bar for each day from {first} to {last}. Thicker bars mean more contributions.", "q")
    d.add(rect(0, 0, W, H, ICE, 22), d.text("A year of work, as a barcode", L, 78, 54, "d"))
    d.add(d.text("One bar a day. The thicker the bar, the busier the day.", L, 112, 24, "r"))
    d.add(d.text(str(total), R, 84, 70, "d", BLUE, "end"), d.text("contributions", R, 112, 24, "r", INK, "end"))
    step, top, height = (R - L) / len(days), 136, 170
    bars, start = "", {}
    for i, (day, n) in enumerate(days.items()):
        x = L + i * step
        if day[:7] not in start and (day.endswith("-01") or i == 0):
            start[day[:7]] = x
        w = 0 if n == 0 else min(step * .98, .7 + n ** .6 * .62)
        if w:
            bars += f"M{x:.2f} {top}h{w:.2f}v{height}h-{w:.2f}z"
    d.add(f'<path d="{bars}" fill="{INK}"/>')
    T = 14
    keys = [k for k in start]
    for j, k in enumerate(keys):
        x = start[k]
        if j == 0 and len(keys) > 1 and start[keys[1]] - x < 60:
            continue
        at = (x - L) / (R - L) * 88 + 4
        d.style(f"@keyframes m{j}{{0%,{at:.1f}%{{fill:{INK}}}{at + .5:.1f}%,{at + 7.5:.1f}%{{fill:{CORAL}}}{at + 10:.1f}%,100%{{fill:{INK}}}}}"
                f".m{j}{{animation:m{j} {T}s linear infinite}}")
        d.add(f'<g class="m{j}" fill="{INK}">' + d.text(f"{date.fromisoformat(k + '-01'):%b}", x, 342, 27, "b", "inherit") + "</g>")
    d.style(f"@keyframes scan{{0%,4%{{transform:none}}92%,100%{{transform:translateX({R - L}px)}}}}"
            f"@keyframes on{{0%,3%{{opacity:0}}5%,91%{{opacity:1}}93%,100%{{opacity:0}}}}"
            f".scan{{animation:scan {T}s linear infinite,on {T}s linear infinite}}")
    glow = rect(L - 26, top - 12, 26, height + 24, CORAL, 0, 'opacity=".22"')
    d.add(f'<g class="scan">{glow}{rect(L - 2, top - 16, 5, height + 32, CORAL, 2)}</g>')
    d.save("commits.svg")


def buttons():
    for name, label, sub, ground, ink in [
            ("linkedin", "LinkedIn", "say hello", BLUE, ICE), ("email", "Email", "send a hard problem", CORAL, INK),
            ("leetcode", "LeetCode", "watch me practise", MINT, INK), ("codeforces", "Codeforces", "timed rounds", LILAC, INK)]:
        d = Doc(290, 110, label, f"{label}: {sub}", "b")
        d.add(f'<path d="M30 0H276a14 14 0 0 1 14 14V96a14 14 0 0 1-14 14H30L0 80V30ZM30 44a11 11 0 1 0 0 22a11 11 0 1 0 0-22Z" fill="{ground}" fill-rule="evenodd"/>')
        d.add(d.text(label, 58, 58, 42, "d", ink), d.text(sub, 59, 86, 21, "r", ink))
        d.save(f"btn-{name}.svg")


if __name__ == "__main__":
    receipt(), composition(), conveyor(sys.argv[1]), commits(sys.argv[2]), buttons()
