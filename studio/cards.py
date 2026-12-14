"""One card per project. Each illustration acts out what the project does."""
import math
import random

from kit import *

W, H, ART = 600, 420, 236  # the art sits above y = ART


def card(uid, name, line1, line2, tech, ground, ink, desc):
    d = Doc(W, H + 14, name, desc, uid)  # 14 clear units keep the rows apart
    d.defs.append(f'<clipPath id="{uid}c"><rect width="{W}" height="{H}" rx="18"/></clipPath>')
    d.add(f'<g clip-path="url(#{uid}c)">', rect(0, 0, W, H, ground))
    d.foot = [d.text(name, 28, 306, 66, "d", ink), d.text(line1, 30, 340, 24.5, "b", ink),
              d.text(line2, 30, 368, 24.5, "b", ink), d.text(tech, 30, 399, 20, "r", ink)]
    return d


def done(d, name):
    d.add(*d.foot, "</g>")
    d.save(f"card-{name}.svg")


def dropzone():
    d = card("dz", "DropZone", "Thousands press Buy at once.", "It never sells a pair twice.",
             "Java, Spring Boot, Kafka, Redis, PostgreSQL", CORAL, INK,
             "A queue of buyers feeds a grid of stock that sells out, then the gate closes.")
    n, T = 40, 9
    d.style("@keyframes q{to{transform:translateX(26px)}}.q{animation:q .5s linear infinite}"
            f"@keyframes gate{{0%,62%{{transform:translateY(-120px)}}66%,94%{{transform:none}}100%{{transform:translateY(-120px)}}}}"
            f".gate{{animation:gate {T}s cubic-bezier(.5,0,.3,1) infinite}}"
            f"@keyframes sold{{0%,64%{{opacity:0}}67%,95%{{opacity:1}}100%{{opacity:0}}}}.sold{{animation:sold {T}s infinite}}")
    for row in range(5):
        y = 62 + row * 32
        dots = "".join(f'<circle cx="{-40 + i * 26 + (row % 2) * 13}" cy="{y}" r="9"/>' for i in range(11))
        d.add(f'<g class="q" fill="{INK}" style="animation-delay:-{row * .17:.2f}s">{dots}</g>')
    d.add(rect(262, 0, 340, ART + 10, CORAL), rect(262, 34, 12, 188, INK, 6))
    d.add(f'<g class="gate">{rect(256, 74, 24, 108, ICE, 6)}</g>')
    for i in range(n):
        at = 3 + i / n * 58
        d.style(f"@keyframes s{i}{{0%,{at:.1f}%{{fill:{ICE}}}{at + .1:.1f}%,97%{{fill:{INK}}}100%{{fill:{ICE}}}}}"
                f".s{i}{{animation:s{i} {T}s infinite}}")
        d.add(f'<rect class="s{i}" x="{302 + i % 8 * 34}" y="{46 + i // 8 * 34}" width="27" height="27" rx="4" fill="{INK}"/>')
    d.add('<g class="sold"><g transform="rotate(-8 436 130)">', rect(318, 100, 236, 62, ICE, 4),
          d.text("0 oversold", 436, 147, 48, "d", CORAL, "middle"), "</g></g>")
    done(d, "dropzone")


def untangle():
    d = card("un", "Untangle", "Support tickets pulled straight,", "with nothing counted twice.",
             "Java, Spring Boot, PostgreSQL, React", MINT, INK,
             "Five knotted ropes pull themselves into five straight lanes.")
    rng = random.Random(11)
    cols = [INK, BLUE, CORAL, "#FFFFFF", "#7A4DFF"]
    order = [3, 0, 4, 1, 2]
    for i in range(5):
        y1, y2 = 46 + order[i] * 38, 46 + i * 38
        pts = [(x, rng.uniform(20, 225)) for x in (150, 235, 320, 405, 480)]
        knot = f"M-20 {y1}C60 {y1} 70 {pts[0][1]:.0f} 150 {pts[0][1]:.0f}"
        flat = f"M-20 {y2}C60 {y2} 70 {y2} 150 {y2}"
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            loop = rng.choice([50, 95, 130])
            knot += f"C{xa + loop} {ya:.0f} {xb - loop} {yb:.0f} {xb} {yb:.0f}"
            flat += f"C{xa + 28} {y2} {xb - 28} {y2} {xb} {y2}"
        knot += f"C540 {pts[-1][1]:.0f} 540 {y2} 620 {y2}"
        flat += f"C540 {y2} 540 {y2} 620 {y2}"
        ease = ".7 0 .2 1"
        for width, col in ((21, MINT), (14, cols[i])):
            d.add(f'<path d="{knot}" fill="none" stroke="{col}" stroke-width="{width}" stroke-linecap="round">'
                  f'<animate attributeName="d" dur="8s" repeatCount="indefinite" calcMode="spline" '
                  f'keyTimes="0;.22;.5;.86;1" keySplines="{ease};{ease};{ease};{ease}" '
                  f'values="{knot};{knot};{flat};{flat};{knot}"/></path>')
    done(d, "untangle")


def ektasahyog():
    d = card("ek", "EktaSahyog", "One home for all of India: artisans,", "relief projects, stories and chat.",
             "React, Node.js, MongoDB, Three.js, Socket.IO", LILAC, INK,
             "Seven people from different states stand hand in hand and greet each other in their own languages.")
    T, n, gap = 9, 7, 84
    folk = [(INK, CORAL, "#8A5A3C", "turban"), (CORAL, ICE, "#B97A50", "bun"), (BLUE, MINT, "#6E4630", "short"), (ICE, CORAL, "#A86C46", "braid"),
            (INK, MINT, "#C68A5E", "cap"), (MINT, BLUE, "#7C4F35", "bun"), (CORAL, INK, "#9C6240", "short")]
    hello = ["ਸਤ ਸ੍ਰੀ ਅਕਾਲ", "নমস্কার", "வணக்கம்", "नमस्ते", "નમસ્તે", "నమస్కారం", "നമസ്കാരം"]
    group = [0, 1, 2, 0, 1, 2, 0]
    d.style("@keyframes hop{0%,100%{transform:translateY(0)}50%{transform:translateY(-9px)}}.hop{animation:hop 1.5s ease-in-out infinite}"
            f"@keyframes say{{0%{{transform:scale(0)}}3%{{transform:scale(1.08)}}5%,30%{{transform:scale(1)}}33%,100%{{transform:scale(0)}}}}.say{{animation:say {T}s infinite backwards}}")
    d.add(rect(0, 226, W, 5, INK))
    for i, (cloth, trim, skin, kind) in enumerate(folk):
        x, g = 48 + i * gap, []
        wait = f'class="hop" style="animation-delay:{-1.5 + i * .18:.2f}s"'
        if i < n - 1:
            g.append(f'<path d="M{x + 14} 142Q{x + 24} 178 {x + 42} 176Q{x + 60} 178 {x + gap - 14} 142" fill="none" stroke="{skin}" stroke-width="10" stroke-linecap="round"/>')
        long = kind in ("bun", "braid")
        g.append(f'<path d="M{x - 9} 200V226M{x + 9} 200V226" stroke="{skin}" stroke-width="9"/>')
        g.append(f'<path d="M{x - 19} 134Q{x} 122 {x + 19} 134L{x + (27 if long else 21)} {216 if long else 204}H{x - (27 if long else 21)}Z" fill="{cloth}"/>')
        g.append(f'<path d="M{x - 17} 132L{x + 25} 206L{x + 26} 214L{x + 6} 214Z" fill="{trim}"/>' if long else f'<path d="M{x} 138v0M{x} 152v0M{x} 166v0" stroke="{trim}" stroke-width="6" stroke-linecap="round"/><path d="M{x - 9} 130Q{x} 137 {x + 9} 130" fill="none" stroke="{trim}" stroke-width="5"/>')
        hair = "#1B1210"
        if kind == "bun":
            g.append(f'<circle cx="{x}" cy="84" r="9" fill="{hair}"/><circle cx="{x}" cy="104" r="20" fill="{hair}"/>')
        if kind == "braid":
            g.append(f'<circle cx="{x}" cy="104" r="20" fill="{hair}"/><path d="M{x + 17} 108Q{x + 25} 130 {x + 19} 152" fill="none" stroke="{hair}" stroke-width="8" stroke-linecap="round"/>')
        g.append(f'<circle cx="{x}" cy="109" r="17" fill="{skin}"/>')
        g.append({"turban": f'<path d="M{x - 21} 104Q{x - 22} 80 {x} 80T{x + 21} 104Q{x} 92 {x - 21} 104Z" fill="{trim}"/><path d="M{x - 19} 98Q{x + 4} 84 {x + 16} 88" fill="none" stroke="{cloth}" stroke-width="3"/>',
                  "cap": f'<path d="M{x - 18} 101L{x - 13} 83H{x + 15}L{x + 18} 101Z" fill="{ICE}"/>',
                  "short": f'<path d="M{x - 18} 108Q{x - 20} 88 {x} 88T{x + 18} 108Q{x + 10} 97 {x} 99T{x - 18} 108Z" fill="{hair}"/>'}.get(kind, f'<circle cx="{x}" cy="103" r="2.6" fill="{CORAL}"/>'))
        g.append(f'<path d="M{x - 6} 109h0M{x + 6} 109h0" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M{x - 5} 116q5 5 10 0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
        d.add(f"<g {wait}>", *g, "</g>")
    for i, s in enumerate(hello):
        x = 48 + i * gap
        bx = min(max(x - 76, 8), W - 160)
        base = "" if group[i] == 0 else ".s%d{transform:scale(0)}" % i
        d.style(f"{base}.s{i}{{transform-origin:{x}px 74px;animation-delay:{group[i] * 3}s}}")
        d.add(f'<g class="say s{i}">', rect(bx, 12, 152, 48, ICE, 13), f'<path d="M{x - 9} 56L{x} 74L{x + 11} 56Z" fill="{ICE}"/>',
              word(s, bx + 76, 45, 22 if len(s) > 10 else 24, INK), "</g>")
    done(d, "ektasahyog")


def vaapsi():
    d = card("va", "Vaapsi", "Finds failed payments and", "brings the money back.",
             "Python, LangGraph, FastAPI, Java", INK, ICE,
             "A rupee coin flies away from a shop, loops around and comes back.")
    path = "M118 150C210 10 420 -10 520 60C600 130 520 215 400 200C290 186 210 180 118 150"
    d.add(f'<path d="{path}" fill="none" stroke="{LILAC}" stroke-width="4" stroke-dasharray="2 13" stroke-linecap="round"/>')
    awning = "".join(rect(50 + i * 28, 92, 28, 34, CORAL if i % 2 == 0 else ICE) for i in range(5))
    d.add(rect(58, 110, 124, 112, BLUE), awning, rect(80, 146, 34, 76, INK), rect(128, 146, 38, 36, MINT))
    d.style("@keyframes spin{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.12)}}.spin{animation:spin 1.1s ease-in-out infinite}")
    rupee = ('<path d="M-13 -17H13M-13 -7H13M-13 -17H-4C10 -17 10 3 -4 3H-12L7 20" fill="none" '
             f'stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/>')
    for delay, o in ((.16, .25), (.08, .5), (0, 1)):
        d.add(f'<g opacity="{o}"><animateMotion dur="5s" begin="{delay - 5}s" repeatCount="indefinite" calcMode="spline" '
              f'keyTimes="0;.12;.5;.88;1" keyPoints="0;0;.5;1;1" keySplines="0 0 1 1;.3 0 .6 1;.4 0 .3 1;0 0 1 1" path="{path}"/>'
              f'<g class="spin"><circle r="36" fill="{MINT}"/>{rupee}</g></g>')
    done(d, "vaapsi")


def samjhauta():
    d = card("sa", "Samjhauta", "Two AI agents haggle for two", "people until they both agree.",
             "Python, FastAPI, Next.js, WebSocket", ICE, INK,
             "Two offers start far apart and step towards each other until they meet.")
    T, n = 8, 7
    top = bot = ""
    for i in range(n + 1):
        x, g = 30 + i * 62, 92 * (1 - (i / n) ** .8)
        step = f"{'M' if i == 0 else 'H'}{x}" + (f" {{}}" if i == 0 else "V{}")
        top += step.format(f"{124 - g:.0f}")
        bot += step.format(f"{124 + g:.0f}")
    d.style(f"@keyframes off{{0%,4%{{stroke-dashoffset:1}}60%,93%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:1}}}}"
            f".off{{stroke-dasharray:1 1;animation:off {T}s cubic-bezier(.3,.1,.4,1) infinite}}"
            f"@keyframes deal{{0%,58%{{transform:scale(0)}}64%{{transform:scale(1.2)}}68%,93%{{transform:scale(1)}}98%,100%{{transform:scale(0)}}}}"
            f".deal{{transform-origin:514px 124px;animation:deal {T}s infinite}}")
    for p, c in ((top, CORAL), (bot, BLUE)):
        d.add(f'<path class="off" pathLength="1" d="{p}" fill="none" stroke="{c}" stroke-width="15" stroke-linejoin="round"/>')
    d.add(d.text("asks", 34, 78, 27, "b", CORAL), d.text("offers", 34, 190, 27, "b", BLUE))
    d.add('<g class="deal">', f'<circle cx="514" cy="124" r="62" fill="{INK}"/>',
          d.text("deal", 514, 139, 48, "d", MINT, "middle"), "</g>")
    done(d, "samjhauta")


def krishivaani():
    d = card("kv", "KrishiVaani", "Farmers photograph a sick leaf and", "hear the cure in their own language.",
             "Python, PyTorch, Flask, JavaScript", BLUE, ICE,
             "A phone camera scans a pixel-art leaf, finds the sick spots and answers in Hindi.")
    T, s = 7, 15
    leaf = ["..........gg..", ".......gggLg..", ".....ggggLgg..", "...gggggLggg..", "..gggxgLgggg..", "..ggxxLggxgg..", ".ggggLggxxg...", ".gggLggggg....", ".ggLggggg.....", "..Lgggg.......", ".L............", "L............."]
    spots = [(i, j) for j, row in enumerate(leaf) for i, c in enumerate(row) if c == "x"]
    x0, y0 = 62, 28
    for ch, col in (("g", MINT), ("x", MINT), ("L", INK)):
        d.add(f'<path fill="{col}" d="' + "".join(f"M{x0 + i * s} {y0 + j * s}h{s}v{s}h-{s}z" for j, row in enumerate(leaf) for i, c in enumerate(row) if c == ch) + '"/>')
    d.style(f"@keyframes sick{{0%,24%{{opacity:.35}}27%,32%,37%{{opacity:1}}29%,34%{{opacity:.2}}40%,95%{{opacity:1}}100%{{opacity:.35}}}}.sick{{animation:sick {T}s linear infinite}}"
            f"@keyframes beam{{0%,6%{{transform:none;opacity:0}}8%{{opacity:1}}34%{{transform:translateY(186px);opacity:1}}36%,100%{{transform:translateY(186px);opacity:0}}}}.beam{{animation:beam {T}s linear infinite}}"
            f"@keyframes talk{{0%,42%{{transform:scale(0)}}46%{{transform:scale(1.08)}}49%,94%{{transform:scale(1)}}98%,100%{{transform:scale(0)}}}}.talk{{transform-origin:322px 170px;animation:talk {T}s infinite}}"
            "@keyframes wave2{0%,100%{transform:scaleY(.3)}50%{transform:scaleY(1)}}.v{transform-box:fill-box;transform-origin:center;animation:wave2 .7s ease-in-out infinite}")
    d.add(f'<path class="sick" fill="{CORAL}" d="' + "".join(f"M{x0 + i * s} {y0 + j * s}h{s}v{s}h-{s}z" for i, j in spots) + '"/>')
    d.add(f'<path d="M36 52V20H68M256 20H288V52M288 188V220H256M68 220H36V188" fill="none" stroke="{ICE}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>')
    d.add(f'<g class="beam">{rect(40, 22, 244, 8, CORAL, 4)}</g>')
    d.add('<g class="talk">', rect(330, 44, 240, 136, ICE, 18), f'<path d="M336 140L310 176L372 178Z" fill="{ICE}"/>', word("इलाज मिल गया!", 450, 98, 28, INK))
    for i, hh in enumerate([14, 26, 38, 22, 42, 30, 18, 36, 24, 40, 16, 28]):
        d.add(f'<rect class="v" style="animation-delay:{-i * .13:.2f}s" x="{362 + i * 15}" y="{146 - hh / 2}" width="8" height="{hh}" rx="4" fill="{CORAL}"/>')
    d.add("</g>")
    done(d, "krishivaani")


if __name__ == "__main__":
    for make in (dropzone, untangle, ektasahyog, vaapsi, samjhauta, krishivaani):
        make()
