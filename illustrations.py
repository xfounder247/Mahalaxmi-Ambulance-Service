# -*- coding: utf-8 -*-
"""Vector illustrations and icons (inline SVG: no downloads, loads instantly, sharp on every screen)."""
import math, os
INK, RED, AMBER = "#0E2433", "#C91D36", "#F5B400"

def svg(inner, label, vb="0 0 560 380"):
    return f'<svg class="art" viewBox="{vb}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'

def bg(tint, accent):
    return (f'<rect width="560" height="380" rx="26" fill="{tint}"/>'
            f'<circle cx="450" cy="100" r="150" fill="{accent}" opacity=".13"/>'
            f'<circle cx="80" cy="320" r="120" fill="{accent}" opacity=".11"/>'
            '<path d="M0 318H560V354a26 26 0 0 1-26 26H26A26 26 0 0 1 0 354Z" fill="#fff" opacity=".6"/>'
            '<path d="M20 330H540" stroke="#fff" stroke-width="3" stroke-dasharray="26 18" opacity=".9"/>')

def snow(cx, cy, r, color="#fff", w=3):
    out = ""
    for a in (0, 60, 120):
        dx, dy = r*math.cos(math.radians(a)), r*math.sin(math.radians(a))
        out += f'<line x1="{cx-dx:.1f}" y1="{cy-dy:.1f}" x2="{cx+dx:.1f}" y2="{cy+dy:.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
    return out + f'<circle cx="{cx}" cy="{cy}" r="{r*.22:.1f}" fill="{color}"/>'

def amb(x, y, s=1, body="#fff", stripe=RED, cross=True, snowflake=False):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<ellipse cx="125" cy="146" rx="128" ry="8" fill="{INK}" opacity=".13"/>'
    g += f'<rect x="0" y="20" width="170" height="104" rx="12" fill="{body}" stroke="{INK}" stroke-width="3"/>'
    g += f'<path d="M170 48H214L248 90V124H170Z" fill="{body}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    g += f'<path d="M180 58H208L232 90H180Z" fill="#BFE3F5" stroke="{INK}" stroke-width="2"/>'
    g += f'<rect x="1.5" y="92" width="167" height="12" fill="{stripe}"/><rect x="172" y="104" width="74" height="8" fill="{stripe}"/>'
    if cross:
        g += f'<rect x="58" y="36" width="14" height="42" rx="2" fill="{stripe}"/><rect x="44" y="50" width="42" height="14" rx="2" fill="{stripe}"/>'
    if snowflake:
        g += snow(85, 56, 22, stripe, 4)
    g += f'<rect x="72" y="7" width="30" height="14" rx="4" fill="{RED}" class="siren"/><rect x="76" y="3" width="22" height="5" rx="2" fill="{INK}"/>'
    for cx in (48, 206):
        g += f'<circle cx="{cx}" cy="124" r="20" fill="{INK}"/><circle cx="{cx}" cy="124" r="8" fill="#cfd8df"/><circle cx="{cx}" cy="124" r="3" fill="{INK}"/>'
    g += f'<circle cx="244" cy="100" r="5" fill="{AMBER}"/><rect x="160" y="70" width="8" height="4" rx="2" fill="{INK}"/>'
    return g + "</g>"

def ecg(x, y, w=1, color="#5CFFA0", sw=3):
    return f'<path transform="translate({x} {y}) scale({w} 1)" d="M0 0H42L54 -26L70 34L88 -40L104 0H190" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'

def heart(cx, cy, s, color):
    return f'<path transform="translate({cx} {cy}) scale({s})" d="M0 40C-70 -5 -45 -55 0 -22C45 -55 70 -5 0 40Z" fill="{color}" stroke="{INK}" stroke-width="{3/s:.2f}" stroke-linejoin="round"/>'

def pin(x, y, color=RED, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0C-22 -24 -26 -34 -26 -44A26 26 0 0 1 26 -44C26 -34 22 -24 0 0Z" fill="{color}" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="-44" r="10" fill="#fff"/></g>'

def lungs(cx, cy, s, color):
    L = "M-8 -52V-6C-8 22 -22 44 -48 44C-76 44 -80 12 -70 -22C-62 -44 -40 -54 -8 -52Z"
    return (f'<g transform="translate({cx} {cy}) scale({s})"><path d="M0 -70V-10" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M0 -40L-18 -16M0 -40L18 -16" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="{L}" fill="{color}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="{L}" transform="scale(-1 1)" fill="{color}" stroke="{INK}" stroke-width="3"/></g>')

def house(x, y, s, color):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="40" width="90" height="60" fill="#fff" stroke="{INK}" stroke-width="3"/><path d="M-10 44L45 0L100 44Z" fill="{color}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><rect x="36" y="62" width="18" height="38" fill="{INK}"/></g>'

def hospital(x, y, s, color):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="20" width="110" height="100" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="-8" y="10" width="126" height="14" fill="{color}" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="48" y="38" width="14" height="38" fill="{RED}"/><rect x="36" y="50" width="38" height="14" fill="{RED}"/>'
            f'<rect x="44" y="92" width="22" height="28" fill="{INK}"/>' +
            "".join(f'<rect x="{wx}" y="{wy}" width="14" height="14" fill="#BFE3F5"/>' for wx in (10, 86) for wy in (40, 70)) + '</g>')

def diya(x, y, s, color):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0H60C55 40 30 55 0 55C-30 55 -55 40 -60 0Z" fill="{color}" stroke="{INK}" stroke-width="3.5"/>'
            f'<path d="M0 -76C28 -44 24 -16 0 -8C-24 -16 -28 -44 0 -76Z" fill="{AMBER}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M0 -48C10 -34 8 -22 0 -18C-8 -22 -10 -34 0 -48Z" fill="#fff"/></g>')

def garland(y0=36, bend=110, n=17):
    out = ""
    for i in range(n):
        t = i/(n-1)
        x = 20 + 520*t
        y = y0 + 2*bend*t*(1-t)*1.0
        out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{"#E4761B" if i%2 else AMBER}" stroke="{INK}" stroke-width="2"/><circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#fff" opacity=".7"/>'
    return out

# ---------------------------------------------------------- service scenes
def art_icu(t, a):
    m = (f'<g transform="translate(305 40)"><rect width="220" height="150" rx="14" fill="{INK}"/><rect x="14" y="14" width="192" height="100" rx="8" fill="#08342a"/>'
         + ecg(22, 66, .88) + '<text x="22" y="40" fill="#5CFFA0" font-size="15" font-family="Bricolage Grotesque,sans-serif" font-weight="700">ECG</text>'
         '<text x="150" y="102" fill="#7FD8FF" font-size="15" font-family="Bricolage Grotesque,sans-serif" font-weight="700">SpO2</text>'
         f'<circle cx="30" cy="132" r="5" fill="{RED}"/><circle cx="50" cy="132" r="5" fill="{AMBER}"/><circle cx="70" cy="132" r="5" fill="#5CFFA0"/>'
         f'<rect x="98" y="150" width="24" height="22" fill="{INK}"/><rect x="66" y="170" width="88" height="9" rx="4" fill="{INK}"/></g>')
    return bg(t, a) + amb(24, 172) + m + heart(500, 235, .5, RED)

def art_vent(t, a):
    mach = (f'<g transform="translate(300 40)"><rect width="160" height="124" rx="14" fill="#fff" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="14" y="14" width="132" height="58" rx="6" fill="#0b2a3a"/><path d="M22 52Q40 22 58 52T94 52T130 52" fill="none" stroke="#7FD8FF" stroke-width="3"/>'
            f'<circle cx="38" cy="96" r="12" fill="{a}" stroke="{INK}" stroke-width="2"/><circle cx="78" cy="96" r="12" fill="{AMBER}" stroke="{INK}" stroke-width="2"/><rect x="108" y="86" width="38" height="20" rx="6" fill="{INK}"/></g>')
    tube = f'<path d="M380 164C380 200 420 190 420 205" fill="none" stroke="{a}" stroke-width="8" stroke-linecap="round"/>'
    return bg(t, a) + amb(24, 172) + mach + tube + lungs(420, 250, .85, "#FFB3BD")

def art_cardiac(t, a):
    return bg(t, a) + amb(24, 172) + heart(415, 140, 1.7, RED) + ecg(318, 150, 1.1, "#fff", 4) + f'<circle cx="500" cy="52" r="8" fill="{RED}" class="siren"/><circle cx="330" cy="248" r="6" fill="{RED}" opacity=".5"/>'

def art_stroke(t, a):
    cl = [(-42,-6,30),(-8,-32,32),(32,-24,30),(52,10,26),(18,34,30),(-24,30,30),(-56,22,22)]
    brain = "".join(f'<circle cx="{410+x}" cy="{135+y}" r="{r}" fill="#D9CCFA" stroke="{INK}" stroke-width="3"/>' for x, y, r in cl)
    brain += "".join(f'<circle cx="{410+x}" cy="{135+y}" r="{r-3}" fill="#D9CCFA"/>' for x, y, r in cl)
    brain += f'<path d="M370 128Q390 108 410 126T450 118M380 160Q404 144 424 164M410 104V150" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round"/>'
    clock = f'<circle cx="495" cy="228" r="36" fill="#fff" stroke="{INK}" stroke-width="4"/><path d="M495 228V206M495 228L511 238" stroke="{RED}" stroke-width="5" stroke-linecap="round"/><circle cx="495" cy="228" r="4" fill="{INK}"/>'
    bolt = f'<path d="M352 60L336 96H358L344 128" fill="none" stroke="{AMBER}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return bg(t, a) + amb(24, 172) + brain + clock + bolt

def art_critical(t, a):
    st = (f'<g transform="translate(296 150)"><rect x="0" y="30" width="230" height="26" rx="13" fill="#fff" stroke="{INK}" stroke-width="3"/>'
          f'<rect x="20" y="8" width="150" height="30" rx="15" fill="{a}" stroke="{INK}" stroke-width="3"/><circle cx="198" cy="26" r="17" fill="#FFD9B8" stroke="{INK}" stroke-width="3"/>'
          f'<path d="M30 56L50 100M200 56L180 100M24 78H206" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
          f'<circle cx="46" cy="110" r="12" fill="{INK}"/><circle cx="184" cy="110" r="12" fill="{INK}"/><circle cx="46" cy="110" r="4" fill="#cfd8df"/><circle cx="184" cy="110" r="4" fill="#cfd8df"/></g>')
    iv = f'<path d="M330 150V50H370" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><rect x="362" y="50" width="26" height="40" rx="8" fill="#BFE3F5" stroke="{INK}" stroke-width="3"/><path d="M375 90V130" stroke="{RED}" stroke-width="3"/>'
    badge = f'<circle cx="490" cy="70" r="34" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="483" y="50" width="14" height="40" rx="2" fill="{RED}"/><rect x="470" y="63" width="40" height="14" rx="2" fill="{RED}"/>'
    return bg(t, a) + amb(24, 172) + st + iv + badge

def art_oxygen(t, a):
    cyl = (f'<g transform="translate(390 52)"><rect x="0" y="22" width="76" height="180" rx="34" fill="{a}" stroke="{INK}" stroke-width="3"/><rect x="24" y="0" width="28" height="30" rx="6" fill="{INK}"/><rect x="12" y="0" width="52" height="8" rx="4" fill="{INK}"/>'
           f'<rect x="0" y="100" width="76" height="40" fill="#fff" stroke="{INK}" stroke-width="3"/><text x="38" y="129" text-anchor="middle" font-size="24" font-weight="800" fill="{INK}" font-family="Bricolage Grotesque,sans-serif">O2</text></g>')
    mask = (f'<g transform="translate(308 170)"><path d="M0 0C0 -34 56 -34 56 0C56 32 34 46 28 46C22 46 0 32 0 0Z" fill="#BFE3F5" stroke="{INK}" stroke-width="3"/><circle cx="28" cy="10" r="8" fill="#fff" stroke="{INK}" stroke-width="2"/></g>')
    tube = f'<path d="M364 176C384 214 372 120 392 80" fill="none" stroke="{a}" stroke-width="7" stroke-linecap="round" opacity=".0"/><path d="M364 170C395 190 360 230 400 224C430 222 428 190 428 200" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    bub = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{a}" stroke-width="2"/>' for x, y, r in ((340,130,7),(356,108,5),(330,96,4),(352,78,6)))
    return bg(t, a) + amb(24, 172) + cyl + mask + bub

def art_freezer(t, a):
    box = (f'<g transform="translate(150 118)"><rect x="0" y="34" width="260" height="124" rx="14" fill="#fff" stroke="{INK}" stroke-width="3.5"/>'
           f'<rect x="-10" y="6" width="280" height="40" rx="14" fill="{a}" stroke="{INK}" stroke-width="3.5"/><rect x="100" y="-4" width="60" height="12" rx="6" fill="{INK}"/>'
           f'<rect x="22" y="70" width="88" height="46" rx="8" fill="{INK}"/><text x="66" y="102" text-anchor="middle" fill="#7FD8FF" font-size="20" font-weight="700" font-family="Bricolage Grotesque,sans-serif">FREEZE</text>'
           + snow(190, 94, 30, a, 5) + f'<rect x="20" y="158" width="20" height="14" fill="{INK}"/><rect x="220" y="158" width="20" height="14" fill="{INK}"/></g>')
    cable = f'<path d="M410 230C450 230 440 280 480 270" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><rect x="478" y="258" width="26" height="22" rx="4" fill="{AMBER}" stroke="{INK}" stroke-width="3"/>'
    return bg(t, a) + house(36, 150, 1.1, a) + box + cable

def art_mortuary(t, a):
    return bg(t, a) + amb(40, 150, 1.2, body="#EEF2F5", stripe="#4A5E6D", cross=False, snowflake=True) + snow(480, 90, 40, a, 6) + f'<circle cx="480" cy="90" r="56" fill="none" stroke="{a}" stroke-width="3" opacity=".5"/>' + \
        "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{c}" stroke="{INK}" stroke-width="2"/>' for x, y, c in ((455,250,AMBER),(478,238,"#E4761B"),(500,252,AMBER),(466,268,"#E4761B"),(490,272,AMBER)))

def art_funeral(t, a):
    return (bg(t, a) + garland() + diya(280, 215, 1.25, a) + diya(125, 255, .8, "#E4761B") + diya(435, 255, .8, "#E4761B")
            + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" stroke="{INK}" stroke-width="2"/>' for x, y, c in ((205,290,AMBER),(225,300,"#E4761B"),(335,300,AMBER),(355,290,"#E4761B"))))

def art_dead(t, a):
    route = f'<path d="M370 216C400 130 440 216 470 150" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round"/>'
    return bg(t, a) + amb(24, 172, body="#EEF2F5", stripe="#4A5E6D", cross=False, snowflake=True) + hospital(300, 70, .8, a) + house(450, 74, .75, "#E4761B") + route + pin(370, 262, RED, .8)

def art_out(t, a):
    sign = f'<g transform="translate(338 214)"><rect x="0" y="0" width="170" height="56" rx="8" fill="#1d7a4f" stroke="#fff" stroke-width="3"/><text x="85" y="35" text-anchor="middle" fill="#fff" font-size="21" font-weight="800" font-family="Bricolage Grotesque,sans-serif">OUTSTATION</text></g><rect x="418" y="270" width="10" height="48" fill="{INK}"/>'
    route = f'<path d="M335 200C360 90 440 210 500 80" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round"/>'
    return bg(t, a) + amb(24, 172) + route + pin(335, 208, RED, .9) + pin(505, 90, a, .9) + sign

def art_hero():
    b = ""
    sky = "#DCEBF5"
    b += f'<rect width="640" height="470" rx="30" fill="{sky}"/><circle cx="520" cy="90" r="46" fill="{AMBER}" opacity=".9"/><circle cx="520" cy="90" r="70" fill="{AMBER}" opacity=".25"/>'
    for x, h, w, c in ((20,170,70,"#B9CFDE"),(100,230,80,"#A9C3D4"),(190,150,60,"#B9CFDE"),(350,200,60,"#A9C3D4"),(590,180,45,"#B9CFDE")):
        b += f'<rect x="{x}" y="{400-h}" width="{w}" height="{h}" fill="{c}"/>'
        for wy in range(400-h+16, 392, 30):
            for wx in range(x+10, x+w-10, 20):
                b += f'<rect x="{wx}" y="{wy}" width="9" height="12" fill="#fff" opacity=".65"/>'
    b += hospital(452, 238, 1.12, "#2B8FD6")
    b += f'<rect x="0" y="392" width="640" height="78" fill="{INK}"/><path d="M0 392H640" stroke="{AMBER}" stroke-width="5"/><path d="M20 436H620" stroke="#fff" stroke-width="5" stroke-dasharray="40 28"/><path d="M0 470V440a30 30 0 0 0 30 30Z" fill="#fff" opacity="0"/>'
    b += f'<circle cx="215" cy="250" r="90" fill="{RED}" opacity=".12" class="glow"/>'
    b += amb(36, 214, 1.55)
    return svg(b, "Mahalaxmi ambulance rushing to a hospital in Delhi NCR", "0 0 640 470")

def art_area(a="#2B8FD6"):
    b = (f'<rect width="560" height="300" rx="26" fill="#E3F0F8"/>'
         + "".join(f'<circle cx="280" cy="190" r="{r}" fill="none" stroke="{a}" stroke-width="3" opacity="{o}"/>' for r, o in ((150,.2),(110,.35),(70,.55)))
         + hospital(228, 118, 1.0, a) + pin(280, 108, RED, 1.1)
         + amb(30, 190, .5) + amb(400, 190, .5, ) + '<path d="M0 262H560" stroke="#fff" stroke-width="4" stroke-dasharray="24 16"/>')
    return svg(b, "Ambulance coverage around the hospital area", "0 0 560 300")

def art_map(counts):
    nodes = {"Delhi": (300,170,46), "Gurugram": (150,270,34), "Faridabad": (300,340,34), "Noida": (450,270,34), "Ghaziabad": (460,140,34)}
    b = '<rect width="620" height="420" rx="26" fill="#E3F0F8"/>'
    b += f'<path d="M345 20C360 120 400 190 380 260C370 320 400 380 392 410" fill="none" stroke="#9CCBEA" stroke-width="16" stroke-linecap="round" opacity=".8"/>'
    for n, (x, y, r) in nodes.items():
        if n != "Delhi":
            b += f'<path d="M300 170L{x} {y}" stroke="{INK}" stroke-width="3" stroke-dasharray="3 10" stroke-linecap="round"/>'
    for n, (x, y, r) in nodes.items():
        col = RED if n == "Delhi" else "#2B8FD6"
        b += (f'<a href="areas.html#{n.lower()}" aria-label="{n} ambulance areas"><circle cx="{x}" cy="{y}" r="{r+10}" fill="{col}" opacity=".18"/><circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#fff" stroke-width="4"/>'
              f'<text x="{x}" y="{y-2}" text-anchor="middle" fill="#fff" font-size="{15 if n!="Delhi" else 19}" font-weight="800" font-family="Bricolage Grotesque,sans-serif">{n}</text>'
              f'<text x="{x}" y="{y+16}" text-anchor="middle" fill="#fff" font-size="12" font-family="Hind,sans-serif">{counts.get(n,0)} areas</text></a>')
    return svg(b, "Map of Delhi NCR cities we serve: Delhi, Gurugram, Noida, Ghaziabad and Faridabad", "0 0 620 420")

# ---------------------------------------------------------- icons (24px line icons)
_I = {
 "ambulance": '<path d="M3 17V7h11v10"/><path d="M14 10h4l3 3v4h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/><path d="M8.5 9.5v4M6.5 11.5h4"/>',
 "monitor": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M6 11h3l1.5-3 3 6 1.5-3H18M9 20h6M12 16v4"/>',
 "lungs": '<path d="M12 4v8"/><path d="M12 8c-4 0-7 4-7 9 0 2 1.5 3 3 3 2.5 0 4-1.5 4-4"/><path d="M12 8c4 0 7 4 7 9 0 2-1.5 3-3 3-2.5 0-4-1.5-4-4"/>',
 "heart": '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/><path d="M7 11h2.5l1.5-2.5 2 5 1.5-2.5H17"/>',
 "brain": '<path d="M9 4a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 3 3h1V4z"/><path d="M15 4a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-3 3h-1V4z"/>',
 "stretcher": '<path d="M2 14h20"/><path d="M5 14v-3a2 2 0 0 1 2-2h9a4 4 0 0 1 4 4"/><circle cx="6" cy="18" r="1.5"/><circle cx="18" cy="18" r="1.5"/>',
 "oxygen": '<rect x="8" y="7" width="8" height="14" rx="3"/><path d="M10 7V5h4v2M12 5V3h3M8 13h8"/>',
 "snow": '<path d="M12 2v20M4 7l16 10M20 7L4 17M9.5 3.5L12 6l2.5-2.5M9.5 20.5L12 18l2.5 2.5"/>',
 "van": '<path d="M2 7h13v10H2z"/><path d="M15 10h4l3 3v4h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="18" cy="17.5" r="1.8"/><path d="M6 12h5"/>',
 "lotus": '<path d="M12 20c-4 0-7-2-8-5 3 0 5 1 8 4 3-3 5-4 8-4-1 3-4 5-8 5z"/><path d="M12 19c-3-2-4-6 0-12 4 6 3 10 0 12z"/>',
 "route": '<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h6a3 3 0 0 0 0-6h-4a3 3 0 0 1 0-6h6"/>',
 "pin": '<path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "rupee": '<path d="M7 5h10M7 9h10M7 5c6 0 6 8 0 8l7 7"/>',
 "users": '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-4 3-6 6-6s6 2 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14c3 0 5 2 5 5"/>',
 "check": '<path d="M5 12l4.5 4.5L19 7"/>',
 "hospital": '<path d="M4 21V6l8-3 8 3v15z"/><path d="M12 8v6M9 11h6M10 21v-4h4v4"/>',
 "doc": '<path d="M7 3h8l4 4v14H7z"/><path d="M15 3v4h4M10 12h6M10 16h6"/>',
 "phone": '<path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11 11 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/>',
 "bolt": '<path d="M13 2L5 14h6l-1 8 8-12h-6z"/>',
}
def icon(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_I[name]}</svg>'

# slug -> (icon, tint, accent, art function)
META = {
 "icu-ambulance": ("monitor", "#E3F1FB", "#1E88C9", art_icu),
 "ventilator-ambulance": ("lungs", "#E1F5F1", "#12998A", art_vent),
 "cardiac-ambulance": ("heart", "#FDE8EB", "#C91D36", art_cardiac),
 "stroke-emergency-ambulance": ("brain", "#EEE8FB", "#6B4FC6", art_stroke),
 "critical-patient-transport": ("stretcher", "#FFF1DB", "#E08A00", art_critical),
 "oxygen-supported-patient-transport": ("oxygen", "#E3F5EA", "#1E9B57", art_oxygen),
 "home-freezer-box": ("snow", "#E6F0FA", "#3A7CC3", art_freezer),
 "mobile-mortuary-van": ("van", "#ECEFF3", "#4A5E6D", art_mortuary),
 "funeral-services": ("lotus", "#FFF0DD", "#E4761B", art_funeral),
 "dead-body-transport": ("route", "#EFEAF5", "#5C4B8A", art_dead),
 "outstation-ambulance": ("pin", "#E5F4F7", "#178AA3", art_out),
}

def visual(slug, name, root="", folder="assets/img"):
    """Uses your real photo if you add one (assets/img/<slug>.jpg|webp|png), otherwise the vector illustration."""
    for ext in ("jpg", "jpeg", "webp", "png"):
        if os.path.exists(f"{folder}/{slug}.{ext}"):
            return f'<img class="art photo" src="{root}assets/img/{slug}.{ext}" alt="{name} in Delhi NCR" loading="lazy" decoding="async" width="1120" height="760">'
    _, t, a, fn = META[slug]
    return svg(fn(t, a), f"Illustration of {name}")
