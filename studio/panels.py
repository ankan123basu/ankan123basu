"""The receipt, the composition label, the workshop machine, the crash test, the commit barcode and the buttons."""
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


LOGOS = ("java spring hibernate kafka redis postgres mysql mongodb nodejs express fastapi ts "
         "js python react nextjs tailwind docker jenkins actions nginx prometheus grafana linux").split()
BUILDS = [("DropZone", CORAL, INK, "java spring kafka redis postgres"), ("Untangle", MINT, INK, "java spring postgres react grafana"),
          ("EktaSahyog", ICE, INK, "react nodejs express mongodb tailwind"), ("Vaapsi", INK, ICE, "python fastapi java react ts"),
          ("Samjhauta", CORAL, INK, "python fastapi nextjs react ts"), ("QuantumBook", MINT, INK, "java spring mongodb react nginx")]


def workshop(icons):
    """Logos hop off their shelf, ride into the machine and come out as the project they built."""
    raw = Path(icons).read_text(encoding="utf-8")
    parts = re.split(r'(?=<g transform="translate\(\d+, ?0\)">)', raw[raw.index(">") + 1:raw.rindex("</svg>")])[1:]
    assert len(parts) == len(LOGOS)
    W, H, D = 1200, 640, 7
    T = D * len(BUILDS)
    d = Doc(W, H, "The machine: tools go in, projects come out",
            "24 logos stand on two shelves: Java, Spring, Hibernate, Kafka, Redis, PostgreSQL, MySQL, MongoDB, Node.js, Express, "
            "FastAPI, TypeScript, JavaScript, Python, React, Next.js, Tailwind, Docker, Jenkins, GitHub Actions, Nginx, Prometheus, "
            "Grafana and Linux. The ones each project uses ride a belt into a machine, and the finished project comes out in a box.", "w")
    for i, p in enumerate(parts):
        p = re.sub(r'^<g transform="[^"]*">', "", p)
        p = p[:p.rindex("</g>")]
        for old in set(re.findall(r'id="([^"]+)"', p)):
            p = p.replace(f'id="{old}"', f'id="i{i}{old}"').replace(f"url(#{old})", f"url(#i{i}{old})").replace(f'"#{old}"', f'"#i{i}{old}"')
        d.defs.append(f'<g id="logo{i}"><g transform="scale(.297)">{p}</g></g>')
    d.defs.append('<clipPath id="wc"><rect width="1200" height="640" rx="22"/></clipPath>')
    d.add('<g clip-path="url(#wc)">', rect(0, 0, W, H, LILAC))
    pc = lambda s: f"{s / T * 100:.2f}%"
    slot = lambda i: (30 + i % 12 * 97, 22 + i // 12 * 104)
    for y in (98, 202):
        d.add(rect(14, y, W - 28, 10, INK, 3))
    # shelf: a logo fades while its copy is away at work
    for i, name in enumerate(LOGOS):
        x, y = slot(i)
        away = [k * D for k, b in enumerate(BUILDS) if name in b[3].split()]
        cls = ""
        if away:
            keys = "0%{opacity:1}" + "".join(f"{pc(s + .1)}{{opacity:1}}{pc(s + .15)},{pc(s + 4.6)}{{opacity:.18}}{pc(s + 5)}{{opacity:1}}" for s in away) + "100%{opacity:1}"
            d.style(f"@keyframes s{i}{{{keys}}}.s{i}{{animation:s{i} {T}s linear infinite}}")
            cls = f' class="s{i}"'
        d.add(f'<g{cls}><use href="#logo{i}" x="{x}" y="{y}"/></g>')
    # belts move at the same speed as whatever rides on them
    BY, SPEED, OUT = 500, 230, 92
    d.style(f"@keyframes in{{to{{transform:translateX(46px)}}}}.in{{animation:in {46 / SPEED:.3f}s linear infinite}}"
            f".out{{animation:in {46 / OUT:.3f}s linear infinite}}"
            "@keyframes turn{to{transform:rotate(360deg)}}.t{transform-box:fill-box;transform-origin:center;animation:turn 1.2s linear infinite}"
            ".t2{animation-duration:2.4s}.t3{animation-direction:reverse}")
    for x0, x1, c in ((-60, 760, "in"), (880, 1260, "out")):
        teeth = "".join(f"M{x} {BY + 3}l12 14h-12l-12 -14z" for x in range(x0, x1, 46))
        d.add(rect(x0, BY, x1 - x0, 20, INK), f'<path class="{c}" d="{teeth}" fill="{BLUE}"/>')
        for x in range(x0 + 88, x1, 92):
            d.add(f'<g class="t{" t2" if c == "out" else ""}"><circle cx="{x}" cy="{BY + 37}" r="15" fill="{INK}"/>{rect(x - 2, BY + 25, 4, 24, LILAC)}</g>')
    d.add(d.text("Parts go in", 40, 606, 40, "d"), d.text("Projects come out", 1160, 606, 40, "d", INK, "end"))
    # boxes, then flying logos, both drawn before the machine so it swallows them
    for k, (name, ground, ink, uses) in enumerate(BUILDS):
        s = k * D
        t0, t1 = s + 4.4, s + 4.4 + 530 / OUT
        cut = ""
        at = lambda t: 530 * (t - t0) / (t1 - t0)
        if t1 <= T:
            cut = f"0%,{pc(t0)}{{transform:none}}{pc(t1)},100%{{transform:translateX(530px)}}"
        else:
            cut = f"0%{{transform:translateX({at(T):.0f}px)}}{pc(t1 - T)}{{transform:translateX(530px)}}{pc(t1 - T + .01)},{pc(t0)}{{transform:none}}100%{{transform:translateX({at(T):.0f}px)}}"
        d.style(f"@keyframes p{k}{{{cut}}}.p{k}{{animation:p{k} {T}s linear infinite}}")
        d.add(f'<g class="p{k}">', rect(690, BY - 116, 196, 116, ground, 6), rect(690, BY - 116, 196, 26, "#FFFFFF", 6, 'opacity=".28"'),
              rect(772, BY - 116, 32, 44, ink, 0, 'opacity=".9"'), d.text(name, 788, BY - 24, 40, "d", ink, "middle"), "</g>")
        for j, logo in enumerate(uses.split()):
            i = LOGOS.index(logo)
            (x, y), gx, gy = slot(i), 36 + j * 112, BY - 76
            up, land = s + .15 + j * .13, s + 1.15 + j * .13
            gone = land + (770 - gx) / SPEED
            d.style(f"@keyframes x{k}{j}{{0%,{pc(up)}{{transform:translateX({x}px)}}{pc(land)}{{transform:translateX({gx}px)}}{pc(gone)},100%{{transform:translateX(770px)}}}}"
                    f"@keyframes y{k}{j}{{0%,{pc(up)}{{transform:translateY({y}px);opacity:0;animation-timing-function:step-start}}"
                    f"{pc(up + .01)}{{transform:translateY({y}px);opacity:1;animation-timing-function:cubic-bezier(.2,.6,.5,1)}}"
                    f"{pc(up + .28)}{{transform:translateY({y - 20}px);opacity:1;animation-timing-function:cubic-bezier(.6,0,1,.7)}}"
                    f"{pc(land)}{{transform:translateY({gy}px);opacity:1;animation-timing-function:ease-out}}"
                    f"{pc(land + .1)}{{transform:translateY({gy - 13}px);opacity:1;animation-timing-function:ease-in}}"
                    f"{pc(land + .2)},{pc(gone)}{{transform:translateY({gy}px);opacity:1}}{pc(gone + .01)},100%{{transform:translateY({gy}px);opacity:0}}}}"
                    f".x{k}{j}{{animation:x{k}{j} {T}s linear infinite}}.y{k}{j}{{opacity:0;animation:y{k}{j} {T}s linear infinite}}")
            d.add(f'<g class="x{k}{j}"><g class="y{k}{j}"><use href="#logo{i}"/></g></g>')
    # the machine shakes while it works
    d.style(f"@keyframes shake{{0%,32%,66%,100%{{transform:none}}36%,44%,52%,60%{{transform:translate(-3px,1px) rotate(-.5deg)}}40%,48%,56%,64%{{transform:translate(3px,-2px) rotate(.5deg)}}}}"
            f".shake{{transform-origin:790px 560px;animation:shake {D}s linear infinite}}"
            f"@keyframes puff{{0%,34%{{transform:translateY(16px) scale(.2);opacity:0}}42%{{opacity:1}}72%,100%{{transform:translateY(-34px) scale(1.15);opacity:0}}}}"
            f".puff{{transform-box:fill-box;transform-origin:center;opacity:0;animation:puff {D}s ease-out infinite}}"
            f"@keyframes cup{{0%,30%{{transform:scaleY(1)}}66%{{transform:scaleY(.25)}}92%,100%{{transform:scaleY(1)}}}}"
            f".cup{{transform-origin:0 311px;animation:cup {D}s ease-in-out infinite}}")
    for x, r, w in ((852, 15, 0), (872, 20, .25), (846, 23, .5)):
        d.add(f'<circle class="puff" style="animation-delay:{w}s" cx="{x}" cy="246" r="{r}" fill="{ICE}"/>')
    d.add('<g class="shake">', rect(838, 268, 40, 60, INK, 4), rect(830, 260, 56, 14, INK, 5))
    # coffee tank
    d.add(rect(694, 236, 92, 80, ICE, 10), f'<g class="cup">{rect(700, 254, 80, 57, "#6B3A2A", 5)}</g>',
          f'<path d="M786 254h14a14 14 0 0 1 0 40h-14" fill="none" stroke="{ICE}" stroke-width="9"/>')
    d.add(rect(670, 312, 240, 240, BLUE, 16), rect(670, 312, 240, 24, INK, 12), rect(660, 546, 260, 18, INK, 6))
    d.add(rect(688, 350, 204, 62, INK, 8))
    for k, (name, *_x) in enumerate(BUILDS):
        s = k * D
        d.style(f"@keyframes n{k}{{0%,{pc(s)}{{opacity:0}}{pc(s + .02)},{pc(s + D - .02)}{{opacity:1}}{pc(s + D)},100%{{opacity:0}}}}"
                f".n{k}{{opacity:{int(k == 0)};animation:n{k} {T}s step-end infinite}}")
        d.add(f'<g class="n{k}">' + d.text(name, 790, 396, 41, "d", MINT, "middle") + "</g>")
    for cx, cy, r, c in ((744, 478, 40, "t t2"), (816, 464, 28, "t t2 t3")):
        n = 8 if r == 40 else 6
        cogs = "".join(f'<rect x="{cx - 7}" y="{cy - r - 9}" width="14" height="20" rx="3" transform="rotate({q * 360 / n} {cx} {cy})"/>' for q in range(n))
        d.add(f'<g class="{c}" fill="{MINT if r == 40 else CORAL}"><circle cx="{cx}" cy="{cy}" r="{r}"/>{cogs}<circle cx="{cx}" cy="{cy}" r="{r * .36:.0f}" fill="{BLUE}"/></g>')
    d.add(d.text("Ankan", 876, 532, 32, "d", ICE, "end"), "</g></g>")
    d.save("workshop.svg")


def crash():
    """Real results from scripts/chaos.ps1 in DropZone, 13 Dec 2026."""
    W, H, S = 1200, 600, 3
    tests = [("Kafka", "Pairs go back", "on sale"), ("Redis", "Buying stops,", "then continues"), ("Worker", "Kafka keeps", "the orders"),
             ("API server", "The others", "take over"), ("PostgreSQL", "Orders are", "written later")]
    T = S * len(tests)
    d = Doc(W, H, "Crash test: DropZone", "A crash-test weight flattens Kafka, Redis, the worker, one API server and PostgreSQL in turn, each in "
            "the middle of a test sale. Every time, exactly 1,000 of 1,000 pairs were sold.", "x")
    d.defs.append('<clipPath id="xc"><rect width="1200" height="600" rx="22"/></clipPath><clipPath id="xr"><rect x="-60" y="152" width="120" height="448"/></clipPath>')
    d.add('<g clip-path="url(#xc)">', rect(0, 0, W, H, CORAL))
    d.add(d.text("I broke DropZone five times, on purpose", 48, 76, 56, "d"),
          d.text("Each part was killed for 15 seconds in the middle of a test sale.", 49, 112, 25, "r"))
    d.add(rect(0, 142, W, 12, INK))
    pc = lambda s: f"{s / T * 100:.2f}%"
    cx = lambda i: 140 + i * 230
    GY, BH = 412, 108
    d.add(rect(0, GY, W, 188, INK))
    d.add('<path d="' + "".join(f"M{x} {GY}h22l-14 14h-22z" for x in range(-10, 1230, 44)) + f'" fill="{ICE}"/>')
    tx = ty = ""
    for i, (name, a, b) in enumerate(tests):
        s, x = i * S, cx(i)
        hit, back = s + 1.0, s + 2.9
        d.style(f"@keyframes h{i}{{0%,{pc(hit)}{{transform:none}}{pc(hit + .07)}{{transform:scale(1.16,.2)}}{pc(hit + .2)},{pc(back)}{{transform:scale(1.12,.26);animation-timing-function:cubic-bezier(.2,1.9,.4,1)}}"
                f"{pc(back + .09) if i == 4 else pc(back + .5)},100%{{transform:none}}}}.h{i}{{transform-origin:{x}px {GY}px;animation:h{i} {T}s linear infinite}}")
        d.add(f'<g class="h{i}">', rect(x - 92, GY - BH, 184, BH, BLUE, 10), rect(x - 92, GY - BH, 184, 22, INK, 10),
              f'<circle cx="{x - 74}" cy="{GY - BH + 11}" r="5" fill="{MINT}"/>', d.text(name, x, GY - 30, 38, "d", ICE, "middle"), "</g>")
        d.add(d.text(a, x, 462, 25, "b", ICE, "middle"), d.text(b, x, 490, 25, "b", ICE, "middle"))
        d.style(f"@keyframes r{i}{{0%,{pc(hit)}{{transform:none}}{pc(hit + .15)}{{transform:scale(1.22)}}{pc(hit + .5)},100%{{transform:none}}}}"
                f".r{i}{{transform-origin:{x}px 540px;animation:r{i} {T}s ease-out infinite}}")
        d.add(f'<g class="r{i}">', rect(x - 88, 514, 176, 52, MINT, 26), d.text("1,000 sold", x, 551, 35, "d", INK, "middle"), "</g>")
        tx += f"{pc(s) if i == 0 else pc(s + .55)},{pc(s + 2.2)}{{transform:translateX({x}px)}}"
        ty += (f"{pc(s)},{pc(s + .7)}{{transform:none;animation-timing-function:cubic-bezier(.6,0,1,.6)}}{pc(hit + .07)},{pc(hit + .35)}{{transform:translateY(144px);animation-timing-function:ease-in-out}}"
               f"{pc(s + 2.0)}{{transform:none}}")
    d.style(f"@keyframes tx{{{tx}100%{{transform:translateX({cx(0)}px)}}}}@keyframes ty{{{ty}100%{{transform:none}}}}"
            f".tx{{transform:translateX({cx(0)}px);animation:tx {T}s cubic-bezier(.5,0,.3,1) infinite}}.ty{{animation:ty {T}s linear infinite}}")
    r = 44
    target = (f'<circle cy="204" r="{r}" fill="{ICE}"/><path d="M0 204V{204 - r}A{r} {r} 0 0 1 {r} 204ZM0 204V{204 + r}A{r} {r} 0 0 1 -{r} 204Z" fill="{INK}"/>'
              f'<circle cy="204" r="{r}" fill="none" stroke="{INK}" stroke-width="7"/>')
    d.add('<g class="tx">', f'<g clip-path="url(#xr)"><g class="ty">{rect(-4, -60, 8, 224, INK)}{target}</g></g>', rect(-34, 136, 68, 24, INK, 6), "</g></g>")
    d.save("crash-test.svg")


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
    receipt(), composition(), workshop(sys.argv[1]), crash(), commits(sys.argv[2]), buttons()
