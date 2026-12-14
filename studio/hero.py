"""The banner: a swing tag that sways on its string and flips to its care instructions."""
import sys

import cv2
import numpy as np

from kit import *


def portrait(path, x, y, w, pitch=4.7):
    """Ink-dot portrait. The background is removed first."""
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
                   + "".join(f"M{a:.1f} {b:.1f}h0" for a, b in pts) + '"/>' for r, pts in sorted(levels.items())), ph


def main(photo):
    d = Doc(1200, 640, "Ankan Basu, backend and mobile engineer, one of one",
            "The name Ankan Basu in huge letters next to a product tag with an ink-dot portrait. The tag sways on a "
            "string, then flips to show care instructions.", "h")
    d.add(rect(0, 0, 1200, 640, BLUE, 22))
    d.defs.append('<clipPath id="frame"><rect width="1200" height="640" rx="22"/></clipPath>'
                  '<linearGradient id="foil" x1="0" y1="0" x2="1" y2="1">'
                  + "".join(f'<stop offset="{i / 6:.2f}" stop-color="{c}"/>' for i, c in enumerate(
                      [MINT, "#FFFFFF", LILAC, "#FF9FB0", "#FFF3B8", MINT, LILAC]))
                  + '<animateTransform attributeName="gradientTransform" type="rotate" values="0 .5 .5;360 .5 .5" '
                    'dur="9s" repeatCount="indefinite"/></linearGradient>')
    d.add('<g clip-path="url(#frame)">')
    d.add(d.text("ANKAN", 44, 258, 322, "d", ICE), d.text("BASU", 44, 496, 322, "d", ICE))

    # Tape with moving lettering
    phrase = "   /   ".join(["sudo hire ankan", "exit code 0", "works on your machine too", "O(1) of 1", "cache me if you can", "it was DNS",
                             "0 merge conflicts with HR", "there is no place like 127.0.0.1", "git blame coffee", ""])
    pw = measure(phrase, 34, "d", 1)
    d.style(f"@keyframes tape{{to{{transform:translateX(-{pw:.1f}px)}}}}.tape{{animation:tape 34s linear infinite}}")
    d.add(f'<g transform="rotate(-2.2 600 586)">{rect(-30, 556, 1270, 58, CORAL)}<g class="tape">'
          + d.text(phrase * 2, -20, 597, 34, "d", INK, track=1) + "</g></g>")

    # Tag geometry: the string hangs from (cx, -30)
    cx, x, y, w, h = 950, 775, 88, 350, 500
    cut = 62
    shape = (f"M{x + cut} {y}H{x + w - cut}L{x + w} {y + cut}V{y + h - 14}a14 14 0 0 1-14 14H{x + 14}"
             f"a14 14 0 0 1-14-14V{y + cut}Z")
    hole = f"M{cx - 13} {y + 30}a13 13 0 1 0 26 0a13 13 0 1 0-26 0Z"
    d.style("@keyframes sway{0%,100%{transform:rotate(-2.4deg)}50%{transform:rotate(2.4deg)}}"
            f".sway{{transform-origin:{cx}px -30px;animation:sway 5.5s ease-in-out infinite}}"
            "@keyframes front{0%,52%{transform:scaleX(1)}54.5%,92%{transform:scaleX(0)}94.5%,100%{transform:scaleX(1)}}"
            "@keyframes back{0%,54.5%{transform:scaleX(0)}57%,89.5%{transform:scaleX(1)}92%,100%{transform:scaleX(0)}}"
            f".front,.back{{transform-origin:{cx}px 300px}}.back{{transform:scaleX(0)}}"
            ".front{animation:front 15s ease-in-out infinite}.back{animation:back 15s ease-in-out infinite}")
    d.add('<g class="sway">')
    d.add(f'<path d="M{cx - 5} -30C{cx - 26} 30 {cx + 10} 70 {cx - 3} {y + 24}M{cx + 5} -30C{cx + 24} 24 {cx - 14} 66 '
          f'{cx + 4} {y + 24}" fill="none" stroke="{CORAL}" stroke-width="5" stroke-linecap="round"/>')

    # Front
    dots, ph = portrait(photo, 0, 0, 206, 3.9)
    d.defs.append(f'<clipPath id="photo"><rect x="{x + 44}" y="{y + 62}" width="262" height="236"/></clipPath>')
    d.add('<g class="front">', f'<path d="{shape}{hole}" fill="{ICE}" fill-rule="evenodd"/>')
    d.add(rect(x + 44, y + 62, 262, 236, LILAC))
    d.add(f'<g clip-path="url(#photo)"><g transform="translate({x + 72} {y + 60})" stroke="{INK}" '
          f'stroke-linecap="round">{dots}</g></g>')
    d.add(d.text("Ankan Basu", x + 26, y + 344, 46, "d"))
    d.add(d.text("Backend and mobile", x + 26, y + 371, 23, "r"))
    for i, (a, b) in enumerate([("Now at", "Prosperr.io, intern"), ("From", "LPU, CSE, 9.04 CGPA")]):
        yy = y + 405 + i * 26
        d.add(d.text(a, x + 26, yy, 20, "r", BLUE), d.text(b, x + 92, yy, 20, "b"))
    d.add(barcode("ANKAN123BASU", x + 26, y + 446, 298, 34, INK))
    sx, sy = x + 296, y + 322
    star = "".join(f"{'M' if i == 0 else 'L'}{sx + (48 if i % 2 else 41) * np.cos(i * np.pi / 18):.1f} "
                   f"{sy + (48 if i % 2 else 41) * np.sin(i * np.pi / 18):.1f}" for i in range(36)) + "Z"
    d.add(f'<g transform="rotate(12 {sx} {sy})"><path d="{star}" fill="url(#foil)"/>'
          + d.text("1 of 1", sx, sy + 11, 33, "d", INK, "middle") + "</g></g>")

    # Back
    d.add('<g class="back">', f'<path d="{shape}{hole}" fill="{MINT}" fill-rule="evenodd"/>')
    d.add(d.text("Care", cx, y + 124, 66, "d", anchor="middle"), d.text("instructions", cx, y + 168, 50, "d", anchor="middle"))
    lines = ["Give one hard problem.", "Pour coffee till it compiles.", "Thread-safe at peak load.",
             "Retries with backoff.", "Never deploy on Friday."]
    for i, s in enumerate(lines):
        yy = y + 222 + i * 42
        d.add(rect(x + 36, yy - 15, 13, 13, INK, 2), d.text(s, x + 62, yy, 25, "b"))
    d.add(rect(x, y + 428, w, 50, INK), d.text("Stock left: 1", cx, y + 463, 32, "d", MINT, "middle"))
    d.add("</g></g></g>")
    d.save("banner.svg")


if __name__ == "__main__":
    main(sys.argv[1])
