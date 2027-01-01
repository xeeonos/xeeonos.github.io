#!/usr/bin/env python3
"""Builds the XeeonOS website: one folder per language, four pages each. Usage: python3 src/gen.py [output folder]"""
import html, importlib, os, re, sys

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
    return f'<footer class="foot"><p class="wrap">{e(T["foot_fine"])}</p></footer>'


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
    if kind == "icons":
        return shot("desktop-icons", ALT["desktop"], dark=False, size=(1280, 800))
    if kind == "installer":
        return shot("installer", ALT[kind], dark=False, size=(1600, 1116))
    return shot(FILE.get(kind, kind), ALT[kind], cls="" if kind == "sharing" else "set",
                size=(1600, 1000) if kind == "sharing" else (1600, 996))


def home(T):
    pillars = "".join(f'<article class="tile"><h3>{br(T[k + "_h"])}</h3><p>{e(T[k + "_p"])}</p></article>' for k in ("upd", "safe", "speed"))
    return f"""<section class="hero">
<h1>XeeonOS 27</h1>
<p class="tag">{e(T['hero_tag'])}</p>
<p class="lead">{e(T['hero_lead'])}</p>
<div class="cta"><a class="btn" href="download.html">{e(T['download'])}</a><a class="btn ghost" href="features.html">{e(T['hero_cta2'])} ›</a></div>
<div class="hero-scene">{shot("desktop", ALT["desktop"], size=(2000, 1250))}</div>
</section>

<section class="band"><div class="narrow">
<h2 class="big">{br(T['simple_h'])}</h2>
<p class="sub">{e(T['simple_p'])}</p></div>
<div class="wrap"><div class="pic">{illus('scene')}</div></div></section>

<section class="band alt"><div class="wrap"><div class="grid3 pillars">{pillars}</div></div></section>

<section class="band"><div class="narrow">
<h2 class="mid">{br(T['arch_h'])}</h2>
<p class="sub">{e(T['arch_p'])}</p>
<div class="hero-cta"><a class="btn ghost" href="guide.html#architecture">{e(T['arch_cta'])} ›</a></div></div></section>

<section class="band night"><div class="narrow">
<h2 class="big">{e(T['cta_h'])}</h2>
<div class="hero-cta"><a class="btn inv" href="download.html">{e(T['download'])}</a><a class="btn ghost" href="features.html" style="color:#8fc0ff">{e(T['hero_cta2'])} ›</a></div>
</div></section>"""


def features(T):
    toc = "".join(f'<a href="#{f[0]}">{e(f[1])}</a>' for f in T["feats"])
    rows = []
    for i, (fid, eyebrow, h, p, pts, kind) in enumerate(T["feats"]):
        band = " alt" if i % 2 else ""
        if kind == "gesture":
            d = T["ges_demos"]
            rows.append(f"""<section class="band{band}" id="{fid}"><div class="narrow">
<p class="eyebrow">{e(eyebrow)}</p><h2 class="big">{br(h)}</h2><p class="sub">{e(p)}</p></div>
<div class="wrap"><div class="demos">{demo("overview", "up", d[0])}{demo("workspace", "side", d[1])}</div></div></section>""")
            continue
        flip = " flip" if i % 2 else ""
        badge = note = ""
        if fid == "sharing":
            badge = f' <span class="badge">{e(T["ext_note"])}</span>'
            ul = '<ul class="plain">' + "".join(f"<li><b>{e(a)}</b> {e(b)}</li>" for a, b in pts) + "</ul>"
            note = f'<p class="note">{e(T["sh_note"])}</p>'
        else:
            ul = "<ul>" + "".join(f"<li>{e(x)}</li>" for x in pts) + "</ul>" if pts else ""
        rows.append(f"""<section class="band{band}" id="{fid}"><div class="wrap"><div class="row{flip}">
<div class="txt"><p class="eyebrow">{e(eyebrow)}{badge}</p><h2>{br(h)}</h2><p>{e(p)}</p>{ul}{note}</div>
<div>{illus({"update": "updates"}.get(kind, kind))}</div></div></div></section>""")
    return f"""<section class="band"><div class="narrow">
<p class="eyebrow">XeeonOS 27</p>
<h1 class="big">{e(T['feat_h'])}</h1>
<p class="sub">{e(T['feat_lead'])}</p>
<nav class="toc">{toc}</nav></div></section>
{''.join(rows)}"""


# the names of the parts, the same in every language (T["tech"]["parts"] says what each one is)
PARTS = ["Arch Linux", "Linux", "systemd-boot, UKI, Secure Boot", "erofs, dm-verity", "Btrfs, LUKS2", "systemd-sysupdate, GnuPG", "systemd-sysext", "GNOME, Wayland",
         "PipeWire", "NetworkManager", "nftables", "scx_lavd (sched_ext)", "zram, systemd-oomd", "xctl (Rust)", "mkosi, GitHub Actions"]


def architecture(T):
    """The technical part at the end of the guide."""
    t = T["tech"]

    def blocks(items):
        return "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in items)

    def head(k):
        sub = f'<p class="sub">{e(t[k + "_p"])}</p>' if k + "_p" in t else ""
        return f'<div class="narrow"><h2 class="mid">{e(t[k + "_h"])}</h2>{sub}</div>'

    def points(items):
        return "".join(f"<div><h3>{e(a)}</h3><p class=mute>{e(b)}</p></div>" for a, b in items)

    def zone(k):
        title, sub, items = t[k]
        return f'<div class="zone {k}"><h3>{e(title)}</h3><p>{e(sub)}</p><ul>{blocks(items)}</ul></div>'

    disk = "".join(f'<li class="p{i}"><b>{e(a)}</b><i>{e(size)}</i><span>{e(b)}</span></li>' for i, (a, size, b) in enumerate(t["disk"]))
    parts = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in zip(t["parts"], PARTS, strict=True))
    return f"""<section class="band alt" id="architecture"><div class="narrow">
<p class="eyebrow">{e(t['name'])}</p>
<h2 class="big">{e(t['h'])}</h2>
<p class="sub">{e(t['lead'])}</p></div></section>

<section class="band">{head("map")}
<div class="wrap"><div class="map">{zone("sys")}{zone("data")}
<div class="zone base"><h3>{e(t['base'][0])}</h3><ul>{blocks(t['base'][1])}</ul></div></div></div></section>

<section class="band alt">{head("disk")}
<div class="wrap"><ul class="disk">{disk}</ul><div class="points three">{points(t['disk_pts'])}</div></div></section>

<section class="band night">{head("boot")}
<div class="wrap"><ol class="flow">{blocks(t['boot'])}</ol></div></section>

<section class="band">{head("upd")}
<div class="wrap"><ol class="flow">{blocks(t['upd'])}</ol>
<div class="ends"><div class="ok"><h3>{e(t['ok'][0])}</h3><p>{e(t['ok'][1])}</p></div><div class="ko"><h3>{e(t['ko'][0])}</h3><p>{e(t['ko'][1])}</p></div></div></div></section>

<section class="band alt">{head("in")}
<div class="wrap"><div class="points three">{points(t['in_pts'])}</div></div></section>

<section class="band">{head("build")}
<div class="wrap"><ol class="flow">{blocks(t['build'])}</ol></div></section>

<section class="band alt">{head("parts")}
<div class="narrow"><dl class="parts">{parts}</dl>
<div class="hero-cta"><a class="btn ghost" href="{REPO}">{e(t['src'])} ›</a></div></div></section>"""


def download(T):
    reqs = "".join(f'<div><div class="k">{e(a)}</div><p class=mute>{e(b)}</p></div>' for a, b in T["reqs"])
    steps = "".join(f'<article class="tile"><h3>{e(a)}</h3><p>{e(b)}</p></article>' for a, b in T["steps"])
    return f"""<section class="hero get">
<h1 style="font-size:clamp(36px,7vw,88px)">{e(T['dl_h'])}</h1>
<p class="lead">{e(T['dl_lead'])}</p>
<div class="wrap"><div class="choose">
<article class="tile"><span class="badge">{e(T['stable_badge'])}</span><h3>{e(T['stable_h'])} · 27</h3><p>{e(T['stable_p'])}</p><div class="get-row"><a class="btn" href="{REPO}/releases/latest">{e(T['stable_btn'])}</a><a href="{REPO}/releases/latest/download/SHA256SUMS">{e(T['checksum'])}</a></div></article>
<article class="tile"><span class="badge">{e(T['testing_badge'])}</span><h3>{e(T['testing_h'])}</h3><p>{e(T['testing_p'])}</p><a class="btn" href="{REPO}/releases">{e(T['testing_btn'])}</a></article>
</div></div>
<div style="height:72px"></div>
</section>

<section class="band"><div class="narrow"><h2 class="big">{e(T['req_h'])}</h2></div>
<div class="wrap"><div class="points" style="grid-template-columns:repeat(auto-fit,minmax(180px,1fr));text-align:center">{reqs}</div></div></section>

<section class="band alt"><div class="narrow"><h2 class="big">{e(T['steps_h'])}</h2></div>
<div class="wrap"><div class="steps">{steps}</div></div></section>"""


def first(p):
    """The first sentence of a text."""
    return re.split(r"(?<=[.?!]) ", p)[0]


def guide(T):
    idx = "".join(f'<a href="#{tid}"><b>{e(h)}</b><span>{e(first(p))}</span></a>' for tid, h, p, _ in T["topics"])
    t = T["tech"]
    idx += f'<a href="#architecture"><b>{e(t["name"])}</b><span>{e(t["h"])}</span></a>'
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
<section class="band" style="padding-top:24px"><div class="wrap">{''.join(out)}</div></section>

{architecture(T)}"""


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
