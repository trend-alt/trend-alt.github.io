#!/usr/bin/env python3
"""Builds the Simplistic Apps website (home + one page per app).

Run from the repo root:  python3 tools/build.py
Public rule: brand "Simplistic Apps" only, contact papakilozoro@gmail.com only,
no personal names, phone numbers, city or other emails anywhere.
"""
import html, json, os, urllib.parse

SITE = "https://trend-alt.github.io"
BRAND = "Simplistic Apps"
EMAIL = "papakilozoro@gmail.com"


def play(pkg, source, medium):
    ref = urllib.parse.quote(f"utm_source={source}&utm_medium={medium}", safe="")
    return f"https://play.google.com/store/apps/details?id={pkg}&referrer={ref}"


APPS = [
    dict(
        slug="cook-maid", pkg="com.jeuxdevelopers.housecookmaid",
        name="All Home Services: Cook, Maid",
        tagline="Find a cook, maid or plumber near you. Free, no commission, no middleman.",
        desc="Families post what they need once, and home workers nearby get an instant alert. Message each other directly in the app; phone numbers stay private.",
        keywords="find cook near me, maid app India, house help app, plumber electrician near me, no commission home services",
        features=[
            "Cooks, maids, plumbers, electricians, milk, vegetable and grocery sellers, and 50+ more services",
            "Nearest workers first, top-rated at the top",
            "Chat in the app; your phone number is never shown",
            "Workers get job alerts and keep 100% of what they earn",
            "Voice announcements for new messages, in Hindi and English",
            "100% free for families and workers",
        ],
        faq=[
            ("Is it really free?", "Yes. Families and workers both use it free. There is no commission and no fee."),
            ("Will people see my phone number?", "No. You talk through in-app messages, so your number stays private."),
            ("Which languages does it support?", "Hindi and English."),
        ],
        shots=["cook-maid-1"], privacy="https://cook-and-maid.web.app/privacy-policy",
        share="Find a cook, maid or plumber near you, free and with no commission:",
    ),
    dict(
        slug="true-ride", pkg="in.autolink.app",
        name="True Ride: Auto Rickshaw Ride",
        tagline="Fair auto rickshaw rides: more for the driver, less for the passenger.",
        desc="True Ride connects riders directly with auto rickshaw drivers near them, anywhere in India. Riders pay only the fare; drivers keep 90 to 95% of it.",
        keywords="auto rickshaw booking app, auto fare per km, cheap auto ride India, auto driver app no commission",
        features=[
            "Riders pay only the fare: no booking fee, no convenience fee, no surge",
            "Drivers keep 90 to 95% of every fare",
            "See the fare before you book; same rate at any time of day",
            "Rs 45 for the first 1.5 km, then Rs 14 per km",
            "If your auto is late, Rs 5 comes off for every 15 minutes",
            "GPS pickup with the real address; Hindi and English",
        ],
        faq=[
            ("How much does a 5 km ride cost?", "The rider pays Rs 94 and the driver keeps Rs 89."),
            ("Is there surge pricing?", "No. The rate is the same at any time of day."),
            ("Where does it work?", "Anywhere in India."),
        ],
        hindi=("सस्ती और सही ऑटो सेवा।", "राइडर सिर्फ़ किराया देते हैं: कोई बुकिंग फ़ीस नहीं, कोई सर्ज नहीं। ड्राइवर हर किराए का 90 से 95% रखते हैं। बुक करने से पहले किराया देखें।"),
        shots=["true-ride-1", "true-ride-2"], privacy="https://trend-alt.github.io/trueride-legal/privacy.html",
        share="Fair auto rickshaw rides, no booking fee, drivers keep 90-95% of the fare:",
    ),
    dict(
        slug="app-lock", pkg="com.applock.simplistic.safe",
        name="Simplistic App Lock",
        tagline="Lock any app with a PIN, pattern or fingerprint. Catch who tried to open it.",
        desc="Keep chats, photos and banking apps private. App Lock works fully on your phone: no account, no data collected.",
        keywords="app lock with intruder photo, lock apps with PIN, lock WhatsApp, app locker fingerprint, private app lock no data",
        features=[
            "PIN, pattern, or fingerprint/face unlock",
            "Intruder photo: a front-camera photo when someone enters a wrong PIN",
            "Lock all apps with one switch; Phone and Messages stay open",
            "Optional: block internet for locked apps, on your phone only",
            "Unlock log of attempts",
            "No data collected, nothing leaves your phone",
        ],
        faq=[
            ("Where are intruder photos stored?", "Only on your phone."),
            ("Can I still take calls when all apps are locked?", "Yes. Phone and Messages stay open."),
            ("Does it need an account?", "No."),
        ],
        shots=["app-lock-1", "app-lock-2", "app-lock-3"], privacy=None,
        share="Lock any app with a PIN and see who tried to open it:",
    ),
    dict(
        slug="earnings-dashboard", pkg="com.earningsdashboard.app",
        name="Earnings DashBoard: Results",
        tagline="Only the earnings numbers that matter. Nothing extra.",
        desc="See when NIFTY 500 companies report results and how they did, on one clean screen. No news feed, no sign-in.",
        keywords="NIFTY 500 result dates, quarterly results app India, earnings calendar India, company results tracker",
        features=[
            "Next result date with a countdown, plus the last result date",
            "Latest quarter's revenue and profit, with year-on-year and quarter-on-quarter change",
            "Last 8 quarters as a simple chart and table",
            "Watchlist with reminders so you never miss a result",
            "No news feeds, no noise, no sign-in",
        ],
        faq=[
            ("Which companies are covered?", "All NIFTY 500 companies."),
            ("Do I need an account?", "No."),
            ("Is this investment advice?", "No. It shows data only. Figures may be delayed or wrong."),
        ],
        shots=["earnings-dashboard-1", "earnings-dashboard-2"], privacy="https://trend-alt.github.io/earnings-dashboard-data/privacy.html",
        share="NIFTY 500 result dates and numbers on one clean screen:",
    ),
    dict(
        slug="candle-signals", pkg="com.simplisticapps.candlesignals",
        name="Candle Signals: Pattern Alerts",
        tagline="Learn to read candlestick charts the simple way.",
        desc="A beginner-friendly guide to the 18 most common candlestick patterns, with real chart examples, quizzes and a watchlist with alerts.",
        keywords="learn candlestick patterns, candlestick patterns app Hindi English, hammer candle, engulfing pattern, stock chart patterns for beginners",
        features=[
            "18 patterns, split into bullish and bearish, each with a drawing and a plain-English explanation",
            "Real chart examples from Nifty 50 stocks",
            "Quiz rounds and badges to test yourself",
            "Watchlist with price alerts (voice alerts too)",
            "No account, no login; your watchlist stays on your phone",
        ],
        faq=[
            ("Is it for beginners?", "Yes. Every pattern is explained in plain English with a small drawing."),
            ("Is it free?", "Yes, with ads. Watchlist Pro adds more stocks and pattern alerts with no ads."),
            ("Is this trading advice?", "No. It is for learning and information only."),
        ],
        shots=["candle-signals-1", "candle-signals-2"], privacy="https://candle-signals.netlify.app/privacy.html",
        share="Learn candlestick patterns the simple way:",
    ),
]

CSS = """
:root{--ink:#16202a;--muted:#5b6774;--line:#e4e8ec;--bg:#f7f8fa;--card:#fff;--accent:#0b7a5c;--accent2:#095f48}
*{box-sizing:border-box}body{margin:0;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans Devanagari",sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--accent)}.wrap{max-width:880px;margin:0 auto;padding:0 20px}
header.top{background:#fff;border-bottom:1px solid var(--line)}header.top .wrap{display:flex;align-items:center;justify-content:space-between;height:60px}
.brand{font-weight:700;font-size:19px;color:var(--ink);text-decoration:none}nav a{margin-left:18px;color:var(--muted);text-decoration:none;font-size:15px}
.hero{padding:48px 0 24px}.hero h1{font-size:34px;line-height:1.2;margin:0 0 10px}.hero p{color:var(--muted);margin:0;max-width:620px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px;padding:16px 0 48px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;display:flex;flex-direction:column;gap:10px;text-decoration:none;color:var(--ink)}
.card:hover{border-color:var(--accent)}.card img{width:64px;height:64px;border-radius:14px}.card h2{font-size:18px;margin:0}.card p{margin:0;color:var(--muted);font-size:15px}
.app-head{display:flex;gap:20px;align-items:center;padding:40px 0 8px}.app-head img{width:96px;height:96px;border-radius:22px;box-shadow:0 2px 8px rgba(0,0,0,.08)}
.app-head h1{font-size:28px;line-height:1.2;margin:0 0 6px}.app-head p{margin:0;color:var(--muted)}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin:22px 0}.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 20px;border-radius:12px;font-weight:600;text-decoration:none}
.btn.play{background:var(--accent);color:#fff}.btn.play:hover{background:var(--accent2)}.btn.wa{background:#fff;color:var(--ink);border:1px solid var(--line)}
section{background:#fff;border:1px solid var(--line);border-radius:16px;padding:22px 24px;margin:16px 0}section h2{font-size:20px;margin:0 0 10px}
ul.f{padding-left:20px;margin:0}ul.f li{margin:4px 0}.shots{display:flex;gap:12px;overflow-x:auto;padding:4px 0}.shots img{height:420px;border-radius:14px;border:1px solid var(--line)}
details{border-top:1px solid var(--line);padding:10px 0}details:first-of-type{border-top:0}summary{font-weight:600;cursor:pointer}
.hi{font-size:18px}footer{color:var(--muted);font-size:14px;padding:32px 0 48px;text-align:center}
@media (max-width:600px){.hero h1{font-size:27px}.app-head{flex-direction:column;align-items:flex-start}.shots img{height:340px}}
"""


def esc(s):
    return html.escape(s, quote=True)


def page(title, description, path, body, extra_head=""):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}"><meta property="og:type" content="website">
<link rel="stylesheet" href="/assets/site.css">{extra_head}
</head><body>
<header class="top"><div class="wrap"><a class="brand" href="/">{BRAND}</a><nav><a href="/#apps">Apps</a><a href="mailto:{EMAIL}">Feedback</a></nav></div></header>
<main class="wrap">{body}</main>
<footer class="wrap">{BRAND} · Simple Android apps, no clutter · Feedback: <a href="mailto:{EMAIL}">{EMAIL}</a></footer>
</body></html>
"""


def home():
    cards = "".join(
        f'<a class="card" href="/{a["slug"]}/"><img src="/assets/icons/{a["slug"]}.png" alt="" width="64" height="64">'
        f'<h2>{esc(a["name"])}</h2><p>{esc(a["tagline"])}</p></a>' for a in APPS)
    body = f"""<div class="hero"><h1>Simple Android apps that do one job well</h1>
<p>No clutter, no sign-up walls. Made in India, in Hindi and English where it helps.</p></div>
<div class="grid" id="apps">{cards}</div>
<section><h2>Feedback and ideas</h2><p>Found a bug or want a feature? Write to <a href="mailto:{EMAIL}">{EMAIL}</a>. We read every message.</p></section>"""
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": SITE + "/", "email": EMAIL}
    return page(f"{BRAND}: simple Android apps", "Simple Android apps: home services, auto rides, app lock, earnings results and candlestick patterns.", "/", body,
                f'\n<script type="application/ld+json">{json.dumps(ld)}</script>')


def app_page(a):
    s = a["slug"]
    play_url = play(a["pkg"], "website", s)
    wa_text = f'{a["share"]} {play(a["pkg"], "whatsapp", "website_share")}'
    wa = "https://wa.me/?text=" + urllib.parse.quote(wa_text, safe="")
    feats = "".join(f"<li>{esc(f)}</li>" for f in a["features"])
    shots = "".join(f'<img src="/assets/shots/{x}.jpg" alt="{esc(a["name"])} screenshot" loading="lazy">' for x in a["shots"])
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(ans)}</p></details>" for q, ans in a["faq"])
    hindi = ""
    if a.get("hindi"):
        hindi = f'<section lang="hi"><h2>हिंदी में</h2><p class="hi"><b>{esc(a["hindi"][0])}</b></p><p class="hi">{esc(a["hindi"][1])}</p></section>'
    priv = f' · <a href="{a["privacy"]}">Privacy policy</a>' if a["privacy"] else ""
    body = f"""<div class="app-head"><img src="/assets/icons/{s}.png" alt="{esc(a["name"])} icon" width="96" height="96">
<div><h1>{esc(a["name"])}</h1><p>{esc(a["tagline"])}</p></div></div>
<div class="btns"><a class="btn play" href="{play_url}">Get it on Google Play</a><a class="btn wa" href="{wa}">Share on WhatsApp</a></div>
<section><h2>What it does</h2><p>{esc(a["desc"])}</p><ul class="f">{feats}</ul></section>
<section><h2>Screenshots</h2><div class="shots">{shots}</div></section>
{hindi}
<section><h2>Questions</h2>{faq}</section>
<section><h2>Feedback</h2><p>Ideas or problems? Write to <a href="mailto:{EMAIL}">{EMAIL}</a>{priv}</p></section>"""
    ld = [
        {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": a["name"], "operatingSystem": "Android",
         "applicationCategory": "MobileApplication", "description": a["desc"],
         "url": f"https://play.google.com/store/apps/details?id={a['pkg']}",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
         "publisher": {"@type": "Organization", "name": BRAND}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faq"]]},
    ]
    head = f'\n<meta name="keywords" content="{esc(a["keywords"])}">\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    return page(f'{a["name"]} | {BRAND}', f'{a["tagline"]} {a["desc"]}', f"/{s}/", body, head)


def main():
    os.makedirs("assets", exist_ok=True)
    open("assets/site.css", "w").write(CSS.strip() + "\n")
    open("index.html", "w").write(home())
    for a in APPS:
        os.makedirs(a["slug"], exist_ok=True)
        open(f'{a["slug"]}/index.html', "w").write(app_page(a))
    urls = ["/"] + [f'/{a["slug"]}/' for a in APPS]
    open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                   + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print("built", len(urls), "pages")


if __name__ == "__main__":
    main()
