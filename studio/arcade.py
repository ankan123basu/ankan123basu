"""The arcade: link cabinets, the boss fight and the bag check."""
import math

from kit import *

YELLOW = "#FFF3B8"


def kf(d, cls, dur, steps, rest="", ease="linear", extra=""):
    """Animate .cls. steps: (percent or (from, to), css). rest: the look without motion."""
    css = ""
    for at, decl in steps:
        at = at if isinstance(at, tuple) else (at,)
        css += ",".join(f"{a:g}%" for a in at) + "{" + decl + "}"
    d.style(f"@keyframes {cls}{{{css}}}.{cls}{{{rest}animation:{cls} {dur}s {ease} infinite{extra}}}")


def pixels(rows, x, y, s, colours):
    """Pixel art from strings. Each letter is a colour, a dot is empty."""
    out = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != ".":
                out[ch] = out.get(ch, "") + f"M{x + i * s} {y + j * s}h{s}v{s}h-{s}z"
    return "".join(f'<path fill="{colours[c]}" d="{p}"/>' for c, p in out.items())


# ------------------------------------------------------------------ cabinets

def pong(d, x, y, w, h):
    d.add(f'<path d="M{x + w / 2} {y + 8}V{y + h - 8}" stroke="{ICE}" stroke-width="4" stroke-dasharray="8 9" opacity=".5"/>')
    kf(d, "pl", 2.4, [((0, 100), "transform:translateY(-26px)"), (50, "transform:translateY(24px)")], ease="ease-in-out")
    kf(d, "pr", 2.4, [((0, 100), "transform:translateY(22px)"), (50, "transform:translateY(-20px)")], ease="ease-in-out")
    kf(d, "bx", 2.4, [((0, 100), "transform:translateX(-62px)"), (50, "transform:translateX(62px)")])
    kf(d, "by", 1.9, [((0, 100), "transform:translateY(-30px)"), (50, "transform:translateY(30px)")], ease="ease-in-out")
    cy = y + h / 2
    d.add(f'<g class="pl">{rect(x + 14, cy - 24, 10, 48, CORAL)}</g><g class="pr">{rect(x + w - 24, cy - 24, 10, 48, MINT)}</g>')
    d.add(f'<g class="bx"><g class="by">{rect(x + w / 2 - 23, cy - 16, 46, 30, ICE, 6)}<path d="M{x + w / 2 - 12} {cy + 12}v12l12 -12z" fill="{ICE}"/>'
          + d.text("hi", x + w / 2, cy + 8, 25, "d", INK, "middle") + "</g></g>")


BUG = ["..a..a..", "..aaaa..", ".a.aa.a.", "aaaaaaaa", "a.aaaa.a", "a.a..a.a"]


def invaders(d, x, y, w, h):
    kf(d, "march", 4, [((0, 100), "transform:translateX(-16px)"), (50, "transform:translateX(16px)")], ease="steps(8)")
    d.add('<g class="march">')
    for i in range(8):
        bx, by = x + 30 + i % 4 * 44, y + 14 + i // 4 * 32
        boom = i == 5
        if boom:
            kf(d, "pop", 2, [((0, 44), "opacity:1"), ((45, 92), "opacity:0"), (100, "opacity:1")])
        d.add(f'<g{" class=" + chr(34) + "pop" + chr(34) if boom else ""}>{pixels(BUG, bx, by, 3.6, {"a": [MINT, LILAC][i // 4]})}</g>')
    d.add("</g>")
    cx = x + 88
    kf(d, "mail", 2, [(0, "transform:none;opacity:1"), (44, "transform:translateY(-72px);opacity:1"), ((45, 99), "transform:translateY(-72px);opacity:0"), (100, "transform:none;opacity:0")])
    d.add(f'<g class="mail">{rect(cx - 13, y + h - 46, 26, 18, ICE, 2)}<path d="M{cx - 13} {y + h - 45}l13 10l13 -10" fill="none" stroke="{CORAL}" stroke-width="3"/></g>')
    d.add(pixels(["...a...", "..aaa..", "aaaaaaa", "aaaaaaa"], cx - 17.5, y + h - 26, 5, {"a": CORAL}))


def blocks(d, x, y, w, h):
    s, ox = 14, x + 45
    stack = ["a.bbcc.aab", "aabbcc.cab", "dda.b..ccc".replace(".", "d"), "dabbcddcca"]
    cols = {"a": CORAL, "b": MINT, "c": LILAC, "d": YELLOW}
    rows = [r[:6] + "." + r[7:] for r in ("aadbbc.ddb", "dabbcc.adb", "ddabca.ccc", "dabbcd.cca")]
    top = y + h - 4 * s - 6
    d.add(f'<path d="M{ox - 4} {y + 4}V{y + h - 3}H{ox + 10 * s + 4}V{y + 4}" fill="none" stroke="{ICE}" stroke-width="4"/>')
    kf(d, "rows", 4, [((0, 56), "opacity:1"), (59, "opacity:.1"), (62, "opacity:1"), (65, "opacity:.1"), ((68, 90), "opacity:0"), (94, "opacity:1"), (100, "opacity:1")])
    kf(d, "drop", 4, [(0, f"transform:translateY(-{top - y + 4 * s}px)"), ((50, 62), "transform:none;opacity:1"), ((68, 100), "transform:none;opacity:0")], ease="steps(9)")
    d.add(f'<g class="rows">{pixels(rows, ox, top, s, cols)}</g><g class="drop">{rect(ox + 6 * s, top, s, 4 * s, "#FFFFFF")}</g>')
    kf(d, "won", 4, [((0, 66), "opacity:0"), ((69, 90), "opacity:1"), ((94, 100), "opacity:0")], rest="opacity:0;")
    d.add(f'<g class="won">' + d.text("Accepted", x + w / 2, y + h / 2 + 16, 44, "d", MINT, "middle") + "</g>")


def runner(d, x, y, w, h):
    g = y + h - 22
    d.add(rect(x, g, w, 5, ICE))
    kf(d, "scroll", 1.5, [(0, "transform:none"), (100, f"transform:translateX(-{w / 2:.0f}px)")])
    bars = "".join(rect(x + w * .48 + k * w / 2 + j * 11, g - hh, 9, hh, c) for k in range(3) for j, (hh, c) in enumerate(((18, YELLOW), (32, LILAC), (24, CORAL))))
    d.add(f'<g class="scroll">{bars}</g>')
    kf(d, "leap", 1.5, [((0, 12), "transform:none;animation-timing-function:cubic-bezier(.2,.7,.5,1)"), (46, "transform:translateY(-62px);animation-timing-function:cubic-bezier(.5,0,.8,.3)"), ((80, 100), "transform:none")])
    man = ["..aaa..", "..aba..", "..aaa..", ".cccc..", "c.ccc.c", "..ccc..", ".d..d..", ".d...d."]
    d.add(f'<g class="leap">{pixels(man, x + 26, g - 40, 5, {"a": "#C68A5E", "b": INK, "c": MINT, "d": ICE})}</g>')
    d.add(d.text("2:00:00", x + w - 12, y + 30, 25, "d", YELLOW, "end"))


def cabinets():
    for name, label, sub, body, ink, game in (
            ("linkedin", "LinkedIn", "player 2 wanted", BLUE, ICE, pong), ("email", "Email", "fire a hard problem", CORAL, INK, invaders),
            ("leetcode", "LeetCode", "watch me stack", MINT, INK, blocks), ("codeforces", "Codeforces", "beat the clock", LILAC, INK, runner)):
        W, H = 290, 400
        d = Doc(W, H, label, f"An arcade cabinet that opens {label}. {sub}.", "a")
        dark = INK if body != INK else BLUE
        d.add(f'<path d="M22 8H268a12 12 0 0 1 12 12L276 226L288 300V388a10 10 0 0 1 -10 10H12a10 10 0 0 1 -10 -10V300L14 226L10 20A12 12 0 0 1 22 8Z" fill="{body}"/>')
        # sign with running bulbs
        d.add(rect(22, 18, 246, 58, dark, 8), d.text(label, 145, 62, 43, "d", ICE if body == BLUE else body, "middle"))
        d.style("@keyframes bulb{0%,100%{opacity:1}50%{opacity:.2}}.bulb{animation:bulb .8s steps(2) infinite}.odd{animation-delay:-.4s}")
        for odd in (0, 1):
            dots = "".join(f"M{30 + i * 10} {yy}h0" for yy in (23, 71) for i in range(24) if i % 2 == odd)
            d.add(f'<path class="bulb{" odd" if odd else ""}" d="{dots}" stroke="{YELLOW}" stroke-width="4" stroke-linecap="round"/>')
        # screen
        d.defs.append('<clipPath id="scr"><rect x="32" y="92" width="226" height="134" rx="8"/></clipPath>')
        d.add(rect(24, 84, 242, 150, "#05031A", 12), f'<g clip-path="url(#scr)">{rect(32, 92, 226, 134, dark)}')
        game(d, 32, 92, 226, 134)
        d.add(f'<path d="{"".join(f"M32 {yy}h226" for yy in range(94, 226, 4))}" stroke="#000" stroke-width="1.2" opacity=".22"/></g>')
        # controls
        d.style("@keyframes stick{0%,100%{transform:rotate(-16deg)}50%{transform:rotate(16deg)}}.stick{transform-origin:70px 284px;animation:stick 1.2s ease-in-out infinite}"
                "@keyframes press{0%,60%,100%{transform:none}75%{transform:translateY(5px)}}.press{animation:press 1s infinite}")
        d.add(f'<path d="M16 246H274L284 296H6Z" fill="{dark}"/>')
        d.add(f'<g class="stick">{rect(66, 250, 8, 34, ICE, 4)}<circle cx="70" cy="248" r="13" fill="{CORAL if body != CORAL else MINT}"/></g><ellipse cx="70" cy="284" rx="20" ry="6" fill="{ICE}"/>')
        for i, c in enumerate((YELLOW, MINT if body != MINT else CORAL, LILAC if body != LILAC else CORAL)):
            d.add(f'<g class="press" style="animation-delay:{i * -.33:.2f}s"><ellipse cx="{150 + i * 42}" cy="{272 - i % 2 * 5}" rx="15" ry="9" fill="{c}"/></g>')
        d.add(d.text(sub, 145, 333, 27, "b", ink, "middle"))
        d.style("@keyframes start{0%,55%{opacity:1}56%,100%{opacity:.15}}.start{animation:start 1.1s infinite}")
        d.add(rect(70, 348, 150, 34, dark, 6), '<g class="start">', d.text("press start", 145, 373, 26, "d", YELLOW, "middle"), "</g>")
        d.save(f"arcade-{name}.svg")


# ------------------------------------------------------------------ boss fight

def eyes(x, y, gap, r, look=-3, white=ICE):
    return "".join(f'<circle cx="{x + s * gap}" cy="{y}" r="{r}" fill="{white}"/><circle cx="{x + s * gap + look}" cy="{y + 1}" r="{r * .5:.1f}" fill="{INK}"/>' for s in (-1, 1))


def brows(x, y, gap, w=20, c=INK):
    return f'<path d="M{x - gap - w / 2} {y - 7}L{x - gap + w / 2} {y + 5}M{x + gap + w / 2} {y - 7}L{x + gap - w / 2} {y + 5}" stroke="{c}" stroke-width="7" stroke-linecap="round"/>'


def reaper(d):
    return (f'<path d="M70 -232L58 8" stroke="{LILAC}" stroke-width="10" stroke-linecap="round"/><path d="M72 -228C20 -262 -60 -240 -92 -178C-50 -212 10 -214 70 -200Z" fill="{ICE}"/>'
            f'<path d="M-66 0L-52 -120C-50 -196 50 -196 54 -120L70 0L46 -16L24 0L0 -16L-22 0L-44 -16Z" fill="{INK}"/><ellipse cx="-4" cy="-126" rx="38" ry="36" fill="#05031A"/>'
            + eyes(-6, -128, 15, 8, -2, CORAL) + d.text("kill -9", 2, -50, 34, "d", ICE, "middle"))


def clones(d):
    out, k = "", 0
    for row, n in enumerate((6, 5, 4, 3, 2)):  # twenty of them
        for i in range(n):
            x, y = (i - (n - 1) / 2) * 50, -row * 42
            out += f'<path d="M{x - 22} {y}v-13a6 6 0 0 0 0 -12v-13h44v13a6 6 0 0 0 0 12v13z" fill="{(MINT, LILAC, ICE)[(row + i) % 3]}"/>' + eyes(x, y - 23, 8, 5, -1.5, "#FFFFFF") + f'<path d="M{x - 7} {y - 9}h14" stroke="{INK}" stroke-width="3"/>'
            k += 1
    assert k == 20
    return out


def swarm(d):
    out = f'<path d="M-130 0C-160 -60 -120 -90 -128 -130C-100 -220 -40 -190 0 -226C50 -200 120 -210 122 -130C116 -80 160 -50 130 0Z" fill="{LILAC}"/>'
    k = 0
    for row, n in enumerate((10, 10, 10, 9, 7, 4)):  # fifty eyes
        for i in range(n):
            x, y = (i - (n - 1) / 2) * 24, -42 - row * 29
            r = 7 + (i * 3 + row) % 4
            out += f'<circle cx="{x:.0f}" cy="{y}" r="{r}" fill="#FFFFFF"/><circle cx="{x - 2:.0f}" cy="{y + 1}" r="{r * .5:.1f}" fill="{INK}"/>'
            k += 1
    assert k == 50
    return out + f'<path d="M-70 -16l14 -10l14 10l14 -10l14 10l14 -10l14 10l14 -10l14 10l14 -10l14 10" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'


def twins(d):
    def one(x, c, o):
        return (f'<g transform="translate({x} 0)" opacity="{o}"><path d="M-62 -150L-78 -196L-40 -172M62 -150L78 -196L40 -172" fill="{c}"/>{rect(-66, -178, 132, 150, c, 30)}{rect(-44, -32, 26, 32, c, 8)}{rect(18, -32, 26, 32, c, 8)}'
                + eyes(0, -126, 25, 15, -4, "#FFFFFF") + brows(0, -148, 25) + f'<path d="M-30 -76q30 -18 60 0" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>' + d.text("pay", 0, -42, 28, "d", INK, "middle") + "</g>")
    return one(46, MINT, .55) + one(-40, MINT, 1)


def clicks(d):
    arrow = "M0 0V150L38 116L64 176L94 163L68 104H118Z"
    small = "".join(f'<path transform="translate({x} {y}) rotate({r}) scale(.27)" d="{arrow}" fill="{c}" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>'
                    for x, y, r, c in ((-128, -60, -20, MINT), (-104, -170, 10, YELLOW), (-60, -236, -8, LILAC), (70, -232, 14, MINT), (104, -150, -14, LILAC), (112, -64, 12, YELLOW), (-70, -40, 4, LILAC), (62, -34, -10, MINT)))
    return small + f'<path transform="translate(-52 -206) scale(1.12)" d="{arrow}" fill="{ICE}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>' + eyes(-14, -112, 16, 12, -3, "#FFFFFF") + brows(-14, -130, 16, 20) + f'<path d="M-30 -84q16 -12 32 0" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'


def outage(d):
    bars = "".join(rect(-84, -196 + i * 62, 168, 54, INK, 8) + f'<circle cx="62" cy="{-169 + i * 62}" r="7" fill="{CORAL}"/>' for i in range(3))
    return (f'<path d="M84 -20C150 -10 130 40 176 6" fill="none" stroke="{INK}" stroke-width="9"/>{rect(170, -10, 26, 20, ICE, 4)}<path d="M196 -5h13M196 5h13" stroke="{ICE}" stroke-width="4"/>' + bars
            + f'<path d="M-52 -182l24 24m0 -24l-24 24M2 -182l24 24m0 -24l-24 24" stroke="{ICE}" stroke-width="7" stroke-linecap="round"/><path d="M-50 -100q25 -18 50 0t50 0" fill="none" stroke="{ICE}" stroke-width="6" stroke-linecap="round"/>' + d.text("503", -14, -32, 40, "d", CORAL, "middle"))


def boss():
    """Six rounds. Every result is real.

    DropZone: scripts/chaos.ps1. Untangle: ConcurrencyIntegrationTest. EktaSahyog: lowest rate in scripts/benchmark-load.js.
    Vaapsi: test_webhooks.py. BookMyCampus: test_concurrency.py. KrishiVaani: test_mandi_failure_serves_last_good_copy.
    """
    rounds = [("DropZone", "Sir Kill-9", reaper, "SIGKILL!", "Kills five parts,", "one sale for each", "1,000 of 1,000 sold", MINT, INK),
              ("KrishiVaani", "Error 503", outage, "OFFLINE!", "The market price", "site goes down", "Prices still shown", YELLOW, INK),
              ("Untangle", "The Clone Army", clones, "x20!", "Sends one ticket", "20 times at once", "1 ticket made", BLUE, ICE),
              ("EktaSahyog", "The Stampede", swarm, "FLOOD!", "50 connections,", "no breaks", "1,492 a second", ICE, INK),
              ("Vaapsi", "Déjà Vu", twins, "AGAIN!", "Sends the same", "payment alert twice", "Second ignored", LILAC, INK),
              ("BookMyCampus", "The Click Storm", clicks, "MINE! MINE!", "500 people click the", "same slot at once", "1 booking made", MINT, INK)]
    W, H, D = 1200, 720, 5
    T = D * len(rounds)
    d = Doc(W, H, "Boss fight: six projects against six ways to break them",
            " ".join(f"{p} against {m}: {a} {b}. Result: {r}." for p, m, _, _, a, b, r, *_ in rounds), "z")
    d.defs.append('<clipPath id="zc"><rect width="1200" height="720" rx="22"/></clipPath>')
    d.add('<g clip-path="url(#zc)">', rect(0, 0, W, H, CORAL))
    # arena: sun rays turning behind the fighters
    rays = "".join(f"M600 330L{600 + 1100 * math.cos(a):.0f} {330 + 1100 * math.sin(a):.0f}L{600 + 1100 * math.cos(a + .13):.0f} {330 + 1100 * math.sin(a + .13):.0f}Z" for a in (i * math.tau / 24 for i in range(24)))
    d.style("@keyframes rays{to{transform:rotate(30deg)}}.rays{transform-origin:600px 330px;animation:rays 4s linear infinite}")
    d.add(f'<path class="rays" d="{rays}" fill="#FF7383"/>')
    GY = 505
    d.add(rect(0, GY, W, 8, INK), rect(0, GY + 8, W, H, BLUE))
    # health bars
    for x, cls, c in ((48, "hp1", MINT), (672, "hp2", YELLOW)):
        d.add(rect(x, 34, 480, 40, INK, 8), f'<g class="{cls}">{rect(x + 6, 40, 468, 28, c, 4)}</g>')
    kf(d, "hp1", D, [((0, 31), "transform:scaleX(1)"), ((34, 99), "transform:scaleX(.58)"), (100, "transform:scaleX(1)")], rest="transform-origin:54px 0;")
    kf(d, "hp2", D, [((0, 51), "transform:scaleX(1)"), ((56, 99), "transform:scaleX(0)"), (100, "transform:scaleX(1)")], rest="transform-origin:1146px 0;")
    d.add(f'<circle cx="600" cy="54" r="42" fill="{INK}"/>')
    show = []
    for k in range(len(rounds)):
        a, b = k * D / T * 100, (k + 1) * D / T * 100
        steps = ([(0, "opacity:0")] if k else []) + [((a + .01 if k else 0, b - .01), "opacity:1")] + ([(b, "opacity:0"), (100, "opacity:0")] if k < len(rounds) - 1 else [(100, "opacity:0")])
        kf(d, f"g{k}", T, steps, rest=f"opacity:{int(k == 0)};", ease="step-end")
        show.append(f'<g class="g{k}">')
    # the moves are the same each round, so the whole fight needs only a few animations
    kf(d, "mon", D, [(0, "transform:translateX(460px)"), ((10, 23), "transform:none"), (27, "transform:translate(50px,0) rotate(7deg)"), (31, "transform:translate(-350px,-26px) rotate(-14deg)"),
                     ((38, 51), "transform:none"), (53, "transform:translate(26px,-12px) rotate(12deg)"), ((64, 99.9), "transform:translate(560px,-460px) rotate(500deg)"), (100, "transform:translateX(460px)")], rest="transform-origin:860px 400px;")
    kf(d, "hero", D, [(0, "transform:translateX(-460px)"), ((10, 30.5), "transform:none"), (32, "transform:scale(1.28,.5)"), (37, "transform:scale(.94,1.1)"), ((40, 44), "transform:none"), (47, "transform:translateX(-44px) rotate(-8deg)"),
                      (51.5, "transform:translate(352px,-34px) rotate(10deg)"), ((59, 66, 73, 80, 93), "transform:none"), ((62.5, 69.5, 76.5), "transform:translateY(-34px)"), (100, "transform:translateX(-460px)")], rest=f"transform-origin:330px {GY}px;")
    kf(d, "fist", D, [((0, 48, 58, 100), "transform:none"), (51.5, "transform:translateX(46px)")])
    kf(d, "ow", D, [((0, 30.5), "transform:scale(0)"), (33, "transform:scale(1.15)"), ((35, 43), "transform:scale(1)"), ((46, 100), "transform:scale(0)")], rest="transform-origin:330px 250px;transform:scale(0);")
    kf(d, "pow", D, [((0, 51), "transform:scale(0) rotate(-20deg)"), (53, "transform:scale(1.2) rotate(6deg)"), ((58, 100), "transform:scale(0) rotate(20deg)")], rest="transform-origin:790px 360px;transform:scale(0);")
    kf(d, "ko", D, [((0, 57), "transform:scale(3);opacity:0"), (62, "transform:scale(1);opacity:1"), (94, "transform:scale(1);opacity:1"), ((97, 100), "transform:scale(1);opacity:0")], rest="transform-origin:780px 290px;opacity:0;", ease="ease-out")
    kf(d, "fight", D, [((0, 9), "transform:scale(0)"), (12, "transform:scale(1.15)"), ((14, 22), "transform:scale(1)"), ((25, 100), "transform:scale(0)")], rest="transform-origin:600px 250px;transform:scale(0);")
    names, foes, heroes, ows, kos, starts = [], [], [], [], [], []
    for k, (proj, foe, art, shout, a, b, res, ground, ink) in enumerate(rounds):
        g = show[k]
        names.append(g + d.text(proj, 52, 112, 40, "d", INK) + d.text(foe, 1148, 112, 40, "d", INK, "end") + d.text(str(k + 1), 600, 74, 56, "d", YELLOW, "middle") + "</g>")
        foes.append(f'{g}<g transform="translate(860 {GY})">{art(d)}</g></g>')
        heroes.append(g + f'<path d="M290 460V{GY - 6}h-18M370 460V{GY - 6}h-18" fill="none" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
                      + rect(228, 312, 204, 156, ground, 8) + rect(312, 312, 36, 156, ink, 0, 'opacity=".14"') + rect(228, 312, 204, 24, "#FFFFFF", 8, 'opacity=".3"')
                      + eyes(330, 376, 30, 17, 5, "#FFFFFF") + brows(330, 350, 30, 30) + d.text(proj, 330, 444, 40 if len(proj) < 12 else 37, "d", ink, "middle")
                      + f'<path d="M230 400q-34 10 -26 44" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><circle cx="206" cy="448" r="19" fill="{YELLOW}"/>'
                      + f'<g class="fist"><path d="M428 410h44" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><circle cx="486" cy="408" r="25" fill="{YELLOW}"/><path d="M478 396h22M478 407h24" stroke="{INK}" stroke-width="3"/></g></g>')
        w = measure(shout, 64, "d") / 2 + 30
        ows.append(g + f'<path d="M{330 - w:.0f} 188H{330 + w:.0f}V262H352L330 292L312 262H{330 - w:.0f}Z" fill="{INK}"/>' + d.text(shout, 330, 249, 64, "d", YELLOW, "middle") + "</g>")
        rw = max(measure(res, 52, "d") + 56, 330)
        kos.append(g + rect(780 - rw / 2, 352, rw, 76, INK, 12) + d.text(res, 780, 408, 52, "d", MINT, "middle") + "</g>")
        starts.append(g + d.text(f"Round {k + 1}", 600, 272, 110, "d", INK, "middle") + d.text("fight!", 600, 344, 74, "d", ICE, "middle") + "</g>")
    star = "".join(f"{'M' if i == 0 else 'L'}{790 + (110 if i % 2 else 58) * math.cos(i * math.pi / 11):.0f} {360 + (110 if i % 2 else 58) * math.sin(i * math.pi / 11):.0f}" for i in range(22)) + "Z"
    d.add(*names, '<g class="mon">', *foes, '</g><g class="hero">', *heroes, '</g><g class="ow">', *ows, "</g>")
    d.add(f'<g class="pow"><path d="{star}" fill="{YELLOW}"/></g>')
    d.add('<g class="ko">', d.text("K.O.", 780, 322, 190, "d", INK, "middle"), *kos, '</g><g class="fight">', *starts, "</g>")
    # scoreboard: every result is always on screen
    for k, (proj, foe, _, _, a, b, res, *_x) in enumerate(rounds):
        x, s = 110 + k * 196, k * D / T * 100
        step = 100 / len(rounds)
        kf(d, f"w{k}", T, ([(0, f"fill:{INK}")] if k else []) + [((s, s + step * .56), f"fill:{INK}"), ((s + step * .6, s + step * .97), f"fill:{YELLOW}"), (min(s + step, 100), f"fill:{INK}"), (100, f"fill:{INK}")], ease="linear")
        d.add(f'<rect class="w{k}" x="{x - 93}" y="528" width="186" height="176" rx="14" fill="{INK}"/>', rect(x - 88, 533, 176, 166, INK, 10))
        d.add(d.text(proj, x, 566, 31, "d", ICE, "middle"), d.text(a, x, 594, 20, "r", ICE, "middle"), d.text(b, x, 617, 20, "r", ICE, "middle"))
        d.add(rect(x - 82, 640, 164, 44, MINT, 8), d.text(res, x, 670, 25 if len(res) < 18 else 24, "d", INK, "middle"))
    d.add("</g>")
    d.save("boss-fight.svg")


# ------------------------------------------------------------------ bag check

def bag(langs, projects):
    """An airport X-ray of one backpack. It replaces the CV part of the page."""
    W, H, T = 1200, 690, 12
    report = [("Phone", "SDE Intern at Prosperr.io", "React Native, Spring Boot, AWS", MINT), ("Scroll", "B.Tech CSE, LPU, 9.04 CGPA", "genuine, held up to the light", YELLOW),
              ("Metal", "3 hackathon wins", "set off the alarm three times", CORAL), ("Laptop", projects, "in " + ", ".join(n for n, _ in langs[:-1]) + " and " + langs[-1][0], LILAC),
              ("Timer", "Kaizen, built solo in 3 hours", "not a bomb, only a deadline", CORAL), ("Liquid", "Coffee, well over 100 ml", "declared as fuel", YELLOW),
              ("Animal", "Rubber duck", "senior debugger, flies free", MINT)]
    d = Doc(W, H, "Bag check: what the X-ray found in my backpack", " ".join(f"{i + 1}. {b}: {c}." for i, (a, b, c, _) in enumerate(report)) + " Verdict: cleared for hire.", "k")
    d.defs.append('<clipPath id="kc"><rect width="1200" height="690" rx="22"/></clipPath><clipPath id="ks"><rect x="40" y="134" width="600" height="440" rx="12"/></clipPath>')
    d.add('<g clip-path="url(#kc)">', rect(0, 0, W, H, ICE))
    d.add(d.text("Bag check", 48, 80, 62, "d"), d.text("They X-rayed my backpack at the airport.", 49, 112, 24, "r"))
    d.add(rect(26, 124, 628, 474, BLUE, 22), rect(40, 134, 600, 440, "#05031A", 12))
    d.add('<g clip-path="url(#ks)">')
    grid = "".join(f"M{x} 134v440" for x in range(40, 641, 40)) + "".join(f"M40 {y}h600" for y in range(134, 575, 40))
    d.add(f'<path d="{grid}" stroke="{BLUE}" stroke-width="1.5" opacity=".45"/>')
    shape = "M150 556V300C150 210 220 178 340 178S530 210 530 300V556a14 14 0 0 1 -14 14H164a14 14 0 0 1 -14 -14Z"
    handle = "M290 182V164a22 22 0 0 1 22 -22h56a22 22 0 0 1 22 22v18"

    def ghost(body, c):  # X-ray look: glowing edge, see-through inside
        return f'<g fill="{c}" fill-opacity=".26" stroke="{c}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">{body}</g>'
    inside = [f'<path d="{handle}" fill="none" stroke="{BLUE}" stroke-width="12"/><path d="{shape}" fill="{BLUE}" fill-opacity=".34" stroke="#7F8CFF" stroke-width="5"/><path d="M176 296Q340 226 504 296" fill="none" stroke="#7F8CFF" stroke-width="4" stroke-dasharray="3 8"/>']
    spots = [(463, 396), (238, 232), (400, 262), (186, 416), (480, 340), (506, 396), (196, 318)]
    inside.append(ghost('<rect x="424" y="404" width="62" height="138" rx="12"/><rect x="432" y="420" width="46" height="100" rx="3"/><path d="M448 531h14"/>', MINT))
    inside.append(ghost('<path d="M222 222H352a12 12 0 0 1 0 30H222a15 15 0 0 1 0 -30Z"/><path d="M296 222v30M310 222v30M300 252l-8 22l11 -6l11 6l-6 -22"/><circle cx="222" cy="237" r="6"/>', YELLOW))
    cup = "".join(f'<g transform="translate({x} {y})"><path d="M-16 -24H16V-8A16 16 0 0 1 -16 -8ZM-16 -20h-9q0 16 11 16M16 -20h9q0 16 -11 16M0 8v12M-12 24h24v-5h-24z"/></g>' for x, y in ((304, 330), (362, 322), (420, 334)))
    inside.append(ghost(cup, CORAL))
    bars = ""
    for i, (n, c) in enumerate(langs):
        bars += f'<rect x="206" y="{420 + i * 22}" width="{c * 17}" height="14" rx="2" fill-opacity=".75" stroke="none"/>'
    inside.append(ghost(f'<rect x="192" y="406" width="206" height="106" rx="8"/><path d="M176 518H414l10 22H166Z"/>{bars}', LILAC))
    d.style("@keyframes tick{to{transform:rotate(360deg)}}.tick{transform-origin:482px 340px;animation:tick 3s steps(12) infinite}")
    inside.append(ghost('<circle cx="482" cy="340" r="25"/><path d="M482 315v-9M474 304h16"/><path class="tick" d="M482 340V323" stroke-width="5"/>', CORAL))
    inside.append(ghost('<path d="M498 424h14v16l6 12v86a5 5 0 0 1 -5 5h-16a5 5 0 0 1 -5 -5v-86l6 -12Z"/><path d="M493 474h24v64h-24z" fill-opacity=".7" stroke="none"/>', YELLOW))
    inside.append(ghost('<circle cx="232" cy="322" r="18"/><path d="M216 326l-17 4l15 8"/><path d="M196 362q4 26 40 26t46 -40q-14 10 -30 6q-12 -14 -32 -8q-22 2 -24 16Z"/><circle cx="227" cy="318" r="2.5"/>', MINT))
    # the closed bag, with stickers
    closed = (f'<path d="{handle}" fill="none" stroke="{ICE}" stroke-width="14"/><path d="{shape}" fill="{CORAL}"/><path d="M150 330Q340 250 530 330V300C530 210 460 178 340 178S150 210 150 300Z" fill="#E53A50"/>'
              f'<path d="M196 400H484a12 12 0 0 1 12 12V560H184V412a12 12 0 0 1 12 -12Z" fill="#E53A50"/><path d="M184 438H496" stroke="{INK}" stroke-width="5" stroke-dasharray="10 6"/>'
              f'<g transform="rotate(-9 262 342)">{rect(196, 318, 136, 50, MINT, 8)}' + d.text("it was DNS", 264, 354, 29, "d", INK, "middle") + f'</g><g transform="rotate(7 426 350)">{rect(368, 324, 118, 50, YELLOW, 25)}' + d.text("sudo", 427, 361, 36, "d", INK, "middle")
              + f'</g><g transform="rotate(-4 340 500)">{rect(214, 464, 252, 68, ICE, 8)}' + d.text("fragile: ego only", 340, 510, 38, "d", BLUE, "middle") + "</g>")
    span = 'dur="%ds" repeatCount="indefinite" calcMode="spline" keyTimes="0;.06;.42;.62;.94;1" keySplines="0 0 1 1;.4 0 .6 1;0 0 1 1;.4 0 .6 1;0 0 1 1"' % T
    d.defs.append(f'<clipPath id="kx"><rect x="40" y="134" width="600" height="440"><animate attributeName="width" values="90;90;600;600;90;90" {span}/></rect></clipPath>')
    d.add(closed, f'<g clip-path="url(#kx)">{rect(40, 134, 600, 440, "#05031A")}<path d="{grid}" stroke="{BLUE}" stroke-width="1.5" opacity=".45"/>', *inside)
    for i, (x, y) in enumerate(spots):
        c = report[i][3]
        d.add(f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>', d.text(str(i + 1), x, y + 8, 23, "d", INK, "middle"))
    d.add("</g>")
    d.add(f'<g><animateTransform attributeName="transform" type="translate" values="-510 0;-510 0;0 0;0 0;-510 0;-510 0" {span}/>{rect(600, 134, 40, 440, MINT, 0, "opacity=" + chr(34) + ".25" + chr(34))}{rect(636, 134, 5, 440, MINT)}</g></g>')
    # the belt under the scanner
    d.style("@keyframes kb{to{transform:translateX(40px)}}.kb{animation:kb 1s linear infinite}")
    d.add(rect(0, 618, 680, 24, INK), f'<path class="kb" d="{"".join(f"M{x} 622l12 16h-14l-12 -16z" for x in range(-60, 660, 40))}" fill="{BLUE}"/>', rect(680, 606, 14, 48, INK, 4))
    for x in range(30, 670, 64):
        d.add(f'<circle cx="{x}" cy="660" r="14" fill="{INK}"/>')
    # the report
    for i, (kind, what, note, c) in enumerate(report):
        y = 66 + i * 73
        d.add(f'<circle cx="722" cy="{y - 2}" r="21" fill="{c}"/>', d.text(str(i + 1), 722, y + 9, 32, "d", INK, "middle"))
        d.add(d.text(what, 758, y + 2, 31, "d"), d.text(note, 758, y + 27, 21 if len(note) < 40 else 19.5, "r"))
    kf(d, "stamp", T, [((0, 44), "transform:scale(1);opacity:1"), (45, "transform:scale(1);opacity:0"), (50, "transform:scale(2.4);opacity:0"), (53, "transform:scale(.94);opacity:1"), ((55, 100), "transform:scale(1);opacity:1")], rest="transform-origin:930px 618px;", ease="ease-in")
    d.add('<g class="stamp"><g transform="rotate(-3 930 618)">', f'<rect x="716" y="578" width="428" height="82" rx="12" fill="{ICE}" stroke="{CORAL}" stroke-width="8"/>',
          d.text("Cleared for hire", 930, 638, 58, "d", CORAL, "middle"), "</g></g></g>")
    d.save("bag-check.svg")


if __name__ == "__main__":
    cabinets()
    boss()
    bag([("TypeScript", 10), ("Java", 9), ("Python", 9), ("JavaScript", 6)], "30+ projects")
