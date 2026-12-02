"""Generate demo sites for KC niche leads (backflow, grease trap).

Usage: python3 niche-kc/gen.py  -> writes niche-kc/<slug>/index.html
Uses only facts in leads.json; everything else is labeled a placeholder.
"""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
e = lambda s: html.escape(s, quote=True)


def tel(p):
    return "+1" + re.sub(r"\D", "", p)


TEST_FORM = """
<label>Name<input name="name" required autocomplete="name"></label>
<label>Phone<input name="phone" type="tel" required autocomplete="tel"></label>
<label>Service address<input name="address" required autocomplete="street-address"></label>
<label>Water utility<select name="utility">{opts}<option>Not sure</option></select></label>
<label>Device type<select name="device"><option>Not sure</option><option>RPZ</option><option>Double check</option><option>PVB (sprinkler)</option></select></label>
<label>Test due by<input name="due" type="date"></label>
<label class="wide">Notes<textarea name="notes" rows="3" placeholder="Number of devices, where they are, anything from your notice"></textarea></label>
"""

GREASE_FORM = """
<label>Contact name<input name="name" required autocomplete="name"></label>
<label>Phone<input name="phone" type="tel" required autocomplete="tel"></label>
<label>Business name<input name="business" required autocomplete="organization"></label>
<label>Address<input name="address" required autocomplete="street-address"></label>
<label>Trap type<select name="trap"><option>Not sure</option><option>Indoor trap</option><option>Outdoor interceptor</option></select></label>
<label>How often<select name="freq"><option>Not sure / city decides</option><option>Monthly</option><option>Every 2 months</option><option>Quarterly</option><option>One-time pump-out</option></select></label>
<label class="wide"><span><input type="checkbox" name="oil" value="yes"> Also pick up used cooking oil</span></label>
<label class="wide">Notes<textarea name="notes" rows="3" placeholder="Trap size, access, inspection date"></textarea></label>
"""

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>{name}</title>
<meta name="description" content="{name}: {eyebrow_txt}">
<script type="application/ld+json">{ld}</script>
<style>
:root{{--bg:#fbfaf7;--ink:#16181d;--muted:#5b6170;--line:#e4e1da;--panel:#f2efe8;--acc:{accent};--on:#fff}}
@media (prefers-color-scheme:dark){{:root{{--bg:#121417;--ink:#eceae4;--muted:#a2a7b3;--line:#2a2e35;--panel:#1b1e23;--on:#fff}}}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
a{{color:inherit}}.wrap{{max-width:1080px;margin:0 auto;padding:0 20px}}
.rib{{background:var(--panel);color:var(--muted);font-size:13px;text-align:center;padding:6px 16px}}
header{{border-bottom:1px solid var(--line)}}header .wrap{{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-top:14px;padding-bottom:14px}}
.brand{{font-weight:800;letter-spacing:-.01em;font-size:19px;text-decoration:none}}
.btn{{display:inline-block;background:var(--acc);color:var(--on);text-decoration:none;font-weight:700;padding:12px 18px;border-radius:10px;border:0;font-size:16px;cursor:pointer}}
.btn.ghost{{background:transparent;color:var(--ink);border:1.5px solid var(--line)}}
.hero{{padding-top:64px;padding-bottom:48px}}.eyebrow{{color:var(--acc);font-weight:700;font-size:14px;letter-spacing:.02em;text-transform:uppercase}}
h1{{font-size:clamp(32px,5.5vw,54px);line-height:1.08;letter-spacing:-.02em;margin:12px 0 16px;max-width:18ch}}
.lede{{color:var(--muted);font-size:19px;max-width:60ch;margin:0 0 26px}}.cta{{display:flex;gap:12px;flex-wrap:wrap}}
.chips{{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}}.chip{{border:1px solid var(--line);border-radius:999px;padding:5px 12px;font-size:14px;color:var(--muted)}}
section{{padding:52px 0;border-top:1px solid var(--line)}}h2{{font-size:clamp(24px,3.4vw,34px);letter-spacing:-.015em;margin:0 0 22px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}}
.card{{background:var(--panel);border-radius:14px;padding:20px}}.card h3{{margin:0 0 6px;font-size:18px}}.card p{{margin:0;color:var(--muted);font-size:15.5px}}
.steps{{counter-reset:s;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}}
.steps div{{counter-increment:s;padding-left:46px;position:relative}}.steps div:before{{content:counter(s);position:absolute;left:0;top:0;width:32px;height:32px;border-radius:50%;background:var(--acc);color:var(--on);display:grid;place-items:center;font-weight:800}}
.steps b{{display:block}}.steps span{{color:var(--muted);font-size:15.5px}}
form{{display:grid;grid-template-columns:1fr 1fr;gap:14px;background:var(--panel);padding:22px;border-radius:14px}}
label{{display:flex;flex-direction:column;gap:6px;font-weight:600;font-size:14.5px}}label.wide{{grid-column:1/-1}}
input,select,textarea{{font:inherit;font-weight:400;padding:11px 12px;border:1px solid var(--line);border-radius:9px;background:var(--bg);color:var(--ink);width:100%}}
input[type=checkbox]{{width:auto;margin-right:8px}}
@media (max-width:640px){{form{{grid-template-columns:1fr}}.hero{{padding-top:40px;padding-bottom:32px}}header .btn{{display:none}}}}
footer{{border-top:1px solid var(--line);padding:30px 0 90px;color:var(--muted);font-size:14.5px}}
.callbar{{position:fixed;left:12px;right:12px;bottom:12px;display:none}}.callbar .btn{{display:block;text-align:center;box-shadow:0 6px 20px rgba(0,0,0,.2)}}
@media (max-width:640px){{.callbar{{display:block}}}}
:focus-visible{{outline:3px solid var(--acc);outline-offset:2px}}
</style>
</head>
<body>
<div class="rib">Preview for {name} · not the live site · service details are placeholders to confirm</div>
<header><div class="wrap"><a class="brand" href="#">{name}</a><a class="btn" href="tel:{tel}">Call {phone}</a></div></header>
<main>
<div class="hero wrap">
  <div class="eyebrow">{eyebrow}</div>
  <h1>{headline}</h1>
  <p class="lede">{lede}</p>
  <div class="cta"><a class="btn" href="#book">{cta}</a><a class="btn ghost" href="tel:{tel}">Call {phone}</a></div>
  <div class="chips">{chips}</div>
</div>
<section><div class="wrap"><h2>What we do</h2><div class="grid">{cards}</div></div></section>
<section><div class="wrap"><h2>How it works</h2><div class="steps">{steps}</div></div></section>
<section><div class="wrap"><h2>Areas we serve</h2><div class="chips">{areas}</div></div></section>
<section id="book"><div class="wrap"><h2>{form_title}</h2>
<form name="{slug}-request" method="POST" data-netlify="true" netlify-honeypot="bot" action="/?sent=1">
<input type="hidden" name="form-name" value="{slug}-request"><p hidden><label>Skip<input name="bot"></label></p>
{form}
<div class="wide" style="grid-column:1/-1"><button class="btn" type="submit">Send request</button> <span style="color:var(--muted);font-size:14px;margin-left:8px">We'll call to confirm a time.</span></div>
</form></div></section>
</main>
<footer><div class="wrap"><b>{name}</b> · {addr} · <a href="tel:{tel}">{phone}</a></div></footer>
<div class="callbar"><a class="btn" href="tel:{tel}">Call {phone}</a></div>
</body>
</html>
"""

STEPS = {
    "backflow": [("Send us your notice", "Call or use the form. Tell us your utility and due date."),
                 ("We test on site", "Most tests take under an hour. You don't need to be home if we can reach the device."),
                 ("We file the report", "Results go to your water utility, and we remind you next year.")],
    "grease": [("Set your schedule", "Tell us your trap size and how often your city requires pumping."),
               ("We pump and haul", "Trucks arrive on schedule, before or after your service hours."),
               ("You keep the record", "A pump log after every visit, ready for your inspector.")],
}


def build(L):
    kind = L["kind"]
    chips = [f'<span class="chip">{e(L["city"])}, {L["region"]}</span>']
    if L.get("rating"):
        chips.insert(0, f'<span class="chip"><b>{e(L["rating"])}</b></span>')
    opts = "".join(f"<option>{e(u)}</option>" for u in L["utilities"])
    addr = ", ".join(x for x in [L.get("street"), f'{L["city"]}, {L["region"]}'] if x)
    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": L["name"], "telephone": tel(L["phone"]),
          "address": {"@type": "PostalAddress", "addressLocality": L["city"], "addressRegion": L["region"], "addressCountry": "US"}}
    if L.get("street"):
        ld["address"]["streetAddress"] = L["street"]
    return PAGE.format(
        name=e(L["name"]), slug=L["slug"], phone=L["phone"], tel=tel(L["phone"]), accent=L["accent"],
        eyebrow=L["eyebrow"], eyebrow_txt=re.sub("&amp;", "and", L["eyebrow"]),
        headline=e(L["headline"]), lede=e(L["lede"]), addr=e(addr),
        ld=json.dumps(ld).replace("</", "<\\/"),
        cta="Schedule my test" if kind == "backflow" else "Set up pumping",
        chips="".join(chips),
        cards="".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in L["services"]),
        steps="".join(f"<div><b>{t}</b><span>{d}</span></div>" for t, d in STEPS[kind]),
        areas="".join(f'<span class="chip">{e(u)}</span>' for u in L["utilities"]),
        form_title="Schedule your backflow test" if kind == "backflow" else "Set up grease trap service",
        form=TEST_FORM.format(opts=opts) if L["form"] == "test" else GREASE_FORM,
    )


for L in json.loads((HERE / "leads.json").read_text()):
    out = HERE / L["slug"] / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(build(L))
    print("wrote", out.relative_to(HERE))
