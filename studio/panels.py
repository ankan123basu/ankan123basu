"""The receipt, the composition label, the Prosperr.io panel, the workshop machine, the crash test, the commit roller coaster and the buttons."""
import math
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
    items = [("Internship, Prosperr.io", "now", "React Native, Spring Boot, AWS"),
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
         "js python react nextjs tailwind docker jenkins actions nginx prometheus grafana linux aws three").split()
BUILDS = [("Prosperr.io", BLUE, ICE, "react java spring aws"),
          ("DropZone", CORAL, INK, "java spring kafka redis postgres"), ("Untangle", MINT, INK, "java spring postgres react grafana"),
          ("EktaSahyog", ICE, INK, "react nodejs express mongodb three"), ("Vaapsi", INK, ICE, "python fastapi java react ts"),
          ("Samjhauta", CORAL, INK, "python fastapi nextjs react ts"), ("QuantumBook", MINT, INK, "java spring mongodb react nginx")]


def logos(*files):
    """The icons as defs, with ids that cannot clash."""
    parts = []
    for f in files:
        raw = Path(f).read_text(encoding="utf-8")
        parts += re.split(r'(?=<g transform="translate\(\d+, ?0\)">)', raw[raw.index(">") + 1:raw.rindex("</svg>")])[1:]
    assert len(parts) == len(LOGOS)
    out = {}
    for i, p in enumerate(parts):
        p = re.sub(r'^<g transform="[^"]*">', "", p)
        p = p[:p.rindex("</g>")]
        for old in set(re.findall(r'id="([^"]+)"', p)):
            p = p.replace(f'id="{old}"', f'id="i{i}{old}"').replace(f"url(#{old})", f"url(#i{i}{old})").replace(f'"#{old}"', f'"#i{i}{old}"')
        out[LOGOS[i]] = p
    return out


def workshop(icons):
    """Logos hop off their shelf, ride into the machine and come out as the project they built."""
    W, H, D = 1200, 640, 7
    T = D * len(BUILDS)
    d = Doc(W, H, "The machine: tools go in, projects come out",
            "26 logos stand on two shelves: Java, Spring, Hibernate, Kafka, Redis, PostgreSQL, MySQL, MongoDB, Node.js, Express, "
            "FastAPI, TypeScript, JavaScript, Python, React, Next.js, Tailwind, Docker, Jenkins, GitHub Actions, Nginx, Prometheus, "
            "Grafana, Linux, AWS and Three.js. The ones each project uses ride a belt into a machine, and the finished project comes out in a box.", "w")
    for i, p in enumerate(icons.values()):
        d.defs.append(f'<g id="logo{i}"><g transform="scale(.275)">{p}</g></g>')
    d.defs.append('<clipPath id="wc"><rect width="1200" height="640" rx="22"/></clipPath>')
    d.add('<g clip-path="url(#wc)">', rect(0, 0, W, H, LILAC))
    pc = lambda s: f"{s / T * 100:.2f}%"
    slot = lambda i: (24 + i % 13 * 90, 25 + i // 13 * 104)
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
            (x, y), gx, gy = slot(i), 36 + j * 112, BY - 70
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
    """One real test per project.

    DropZone: scripts/chaos.ps1. Untangle: ConcurrencyIntegrationTest. EktaSahyog: lowest rate in scripts/benchmark-load.js.
    Vaapsi: test_webhooks.py. Samjhauta: test_infeasible_session_escalates. QuantumBook: one million random orders from
    eight threads into OrderBook, checked share by share.
    """
    W, H, S = 1200, 600, 3
    tests = [("DropZone", "Five parts killed,", "one sale for each", "1,000 of 1,000 sold"),
             ("Untangle", "One ticket sent 20", "times at once", "1 ticket made"),
             ("EktaSahyog", "50 connections,", "nonstop requests", "1,492 a second"),
             ("Vaapsi", "Same payment", "alert sent twice", "Second ignored"),
             ("Samjhauta", "Two people with", "no common ground", "No fake deal"),
             ("QuantumBook", "1,000,000 random", "orders, 8 threads", "0 shares lost")]
    T = S * len(tests)
    d = Doc(W, H, "Crash test: all six projects", "A crash-test weight flattens each project in turn. " + " ".join(f"{n}: {a} {b}: {r}." for n, a, b, r in tests), "x")
    d.defs.append('<clipPath id="xc"><rect width="1200" height="600" rx="22"/></clipPath><clipPath id="xr"><rect x="-60" y="152" width="120" height="448"/></clipPath>')
    d.add('<g clip-path="url(#xc)">', rect(0, 0, W, H, CORAL))
    d.add(d.text("I tried to break all six", 48, 76, 56, "d"),
          d.text("What I threw at each project, and what came out the other side.", 49, 112, 25, "r"))
    d.add(rect(0, 142, W, 12, INK))
    pc = lambda s: f"{s / T * 100:.2f}%"
    cx = lambda i: 110 + i * 196
    GY, BH = 412, 108
    d.add(rect(0, GY, W, 188, INK))
    d.add('<path d="' + "".join(f"M{x} {GY}h22l-14 14h-22z" for x in range(-10, 1230, 44)) + f'" fill="{ICE}"/>')
    tx = ty = ""
    for i, (name, a, b, out) in enumerate(tests):
        s, x = i * S, cx(i)
        hit, back = s + 1.0, s + 2.9
        d.style(f"@keyframes h{i}{{0%,{pc(hit)}{{transform:none}}{pc(hit + .07)}{{transform:scale(1.16,.2)}}{pc(hit + .2)},{pc(back)}{{transform:scale(1.12,.26);animation-timing-function:cubic-bezier(.2,1.9,.4,1)}}"
                f"{pc(back + .09) if i == len(tests) - 1 else pc(back + .5)},100%{{transform:none}}}}.h{i}{{transform-origin:{x}px {GY}px;animation:h{i} {T}s linear infinite}}")
        d.add(f'<g class="h{i}">', rect(x - 86, GY - BH, 172, BH, BLUE, 10), rect(x - 86, GY - BH, 172, 22, INK, 10),
              f'<circle cx="{x - 68}" cy="{GY - BH + 11}" r="5" fill="{MINT}"/>', d.text(name, x, GY - 30, 34, "d", ICE, "middle"), "</g>")
        d.add(d.text(a, x, 462, 22, "b", ICE, "middle"), d.text(b, x, 488, 22, "b", ICE, "middle"))
        d.style(f"@keyframes r{i}{{0%,{pc(hit)}{{transform:none}}{pc(hit + .15)}{{transform:scale(1.1)}}{pc(hit + .5)},100%{{transform:none}}}}"
                f".r{i}{{transform-origin:{x}px 540px;animation:r{i} {T}s ease-out infinite}}")
        d.add(f'<g class="r{i}">', rect(x - 92, 514, 184, 52, MINT, 26), d.text(out, x, 549, 28, "d", INK, "middle"), "</g>")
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


def prosperr(icons):
    """The internship: one React Native codebase feeding two phones, Spring Boot on AWS behind it."""
    W, H, T = 1200, 500, 8
    d = Doc(W, H, "Now building at Prosperr.io", "Spring Boot services on AWS send data to one React Native codebase, which builds the same "
            "screen on an Android phone and an iPhone at the same moment.", "o")
    for name in ("aws", "spring", "react"):
        d.defs.append(f'<g id="pl{name}">{icons[name]}</g>')
    logo = lambda name, x, y, size: f'<use href="#pl{name}" transform="translate({x} {y}) scale({size / 256:.3f})"/>'
    d.defs.append('<clipPath id="oc"><rect width="1200" height="500" rx="22"/></clipPath>')
    d.add('<g clip-path="url(#oc)">', rect(0, 0, W, H, MINT))
    d.add(d.text("Now building at Prosperr.io", 48, 78, 56, "d"), d.text("Intern on a tax and wealth app for salaried Indians.", 49, 114, 25, "r"))
    # cables, with packets running along them
    d.style("@keyframes run{to{stroke-dashoffset:-64}}.run{animation:run .9s linear infinite}")
    for p in ("M330 310H500", "M620 310C700 310 690 270 780 270", "M620 310C760 310 800 400 990 400"):
        d.add(f'<path d="{p}" fill="none" stroke="{INK}" stroke-width="16"/>',
              f'<path class="run" d="{p}" fill="none" stroke="{CORAL}" stroke-width="7" stroke-dasharray="20 44" stroke-linecap="round"/>')
    # cloud with a server inside
    d.add(f'<path d="M100 410a62 62 0 0 1-12-123a88 88 0 0 1 168-42a72 72 0 0 1 96 66a50 50 0 0 1-10 99Z" fill="{ICE}"/>')
    d.add(logo("aws", 96, 290, 92), logo("spring", 206, 290, 92))
    d.add(d.text("Spring Boot on AWS", 208, 448, 31, "d", INK, "middle"))
    # one codebase
    d.style("@keyframes beat{0%,100%{transform:scale(1)}12%{transform:scale(1.09)}24%{transform:scale(1)}}.beat{transform-origin:560px 310px;animation:beat 2s ease-in-out infinite}")
    d.add('<g class="beat">', rect(492, 242, 136, 136, BLUE, 26), logo("react", 510, 260, 100), "</g>")
    d.add(d.text("One React Native", 560, 416, 31, "d", INK, "middle"), d.text("codebase", 560, 448, 31, "d", INK, "middle"))
    # two phones build the same screen together
    blocks = [(0, 0, 150, 50, BLUE), (0, 60, 70, 56, CORAL), (80, 60, 70, 56, LILAC), (0, 126, 150, 18, "#BFC9F2"), (0, 152, 110, 18, "#BFC9F2"), (0, 186, 150, 40, INK)]
    for i in range(len(blocks)):
        at = 6 + i * 8
        d.style(f"@keyframes u{i}{{0%,{at}%{{transform:translateY(34px);opacity:0}}{at + 6}%,92%{{transform:none;opacity:1}}97%,100%{{transform:translateY(-14px);opacity:0}}}}.u{i}{{animation:u{i} {T}s cubic-bezier(.2,.9,.3,1.2) infinite}}")
    d.style(f"@keyframes tap{{0%,62%{{transform:scale(0);opacity:.9}}74%,100%{{transform:scale(1);opacity:0}}}}.tap{{transform-box:fill-box;transform-origin:center;opacity:0;animation:tap {T}s ease-out infinite}}")
    for x, name, r in ((776, "Android", 18), (984, "iOS", 34)):
        y = 92
        d.add(rect(x - 14, y, 180, 334, INK, r + 4), rect(x - 5, y + 9, 162, 316, "#FFFFFF", r))
        d.add(f'<circle cx="{x + 76}" cy="{y + 24}" r="6" fill="{INK}"/>' if name == "Android" else rect(x + 46, y + 17, 60, 16, INK, 8))
        for i, (bx, by, w, h, c) in enumerate(blocks):
            d.add(f'<g class="u{i}">{rect(x + 1 + bx, y + 48 + by, w, h, c, 8)}</g>')
        d.add(f'<circle class="tap" cx="{x + 76}" cy="{y + 254}" r="42" fill="{CORAL}"/>')
        d.add(rect(x + 46, y + 308, 60, 5, INK, 2) if name == "iOS" else f'<circle cx="{x + 76}" cy="{y + 309}" r="5" fill="{INK}"/>')
        d.add(d.text(name, x + 76, 466, 33, "d", INK, "middle"))
    d.add("</g>")
    d.save("prosperr.svg")


def ride(page):
    """A year of contributions as a roller coaster: hills are busy months, flat track is quiet ones."""
    html = Path(page).read_text(encoding="utf-8")
    ids = {v: k for k, v in re.findall(r'data-date="([\d-]+)" id="(contribution-day-component-\d+-\d+)"', html)}
    days = {ids[c]: 0 if n == "No" else int(n) for c, n in re.findall(r'for="(contribution-day-component-\d+-\d+)"[^>]*>(No|\d+) contribution', html)}
    days = dict(sorted(days.items()))
    names, vals = list(days), list(days.values())
    # one support a week; its height is the total of the four weeks around it
    weeks = [(names[i], sum(vals[max(0, i - 14):i + 14])) for i in range(0, len(vals), 7)]
    total, best = sum(vals), max(range(len(weeks)), key=lambda i: weeks[i][1])
    print(names[0], names[-1], "total", total, "weeks", len(weeks), "best", weeks[best], [n for _, n in weeks])
    W, H, GY, T = 1200, 600, 520, 18
    d = Doc(W, H, f"{total} contributions in a year, as a roller coaster", f"The track runs from {names[0]} to {names[-1]}. "
            f"It climbs when the four weeks around a date were busy. The busiest four weeks had {weeks[best][1]}. A small train rides the whole year.", "q")
    d.defs.append('<clipPath id="qc"><rect width="1200" height="600" rx="22"/></clipPath>')
    d.add('<g clip-path="url(#qc)">', rect(0, 0, W, H, INK))
    top = weeks[best][1]
    X = lambda i: 46 + i * (W - 92) / (len(weeks) - 1)
    Y = lambda n: GY - 34 - (n / top) ** .8 * 262
    pts = [(-260, Y(0)), (-120, Y(0))] + [(X(i), Y(n)) for i, (_, n) in enumerate(weeks)] + [(W + 120, Y(weeks[-1][1])), (W + 260, Y(weeks[-1][1]))]
    # monotone curve: it never overshoots a real total
    sl = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(pts, pts[1:])]
    m = [0] + [0 if p * q <= 0 else 2 * p * q / (p + q) for p, q in zip(sl, sl[1:])] + [0]
    path, line = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}", []
    for (p, q, s, e) in zip(pts, pts[1:], m, m[1:]):
        h = (q[0] - p[0]) / 3
        c = [p, (p[0] + h, p[1] + s * h), (q[0] - h, q[1] - e * h), q]
        path += "C" + " ".join(f"{v:.1f}" for pt in c[1:] for v in pt)
        for k in range(24):
            u = k / 24
            w = [(1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3]
            line.append(tuple(sum(a * pt[z] for a, pt in zip(w, c)) for z in (0, 1)))
    # the train is slow on top and fast at the bottom
    dist, clock = [0], [0]
    for a, b in zip(line, line[1:]):
        ds, height = math.dist(a, b), (GY - 34 - (a[1] + b[1]) / 2) / 262
        dist.append(dist[-1] + ds)
        clock.append(clock[-1] + ds / (.5 + 1.7 * math.sqrt(max(0, 1 - height)) * (1 if b[1] >= a[1] - .5 else .62)))
    L, C = dist[-1], clock[-1]
    lead = lambda t: next(i for i, v in enumerate(clock) if v >= t * C - 1e-6)
    N = 130
    # night sky and lights
    d.add(f'<circle cx="560" cy="200" r="38" fill="{LILAC}"/><circle cx="545" cy="190" r="32" fill="{INK}"/>')
    sky = "".join(f"M{i * 733 % 1171 + 14} {i * 379 % 241 + 134}h0" for i in range(40))
    d.add(f'<path d="{sky}" stroke="{ICE}" stroke-width="3.5" stroke-linecap="round" opacity=".55"/>')
    posts = "".join(f"M{X(i):.1f} {Y(n):.1f}V{GY}" for i, (_, n) in enumerate(weeks))
    brace = "".join(f"M{X(i):.1f} {y}L{X(i + 1):.1f} {y + 40}M{X(i + 1):.1f} {y}L{X(i):.1f} {y + 40}"
                    for i in range(len(weeks) - 1) for y in range(GY - 40, int(max(Y(weeks[i][1]), Y(weeks[i + 1][1]))), -40))
    d.add(f'<path d="{brace}" stroke="{BLUE}" stroke-width="2"/><path d="{posts}" stroke="{BLUE}" stroke-width="5"/>')
    d.add(f'<path d="{path}" transform="translate(0 9)" fill="none" stroke="{LILAC}" stroke-width="3"/><path d="{path}" fill="none" stroke="{CORAL}" stroke-width="7" stroke-linejoin="round"/>')
    d.style("@keyframes lit{0%,100%{opacity:1}50%{opacity:.15}}.lit{animation:lit 1.2s steps(2) infinite}.l2{animation-delay:-.6s}")
    for z in (0, 1):
        dots = "".join(f"M{X(i):.1f} {Y(n):.1f}h0" for i, (_, n) in enumerate(weeks) if i % 2 == z)
        d.add(f'<path class="lit{" l2" if z else ""}" d="{dots}" stroke="#FFF3B8" stroke-width="7" stroke-linecap="round"/>')
    d.add(rect(0, GY, W, H - GY, BLUE))
    seen = set()
    for i, (day, _) in enumerate(weeks):
        for k in range(7):
            j = names.index(day) + k
            if j < len(names) and names[j].endswith("-01"):
                d.add(d.text(f"{date.fromisoformat(names[j]):%b}", X(i + k / 7), GY + 49, 29, "b", ICE, "middle"))
    d.add(d.text("My year, as a roller coaster", 48, 76, 56, "d", ICE),
          d.text("Every hill is a busy month. Hold on for the last one.", 49, 111, 25, "r", ICE))
    d.add(d.text(str(total), 1152, 82, 70, "d", MINT, "end"), d.text("contributions", 1152, 111, 24, "r", ICE, "end"))
    # flag on the busiest week, confetti when the train gets there
    bx, by = X(best), Y(top)
    d.style("@keyframes flag{0%,100%{transform:skewY(-4deg)}50%{transform:skewY(5deg)}}" f".flag{{transform-origin:{bx:.0f}px {by - 60:.0f}px;animation:flag 1.4s ease-in-out infinite}}")
    label = f"{top} in four weeks"
    fw = measure(label, 25, "d") + 24
    d.add(rect(bx - 2, by - 84, 4, 84, ICE), f'<g class="flag">{rect(bx - fw, by - 84, fw, 36, MINT, 3)}' + d.text(label, bx - fw + 12, by - 58, 25, "d", INK) + "</g>")
    when = clock[min(range(len(line)), key=lambda i: math.dist(line[i], (bx, by)))] / C * 100
    for i in range(22):
        a, r = i / 22 * math.tau, 60 + i * 37 % 60
        dx, dy = math.cos(a) * r, math.sin(a) * r * .8 - 20
        d.style(f"@keyframes f{i}{{0%,{when:.1f}%{{transform:none;opacity:0}}{when + .2:.1f}%{{opacity:1}}{when + 5:.1f}%{{transform:translate({dx:.0f}px,{dy:.0f}px) rotate(200deg);opacity:1}}{when + 10:.1f}%,100%{{transform:translate({dx * 1.15:.0f}px,{dy + 90:.0f}px) rotate(420deg);opacity:0}}}}"
                f".f{i}{{transform-box:fill-box;transform-origin:center;opacity:0;animation:f{i} {T}s ease-out infinite}}")
        d.add(f'<rect class="f{i}" x="{bx - 5:.0f}" y="{by - 30:.0f}" width="10" height="10" fill="{[CORAL, MINT, LILAC, "#FFF3B8"][i % 4]}"/>')
    # train: front car first, riders with their hands up
    for car in (2, 1, 0):
        pos = [min(1, max(0, (dist[lead(k / N)] - car * 47) / L)) for k in range(N + 1)]
        ground, shirt = [(CORAL, ICE), (MINT, CORAL), (LILAC, BLUE)][car]
        skin, hair = ["#B97A50", "#7C4F35", "#C68A5E"][car], "#2A1A14"
        rider = (f'<path d="M-8 -30L-17 -54M8 -30L17 -54" stroke="{skin}" stroke-width="5.5" stroke-linecap="round"/>{rect(-11, -36, 22, 20, shirt, 7)}'
                 f'<circle cy="-46" r="11.5" fill="{skin}"/>')
        rider += (f'<path d="M-12 -47a5 5 0 0 1 0 -9a6 6 0 0 1 8 -6a6 6 0 0 1 10 1a6 6 0 0 1 7 7a5 5 0 0 1 -1 7q-6 -6 -12 -5t-12 5Z" fill="{hair}"/>'
                  f'<g fill="none" stroke="{INK}" stroke-width="2"><circle cx="-4" cy="-45" r="3.6"/><circle cx="5" cy="-45" r="3.6"/></g>' if car == 0 else
                  f'<path d="M-12 -46a12 12 0 0 1 24 0q-12 -7 -24 0Z" fill="{hair}"/><path d="M-3 -44h0M5 -44h0" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
        rider += f'<ellipse cx="1" cy="-38.5" rx="3" ry="2.6" fill="{INK}"/>'
        d.add(f'<g><animateMotion dur="{T}s" repeatCount="indefinite" rotate="auto" calcMode="linear" path="{path}" '
              f'keyTimes="{";".join(f"{k / N:.4f}" for k in range(N + 1))}" keyPoints="{";".join(f"{p:.5f}" for p in pos)}"/>'
              f'{rider}<path d="M-22 -22H16Q24 -20 22 -6H-22Z" fill="{ground}"/>{rect(-26, -10, 8, 4, ICE)}'
              f'<circle cx="-12" cy="-4" r="5" fill="{ICE}"/><circle cx="12" cy="-4" r="5" fill="{ICE}"/></g>')
    d.add("</g>")
    d.save("ride.svg")


def buttons():
    for name, label, sub, ground, ink in [
            ("linkedin", "LinkedIn", "say hello", BLUE, ICE), ("email", "Email", "send a hard problem", CORAL, INK),
            ("leetcode", "LeetCode", "watch me practise", MINT, INK), ("codeforces", "Codeforces", "timed rounds", LILAC, INK)]:
        d = Doc(290, 110, label, f"{label}: {sub}", "b")
        d.add(f'<path d="M30 0H276a14 14 0 0 1 14 14V96a14 14 0 0 1-14 14H30L0 80V30ZM30 44a11 11 0 1 0 0 22a11 11 0 1 0 0-22Z" fill="{ground}" fill-rule="evenodd"/>')
        d.add(d.text(label, 58, 58, 42, "d", ink), d.text(sub, 59, 86, 21, "r", ink))
        d.save(f"btn-{name}.svg")


if __name__ == "__main__":
    icons = logos(sys.argv[1], sys.argv[2])
    receipt(), composition(), prosperr(icons), workshop(icons), crash(), ride(sys.argv[3]), buttons()
