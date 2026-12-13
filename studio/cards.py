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
    d = card("ek", "EktaSahyog", "Say it once, and friends read it", "in nine Indian languages.",
             "React, Node.js, MongoDB, Socket.IO", LILAC, INK,
             "Nine chat bubbles say hello, then flip one by one into nine Indian languages.")
    T = 9
    hello = ["नमस्ते", "নমস্কার", "வணக்கம்", "నమస్కారం", "नमस्कार", "નમસ્તે", "ನಮಸ್ಕಾರ", "നമസ്കാരം", "ਸਤ ਸ੍ਰੀ ਅਕਾਲ"]
    looks = [(INK, MINT), (CORAL, INK), (ICE, BLUE), (MINT, INK), (BLUE, ICE), (INK, ICE), (ICE, CORAL), (INK, LILAC), (CORAL, INK)]
    d.style(f".a,.b{{transform-box:fill-box;transform-origin:center;animation:a {T}s infinite backwards}}.a{{transform:scaleY(0)}}.b{{animation-name:b}}"
            "@keyframes a{0%,12%{transform:none}15%,92%{transform:scaleY(0)}95%,100%{transform:none}}"
            "@keyframes b{0%,15%{transform:scaleY(0)}19%,89%{transform:none}92%,100%{transform:scaleY(0)}}")
    for i, (s, (ground, ink)) in enumerate(zip(hello, looks)):
        col, row = i % 3, i // 3
        x, y = 28 + col * 186, 22 + row * 74
        tail = f"M{x + 22} {y + 50}v22l24 -18z" if (col + row) % 2 == 0 else f"M{x + 150} {y + 50}v22l-24 -18z"
        wait = f'style="animation-delay:{(col + row * 1.3) * .38:.2f}s"'
        d.add(rect(x, y, 172, 56, ground, 14), f'<path d="{tail}" fill="{ground}"/>',
              f'<g class="a" {wait}>', d.text("hello", x + 86, y + 39, 34, "b", ink, "middle"), "</g>",
              f'<g class="b" {wait}>', word(s, x + 86, y + 38, 24 if len(s) > 10 else 25 if s[0] in "வనന" else 29, ink), "</g>")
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


def quantumbook():
    d = card("qb", "QuantumBook", "A stock exchange in miniature,", "matching orders as they land.",
             "Java, Spring Boot, WebSocket, MongoDB", BLUE, ICE,
             "Buy and sell orders grow and shrink on both sides of the price.")
    rng = random.Random(5)
    for i in range(8):
        y = 24 + i * 25.5
        for side, col in ((-1, MINT), (1, CORAL)):
            sizes = [min(1, (i + 2) / 9 + rng.uniform(-.14, .2)) for _ in range(5)]
            key = f"b{i}{'l' if side < 0 else 'r'}"
            stops = "".join(f"{k * 20}%{{transform:scaleX({v:.2f})}}" for k, v in enumerate(sizes + sizes[:1]))
            d.style(f"@keyframes {key}{{{stops}}}.{key}{{transform-origin:{300 + side * 5}px 0;"
                    f"animation:{key} {5 + i * .45:.2f}s cubic-bezier(.7,0,.2,1) infinite}}")
            d.add(f'<g class="{key}">' + rect(300 - 265 if side < 0 else 305, y, 260, 18, col, 3) + "</g>")
    d.style("@keyframes hit{0%,100%{opacity:1}50%{opacity:.25}}.hit{animation:hit .9s steps(2) infinite}")
    d.add(f'<g class="hit">{rect(296, 14, 8, 214, ICE, 4)}</g>')
    done(d, "quantumbook")


if __name__ == "__main__":
    for make in (dropzone, untangle, ektasahyog, vaapsi, samjhauta, quantumbook):
        make()
