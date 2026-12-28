#!/usr/bin/env python3
"""Builds the XeeonOS website: one folder per language, four pages each. Usage: python3 src/gen.py [output folder]"""
import html, importlib, os, sys

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SRC, "..")
sys.path.insert(0, SRC)

LANGS = [("en", "en"), ("it", "it"), ("de", "de"), ("fr", "fr"), ("es", "es"), ("pt-br", "pt_br")]
PAGES = [("index", 0), ("features", 1), ("download", 2), ("guide", 3)]
REPO = "https://github.com/xeeonos/core"
SITE = "https://xeeonos.github.io"
e = html.escape


def br(s):
    return e(s).replace("\n", "<br>")


def shot(name, alt, dark=True, cls="", size=(1600, 996)):
    """A real screenshot: img/<name>-l.webp and -d.webp (or img/<name>.webp)."""
    light = f"{name}-l" if dark else name
    src = f'<source srcset="../img/{name}-d.webp" media="(prefers-color-scheme: dark)">' if dark else ""
    return (f'<picture class="shot {cls}">{src}<img src="../img/{light}.webp" alt="{e(alt)}" '
            f'loading="lazy" width="{size[0]}" height="{size[1]}"></picture>')


def clip(name, alt, pad="", eager=False):
    """A real screen recording: video/<name>.mp4, played by site.js while it is on screen.
    pad: "up" or "side" draws a touchpad whose fingers follow the video's own time."""
    dots = f'<div class="pad {pad}" data-pad="{pad}" aria-hidden="true"><i></i><i></i><i></i></div>' if pad else ""
    v = (f'<video muted loop playsinline preload="{"auto" if eager else "none"}" poster="../video/{name}.webp" '
         f'width="1600" height="1000" aria-label="{e(alt)}"><source src="../video/{name}.mp4" type="video/mp4"></video>')
    return v, dots


def nav(T, folder, page, idx):
    links = "".join(
        f'<a href="{p}.html"{" aria-current=page" if i == idx else ""}>{e(T["nav"][i])}</a>'
        for p, i in PAGES)
    langs = "".join(
        f'<li><a href="../{f}/{page}.html" hreflang="{L[f].T["html_lang"]}"'
        f'{" aria-current=true" if f == folder else ""}>{e(L[f].T["lang_name"])}</a></li>'
        for f, _ in LANGS)
    return f"""<header class="nav"><div class="wrap">
<a class="logo" href="index.html" aria-label="XeeonOS"><img class="l" src="../img/xeeonos-scritta-scura.svg" alt="XeeonOS" width="110" height="19"><img class="d" src="../img/xeeonos-scritta-chiara.svg" alt="XeeonOS" width="110" height="19"></a>
<nav class="links">{links}</nav>
<details class="lang"><summary aria-label="{e(T['choose_lang'])}">{e(T['lang_name'])} ▾</summary><ul>{langs}</ul></details>
<a class="btn small" href="download.html">{e(T['download'])}</a>
</div></header>"""


def foot(T):
    n = T["nav"]
    return f"""<footer class="foot"><div class="wrap">
<div><b>{e(T['foot_cols'][0])}</b><a href="index.html">{e(n[0])}</a><a href="features.html">{e(n[1])}</a></div>
<div><b>{e(T['foot_cols'][1])}</b><a href="download.html">{e(n[2])}</a><a href="guide.html">{e(n[3])}</a></div>
<div><b>{e(T['foot_cols'][2])}</b><a href="{REPO}">{e(T['foot_links'][0])}</a><a href="{REPO}/issues">{e(T['foot_links'][1])}</a><a href="{REPO}/releases">{e(T['foot_links'][2])}</a></div>
<div><img src="../img/xeeonos-icona.svg" alt="" width="32" height="32"></div>
<p class="fine">{e(T['foot_based'])}<br>{e(T['foot_fine'])}</p>
</div></footer>"""


def page(T, folder, name, idx, title, body):
    alts = "".join(f'<link rel="alternate" hreflang="{L[f].T["html_lang"]}" href="{SITE}/{f}/{name}.html">' for f, _ in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}/en/{name}.html">'
    return f"""<!DOCTYPE html>
<html lang="{T['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(T['hero_lead'])}">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#09090b" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{SITE}/{folder}/{name}.html">
<meta property="og:type" content="website">
<meta property="og:site_name" content="XeeonOS">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(T['hero_lead'])}">
<meta property="og:url" content="{SITE}/{folder}/{name}.html">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../img/xeeonos-icona.svg" type="image/svg+xml">
<link rel="icon" href="../img/xeeonos-icona-32x32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="../img/xeeonos-icona-256x256.png">
{alts}
<link rel="stylesheet" href="../style.css">
</head>
<body>
{nav(T, folder, name, idx)}
<main>
{body}
</main>
{foot(T)}
<script src="../site.js" defer></script>
</body>
</html>
"""


# ---------- real pictures and recordings of XeeonOS 27 (English UI), see README.md ----------
ALT = {
    "updates": "Settings, Updates: XeeonOS is up to date",
    "security": "Settings, Disk Encryption: password at startup, recovery key, unlock with the security chip",
    "firewall": "Settings, Firewall: the open ports and who opened them",
    "extensions": "Settings, Extensions: each one with its switch",
    "sharing": "The Share window with three devices nearby",
    "installer": "The installer: how do you want to install XeeonOS?",
    "look": "Settings, Appearance: light or dark style and the accent color",
    "recovery": "Settings, Startup & Recovery: go back to the previous version or restart into Recovery",
    "desktop": "The XeeonOS desktop with Files, a note and the Dock",
    "grow": "A window grows to the whole screen: the Dock steps aside, then comes back",
    "overview": "Three fingers up from a maximised app: the overview opens step by step and the Dock comes back with it",
    "workspace": "Three fingers sideways from a maximised app: the next workspace slides in and the Dock rises with it",
}
FILE = {"security": "encryption", "look": "appearance"}


def demo(name, pad, cap):
    v, dots = clip(name, ALT[name], pad)
    return (f'<figure class="demo"><div class="screen">{v}</div><figcaption>{dots}'
            f'<div><b>{e(cap[0])}</b><span>{e(cap[1])}</span></div></figcaption></figure>')


def illus(kind):
    if kind == "scene":
        return f'<div class="screen">{clip("grow", ALT["grow"])[0]}</div>'
    if kind == "installer":
        return shot("installer", ALT[kind], dark=False, size=(1600, 1116))
    return shot(FILE.get(kind, kind), ALT[kind], cls="" if kind == "sharing" else "set",
                size=(1600, 1000) if kind == "sharing" else (1600, 996))


def home(T):
    stats = "".join(f"<div><b>{e(n)}</b><span>{e(l)}</span></div>" for n, l in T["upd_stats"])
    t = T["tiles"]
    tiles = (
        f'<article class="tile w4"><h3>{e(t[0][0])}</h3><p>{e(t[0][1])}</p><div class="tile-pic"><div class="screen">{clip("workspace", ALT["workspace"])[0]}</div></div></article>'
        f'<article class="tile w2 ink"><h3>{e(t[1][0])}</h3><p>{e(t[1][1])}</p><div class="swatches"><i></i><i></i><i></i><i></i><i></i><i></i></div></article>'
        f'<article class="tile w3"><h3>{e(t[2][0])}</h3><p>{e(t[2][1])}</p><div class="tile-pic">{shot("desktop-icons", ALT["desktop"], dark=False, size=(1280, 800))}</div></article>'
        f'<article class="tile w3"><h3>{e(t[3][0])}</h3><p>{e(t[3][1])}</p><div class="tile-pic">{illus("extensions")}</div></article>'
    )
    sec = "".join(f"<div><h3>{e(a)}</h3><p class=mute>{e(b)}</p></div>" for a, b in T["sec_pts"])
    fw = "".join(f"<div><h3>{e(a)}</h3><p class=mute>{e(b)}</p></div>" for a, b in T["fw_pts"])
    sh = "".join(f"<li><b>{e(a)}</b> {e(b)}</li>" for a, b in T["sh_pts"])
    spd = "".join(f'<div><div class="k">{e(k)}</div><h3>{e(a)}</h3><p class=mute>{e(b)}</p></div>' for k, a, b in T["speed_pts"])
    d = T["ges_demos"]
    langs = "".join(f'<span>{e(L[f].T["lang_name"])}</span>' for f, _ in LANGS)
    return f"""<section class="hero">
<h1>XeeonOS 27</h1>
<p class="tag">{e(T['hero_tag'])}</p>
<p class="lead">{e(T['hero_lead'])}</p>
<div class="cta"><a class="btn" href="download.html">{e(T['download'])}</a><a class="btn ghost" href="features.html">{e(T['hero_cta2'])} ›</a></div>
<div class="hero-scene">{shot("desktop", ALT["desktop"], size=(2000, 1250))}</div>
</section>

<section class="band"><div class="narrow">
<p class="eyebrow">{e(T['upd_eyebrow'])}</p>
<h2 class="big">{br(T['upd_h'])}</h2>
<p class="sub">{e(T['upd_p'])}</p></div>
<div class="wrap"><div class="pic slim">{illus('updates')}</div>
<div class="stats">{stats}</div></div>
</section>

<section class="band alt"><div class="narrow"><h2 class="big">{br(T['bento_h'])}</h2></div>
<div class="wrap"><div class="bento">{tiles}</div></div></section>

<section class="band"><div class="narrow">
<p class="eyebrow">{e(T['ges_eyebrow'])}</p>
<h2 class="big">{br(T['ges_h'])}</h2>
<p class="sub">{e(T['ges_p'])}</p></div>
<div class="wrap"><div class="demos">{demo("overview", "up", d[0])}{demo("workspace", "side", d[1])}</div></div></section>

<section class="band night"><div class="narrow">
<p class="eyebrow">{e(T['sec_eyebrow'])}</p>
<h2 class="big">{br(T['sec_h'])}</h2>
<p class="sub">{e(T['sec_p'])}</p></div>
<div class="wrap"><div class="pair">{illus('security')}{shot("recovery", ALT["recovery"], cls="set")}</div><div class="points">{sec}</div></div></section>

<section class="band fw"><div class="wrap"><div class="row">
<div class="txt"><p class="eyebrow">{e(T['fw_eyebrow'])}</p><h2 class="big">{br(T['fw_h'])}</h2><p>{e(T['fw_p'])}</p></div>
<div>{illus('firewall')}</div></div>
<div class="points">{fw}</div></div></section>

<section class="band alt"><div class="wrap"><div class="row flip">
<div class="txt"><p class="eyebrow">{e(T['sh_eyebrow'])} <span class="badge">{e(T['ext_note'])}</span></p><h2 class="big">{e(T['sh_h'])}</h2><p>{e(T['sh_p'])}</p><ul class="plain">{sh}</ul><p class="note">{e(T['sh_note'])}</p></div>
<div>{illus('sharing')}</div></div></div></section>

<section class="band"><div class="narrow">
<p class="eyebrow">{e(T['speed_eyebrow'])}</p>
<h2 class="big">{br(T['speed_h'])}</h2>
<p class="sub">{e(T['speed_p'])}</p></div>
<div class="wrap"><div class="points">{spd}</div></div></section>

<section class="band alt"><div class="narrow">
<h2 class="mid">{br(T['arch_h'])}</h2>
<p class="sub">{e(T['arch_p'])}</p></div></section>

<section class="band"><div class="narrow">
<h2 class="mid">{e(T['lang_h'])}</h2>
<p class="sub">{e(T['lang_p'])}</p>
<div class="langs">{langs}</div></div></section>

<section class="band night"><div class="narrow">
<h2 class="big">{e(T['cta_h'])}</h2>
<p class="sub">{e(T['cta_p'])}</p>
<div class="hero-cta"><a class="btn inv" href="download.html">{e(T['download'])}</a><a class="btn ghost" href="guide.html" style="color:#8fc0ff">{e(T['nav'][3])} ›</a></div>
</div></section>"""


def features(T):
    toc = "".join(f'<a href="#{f[0]}">{e(n)}</a>' for f, n in zip(T["feats"], T["feat_toc"]))
    rows = []
    for i, (fid, eyebrow, h, p, pts, kind) in enumerate(T["feats"]):
        li = "".join(f"<li>{e(x)}</li>" for x in pts)
        band = " alt" if i % 2 else ""
        flip = " flip" if i % 2 else ""
        badge = f' <span class="badge">{e(T["ext_note"])}</span>' if fid == "sharing" else ""
        pic = (f'<div class="demos one">{demo("overview", "up", T["ges_demos"][0])}</div>' if kind == "gesture" else illus({"update": "updates"}.get(kind, kind)))
        rows.append(f"""<section class="band{band}" id="{fid}"><div class="wrap"><div class="row{flip}">
<div class="txt"><p class="eyebrow">{e(eyebrow)}{badge}</p><h2>{e(h)}</h2><p>{e(p)}</p><ul>{li}</ul></div>
<div>{pic}</div></div></div></section>""")
    langs = "".join(f'<span>{e(L[f].T["lang_name"])}</span>' for f, _ in LANGS)
    return f"""<section class="band"><div class="narrow">
<p class="eyebrow">XeeonOS 27</p>
<h1 class="big">{e(T['feat_h'])}</h1>
<p class="sub">{e(T['feat_lead'])}</p>
<nav class="toc">{toc}</nav></div></section>
{''.join(rows)}
<section class="band night"><div class="narrow"><h2 class="big">{e(T['lang_h'])}</h2><p class="sub">{e(T['lang_p'])}</p>
<div class="langs">{langs}</div></div></section>"""


def download(T):
    reqs = "".join(f'<div><div class="k">{e(a)}</div><p class=mute>{e(b)}</p></div>' for a, b in T["reqs"])
    steps = "".join(f'<article class="tile"><h3>{e(a)}</h3><p>{e(b)}</p></article>' for a, b in T["steps"])
    return f"""<section class="hero get">
<h1 style="font-size:clamp(44px,7vw,88px)">{e(T['dl_h'])}</h1>
<p class="lead">{e(T['dl_lead'])}</p>
<div class="wrap"><div class="choose">
<article class="tile"><span class="badge">{e(T['stable_badge'])}</span><h3>{e(T['stable_h'])} · 27</h3><p>{e(T['stable_p'])}</p><a class="btn" href="{REPO}/releases/latest">{e(T['stable_btn'])}</a></article>
<article class="tile"><span class="badge">{e(T['testing_badge'])}</span><h3>{e(T['testing_h'])}</h3><p>{e(T['testing_p'])}</p><a class="btn" href="{REPO}/releases">{e(T['testing_btn'])}</a></article>
</div></div>
<div style="height:72px"></div>
</section>

<section class="band"><div class="narrow"><h2 class="big">{e(T['req_h'])}</h2></div>
<div class="wrap"><div class="points" style="grid-template-columns:repeat(auto-fit,minmax(180px,1fr));text-align:center">{reqs}</div></div></section>

<section class="band alt"><div class="narrow"><h2 class="big">{e(T['steps_h'])}</h2></div>
<div class="wrap"><div class="steps">{steps}</div></div></section>

<section class="band night"><div class="narrow"><h2 class="big">{e(T['verify_h'])}</h2>
<p class="sub">{e(T['verify_p'])}</p></div></section>"""


def guide(T):
    idx = "".join(f'<a href="#{tid}"><b>{e(h)}</b><span>{e(p.split(". ")[0])}.</span></a>' for tid, h, p, _ in T["topics"])
    out = []
    for tid, h, p, cmds in T["topics"]:
        if cmds:
            w = max(len(c) for c, _ in cmds)
            code = "\n".join(f'<span class="p">$</span> {e(c)}{" " * (w - len(c) + 2)}<span class="c"># {e(n)}</span>' for c, n in cmds)
            right = f"<pre>{code}</pre>"
        else:
            right = ""
        out.append(f'<section class="topic" id="{tid}"><div><h2>{e(h)}</h2><p>{e(p)}</p></div><div>{right}</div></section>')
    return f"""<section class="band alt"><div class="narrow">
<h1 class="big">{e(T['guide_h'])}</h1>
<p class="sub">{e(T['guide_lead'])}</p></div>
<div class="wrap"><div class="gidx">{idx}</div></div></section>
<section class="band" style="padding-top:24px"><div class="wrap">{''.join(out)}</div></section>"""


L = {f: importlib.import_module(m) for f, m in LANGS}

for folder, _ in LANGS:
    T = L[folder].T
    os.makedirs(os.path.join(OUT, folder), exist_ok=True)
    bodies = {"index": (T["home_title"], home(T)), "features": (f"{T['feat_title']} · XeeonOS 27", features(T)),
              "download": (f"{T['dl_title']} · XeeonOS 27", download(T)), "guide": (f"{T['guide_title']} · XeeonOS", guide(T))}
    for name, i in PAGES:
        title, body = bodies[name]
        with open(os.path.join(OUT, folder, f"{name}.html"), "w") as fh:
            fh.write(page(T, folder, name, i, title, body))

# root: pick the visitor's language, with plain links as a fallback
links = "".join(f'<a href="{f}/index.html" hreflang="{L[f].T["html_lang"]}">{e(L[f].T["lang_name"])}</a>' for f, _ in LANGS)
with open(os.path.join(OUT, "index.html"), "w") as fh:
    fh.write(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>XeeonOS</title>
<meta name="description" content="{e(L["en"].T["hero_lead"])}">
<meta property="og:title" content="XeeonOS 27">
<meta property="og:description" content="{e(L["en"].T["hero_lead"])}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<link rel="canonical" href="{SITE}/">
<link rel="icon" href="img/xeeonos-icona.svg" type="image/svg+xml">
<style>:root{{color-scheme:light dark}}body{{margin:0;min-height:100vh;display:grid;place-items:center;font:17px system-ui,sans-serif;background:light-dark(#fff,#09090b);color:light-dark(#18181b,#fafafa)}}
main{{text-align:center;padding:24px}}img{{width:72px}}nav{{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:28px}}a{{padding:10px 18px;border-radius:999px;background:light-dark(#f4f4f5,#18181b);color:inherit;text-decoration:none}}</style></head>
<body><main><img src="img/xeeonos-icona.svg" alt="XeeonOS"><nav>{links}</nav></main>
<script>{{const m={{it:"it",de:"de",fr:"fr",es:"es",pt:"pt-br"}};const l=(navigator.language||"en").slice(0,2).toLowerCase();location.replace((m[l]||"en")+"/index.html")}}</script>
</body></html>
""")
print("ok", OUT)
