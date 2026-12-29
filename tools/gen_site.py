"""Builds index.html for the KRIVEN landing page.

Run: python tools/gen_site.py
Products live in PRODUCTS; the page is a single self-contained file so it works
from GitHub Pages with nothing installed.
"""

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from note_factooooo import KICKER as NOTE_KICKER, TITLE as NOTE_TITLE, LEDE as NOTE_LEDE, SECTIONS as NOTE_SECTIONS  # noqa: E402

NOTE_SLUG = "factooooo"

BRAND = "0a9bff"

# name, slug, version, date, blurb, primary (label, url), secondary (label, url), note
PRODUCTS = [
    dict(
        name="Jeeno", letter="J", tone="gold",
        version="v0.6.0", date="29 Dec 2026",
        blurb="Your own small AI assistant for Windows 11: it chats, remembers what matters, keeps your task list and runs ten tools. Everything it knows stays in one SQLite file, and the API key is sealed with Windows' own encryption.",
        primary=("Download for Windows (97 MB)",
                 "https://github.com/nk12Kumar/jeeno-preview/releases/download/v0.6.0/Jeeno-Portable-0.6.0.exe"),
        secondary=("What it does", "https://github.com/nk12Kumar/jeeno-preview"),
        note="Windows 11 · portable .exe · bring your own model key",
    ),
    dict(
        name="Factooooo", letter="F", tone="blue",
        version="v0.17.0", date="22 Nov 2026",
        blurb="Maintenance for a small factory: work orders, machine history, a calendar, spare parts and signed-off PDF reports. One SQLite file, no server, no account — a demo plant ships with it.",
        primary=("Download (98 MB)",
                 "https://github.com/nk12Kumar/factooooo-preview/releases/download/v0.17.0/Factooooo-Portable-0.17.0-x64.exe"),
        secondary=("What it does", "https://nk12kumar.github.io/factooooo-preview/"),
        note="Windows 10/11 · portable .exe · macOS .dmg also on the release page",
    ),
    dict(
        name="Manufacturing Enterprise Portal", letter="M", tone="steel",
        version="v1.1", date="11 Dec 2026",
        blurb="One login for a plant: tasks, production, inventory, quality, purchasing, HR and reports, with permissions on every screen and an audit trail on every action.",
        primary=("Download (24 MB)",
                 "https://github.com/nk12Kumar/mep-portal-releases/releases/download/v1.1/MEP-Portal-v1.1-win64.zip"),
        secondary=("Release notes", "https://github.com/nk12Kumar/mep-portal-releases"),
        note="Windows · unpack and run · preview build",
    ),
    dict(
        name="Yazh", letter="Y", tone="green",
        version="v1.18.0", date="13 Nov 2026",
        blurb="A calm studio app for veena teachers: students, lessons, fees and practice notes — with the monthly paperwork already filled in.",
        primary=("Download (113 MB)",
                 "https://github.com/nk12Kumar/yazh-releases/releases/download/v1.18.0/Yazh-1.18.0-portable.exe"),
        secondary=("Download page", "https://nk12kumar.github.io/yazh-releases/"),
        note="Windows 10/11 · macOS .dmg on the release page",
    ),
    dict(
        name="Enna Ragam?", letter="E", tone="amber",
        version="v0.1.0", date="27 Nov 2026",
        blurb="Listens through the microphone and names the Carnatic raga. 990 ragas, 37 talas and 2,400 compositions to browse when it is wrong, which it sometimes is.",
        primary=("Download (106 MB)",
                 "https://github.com/nk12Kumar/enna-ragam-preview/releases/download/v0.1.0/Enna-Ragam-0.1.0-portable.exe"),
        secondary=("Browse the library", "https://nk12kumar.github.io/enna-ragam-preview/"),
        note="Windows · portable · works offline",
    ),
    dict(
        name="CachyOS Switch", letter="C", tone="cyan",
        version="build", date="on the page",
        blurb="A full CachyOS Linux desktop as a window on Windows, or a straight reboot into it. No USB stick, no repartitioning, and a way back out if you change your mind.",
        primary=("Open the download page", "https://nk12kumar.github.io/cachyos-switch-releases/"),
        secondary=("How it works", "https://github.com/nk12Kumar/cachyos-switch-releases"),
        note="Windows 10/11 · WSL2 · no repartitioning",
    ),
    dict(
        name="DuelMarket", letter="◆", tone="gold",
        version="web", date="live",
        blurb="A Yu-Gi-Oh! card marketplace for the German market: browse by type and set, wishlist, cart, checkout and order tracking — on live card data, installed to a phone home screen.",
        primary=("Open the marketplace", "https://nk12kumar.github.io/duelmarket/"),
        secondary=("How it was built", "https://github.com/nk12Kumar/duelmarket"),
        note="Any phone browser · prices in EUR · demo checkout",
    ),
    dict(
        name="Lilt", letter="L", tone="violet",
        version="v0.2.0", date="2 Dec 2026",
        blurb="A floating lyrics widget: always on top, lyrics fetched and translated, half-transparent so it never wins a fight with your music player.",
        primary=("Download (6 MB)",
                 "https://github.com/nk12Kumar/lilt-releases/releases/download/v0.2.0/Lilt-Portable.exe"),
        secondary=("Release page", "https://github.com/nk12Kumar/lilt-releases"),
        note="Windows · portable · browser extension included",
    ),
    dict(
        name="Driftbusters", letter="D", tone="violet",
        version="v1.0.0", date="22 Nov 2026",
        blurb="A bench test for Xbox and PlayStation controllers: stick drift, trigger travel, deadzones, and a printable report for the shop.",
        primary=("Download (4 MB)",
                 "https://github.com/nk12Kumar/driftbusters/releases/download/v1.0.0/Driftbusters-Portable-1.0.0.exe"),
        secondary=("Source", "https://github.com/nk12Kumar/driftbusters"),
        note="Windows 10/11 · reads raw HID · no drivers",
    ),
    dict(
        name="KisuKisu", letter="K", tone="pink",
        version="in development", date="",
        blurb="A small end-to-end encrypted messenger for a group of friends who would rather not be the product. The design and security model are public; the code stays private.",
        primary=("Read the design", "https://github.com/nk12Kumar/kisukisu-project"),
        secondary=None,
        note="Not downloadable yet",
    ),
]

TONES = {
    "blue":   ("#3b82f6", "#12234a"),
    "steel":  ("#94a3b8", "#1e293b"),
    "green":  ("#34d399", "#064e3b"),
    "amber":  ("#fbbf24", "#78350f"),
    "cyan":   ("#22d3ee", "#0e7490"),
    "violet": ("#a78bfa", "#4c1d95"),
    "pink":   ("#f472b6", "#9d174d"),
    "gold":   ("#d8b25a", "#4a3a12"),
}

CSS = """
  :root {
    --bg: #05070d;
    --panel: #0b1220;
    --panel-2: #0e1727;
    --line: #1c2740;
    --ink: #f2f6fb;
    --muted: #a9b8cd;
    --blue: #0a9bff;
    --cyan: #00c6ff;
    --radius: 16px;
  }
  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  body {
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font: 16px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans", Helvetica, Arial, sans-serif;
    -webkit-font-smoothing: antialiased;
  }
  a { color: var(--blue); text-decoration: none; }
  a:hover { text-decoration: underline; }
  .wrap { width: min(1120px, calc(100% - 40px)); margin: 0 auto; }

  header.top {
    position: sticky; top: 0; z-index: 10;
    background: rgba(5, 7, 13, 0.86);
    backdrop-filter: blur(10px);
    border-bottom: 1px solid var(--line);
  }
  .top .wrap { display: flex; align-items: center; gap: 14px; height: 64px; }
  .top img { width: 30px; height: 30px; border-radius: 8px; }
  .top .name { font-weight: 800; letter-spacing: 0.12em; font-size: 15px; }
  .top nav { margin-left: auto; display: flex; gap: 18px; font-size: 14px; }
  .top nav a { color: var(--muted); }
  .top nav a:hover { color: var(--ink); text-decoration: none; }

  .hero { padding: 64px 0 28px; position: relative; overflow: hidden; }
  .hero::before {
    content: ""; position: absolute; inset: 0;
    background-image: linear-gradient(to right, rgba(255,255,255,.045) 1px, transparent 1px),
                      linear-gradient(to bottom, rgba(255,255,255,.045) 1px, transparent 1px);
    background-size: 40px 40px;
    mask-image: radial-gradient(ellipse at 30% 0%, black, transparent 72%);
  }
  .hero .wrap { position: relative; }
  .eyebrow { color: var(--blue); font-size: 12px; letter-spacing: 0.24em; text-transform: uppercase; margin: 0 0 14px; }
  h1 { font-size: clamp(30px, 4.4vw, 46px); line-height: 1.1; margin: 0 0 18px; letter-spacing: -0.02em; max-width: 20ch; }
  .lede { font-size: 18px; color: #c8d4e6; max-width: 62ch; margin: 0 0 26px; }
  .hero-actions { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; }
  .btn {
    display: inline-flex; align-items: center; gap: 8px;
    padding: 11px 18px; border-radius: 10px; font-weight: 650; font-size: 14.5px;
    border: 1px solid transparent;
  }
  .btn.primary { background: var(--blue); color: #04121f; }
  .btn.primary:hover { background: #35b0ff; text-decoration: none; }
  .btn.ghost { border-color: var(--line); color: var(--ink); background: rgba(255,255,255,.03); }
  .btn.ghost:hover { border-color: #2f4a72; text-decoration: none; }
  .micro { color: var(--muted); font-size: 13px; }

  .shot { margin: 34px 0 10px; border-radius: 18px; overflow: hidden; border: 1px solid var(--line); }
  .shot img { display: block; width: 100%; height: auto; }

  section { padding: 46px 0; }
  h2 { font-size: 13px; letter-spacing: 0.22em; text-transform: uppercase; color: var(--muted); margin: 0 0 22px; font-weight: 600; }

  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(330px, 1fr)); gap: 16px; }
  .card {
    background: linear-gradient(180deg, var(--panel-2), var(--panel));
    border: 1px solid var(--line); border-radius: var(--radius);
    padding: 20px; display: flex; flex-direction: column; gap: 12px;
    transition: border-color .15s ease, transform .15s ease;
  }
  .card:hover { border-color: #2b4670; transform: translateY(-2px); }
  .card .head { display: flex; align-items: center; gap: 12px; }
  .tile { width: 40px; height: 40px; border-radius: 11px; display: grid; place-items: center; font-weight: 800; font-size: 17px; color: #fff; flex: 0 0 40px; }
  .card h3 { margin: 0; font-size: 16px; letter-spacing: -0.01em; }
  .ver { font-size: 12.5px; color: var(--muted); font-variant-numeric: tabular-nums; }
  .card p { margin: 0; color: #b9c6da; font-size: 14.5px; }
  .actions { margin-top: auto; display: flex; flex-wrap: wrap; gap: 10px; align-items: center; padding-top: 12px; }
  .actions .btn { padding: 9px 14px; font-size: 13.5px; }
  .note { font-size: 12px; color: var(--muted); }

  .rules { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 18px; }
  .rule { border-left: 2px solid var(--line); padding-left: 14px; }
  .rule b { display: block; margin-bottom: 4px; }
  .rule span { color: var(--muted); font-size: 14px; }

  .contact {
    border: 1px solid var(--line); border-radius: var(--radius);
    padding: 26px; background:
      radial-gradient(600px 200px at 0% 0%, rgba(10,155,255,.12), transparent 70%), var(--panel);
  }
  .contact h3 { margin: 0 0 8px; font-size: 20px; }
  .contact p { margin: 0 0 16px; color: #b9c6da; max-width: 60ch; }

  footer { border-top: 1px solid var(--line); padding: 26px 0 40px; color: var(--muted); font-size: 13px; }
  footer .wrap { display: flex; flex-wrap: wrap; gap: 14px; align-items: center; }
  footer img { width: 22px; height: 22px; border-radius: 6px; }

  .notes { display: grid; grid-template-columns: repeat(auto-fill, minmax(330px, 1fr)); gap: 16px; }
  .note-card {
    border: 1px solid var(--line); border-radius: var(--radius); padding: 20px;
    background: linear-gradient(180deg, var(--panel-2), var(--panel));
  }
  .note-card .kicker { font-size: 11.5px; letter-spacing: .16em; text-transform: uppercase; color: var(--blue); }
  .note-card h3 { margin: 8px 0 8px; font-size: 18px; letter-spacing: -0.01em; }
  .note-card p { margin: 0 0 14px; color: #b9c6da; font-size: 14.5px; }

  article.prose { max-width: 70ch; padding: 48px 0 10px; }
  article.prose .kicker { font-size: 12px; letter-spacing: .2em; text-transform: uppercase; color: var(--blue); }
  article.prose h1 { font-size: clamp(28px, 3.6vw, 40px); margin: 12px 0 16px; letter-spacing: -0.02em; }
  article.prose .lede { font-size: 18.5px; color: #c8d4e6; margin-bottom: 34px; }
  article.prose h2 { font-size: 21px; letter-spacing: -0.01em; text-transform: none; color: var(--ink); margin: 34px 0 10px; }
  article.prose h3 { font-size: 17px; margin: 22px 0 6px; color: #e8eefa; }
  article.prose p { color: #c2cee0; margin: 0 0 14px; }
  article.prose code { background: rgba(10,155,255,.12); color: #bfe2ff; padding: 1px 5px; border-radius: 5px; font-size: .92em; }
  article.prose strong { color: var(--ink); }
  .backline { margin: 30px 0 60px; font-size: 14px; }

  @media (max-width: 640px) {
    .top nav { display: none; }
    .hero { padding-top: 40px; }
    .grid { grid-template-columns: 1fr; }
  }
"""


def tone(slug: str) -> str:
    a, b = TONES[slug]
    return f"background: linear-gradient(135deg, {a}, {b});"


def card(p: dict) -> str:
    primary_label, primary_url = p["primary"]
    actions = [f'<a class="btn primary" href="{primary_url}">{primary_label}</a>']
    if p.get("secondary"):
        label, url = p["secondary"]
        actions.append(f'<a class="btn ghost" href="{url}">{label}</a>')
    date = f" · {p['date']}" if p["date"] else ""
    return f"""      <article class="card">
        <div class="head">
          <div class="tile" style="{tone(p['tone'])}" aria-hidden="true">{p['letter']}</div>
          <div>
            <h3>{p['name']}</h3>
            <div class="ver">{p['version']}{date}</div>
          </div>
        </div>
        <p>{p['blurb']}</p>
        <div class="note">{p['note']}</div>
        <div class="actions">{''.join(actions)}</div>
      </article>"""


def build() -> str:
    cards = "\n".join(card(p) for p in PRODUCTS)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>KRIVEN — desktop software that finishes the job</title>
<meta name="description" content="KRIVEN is a one-person software studio in Düsseldorf. Maintenance for a factory floor, a bench test for controllers, a veena teacher's studio book, a Linux desktop in a window. Every download is one file.">
<meta property="og:title" content="KRIVEN — desktop software that finishes the job">
<meta property="og:description" content="Maintenance for a factory, a controller bench test, a veena studio book, a Linux desktop in a window. Every download is a single file — no installer, no account.">
<meta property="og:type" content="website">
<meta property="og:image" content="assets/og.png">
<meta name="theme-color" content="#05070d">
<link rel="icon" href="assets/kriven-icon.svg">
<style>{CSS}</style>
</head>
<body>

<header class="top">
  <div class="wrap">
    <img src="assets/kriven-icon.svg" alt="">
    <span class="name">KRIVEN</span>
    <nav>
      <a href="#downloads">Downloads</a>
      <a href="#how">How these are built</a>
      <a href="#notes">Notes</a>
      <a href="https://github.com/nk12Kumar">GitHub</a>
      <a href="mailto:nkneeraj12@gmail.com">Contact</a>
    </nav>
  </div>
</header>

<div class="hero">
  <div class="wrap">
    <p class="eyebrow">Automation · Innovation · Intelligence</p>
    <h1>Desktop software that finishes the job.</h1>
    <p class="lede">
      KRIVEN is a one-person studio in Düsseldorf. I build tools for the places where paper lists
      and spreadsheets still run the show — a factory floor's maintenance board, a bench full of
      drifting controllers, a veena teacher's lesson book, a second Linux desktop inside one window.
    </p>
    <div class="hero-actions">
      <a class="btn primary" href="#downloads">See all {len(PRODUCTS)} downloads</a>
      <a class="btn ghost" href="https://github.com/nk12Kumar">Source on GitHub</a>
      <span class="micro">Windows first · offline by default · one file to run</span>
    </div>
    <div class="shot"><img src="assets/hero.png" alt="Three KRIVEN apps: the Factooooo maintenance dashboard, CachyOS Switch and the Yazh studio"></div>
  </div>
</div>

<section id="downloads">
  <div class="wrap">
    <h2>Downloads</h2>
    <div class="grid">
{cards}
    </div>
  </div>
</section>

<section id="how">
  <div class="wrap">
    <h2>How these are built</h2>
    <div class="rules">
      <div class="rule"><b>Finished, not demonstrated</b><span>A release means a portable build someone can double-click, and a page that explains it without a computer science degree.</span></div>
      <div class="rule"><b>Numbers I can defend</b><span>Every release runs its tests and a self-test against a throwaway database, so a green build means the app worked — not that it compiled.</span></div>
      <div class="rule"><b>Boring on purpose</b><span>Offline by default, data in a local file next to the app, no telemetry, no account, nothing to be locked out of.</span></div>
    </div>
  </div>
</section>

<section id="notes">
  <div class="wrap">
    <h2>Notes</h2>
    <div class="notes">
      <article class="note-card">
        <div class="kicker">{NOTE_KICKER}</div>
        <h3>{NOTE_TITLE}</h3>
        <p>Why a factory tool is one .exe and a SQLite file, the three decisions behind it, and the limits I would rather state than hide.</p>
        <a class="btn ghost" href="notes/{NOTE_SLUG}.html">Read the note</a>
      </article>
    </div>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    <div class="contact">
      <h3>Need a tool for something nobody wants to do on paper?</h3>
      <p>
        I'm Neeraj Kumar Neelamegam, studying Elektro- und Informationstechnik (Mechatronik) at
        Hochschule Düsseldorf and looking for a Werkstudent role where maintenance data, automation
        and honest tooling matter — and I build this kind of thing for small businesses on the side.
      </p>
      <div class="hero-actions">
        <a class="btn primary" href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to=nkneeraj12@gmail.com&amp;su=KRIVEN">Write to me</a>
        <a class="btn ghost" href="mailto:nkneeraj12@gmail.com">Use my mail app</a>
        <a class="btn ghost" href="https://www.linkedin.com/in/neeraj-kumar-neelamegam-314521428">LinkedIn</a>
        <a class="btn ghost" href="https://github.com/nk12Kumar">GitHub</a>
      </div>
      <p class="micro" style="margin:16px 0 0">Or copy it: <code style="background:rgba(10,155,255,.12);color:#bfe2ff;padding:2px 7px;border-radius:6px">nkneeraj12@gmail.com</code></p>
    </div>
  </div>
</section>

<footer>
  <div class="wrap">
    <img src="assets/kriven-icon.svg" alt="">
    <span>KRIVEN · Düsseldorf · 42 releases and counting</span>
    <span style="margin-left:auto" class="micro">No trackers on this page.</span>
  </div>
</footer>

</body>
</html>
"""



def build_note() -> str:
    parts = []
    for h, html_body in NOTE_SECTIONS:
        parts.append("<h2>" + h + "</h2>" + html_body)
    body = chr(10).join(parts)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{NOTE_TITLE} — KRIVEN</title>
<meta name="description" content="{html.escape(NOTE_LEDE[:170])}">
<meta property="og:title" content="{NOTE_TITLE} — KRIVEN">
<meta property="og:description" content="{html.escape(NOTE_LEDE[:170])}">
<meta property="og:image" content="../assets/og.png">
<meta name="theme-color" content="#05070d">
<link rel="icon" href="../assets/kriven-icon.svg">
<style>{CSS}</style>
</head>
<body>

<header class="top">
  <div class="wrap">
    <a href="../index.html" style="display:flex;align-items:center;gap:14px"><img src="../assets/kriven-icon.svg" alt=""><span class="name">KRIVEN</span></a>
    <nav>
      <a href="../index.html#downloads">Downloads</a>
      <a href="../index.html#how">How these are built</a>
      <a href="https://github.com/nk12Kumar">GitHub</a>
    </nav>
  </div>
</header>

<div class="wrap">
  <article class="prose">
    <div class="kicker">{NOTE_KICKER}</div>
    <h1>{NOTE_TITLE}</h1>
    <p class="lede">{NOTE_LEDE}</p>
    {body}
    <p class="backline"><a href="../index.html#downloads">← All downloads</a> · <a href="https://github.com/nk12Kumar/factooooo">Read the source</a></p>
  </article>
</div>

<footer>
  <div class="wrap">
    <img src="../assets/kriven-icon.svg" alt="">
    <span>KRIVEN · Düsseldorf</span>
  </div>
</footer>

</body>
</html>
"""


def main() -> None:
    (ROOT / "index.html").write_text(build(), encoding="utf-8")
    print("  index.html", len(build()), "bytes")
    notes = ROOT / "notes"
    notes.mkdir(exist_ok=True)
    (notes / f"{NOTE_SLUG}.html").write_text(build_note(), encoding="utf-8")
    print(f"  notes/{NOTE_SLUG}.html", (notes / f"{NOTE_SLUG}.html").stat().st_size, "bytes")


if __name__ == "__main__":
    main()
