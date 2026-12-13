"""Small SVG toolkit: text becomes outlines, so it looks the same on every device."""
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BLUE, ICE, INK, CORAL, MINT, LILAC = "#2B22E8", "#E9EEFF", "#100C3A", "#FF4A5E", "#8FF0D0", "#C9B8FF"
ROOT = Path(__file__).resolve().parent.parent
FONT = "C:/Windows/Fonts/bahnschrift.ttf"
EM = 400  # units per em in the SVG
FINE = 4  # tracing happens at this multiple, so edges stay smooth
STYLES = {"d": (700, 75), "b": (600, 80), "r": (400, 88)}  # weight, width
_fonts, _glyphs = {}, {}


def font(style):
    if style not in _fonts:
        f = ImageFont.truetype(FONT, EM * FINE)
        f.set_variation_by_axes(list(STYLES[style]))
        _fonts[style] = f
    return _fonts[style]


def glyph(style, ch):
    """Outline and advance width of one character, traced at EM pixels."""
    key = style + ch
    if key not in _glyphs:
        f = font(style)
        big = EM * FINE
        im = Image.new("L", (big * 2, big * 2))
        ImageDraw.Draw(im).text((big // 2, big * 7 // 5), ch, font=f, fill=255, anchor="ls")
        mask = (np.array(im) > 127).astype("uint8")
        d = ""
        for c in cv2.findContours(mask, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0]:
            pts = cv2.approxPolyDP(c, 1.6, True)[:, 0]
            if len(pts) > 2:
                pts = (pts - [big // 2, big * 7 // 5]) / FINE
                d += "M" + "L".join(f"{x:g} {y:g}" for x, y in pts.round(1)) + "Z"
        _glyphs[key] = (d, f.getlength(ch) / FINE)
    return _glyphs[key]


def measure(s, size, style="b", track=0):
    return sum(glyph(style, c)[1] for c in s) * size / EM + track * max(len(s) - 1, 0)


def word(s, cx, y, size, fill):
    """A word in an Indian script, centred on cx. Letters join, so the word is traced as one shape."""
    f = ImageFont.truetype("C:/Windows/Fonts/Nirmala.ttc", 400, index=1, layout_engine=ImageFont.Layout.RAQM)
    w = int(f.getlength(s))
    im = Image.new("L", (w + 400, 1000))
    ImageDraw.Draw(im).text((200, 600), s, font=f, fill=255, anchor="ls")
    d = ""
    for c in cv2.findContours((np.array(im) > 127).astype("uint8"), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0]:
        pts = cv2.approxPolyDP(c, 1.2, True)[:, 0]
        if len(pts) > 2:
            d += "M" + "L".join(f"{x - 200 - w // 2} {v - 600}" for x, v in pts) + "Z"
    return f'<path transform="translate({cx} {y}) scale({size / 400:.4f})" fill="{fill}" fill-rule="evenodd" d="{d}"/>'


class Doc:
    def __init__(self, w, h, title, desc, uid):
        self.w, self.h, self.title, self.desc, self.uid = w, h, title, desc, uid
        self.body, self.css, self.defs, self.used = [], [], [], {}

    def add(self, *parts):
        self.body.extend(parts)

    def style(self, css):
        self.css.append(css)

    def text(self, s, x, y, size, style="b", fill=INK, anchor="start", track=0, extra=""):
        k = size / EM
        w = measure(s, size, style, track)
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        pen, uses = 0, ""
        for ch in s:
            d, adv = glyph(style, ch)
            if d:
                gid = self.used.setdefault(style + ch, (f"{self.uid}{len(self.used)}", d))[0]
                uses += f'<use href="#{gid}" x="{pen:.0f}"/>'
            pen += adv + track / k
        return f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f})" fill="{fill}"{extra}>{uses}</g>'

    def save(self, name):
        glyphs = "".join(f'<path id="{i}" fill-rule="evenodd" d="{d}"/>' for i, d in self.used.values())
        css = "".join(self.css) + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
        out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
               f'height="{self.h}" role="img"><title>{self.title}</title><desc>{self.desc}</desc>'
               f"<style>{css}</style><defs>{glyphs}{''.join(self.defs)}</defs>{''.join(self.body)}</svg>")
        path = ROOT / "assets" / name
        path.write_text(out, encoding="utf-8")
        print(f"{name:22} {len(out) // 1024} KB")


def rect(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" {extra}/>'


CODE128 = ("212222 222122 222221 121223 121322 131222 122213 122312 132212 221213 221312 231212 112232 122132 122231 "
           "113222 123122 123221 223211 221132 221231 213212 223112 312131 311222 321122 321221 312212 322112 322211 "
           "212123 212321 232121 111323 131123 131321 112313 132113 132311 211313 231113 231311 112133 112331 132131 "
           "113123 113321 133121 313121 211331 231131 213113 213311 213131 311123 311321 331121 312113 312311 332111 "
           "314111 221411 431111 111224 111422 121124 121421 141122 141221 112214 112412 122114 122411 142112 142211 "
           "241211 221114 413111 241112 134111 111242 121142 121241 114212 124112 124211 411212 421112 421211 212141 "
           "214121 412121 111143 111341 131141 114113 114311 411113 411311 113141 114131 311141 411131 211412 211214 "
           "211232 2331112").split()
assert len(CODE128) == 107 and len(set(CODE128)) == 107 and all(sum(map(int, c)) == 11 for c in CODE128[:106])


def barcode(s, x, y, w, h, fill):
    """A real Code 128 barcode of s."""
    codes = [104] + [ord(c) - 32 for c in s]
    codes.append((104 + sum(i * c for i, c in enumerate(codes[1:], 1))) % 103)
    runs = "".join(CODE128[c] for c in codes + [106])
    unit, pen, d = w / sum(map(int, runs)), x, ""
    for i, n in enumerate(map(int, runs)):
        if i % 2 == 0:
            d += f"M{pen:.2f} {y}h{n * unit:.2f}v{h}h-{n * unit:.2f}z"
        pen += n * unit
    return f'<path d="{d}" fill="{fill}"/>'
