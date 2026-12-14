"""The banner: a foil pack rips open and a holographic one-of-one card rises out."""
import sys

import cv2
import numpy as np

from kit import *

YELLOW = "#FFF3B8"


def portrait(path, x, y, w, pitch=4.7):
    """Ink-dot portrait and its cut-out outline. The background is removed first."""
    im = cv2.imread(str(path))
    h0, w0 = im.shape[:2]
    mask = np.full((h0, w0), cv2.GC_PR_BGD, "uint8")
    cv2.ellipse(mask, (int(w0 * .5), int(h0 * .42)), (int(w0 * .30), int(h0 * .38)), 0, 0, 360, cv2.GC_PR_FGD, -1)
    cv2.ellipse(mask, (int(w0 * .5), int(h0 * .45)), (int(w0 * .19), int(h0 * .27)), 0, 0, 360, cv2.GC_FGD, -1)
    cv2.rectangle(mask, (int(w0 * .12), int(h0 * .80)), (int(w0 * .88), h0), cv2.GC_FGD, -1)
    mask[:int(h0 * .05)] = cv2.GC_BGD
    cv2.grabCut(im, mask, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    fg = np.isin(mask, (1, 3)).astype("uint8")
    n, lab, stat, _ = cv2.connectedComponentsWithStats(fg)
    fg = (lab == 1 + stat[1:, 4].argmax()).astype("float32")
    g = cv2.createCLAHE(2.2, (6, 6)).apply(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)).astype("float32") / 255
    g = cv2.GaussianBlur(g, (0, 0), w0 / w * pitch * .28)
    k = w0 / w
    edge = max(cv2.findContours((cv2.GaussianBlur(fg, (0, 0), 9) > .5).astype("uint8"), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)
    cutout = "M" + "L".join(f"{a / k:.1f} {b / k:.1f}" for a, b in cv2.approxPolyDP(edge, 1.2, True)[:, 0]) + "Z"
    levels = {}
    ph = h0 / k
    for j in range(int(ph / (pitch * .5)) + 1):
        for i in range(int(w / pitch) + 1):
            px, py = (i + (j % 2) * .5) * pitch, j * pitch * .5
            sx, sy = int(px * k), int(py * k)
            if sx < w0 and sy < h0 and fg[sy, sx] > .5:
                r = round(min(1, max(0, 1.0 - g[sy, sx]) ** 1.15) * 11)
                if r:
                    levels.setdefault(r, []).append((x + px, y + py))
    return "".join(f'<path stroke-width="{r / 11 * pitch * .98:.2f}" d="'
                   + "".join(f"M{a:.1f} {b:.1f}h0" for a, b in pts) + '"/>' for r, pts in sorted(levels.items())), cutout


CX, CY, CW, CH = 958, 312, 340, 490  # the card
T = 17


def kf(d, cls, steps, rest="", ease="ease-in-out"):
    css = "".join(",".join(f"{a / T * 100:.2f}%" for a in (at if isinstance(at, tuple) else (at,))) + "{" + decl + "}" for at, decl in steps)
    d.style(f"@keyframes {cls}{{{css}}}.{cls}{{{rest}animation:{cls} {T}s {ease} infinite}}")


def holo(d, gid, dur, colours, spread="repeat", size=.5):
    """A rainbow that slides for ever."""
    stops = "".join(f'<stop offset="{i / len(colours):.3f}" stop-color="{c}"/>' for i, c in enumerate(colours + colours[:1]))
    d.defs.append(f'<linearGradient id="{gid}" x1="0" y1="0" x2="{size}" y2="{size}" spreadMethod="{spread}">{stops}'
                  f'<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="{size} {size}" dur="{dur}s" repeatCount="indefinite"/></linearGradient>')


def main(photo):
    d = Doc(1200, 640, "Ankan Basu, SDE Intern at Prosperr.io, one of one",
            "The name Ankan Basu in huge letters. Beside it a foil card pack shakes, rips open, and a holographic trading card rises out: "
            "an ink-dot portrait of Ankan in front of a galaxy, with two special moves. The card flips to show care instructions.", "h")
    d.defs.append('<clipPath id="frame"><rect width="1200" height="640" rx="22"/></clipPath>')
    holo(d, "foil", 5, [MINT, "#FFFFFF", LILAC, "#FF9FB0", YELLOW])
    holo(d, "shine", 7, ["#FF4A5E", "#FFE45C", "#4DFFC3", "#5AA8FF", "#D06BFF"], size=.8)
    d.add('<g clip-path="url(#frame)">', rect(0, 0, 1200, 640, BLUE))

    # light bursts out of the pack when it opens
    rays = "".join(f"M{CX} {CY}L{CX + 1300 * np.cos(a):.0f} {CY + 1300 * np.sin(a):.0f}L{CX + 1300 * np.cos(a + .11):.0f} {CY + 1300 * np.sin(a + .11):.0f}Z" for a in np.arange(18) * np.pi / 9)
    kf(d, "burst", [((0, 1.5), "opacity:0"), (1.75, "opacity:1"), (3.4, "opacity:.5"), ((6, 14.4), "opacity:.28"), ((15.4, T), "opacity:0")], rest="opacity:.28;")
    d.style(f"@keyframes spin{{to{{transform:rotate(20deg)}}}}.spin{{transform-origin:{CX}px {CY}px;animation:spin 5s linear infinite}}")
    d.add(f'<g class="burst"><path class="spin" d="{rays}" fill="#5B53FF"/></g>')

    # the name: letters jump with the shock wave, nearest first, and a foil stripe runs through them
    letters, outline = [], ""
    for word_, y in (("ANKAN", 258), ("BASU", 496)):
        x = 44
        for ch in word_:
            g, adv = glyph("d", ch)
            k = 322 / EM
            letters.append((x + adv * k / 2, y, f'<path transform="translate({x:.1f} {y}) scale({k})" fill="{ICE}" fill-rule="evenodd" d="{g}"/>'))
            outline += f'<path transform="translate({x:.1f} {y}) scale({k})" clip-rule="evenodd" d="{g}"/>'
            x += adv * k
    for i, (mid, y, svg) in enumerate(letters):
        t = 1.6 + (CX - 190 - mid) / 1150
        kf(d, f"j{i}", [((0, t), "transform:none"), (t + .13, f"transform:translateY(-{22 + i % 3 * 7}px) rotate({(-1) ** i * 4}deg)"), (t + .34, "transform:translateY(5px)"), ((t + .5, T), "transform:none")], rest=f"transform-origin:{mid:.0f}px {y}px;")
        d.add(f'<g class="j{i}">{svg}</g>')
    d.defs.append(f'<clipPath id="name">{outline}</clipPath>')
    kf(d, "stripe", [((0, 3.4), "transform:translateX(-420px)"), ((5.6, T), "transform:translateX(1000px)")], rest="transform:translateX(-420px);")
    d.add(f'<g clip-path="url(#name)"><path class="stripe" d="M120 0H330L170 640H-40Z" fill="url(#foil)"/></g>')

    # tape with moving lettering
    phrase = "   /   ".join(["sudo hire ankan", "exit code 0", "works on your machine too", "O(1) of 1", "cache me if you can", "it was DNS",
                             "0 merge conflicts with HR", "there is no place like 127.0.0.1", "git blame coffee", ""])
    pw = measure(phrase, 34, "d", 1)
    d.style(f"@keyframes tape{{to{{transform:translateX(-{pw:.1f}px)}}}}.tape{{animation:tape 34s linear infinite}}")
    d.add(f'<g transform="rotate(-2.2 600 586)">{rect(-30, 556, 1270, 58, CORAL)}<g class="tape">'
          + d.text(phrase * 2, -20, 597, 34, "d", INK, track=1) + "</g></g>")

    # ---- the card. It tilts by squeezing and skewing, and its layers shift against each other
    x, y = CX - CW / 2, CY - CH / 2
    org = f"transform-origin:{CX}px {CY}px;"
    kf(d, "rise", [((0, 1.7), "transform:translateY(34px) scale(.86)"), (2.7, "transform:translateY(-14px) scale(1.04)"), ((3.3, 14.3), "transform:none"), ((15.3, T), "transform:translateY(34px) scale(.86)")], rest=org)
    d.style(f"@keyframes tilt{{0%,100%{{transform:scaleX(.95) skewY(-3.2deg)}}50%{{transform:scaleX(.95) skewY(3.2deg)}}25%,75%{{transform:scaleX(1) skewY(0)}}}}.tilt{{{org}animation:tilt 5s linear infinite}}"
            "@keyframes far{0%,100%{transform:translateX(13px)}50%{transform:translateX(-13px)}}.far{animation:far 5s ease-in-out infinite}"
            "@keyframes near{0%,100%{transform:translateX(-7px)}50%{transform:translateX(7px)}}.near{animation:near 5s ease-in-out infinite}")
    kf(d, "front", [((0, 8.6), "transform:scaleX(1)"), ((8.85, 13.45), "transform:scaleX(0)"), ((13.7, T), "transform:scaleX(1)")], rest=org, ease="ease-in")
    kf(d, "back", [((0, 8.85), "transform:scaleX(0)"), ((9.1, 13.2), "transform:scaleX(1)"), ((13.45, T), "transform:scaleX(0)")], rest=org + "transform:scaleX(0);", ease="ease-in")
    d.add('<g class="rise"><g class="tilt"><g class="front">')
    d.add(rect(x, y, CW, CH, "url(#foil)", 20), rect(x + 11, y + 11, CW - 22, CH - 22, ICE, 12))
    d.add(d.text("Ankan Basu", x + 24, y + 48, 38, "d"), d.text("CGPA", x + CW - 76, y + 47, 19, "b", CORAL, "end"), d.text("9.04", x + CW - 24, y + 48, 34, "d", CORAL, "end"))
    wx, wy, ww, wh = x + 22, y + 60, CW - 44, 226
    d.defs.append(f'<clipPath id="win"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="8"/></clipPath>'
                  f'<clipPath id="bust"><path d="M{wx} {wy - 12}H{wx + ww}V{wy + wh - 8}a8 8 0 0 1 -8 8H{wx + 8}a8 8 0 0 1 -8 -8Z"/></clipPath>')
    rng = np.random.default_rng(3)
    stars = lambda n: "".join(f"M{a:.0f} {b:.0f}h0" for a, b in zip(rng.uniform(wx - 12, wx + ww + 12, n), rng.uniform(wy, wy + wh, n)))
    cone = "".join(f"M{CX} {wy + 130}L{CX + 330 * np.cos(a):.0f} {wy + 130 + 330 * np.sin(a):.0f}L{CX + 330 * np.cos(a + .2):.0f} {wy + 130 + 330 * np.sin(a + .2):.0f}Z" for a in np.arange(12) * np.pi / 6)
    d.style(f"@keyframes cone{{to{{transform:rotate(60deg)}}}}.cone{{transform-origin:{CX}px {wy + 130}px;animation:cone 9s linear infinite}}"
            "@keyframes tw{0%,100%{opacity:1}50%{opacity:.25}}.tw{animation:tw 1.6s steps(3) infinite}")
    d.add(f'<g clip-path="url(#win)">{rect(wx, wy, ww, wh, INK)}<path class="cone" d="{cone}" fill="{BLUE}"/><g class="far">'
          f'<path d="{stars(38)}" stroke="{ICE}" stroke-width="3" stroke-linecap="round"/><path class="tw" d="{stars(16)}" stroke="{YELLOW}" stroke-width="6" stroke-linecap="round"/>'
          f'<circle cx="{wx + 44}" cy="{wy + 56}" r="25" fill="{CORAL}"/><ellipse cx="{wx + 44}" cy="{wy + 56}" rx="43" ry="9" fill="none" stroke="{YELLOW}" stroke-width="5" transform="rotate(-18 {wx + 44} {wy + 56})"/>'
          f'<path d="M{wx + 20} {wy + 48}a25 25 0 0 1 48 0Z" fill="{CORAL}"/><circle cx="{wx + ww - 34}" cy="{wy + 44}" r="17" fill="{MINT}"/><circle cx="{wx + ww - 40}" cy="{wy + 40}" r="4" fill="#5FCBA8"/><circle cx="{wx + ww - 29}" cy="{wy + 50}" r="3" fill="#5FCBA8"/></g></g>')
    dots, shape = portrait(photo, 0, 0, 204, 3.4)
    d.add(f'<g clip-path="url(#bust)"><g class="near"><g transform="translate({CX - 101} {wy - 14})"><path d="{shape}" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="11" stroke-linejoin="round"/>'
          f'<g stroke="{INK}" stroke-linecap="round">{dots}</g></g></g></g>')
    d.add(rect(wx, wy + wh + 8, ww, 34, INK, 6), d.text("SDE Intern, Prosperr.io", CX, wy + wh + 33, 25, "d", MINT, "middle"))
    for i, (move, what, hit) in enumerate((("Exactly Once", "0 oversold at 2,000 tries a second", "2K"), ("Coffee Loop", "while (awake) ship();", "∞"))):
        yy = wy + wh + 72 + i * 50
        d.add(f'<circle cx="{wx + 13}" cy="{yy - 1}" r="13" fill="{(CORAL, BLUE)[i]}"/>', f'<path d="M{wx + 15} {yy - 10}l-8 11h6l-2 9l8 -11h-6Z" fill="#FFFFFF"/>' if i == 0 else f'<path d="M{wx + 6} {yy - 6}h11v7a5 5 0 0 1 -11 0ZM{wx + 17} {yy - 4}a3.5 3.5 0 0 1 0 6" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="1.5"/>')
        d.add(d.text(move, wx + 34, yy + 4, 27, "d"), d.text(what, wx + 34, yy + 23, 16.5, "r"))
        d.add(d.text(hit, wx + ww, yy + 5, 32, "d", INK, "end") if i == 0 else
              f'<path d="M{wx + ww - 22} {yy + 2}c-7 -10 -20 -10 -20 0s13 10 20 0s20 -10 20 0s-13 10 -20 0Z" fill="none" stroke="{INK}" stroke-width="5"/>')
    d.add(d.text("B.Tech CSE, LPU", wx, y + CH - 25, 18, "r"), d.text("ultra rare, 1 of 1", wx + ww, y + CH - 25, 18, "b", CORAL, "end"))
    # holographic film over everything
    d.defs.append(f'<clipPath id="face"><rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="20"/></clipPath>')
    d.style("@keyframes glare{0%,100%{transform:translateX(-250px)}50%{transform:translateX(250px)}}.glare{animation:glare 5s ease-in-out infinite}.film{mix-blend-mode:color}.lite{mix-blend-mode:soft-light}")
    d.add(f'<g clip-path="url(#face)"><rect class="film" x="{x}" y="{y}" width="{CW}" height="{CH}" fill="url(#shine)" opacity=".17"/>'
          f'<g class="glare"><path d="M{CX - 50} {y - 10}H{CX + 70}L{CX - 10} {y + CH + 10}H{CX - 130}Z" fill="#FFFFFF" opacity=".16"/><path d="M{CX + 90} {y - 10}h26l-80 {CH + 20}h-26Z" fill="#FFFFFF" opacity=".16"/></g></g></g>')

    # ---- its back
    d.add('<g class="back">', rect(x, y, CW, CH, "url(#foil)", 20), rect(x + 11, y + 11, CW - 22, CH - 22, MINT, 12))
    d.add(d.text("Care", CX, y + 82, 66, "d", anchor="middle"), d.text("instructions", CX, y + 126, 50, "d", anchor="middle"))
    for i, s in enumerate(["Give one hard problem.", "Pour coffee till it compiles.", "Thread-safe at peak load.", "Retries with backoff.", "Never deploy on Friday."]):
        yy = y + 176 + i * 37
        d.add(rect(x + 36, yy - 15, 13, 13, INK, 2), d.text(s, x + 62, yy, 25, "b"))
    d.add(barcode("ANKAN123BASU", x + 32, y + 352, CW - 64, 44, INK), rect(x + 11, y + 414, CW - 22, 46, INK), d.text("Stock left: 1", CX, y + 447, 32, "d", MINT, "middle"))
    d.add("</g></g></g>")

    # ---- the pack in front of it: shakes, loses its top, drops away
    px, py, pw_, ph = CX - 194, CY - 258, 388, 520
    cut = py + 74
    zig = lambda yy, up: "".join(f"L{px + pw_ - (i + .5) * pw_ / 24:.1f} {yy - up}L{px + pw_ - (i + 1) * pw_ / 24:.1f} {yy}" for i in range(24))
    kf(d, "pack", [((0, .25), "transform:none"), (.4, "transform:translate(-8px,2px) rotate(-2deg)"), (.55, "transform:translate(9px,-3px) rotate(2.4deg)"), (.7, "transform:translate(-10px,2px) rotate(-3deg)"),
                   (.85, "transform:translate(11px,-4px) rotate(3deg)"), (1, "transform:translate(-12px,0) rotate(-3deg)"), (1.15, "transform:translate(12px,-4px) rotate(3deg)"), ((1.4, 1.75), "transform:scale(1.03)"),
                   ((2.6, 14.4), "transform:translateY(660px) rotate(7deg)"), ((15.5, T), "transform:none")], rest=f"transform-origin:{CX}px {CY + 120}px;transform:translateY(660px);")
    kf(d, "lid", [((0, 1.4), "transform:none;opacity:1"), (1.75, "transform:translate(6px,-10px) rotate(17deg);opacity:1"), (2.45, "transform:translate(190px,-300px) rotate(150deg);opacity:1"), (2.5, "transform:translate(190px,-300px) rotate(150deg);opacity:0"),
                  (2.7, "transform:none;opacity:0"), (14.4, "transform:none;opacity:0"), ((14.5, T), "transform:none;opacity:1")], rest=f"transform-origin:{px + pw_}px {py + 40}px;", ease="ease-in")
    crimp = lambda yy: "".join(f"M{px + 8 + i * 12.4:.1f} {yy}v26" for i in range(31))
    d.add('<g class="pack">', f'<path d="M{px} {cut}{"".join(f"L{px + (i + .5) * pw_ / 24:.1f} {cut + 9}L{px + (i + 1) * pw_ / 24:.1f} {cut}" for i in range(24))}V{py + ph}{zig(py + ph, 9)}Z" fill="url(#foil)"/>')
    d.add(rect(px, cut + 46, pw_, 300, INK), f'<path d="{crimp(py + ph - 42)}" stroke="{INK}" stroke-width="3" opacity=".35"/>')
    d.add(f'<g transform="translate({CX - 101} {cut + 62}) scale(1)"><path d="{shape}" fill="{BLUE}"/></g>', d.text("?", CX, cut + 244, 190, "d", YELLOW, "middle"))
    d.add(rect(px, cut + 278, pw_, 68, CORAL), d.text("Who is that engineer?", CX, cut + 324, 42, "d", INK, "middle"), d.text("1 card inside. No restock.", CX, cut + 384, 28, "b", INK, "middle"))
    d.add(f'<g class="lid"><path d="M{px} {py}{"".join(f"L{px + (i + .5) * pw_ / 24:.1f} {py + 9}L{px + (i + 1) * pw_ / 24:.1f} {py}" for i in range(24))}V{cut}{zig(cut, -9)}Z" fill="url(#foil)"/>'
          f'<path d="{crimp(py + 14)}" stroke="{INK}" stroke-width="3" opacity=".35"/><path d="M{px} {cut - 14}H{px + pw_}" stroke="{INK}" stroke-width="3" stroke-dasharray="9 7"/>' + d.text("tear here", px + pw_ - 16, cut - 20, 18, "b", INK, "end") + "</g></g>")

    # sparks
    for i in range(26):
        a, r = i / 26 * 2 * np.pi, 210 + i * 71 % 190
        dx, dy = np.cos(a) * r, np.sin(a) * r * .8 - 60
        kf(d, f"k{i}", [((0, 1.55), "transform:scale(0);opacity:1"), (1.6, "transform:scale(1);opacity:1"), (2.5, f"transform:translate({dx:.0f}px,{dy:.0f}px) rotate(220deg);opacity:1"), (3.6, f"transform:translate({dx * 1.1:.0f}px,{dy + 330:.0f}px) rotate(560deg);opacity:1"), ((4, T), f"transform:translate({dx * 1.12:.0f}px,{dy + 420:.0f}px) rotate(640deg);opacity:0")],
           rest=f"transform-origin:{CX}px 160px;transform:scale(0);", ease="ease-out")
        d.add(f'<rect class="k{i}" x="{CX - 7}" y="153" width="14" height="{14 if i % 2 else 8}" fill="{[CORAL, MINT, LILAC, YELLOW][i % 4]}"/>')
    d.add("</g>")
    d.save("banner.svg")


if __name__ == "__main__":
    main(sys.argv[1])
