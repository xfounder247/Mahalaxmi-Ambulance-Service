# -*- coding: utf-8 -*-
"""Run:  python build.py   -> creates the full website inside the docs/ folder."""
import os, json, shutil, html
from datetime import date
from urllib.parse import quote
from data import *
from extra import *
from illustrations import *

OUT = "docs"
E = html.escape
P1, P2 = PHONES
SV = {s["slug"]: s for s in SERVICES}
def tel(p): return f"tel:+91{p}"
def pretty(p): return f"{p[:5]} {p[5:]}"
def wa_link(msg="Hello, I need an ambulance"): return f"https://wa.me/{WHATSAPP}?text={quote(msg)}"
def svc_url(s): return f"services/{s['slug']}.html"
def area_url(a): return f"areas/ambulance-service-{a[0]}.html"
ICON_CALL = icon("phone", "ic fill")
ICON_WA = '<svg class="ic fill" viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.8 14.2c-.25.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1a17 17 0 0 1-1.7-.6c-3-1.3-4.9-4.3-5-4.5-.15-.2-1.2-1.6-1.2-3s.75-2.1 1-2.4c.25-.3.55-.35.75-.35h.55c.2 0 .4 0 .6.45l.85 2.1c.1.2.1.4 0 .55l-.35.55-.4.45c-.15.15-.3.3-.15.6.2.3.75 1.2 1.6 1.95 1.1 1 2 1.3 2.3 1.4.3.15.45.1.6-.1l.85-1c.2-.25.4-.2.65-.1l2 .95c.25.15.45.2.5.3.1.1.1.65-.15 1.35z"/></svg>'

def faq_html(f): return "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in f)
def faq_schema(f): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in f]}
def crumbs(items): return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":f"{SITE_URL}/{u}"} for i,(n,u) in enumerate(items)]}
def sty(s): _, t, a, _f = META[s["slug"]]; return f'style="--t:{t};--a:{a}"'
def sic(s): return f'<span class="sic">{icon(META[s["slug"]][0])}</span>'

def booking(service="", place=""):
    opts = '<option value="">Select ambulance or service</option>' + "".join(f'<option{" selected" if service==s["name"] else ""}>{E(s["name"])}</option>' for s in SERVICES)
    return f'''<form class="book" id="bookform" data-wa="{WHATSAPP}" novalidate>
<h3>{icon("ambulance")} Book an ambulance or service</h3>
<p class="muted">Fill this in and WhatsApp opens with your details ready to send. For an emergency, please call.</p>
<label>Your name<input name="name" autocomplete="name" required></label>
<label>Mobile number<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required></label>
<label>Service needed<select name="service" required>{opts}</select></label>
<label>Pickup location<input name="pickup" placeholder="Area, hospital or full address" required></label>
<label>Drop location<input name="drop" placeholder="Hospital, home or city" value="{E(place)}"></label>
<label>Patient condition (optional)<textarea name="note" rows="2" placeholder="For example: on oxygen, on ventilator, cardiac, stroke"></textarea></label>
<p class="err" role="alert" hidden>Please fill in your name, mobile number, service and pickup location.</p>
<div class="row"><button type="submit" class="btn wa">{ICON_WA} Send on WhatsApp</button><a class="btn red" href="{tel(P1)}">{ICON_CALL} Call now</a></div></form>'''

def layout(title, desc, path, body, schemas=(), service="", place="", noindex=False):
    root = "../" * path.count("/")
    nav = "".join(f'<a href="{root}{u}">{n}</a>' for n, u in (("Home","index.html"),("Services","services.html"),("Areas we cover","areas.html"),("About","about.html"),("Contact","contact.html")))
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    og = f'<meta property="og:image" content="{SITE_URL}/assets/og.png"><meta name="twitter:card" content="summary_large_image">' if os.path.exists("assets/og.png") else ""
    return f'''<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE_URL}/{path}">
{'<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'}
<meta name="geo.region" content="IN-DL"><meta name="geo.placename" content="Delhi NCR">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website"><meta property="og:locale" content="en_IN"><meta property="og:site_name" content="{BUSINESS}"><meta property="og:url" content="{SITE_URL}/{path}">{og}
<meta name="theme-color" content="#0E2433">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml"><link rel="manifest" href="{root}manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Hind:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/style.css">{ld}</head>
<body>
<div class="strip"><div class="wrap"><span><i class="dot"></i>{"Open day and night" if AVAILABLE_247 else "Call to confirm availability"}</span><a href="{tel(P1)}">{pretty(P1)}</a><a href="{tel(P2)}">{pretty(P2)}</a><span class="hide-s">Delhi, Gurugram, Noida, Ghaziabad, Faridabad</span></div></div>
<header class="top"><div class="wrap bar">
<a class="logo" href="{root}index.html"><span class="mark">{icon("ambulance")}</span><span><b>Mahalaxmi</b><small>Ambulance and Funeral Services</small></span></a>
<button class="menu" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
<nav class="nav">{nav}<a class="btn red navcall" href="{tel(P1)}">{ICON_CALL} Call now</a></nav></div></header>
<div class="check" aria-hidden="true"></div>
<main>{body}
<section class="bookwrap" id="book"><div class="wrap two">
<div><h2>Need help right now? Call first.</h2>
<p class="big"><a href="{tel(P1)}">{pretty(P1)}</a><br><a href="{tel(P2)}">{pretty(P2)}</a></p>
<p class="bl">{"We take calls day and night, every day of the year." if AVAILABLE_247 else "Call us and we will confirm availability."} Tell us where the patient is, where they need to go and the condition. We confirm the vehicle and charges before the trip starts.</p>
<p><a class="btn wa xl" href="{wa_link()}">{ICON_WA} Chat on WhatsApp</a></p></div>
{booking(service, place)}</div></section></main>
<footer><div class="wrap fgrid">
<div><b class="flogo">{BUSINESS}</b><p>{ADDRESS}<br><a href="{tel(P1)}">{pretty(P1)}</a> · <a href="{tel(P2)}">{pretty(P2)}</a></p><p class="small">We are an independent ambulance and funeral service. Hospital names on this website are used only to describe locations and do not mean a partnership.</p></div>
<div><b>Services</b>{"".join(f'<a href="{root}{svc_url(s)}">{E(s["name"])}</a>' for s in SERVICES)}</div>
<div><b>Popular areas</b>{"".join(f'<a href="{root}{area_url(a)}">{E(a[1].split(",")[0])}</a>' for a in AREAS[:12])}<a href="{root}areas.html">All areas</a></div></div>
<div class="wrap small copy">© {date.today().year} {BUSINESS}. All rights reserved.</div></footer>
<div class="dock"><a href="{tel(P1)}" class="d1">{ICON_CALL} Call</a><a href="{wa_link()}" class="d2">{ICON_WA} WhatsApp</a><a href="#book" class="d3">Book</a></div>
<a class="fab" href="{wa_link()}" aria-label="Chat on WhatsApp">{ICON_WA}</a>
<script src="{root}assets/script.js" defer></script></body></html>'''

def business_schema():
    d = {"@context":"https://schema.org","@type":["EmergencyService","LocalBusiness"],"name":BUSINESS,"url":SITE_URL+"/","telephone":[f"+91{p}" for p in PHONES],
         "address":{"@type":"PostalAddress","addressRegion":"Delhi NCR","addressCountry":"IN"},
         "areaServed":["Delhi","Gurugram","Noida","Greater Noida","Ghaziabad","Faridabad"],
         "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s["name"]}} for s in SERVICES]}
    if os.path.exists("assets/og.png"): d["image"] = f"{SITE_URL}/assets/og.png"
    if AVAILABLE_247: d["openingHoursSpecification"]={"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:59"}
    return d

def write(path, content):
    full = os.path.join(OUT, path); os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

def card(s, root=""):
    return f'<a class="scard" {sty(s)} href="{root}{svc_url(s)}"><div class="sart">{visual(s["slug"], s["name"], root)}</div><div class="sbody">{sic(s)}<h3>{E(s["name"])}</h3><p>{E(s["short"])}</p><span class="more">View full details</span></div></a>'

def area_groups(root, limit=None):
    out = ""
    for region in REGION_INTRO:
        items = [a for a in AREAS if a[2]==region]
        if limit: items = items[:limit]
        out += f'<div class="grp" id="{region.lower()}"><h3>{icon("pin")} {region}</h3>' + "".join(f'<a href="{root}{area_url(a)}"><b>{E(a[1])}</b><small>{E(", ".join(a[3][:2]))}</small></a>' for a in items) + "</div>"
    return out

def ticks(items): return "".join(f'<li>{icon("check")}<span>{E(i)}</span></li>' for i in items)

def flow(): return '<ol class="flow">' + "".join(f'<li><b>{n}</b><h3>{E(t)}</h3><p>{E(d)}</p></li>' for n, (t, d) in enumerate(STEPS, 1)) + "</ol>"
def why(): return '<div class="why">' + "".join(f'<div><span class="sic r">{icon(i)}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, t, d in WHY) + "</div>"

def zig(s, i):
    rev = " rev" if i % 2 else ""
    return f'''<section class="zig{rev}" id="{s["slug"]}" {sty(s)}><div class="wrap two"><div class="zart">{visual(s["slug"], s["name"])}</div>
<div class="ztxt">{sic(s)}<h3 class="zh">{E(s["name"])}</h3><p>{E(s["intro"])}</p><ul class="ticks2">{ticks(s["features"][:4])}</ul>
<div class="btns"><a class="btn red" href="{tel(P1)}">{ICON_CALL} Call {pretty(P1)}</a><a class="btn ghost" href="{svc_url(s)}">Full details of {E(s["name"].lower())}</a></div></div></div></section>'''

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT); shutil.copytree("assets", os.path.join(OUT, "assets"))
    urls = ["index.html","services.html","areas.html","about.html","contact.html"]
    counts = {r: len([a for a in AREAS if a[2]==r]) for r in REGION_INTRO}

    # ---------- HOME
    chips = "".join(f'<span class="chip c{i}">{icon(ic)} {n}</span>' for i, (ic, n) in enumerate((("monitor","ICU"),("lungs","Ventilator"),("heart","Cardiac"),("snow","Mortuary van")), 1))
    hero = f'''<section class="hero"><div class="wrap herogrid"><div class="htxt">
<h1>Ambulance and funeral service across Delhi NCR</h1>
<p class="lead">ICU, ventilator, cardiac and stroke ambulance. Home freezer box, mobile mortuary van and complete funeral arrangements. One phone call is enough.</p>
<div class="hero-cta"><a class="btn red xl" href="{tel(P1)}">{ICON_CALL} {pretty(P1)}</a><a class="btn light xl" href="{tel(P2)}">{ICON_CALL} {pretty(P2)}</a><a class="btn wa xl" href="{wa_link()}">{ICON_WA} WhatsApp</a></div>
<p class="hnote"><a href="#book">Prefer to book online? Use the booking form</a></p></div>
<div class="hvis">{art_hero()}{chips}</div></div></section>'''
    trust = '<section class="trust"><div class="wrap">' + "".join(f'<div><span class="sic r">{icon(i)}</span><div><b>{E(t)}</b><span>{E(d)}</span></div></div>' for i, t, d in (("clock","Quick response","We start as soon as you call"),("shield","Trained staff","Careful and respectful handling"),("rupee","Charges told first","Clear amount before the trip"),("users","Families first","Support for patient and attendants"))) + '</div></section>'
    cards = f'<section class="sec"><div class="wrap"><h2 class="c">Our ambulance and funeral services</h2><p class="sub c">Tap any service to see equipment, when to book, steps and questions.</p><div class="sgrid">{"".join(card(s) for s in SERVICES)}</div></div></section>'
    zigs = ""
    for gname, slugs in GROUPS.items():
        zigs += f'<section class="gh"><div class="wrap"><h2>{gname}</h2></div></section>' + "".join(zig(SV[sl], i) for i, sl in enumerate(slugs))
    cover = f'<section class="sec"><div class="wrap two mid"><div><h2>Ambulance in every part of Delhi NCR</h2><p>From AIIMS and Safdarjung in Delhi to Medanta in Gurugram, Fortis in Noida, Yashoda in Ghaziabad and Amrita in Faridabad, we have a page for each major hospital area. Choose your city on the map or browse below.</p><ul class="ticks2">{ticks([f"{r}: {n} hospital areas" for r, n in counts.items()])}</ul><p><a class="btn red" href="areas.html">See all areas</a></p></div><div>{art_map(counts)}</div></div></section>'
    how = f'<section class="sec tint"><div class="wrap"><h2 class="c">How it works</h2><p class="sub c">Four simple steps from your call to a safe handover.</p>{flow()}</div></section>'
    pick = f'''<section class="sec"><div class="wrap two mid"><div><h2>Which ambulance do I need?</h2><p>Not sure? Call us and describe the patient. We will suggest the right vehicle.</p></div><table class="tbl"><tr><th>Situation</th><th>Choose</th></tr>
<tr><td>Patient is on a ventilator</td><td><a href="services/ventilator-ambulance.html">Ventilator ambulance</a></td></tr><tr><td>Unstable or needs monitoring</td><td><a href="services/icu-ambulance.html">ICU ambulance</a></td></tr>
<tr><td>Chest pain or heart attack</td><td><a href="services/cardiac-ambulance.html">Cardiac ambulance</a></td></tr><tr><td>Sudden weakness or slurred speech</td><td><a href="services/stroke-emergency-ambulance.html">Stroke ambulance</a></td></tr>
<tr><td>Stable but needs oxygen</td><td><a href="services/oxygen-supported-patient-transport.html">Oxygen and supported transport</a></td></tr><tr><td>Death at home or hospital</td><td><a href="services/home-freezer-box.html">Freezer box</a> or <a href="services/mobile-mortuary-van.html">mortuary van</a></td></tr></table></div></section>'''
    whyc = f'<section class="sec tint"><div class="wrap"><h2 class="c">Why families call us</h2>{why()}</div></section>'
    areas = f'<section class="sec"><div class="wrap"><h2 class="c">Hospital areas we serve</h2><p class="sub c">One page for every major medical area in Delhi NCR.</p><div class="agrid">{area_groups("", 6)}</div><p class="c" style="margin-top:28px"><a class="btn red" href="areas.html">See all {len(AREAS)} areas</a></p></div></section>'
    faqs = [("Which areas do you cover?","All of Delhi NCR: Delhi, Gurugram, Noida, Greater Noida, Ghaziabad and Faridabad. We also go outstation."),("How fast can the ambulance reach me?","It depends on your location and traffic. We tell you the expected time on the call."),("Do you give charges before the trip?","Yes. Charges depend on distance and the type of ambulance, and we tell you before we start."),("Do you arrange funerals as well?","Yes. We provide freezer box, mortuary van and funeral arrangements."),("Can I book on WhatsApp?","Yes. Message us on WhatsApp or use the booking form on this website.")]
    faqs_html = f'<section class="sec tint"><div class="wrap narrow"><h2 class="c">Common questions</h2><div class="faq">{faq_html(faqs)}</div></div></section>'
    write("index.html", layout(f"Ambulance Service in Delhi NCR | ICU, Ventilator, Mortuary Van | {SHORT}",
        f"{BUSINESS}: ICU, ventilator, cardiac and stroke ambulance, home freezer box, mobile mortuary and funeral services in Delhi, Gurugram, Noida, Ghaziabad and Faridabad. Call {P1}.",
        "index.html", hero + trust + cards + zigs + cover + how + pick + whyc + areas + faqs_html, [business_schema(), faq_schema(faqs)]))

    # ---------- SERVICES INDEX, AREAS INDEX
    write("services.html", layout(f"Ambulance and Funeral Services in Delhi NCR | {SHORT}", "Complete list of ICU, ventilator, cardiac, stroke ambulance, freezer box, mortuary van and funeral services in Delhi NCR.", "services.html",
        f'<section class="page"><div class="wrap"><h1>Our ambulance and funeral services</h1><p class="lead dark">Pick a service to see equipment, use cases, steps and questions.</p></div></section>' +
        "".join(f'<section class="sec"><div class="wrap"><h2>{g}</h2><div class="sgrid">{"".join(card(SV[x]) for x in sl)}</div></div></section>' for g, sl in GROUPS.items()),
        [crumbs([("Home","index.html"),("Services","services.html")])]))
    write("areas.html", layout(f"Ambulance Service Near Hospitals in Delhi NCR | {SHORT}", "Find ambulance service near AIIMS, Medanta, Fortis, Max, Apollo, Sir Ganga Ram and other hospitals in Delhi, Gurugram, Noida, Ghaziabad and Faridabad.", "areas.html",
        f'<section class="page"><div class="wrap two mid"><div><h1>Areas and hospitals we cover in Delhi NCR</h1><p class="lead dark">Select your hospital or locality to see ambulance and funeral services for that area.</p></div><div>{art_map(counts)}</div></div></section><section class="sec"><div class="wrap"><div class="agrid">{area_groups("")}</div></div></section>',
        [crumbs([("Home","index.html"),("Areas","areas.html")])]))

    # ---------- ABOUT / CONTACT
    write("about.html", layout(f"About {BUSINESS}", f"About {BUSINESS}, a Delhi NCR ambulance and funeral service.", "about.html",
        f'''<section class="page"><div class="wrap narrow"><h1>About {BUSINESS}</h1><p class="lead dark">We help families in Delhi NCR at two of the hardest moments: when a loved one is critically ill, and when a family has to say goodbye.</p></div></section>
<section class="sec"><div class="wrap narrow"><p>Our ambulances carry ICU, ventilator, oxygen and cardiac patients between homes and hospitals. Our mortuary van, home freezer box and funeral services help families through the last rites without running around.</p><h2>How we work</h2><p>We answer your call, tell you the vehicle and charges, and arrive with trained staff. We speak plainly and treat every patient and every family with respect.</p></div></section><section class="sec tint"><div class="wrap"><h2 class="c">What we stand for</h2>{why()}</div></section>''',
        [crumbs([("Home","index.html"),("About","about.html")])]))
    write("contact.html", layout(f"Contact {BUSINESS} | Call {P1}", f"Call {P1} or {P2} or WhatsApp {BUSINESS} for ambulance and funeral service in Delhi NCR.", "contact.html",
        f'''<section class="page"><div class="wrap narrow"><h1>Contact us</h1><p class="big dk"><a href="{tel(P1)}">{pretty(P1)}</a><br><a href="{tel(P2)}">{pretty(P2)}</a></p>
<p>WhatsApp: <a href="{wa_link()}">message us</a><br>Service area: {ADDRESS}</p><p>For an emergency, please call. A call is the fastest way to reach us. Use the booking form below for planned transfers.</p></div></section>''',
        [business_schema(), crumbs([("Home","index.html"),("Contact","contact.html")])]))

    # ---------- SERVICE PAGES
    for s in SERVICES:
        funeral = s["slug"] in FUNERAL
        ready = READY_FUNERAL if funeral else READY_PATIENT
        others = [o for o in SERVICES if o is not s and ((o["slug"] in FUNERAL) == funeral)][:3] or [o for o in SERVICES if o is not s][:3]
        near = "".join(f'<a href="../{area_url(a)}">{icon("pin")} {E(s["name"])} near {E(a[1].split(",")[0])}</a>' for a in AREAS[:18])
        facts = "".join(f'<div>{icon(i)}<b>{E(t)}</b><span>{E(d)}</span></div>' for i, t, d in (("pin","Coverage","Delhi NCR and outstation"),("clock","Booking","Call, WhatsApp or form"),("rupee","Charges","Told before the trip"),("users","Staff","Trained and respectful")))
        body = f'''<section class="shero" {sty(s)}><div class="wrap two mid"><div><nav class="crumb"><a href="../index.html">Home</a> / <a href="../services.html">Services</a> / {E(s["name"])}</nav>
{sic(s)}<h1>{E(s["name"])} in Delhi NCR</h1><p class="lead dark">{E(s["short"])}</p>
<div class="hero-cta"><a class="btn red xl" href="{tel(P1)}">{ICON_CALL} {pretty(P1)}</a><a class="btn wa xl" href="{wa_link("Hello, I need "+s["name"])}">{ICON_WA} WhatsApp</a></div></div>
<div class="sartbig">{visual(s["slug"], s["name"], "../")}</div></div></section>
<section class="facts"><div class="wrap">{facts}</div></section>
<section class="sec"><div class="wrap two"><div><h2>About {E(s["name"].lower())}</h2><p>{E(s["intro"])}</p>{"".join(f"<p>{E(p)}</p>" for p in DETAIL[s["slug"]])}</div>
<div class="panel" {sty(s)}><h3>Typical set-up</h3><ul class="ticks2">{ticks(s["features"])}</ul><p class="small">Equipment can vary by vehicle. Please confirm exact equipment when you book.</p></div></div></section>
<section class="sec tint"><div class="wrap two"><div><h2>When to book</h2><ul class="ticks2">{ticks(s["when"])}</ul></div><div><h2>Keep these ready</h2><ul class="ticks2">{ticks(ready)}</ul><p class="small">If something is not available, do not wait. Call us and we will guide you.</p></div></div></section>
<section class="sec"><div class="wrap"><h2 class="c">How it works</h2><p class="sub c">What happens after you contact us.</p>{flow()}</div></section>
<section class="sec tint"><div class="wrap narrow"><h2 class="c">Questions about {E(s["name"].lower())}</h2><div class="faq">{faq_html(s["faq"])}</div></div></section>
<section class="sec"><div class="wrap"><h2>Related services</h2><div class="sgrid">{"".join(card(o, "../") for o in others)}</div></div></section>
<section class="sec tint"><div class="wrap"><h2>Where we provide {E(s["name"].lower())}</h2><div class="links cols">{near}<a href="../areas.html">{icon("pin")} See all areas</a></div></div></section>'''
        sch = {"@context":"https://schema.org","@type":"Service","name":s["name"],"serviceType":s["name"],"description":s["short"],"provider":{"@type":"LocalBusiness","name":BUSINESS,"telephone":f"+91{P1}"},"areaServed":"Delhi NCR"}
        write(svc_url(s), layout(f"{s['name']} in Delhi NCR | Call {P1} | {SHORT}", f"{s['name']} in Delhi, Gurugram, Noida, Ghaziabad and Faridabad. {s['short']} Call {P1}.",
            svc_url(s), body, [sch, faq_schema(s["faq"]), crumbs([("Home","index.html"),("Services","services.html"),(s["name"],svc_url(s))])], service=s["name"]))
        urls.append(svc_url(s))

    # ---------- AREA PAGES
    for a in AREAS:
        key, name, region, hosp, nearby, note = a
        short = name.split(",")[0]
        sibs = [x for x in AREAS if x[2]==region and x is not a][:6]
        faqs = [(f"Do you provide ambulance service near {short}?", f"Yes. We send ambulances to {short} and to {', '.join(nearby[:3])} and nearby places. Call {P1} and share the exact location."),
                (f"Which ambulance can I book for {short}?", "We provide ICU, ventilator, cardiac, stroke, oxygen supported and normal patient transport ambulances. Tell us the patient's condition and we will suggest the right one."),
                (f"Can you take the deceased from {short} to home or cremation ground?", "Yes. We provide mortuary van, home freezer box and funeral arrangements."),
                ("Do you tell the charges before the trip?", "Yes. We tell you the charges on the phone before the ambulance starts.")]
        sv = "".join(f'<a class="mini" {sty(s)} href="../{svc_url(s)}">{sic(s)}<span>{E(s["name"])}</span></a>' for s in SERVICES)
        body = f'''<section class="page"><div class="wrap two mid"><div><nav class="crumb"><a href="../index.html">Home</a> / <a href="../areas.html">Areas</a> / {E(short)}</nav>
<h1>Ambulance service near {E(name)}</h1><p class="lead dark">ICU, ventilator and cardiac ambulance, mortuary van and funeral services for {E(short)} and nearby areas in {region}.</p>
<div class="hero-cta"><a class="btn red xl" href="{tel(P1)}">{ICON_CALL} {pretty(P1)}</a><a class="btn wa xl" href="{wa_link("Hello, I need an ambulance near "+short)}">{ICON_WA} WhatsApp</a></div></div><div>{art_area()}</div></div></section>
<section class="sec"><div class="wrap two"><div><h2>Ambulance for {E(short)}</h2><p>{E(REGION_INTRO[region])}</p><p>{E(note)}</p><p>When you call for {E(short)}, tell us the patient's condition and the pickup address. We confirm the ambulance type and charges before we start.</p>
<h3>Hospitals and centres in this area</h3><div class="tiles">{"".join(f'<div>{icon("hospital")}<span>{E(h)}</span></div>' for h in hosp)}</div><p class="small">Hospital names are used only to describe the location. We are an independent ambulance service.</p></div>
<div><h3>Localities we serve around here</h3><div class="links">{"".join(f'<span class="tag">{icon("pin")} {E(n)}</span>' for n in nearby)}</div></div></div></section>
<section class="sec tint"><div class="wrap"><h2>Services available near {E(short)}</h2><div class="minis">{sv}</div></div></section>
<section class="sec"><div class="wrap narrow"><h2 class="c">Questions about ambulance near {E(short)}</h2><div class="faq">{faq_html(faqs)}</div></div></section>
<section class="sec tint"><div class="wrap"><h2>Other areas in {region}</h2><div class="links cols">{"".join(f'<a href="../{area_url(x)}">{icon("pin")} Ambulance near {E(x[1].split(",")[0])}</a>' for x in sibs)}<a href="../areas.html">{icon("pin")} All areas in Delhi NCR</a></div></div></section>'''
        sch = {"@context":"https://schema.org","@type":"EmergencyService","name":f"{BUSINESS} - {short}","telephone":[f"+91{p}" for p in PHONES],"areaServed":{"@type":"Place","name":name},"url":f"{SITE_URL}/{area_url(a)}"}
        write(area_url(a), layout(f"Ambulance Service in {short} | ICU, Ventilator, Mortuary Van | {SHORT}", f"Ambulance service near {name}. ICU, ventilator, cardiac ambulance, freezer box and mortuary van. Call {P1}.",
            area_url(a), body, [sch, faq_schema(faqs), crumbs([("Home","index.html"),("Areas","areas.html"),(short,area_url(a))])], place=short))
        urls.append(area_url(a))

    # ---------- SEO FILES
    today = date.today().isoformat()
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE_URL}/{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    write("manifest.webmanifest", json.dumps({"name":BUSINESS,"short_name":SHORT,"start_url":"./index.html","display":"standalone","background_color":"#ffffff","theme_color":"#0E2433","icons":[{"src":"assets/favicon.svg","sizes":"any","type":"image/svg+xml"}]}))
    write(".nojekyll", "")
    write("404.html", layout("Page not found", "Page not found", "404.html", f'<section class="page"><div class="wrap narrow"><h1>Page not found</h1><p>Please go to the <a href="index.html">home page</a> or call <a href="{tel(P1)}">{pretty(P1)}</a>.</p></div></section>', noindex=True))
    print(f"Built {len(urls)} pages into {OUT}/")

if __name__ == "__main__":
    build()
