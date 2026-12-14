#!/usr/bin/env python3
"""Slow Tiger 94 — Windows 95 시절 데스크톱을 고증한 홈페이지. python3 site4.py [BASE_URL]
UI(아이콘·메뉴·버튼·제목 표시줄)는 영어, 본문(이야기·곡 목록·소개)은 한국어."""
import json, os, sys, html, shutil
from icons import svg as icon

BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://slowtiger.vercel.app").rstrip("/")
OUT = "dist"
BRAND, BRAND_EN = "슬로우타이거", "Slow Tiger"
YT_CHANNEL = "https://www.youtube.com/@SlowTigerPhoto"
INSTA = "https://www.instagram.com/slowtiger_photo/"
THREADS = "https://www.threads.com/@slowtiger_photo"
INQUIRY = "https://litt.ly/slowtiger"
SAME_AS = [YT_CHANNEL, INSTA, THREADS, INQUIRY]

def secs(t):
    p = [int(x) for x in t.split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]

exec(open("data_block.py").read())
EXTRA = {
    "christmas-2012-new-york": {"en": "Christmas 1", "file": "CHRISTMAS.PLS", "doc": "CHRISTMAS.TXT", "where": "New York City, 2012"},
    "mac-miller-frank-ocean": {"en": "Mac & Frank", "file": "MACFRANK.PLS", "doc": "MACFRANK.TXT", "where": "New York City"},
    "sunset-soul-dream-pop": {"en": "Sunset", "file": "SUNSET.PLS", "doc": "SUNSET.TXT", "where": "Yeongjongdo, Incheon"},
}
for p in PLAYLISTS:
    p.update(EXTRA[p["slug"]])
    p["n"] = sum(len(ts) for _, _, ts in p["parts"])
    p["reel"] = [p["hero"]] + p["photos"]
PHOTO_CAP = {}
for p in PLAYLISTS:
    for ph in p["reel"]:
        PHOTO_CAP.setdefault(ph, (p["where"], p["name"]))
ALL_PHOTOS = []
for p in PLAYLISTS:
    for ph in p["reel"]:
        if ph not in ALL_PHOTOS:
            ALL_PHOTOS.append(ph)

e = html.escape
def u(label):  # 메뉴 접근키 밑줄 (File → F̲ile)
    return f"<u>{label[0]}</u>{label[1:]}"

ARROW = lambda d: "data:image/svg+xml," + {
    "up": "%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16'%3E%3Cpath d='M7 6h1v1h1v1h1v1h-5v-1h1v-1h1z'/%3E%3C/svg%3E",
    "down": "%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16'%3E%3Cpath d='M5 7h5v1h-1v1h-1v1h-1v-1h-1v-1h-1z'/%3E%3C/svg%3E",
}[d]

CSS = r"""
@font-face{font-family:Galmuri;src:url(/fonts/galmuri11.woff2) format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:Galmuri;src:url(/fonts/galmuri11-bold.woff2) format('woff2');font-weight:700;font-display:swap}
:root{--face:#c0c0c0;--hi:#fff;--sh:#808080;--dk:#000;--lt:#dfdfdf;--navy:#000080;--teal:#008080;--sel:#000080}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden;overscroll-behavior:none}
body{font:12px/1.5 Galmuri,"MS Sans Serif",sans-serif;color:#000;background:var(--teal);-webkit-font-smoothing:none;-webkit-tap-highlight-color:transparent;user-select:none;word-break:keep-all;overflow-wrap:break-word;cursor:default}
a{color:inherit}
img{display:block;max-width:100%}
button{font:inherit;color:inherit;background:none;border:0;cursor:default}
u{text-decoration:underline;text-underline-offset:1px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
/* 95 스크롤바 */
::-webkit-scrollbar{width:16px;height:16px}
::-webkit-scrollbar-track{background:repeating-conic-gradient(#c0c0c0 0 25%,#fff 0 50%) 0 0/2px 2px}
::-webkit-scrollbar-thumb{background:var(--face);box-shadow:inset -1px -1px var(--dk),inset 1px 1px var(--lt),inset -2px -2px var(--sh),inset 2px 2px var(--hi)}
::-webkit-scrollbar-button:single-button{display:block;width:16px;height:16px;background-color:var(--face);box-shadow:inset -1px -1px var(--dk),inset 1px 1px var(--lt),inset -2px -2px var(--sh),inset 2px 2px var(--hi)}
::-webkit-scrollbar-button:single-button:vertical:decrement{background-image:url("UPARROW")}
::-webkit-scrollbar-button:single-button:vertical:increment{background-image:url("DOWNARROW")}
::-webkit-scrollbar-corner{background:var(--face)}
/* 바탕화면 */
.desk{position:fixed;left:0;top:0;right:0;bottom:28px;overflow:hidden;background:var(--teal) center/cover no-repeat}
.icons{position:absolute;top:8px;left:4px;bottom:8px;display:flex;flex-direction:column;flex-wrap:wrap;align-content:flex-start;gap:4px 2px;z-index:1}
.ico{display:flex;flex-direction:column;align-items:center;gap:3px;width:76px;padding:2px;color:#fff;text-decoration:none;text-align:center;line-height:1.25;outline:none}
.ico svg{width:32px;height:auto}
.ico span{padding:1px 2px;border:1px dotted transparent}
.ico.sel svg{filter:sepia(1) hue-rotate(190deg) saturate(6) brightness(.55)}
.ico.sel span{background:var(--sel);border-color:#ff0}
.wall-cap{position:absolute;right:10px;bottom:8px;z-index:1;color:#fff;text-align:right;line-height:1.35;pointer-events:none}
.wall-cap b{display:block;font-size:22px}
/* 창 */
.win{position:absolute;display:flex;flex-direction:column;background:var(--face);padding:3px;box-shadow:inset -1px -1px var(--dk),inset 1px 1px var(--lt),inset -2px -2px var(--sh),inset 2px 2px var(--hi);max-width:100%;max-height:100%;min-width:200px}
.win[hidden]{display:none}
.win.max{left:0!important;top:0!important;width:100%!important;height:100%!important}
.tb{display:flex;align-items:center;gap:3px;height:18px;padding:0 2px 0 2px;background:var(--navy);color:#fff;font-weight:700;flex:none}
.win:not(.top) .tb{background:var(--sh);color:var(--face)}
.tb svg{width:16px;height:auto;flex:none}
.tb .t{flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding-left:2px}
.tbb{display:grid;place-items:center;width:16px;height:14px;background:var(--face);color:#000;box-shadow:inset -1px -1px var(--dk),inset 1px 1px var(--hi),inset -2px -2px var(--sh),inset 2px 2px var(--lt)}
.tbb:active{box-shadow:inset 1px 1px var(--dk),inset -1px -1px var(--hi),inset 2px 2px var(--sh)}
.tbb svg{width:8px;height:7px}
.tbb.x{margin-left:2px}
.mb{display:flex;gap:0;padding:1px 0;flex:none}
.mb span{padding:1px 6px}
.mb span:hover{background:var(--sel);color:#fff}
.wb{flex:1;min-height:0;display:flex;flex-direction:column;margin-top:2px}
.sunk{flex:1;min-height:0;overflow:auto;background:#fff;box-shadow:inset 1px 1px var(--sh),inset -1px -1px var(--hi),inset 2px 2px var(--dk),inset -2px -2px var(--lt);padding:2px;user-select:text}
.sb{display:flex;gap:2px;margin-top:2px;flex:none}
.sb span{flex:1;padding:0 4px;box-shadow:inset 1px 1px var(--sh),inset -1px -1px var(--hi);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sb span:last-child{flex:0 0 auto}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:4px;min-width:75px;height:23px;padding:0 10px;background:var(--face);color:#000;text-decoration:none;box-shadow:inset -1px -1px var(--dk),inset 1px 1px var(--hi),inset -2px -2px var(--sh),inset 2px 2px var(--lt)}
.btn:active,.btn.on{box-shadow:inset 1px 1px var(--dk),inset -1px -1px var(--hi),inset 2px 2px var(--sh),inset -2px -2px var(--lt);padding:1px 9px 0 11px}
.btn.def{box-shadow:0 0 0 1px #000,inset -1px -1px var(--dk),inset 1px 1px var(--hi),inset -2px -2px var(--sh),inset 2px 2px var(--lt)}
.btn:focus-visible{outline:1px dotted #000;outline-offset:-5px}
/* TV */
.tvwrap{flex:1;min-height:0;display:flex;flex-direction:column;gap:6px}
.tvbox{flex:1;min-height:0;display:grid;place-items:center;container-type:size;background:#000;padding:0;border:10px solid #000;box-shadow:inset 1px 1px var(--sh),inset -1px -1px var(--hi),inset 2px 2px var(--dk)}
.crt{position:relative;width:min(100cqw,133.33cqh);aspect-ratio:4/3;border-radius:5%/7%;overflow:hidden;background:#000}
.crt img.ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity 1.6s ease}
.crt img.ph.on{opacity:1}
.crt .tg{position:absolute;left:50%;top:6%;width:16%;transform:translateX(-50%);opacity:.9;z-index:2}
.crt::before{content:"";position:absolute;inset:0;z-index:3;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(0,0,0,.2) 0 1px,transparent 1px 3px)}
.crt::after{content:"";position:absolute;inset:0;z-index:3;pointer-events:none;border-radius:inherit;box-shadow:inset 0 0 50px rgba(0,0,0,.8);background:radial-gradient(ellipse at 30% 20%,rgba(255,255,255,.07),transparent 55%)}
.crt canvas{position:absolute;inset:0;width:100%;height:100%;z-index:4;opacity:0;pointer-events:none;image-rendering:pixelated}
.crt canvas.on{opacity:1}
.crt .osd{position:absolute;left:6%;right:6%;bottom:6%;z-index:2;display:flex;align-items:baseline;gap:6px;color:#fff;text-shadow:1px 1px 0 #000}
.crt .osd .lead{flex:1;border-bottom:2px dotted rgba(255,255,255,.6);transform:translateY(-4px)}
.crt .chn{position:absolute;right:6%;top:6%;z-index:2;color:#7CFF6B;font-size:22px;font-weight:700;text-shadow:2px 2px 0 #000}
.crt iframe{position:absolute;inset:0;width:100%;height:100%;border:0;z-index:5}
.tvbar{display:flex;flex-wrap:wrap;gap:4px;flex:none}
.tvbar .sp{flex:1}
/* 탐색기 목록 */
table.lv{width:100%;border-collapse:collapse}
.lv th{position:sticky;top:0;text-align:left;font-weight:400;padding:0 6px;background:var(--face);box-shadow:inset -1px -1px var(--sh),inset 1px 1px var(--hi);white-space:nowrap}
.lv td{padding:1px 6px;white-space:nowrap}
.lv a{display:inline-flex;align-items:center;gap:4px;text-decoration:none;padding:0 2px}
.lv a svg{width:16px;flex:none}
.lv a:hover,.lv a:focus-visible{background:var(--sel);color:#fff;outline:1px dotted #ff0}
/* 사진 */
.thumbs{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:10px 6px;padding:8px}
.thumbs button{display:flex;flex-direction:column;align-items:center;gap:3px;text-align:center}
.thumbs img{width:100%;aspect-ratio:4/3;object-fit:cover;border:1px solid #000}
.thumbs button:hover span,.thumbs button:focus-visible span{background:var(--sel);color:#fff}
.thumbs button:focus-visible{outline:none}
.viewer{flex:1;min-height:0;display:grid;grid-template-rows:1fr auto;background:#000}
.viewer img{width:100%;height:100%;object-fit:contain;min-height:0}
.viewer[hidden]{display:none}
/* 메모장 */
.note{font-size:12px;line-height:1.7;padding:6px 10px 14px;max-width:66ch;user-select:text}
.note h1,.note .h1{font-size:22px;font-weight:700;line-height:1.35}
.note .h2{font-weight:700;margin-top:16px}
.note p+p{margin-top:8px}
.note hr{border:0;border-top:1px dashed #808080;margin:12px 0}
.note a{color:#00e}
ol.tl{list-style:none}
ol.tl a{display:flex;gap:10px;padding:2px 3px;text-decoration:none;color:#000}
ol.tl a:hover,ol.tl a:focus-visible{background:var(--sel);color:#fff;outline:none}
ol.tl .t{width:50px;flex:none;color:#808080}
ol.tl .a{color:#606060}
ol.tl a:hover .t,ol.tl a:hover .a{color:#c0c0ff}
.part-h{margin-top:12px;font-weight:700}
/* 대화상자 */
.dlg{display:flex;gap:14px;padding:14px 12px 6px}
.dlg svg{width:32px;flex:none}
.dlg-b{display:flex;justify-content:center;gap:8px;padding:10px 0 6px}
/* 작업 표시줄 */
.task{position:fixed;left:0;right:0;bottom:0;height:28px;z-index:9000;background:var(--face);box-shadow:inset 0 1px var(--lt),inset 0 2px var(--hi);display:flex;align-items:center;gap:3px;padding:2px}
.start{min-width:0;font-weight:700;height:22px;padding:0 5px;gap:3px}
.start img{width:34px}
.tabs{flex:1;display:flex;gap:3px;min-width:0;overflow:hidden;padding-left:3px;border-left:1px solid var(--sh);box-shadow:inset 1px 0 var(--hi)}
.tabs .btn{justify-content:flex-start;min-width:0;width:160px;flex:0 1 auto;height:22px;padding:0 4px;white-space:nowrap;overflow:hidden}
.tabs .btn.on{font-weight:700;background:repeating-conic-gradient(#c0c0c0 0 25%,#fff 0 50%) 0 0/2px 2px}
.tabs .btn svg{width:16px;flex:none}
.tabs .btn span{overflow:hidden;text-overflow:ellipsis}
.tray{height:22px;display:flex;align-items:center;gap:6px;padding:0 8px 0 6px;box-shadow:inset 1px 1px var(--sh),inset -1px -1px var(--hi)}
.tray a{display:flex}
.tray svg{width:16px}
/* 메뉴(시작·우클릭) */
.menu{position:fixed;z-index:9500;display:flex;background:var(--face);padding:2px;box-shadow:inset -1px -1px var(--dk),inset 1px 1px var(--lt),inset -2px -2px var(--sh),inset 2px 2px var(--hi)}
.menu[hidden]{display:none}
.startmenu{left:2px;bottom:26px}
.banner{width:22px;background:var(--sh);color:var(--face);font-weight:700;font-size:16px;writing-mode:vertical-rl;transform:rotate(180deg);padding:6px 0}
.banner b{color:#fff}
.menu ul{list-style:none;min-width:180px}
.menu li>a,.menu li>button{display:flex;align-items:center;gap:8px;width:100%;padding:4px 20px 4px 6px;text-decoration:none;text-align:left;white-space:nowrap}
.startmenu li>a,.startmenu li>button{padding:5px 22px 5px 4px}
.menu li>a:hover,.menu li>button:hover,.menu li>a:focus-visible,.menu li>button:focus-visible{background:var(--sel);color:#fff;outline:none}
.menu svg{width:24px}
.ctx svg{display:none}
.menu hr{border:0;border-top:1px solid var(--sh);border-bottom:1px solid var(--hi);margin:2px 1px}
/* 종료 화면 */
.off{position:fixed;inset:0;z-index:99999;background:#000;color:#ff8c00;display:grid;place-items:center;text-align:center;font-size:22px;line-height:1.6}
.off[hidden]{display:none}
.off small{display:block;font-size:12px;color:#7a5200;margin-top:16px}
/* 휴대폰: 아이콘 한 번 탭으로 열기, 창은 화면을 꽉 채움 */
@media (max-width:760px){
 .icons{flex-direction:row;flex-wrap:wrap;right:4px;bottom:auto;align-content:flex-start}
 .ico{width:calc(25% - 2px)}
 .desk .win{left:0!important;top:0!important;width:100%!important;height:100%!important}
 .tb{height:24px}.tbb{width:22px;height:20px}
 .wall-cap{display:none}
 #w-tv:not(.max){height:auto!important}
 #w-tv:not(.max) .tvbox{flex:none;aspect-ratio:4/3;height:auto}
 .tabs .btn{width:110px}
}
@media (prefers-reduced-motion:reduce){.crt img.ph{transition:none}}

body.wait,body.wait *{cursor:wait!important}
.boot{position:fixed;inset:0;z-index:99998;background:#000;color:#fff;display:grid;place-items:center;text-align:center}
.boot[hidden],.logon[hidden]{display:none}
.boot-in img{width:180px;margin:0 auto 14px;image-rendering:pixelated}
.boot .bt{font-size:30px;line-height:1.1}.boot .bs{color:#9a9a9a;margin-top:4px}
.boot .bar{width:220px;height:14px;margin:26px auto 10px;padding:2px;box-shadow:inset 1px 1px #808080,inset -1px -1px #fff}
.boot .bar i{display:block;height:100%;width:0;background:repeating-linear-gradient(90deg,#000080 0 8px,transparent 8px 10px)}
.boot .bc{color:#c0c0c0}
.logon{position:fixed;inset:0;z-index:99997;background:var(--teal);display:grid;place-items:center}
.logon .dlg{padding:12px 10px 12px 12px;align-items:flex-start}
.logon .dlg>div:not(.dlg-side){flex:1;min-width:0}
.dlg-side{display:flex;flex-direction:column;gap:6px;flex:none}
.fld{display:flex;align-items:center;gap:8px;margin-top:8px}.fld label{width:72px;flex:none}
.fld input{flex:1;min-width:0;height:21px;padding:0 3px;font:inherit;background:#fff;border:0;box-shadow:inset 1px 1px var(--sh),inset -1px -1px var(--hi),inset 2px 2px var(--dk),inset -2px -2px var(--lt);outline:none}
.logon .hint{margin-top:10px;color:#404040}
.tray button{display:flex}
.tray button .mx{display:none}.tray button.muted .mx{display:inline}.tray button.muted .wv{display:none}
.vol{right:4px;bottom:28px}.vol[hidden]{display:none}
.vol-in{display:flex;flex-direction:column;align-items:center;gap:6px;padding:6px 10px 8px}
.vol input[type=range]{writing-mode:vertical-lr;direction:rtl;height:110px;width:24px;accent-color:#000080}
@media (max-width:760px){.logon .dlg{flex-wrap:wrap}.dlg-side{flex-direction:row;width:100%;justify-content:flex-end}}

""".replace("UPARROW", ARROW("up")).replace("DOWNARROW", ARROW("down"))

SVG_MIN = '<svg viewBox="0 0 8 7"><rect x="0" y="5" width="6" height="2"/></svg>'
SVG_MAX = '<svg viewBox="0 0 8 7"><path d="M0 0h8v7H0zM1 2v4h6V2z" fill-rule="evenodd"/></svg>'
SVG_X = '<svg viewBox="0 0 8 7"><path d="M0 0h2v1h1v1h2V1h1V0h2v1H7v1H6v1H5v1h1v1h1v1h1v1H6V6H5V5H3v1H2v1H0V6h1V5h1V4h1V3H2V2H1V1H0z"/></svg>'

def img(name, alt="", cls="", sizes="(max-width:760px) 100vw, 560px", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/img/{name}-900.webp" srcset="/img/{name}-900.webp 900w, /img/{name}-1800.webp 1800w" '
            f'sizes="{sizes}" alt="{e(alt)}" {load} draggable="false">')

def win(wid, title, ic, body, x, y, w, h, hidden=False, top=False, menu=None, status=None, can_max=True):
    mb = ('<div class="mb">' + "".join(f"<span>{u(m)}</span>" for m in menu) + "</div>") if menu else ""
    sb = ('<div class="sb">' + "".join(f"<span>{s}</span>" for s in status) + "</div>") if status else ""
    mx = f'<button class="tbb" data-max aria-label="Maximize">{SVG_MAX}</button>' if can_max else ""
    return f"""<section class="win{' top' if top else ''}" id="{wid}" data-title="{e(title)}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"{' hidden' if hidden else ''} aria-label="{e(title)}">
<div class="tb">{icon(ic,16)}<span class="t">{e(title)}</span><button class="tbb" data-min aria-label="Minimize">{SVG_MIN}</button>{mx}<button class="tbb x" data-close aria-label="Close">{SVG_X}</button></div>
{mb}<div class="wb">{body}</div>{sb}
</section>"""

def tv_window(p, top, x, y):
    chans = json.dumps([{"slug": q["slug"], "name": q["name"], "en": q["en"], "yt": q["youtube"], "photos": q["reel"]} for q in PLAYLISTS], ensure_ascii=False)
    idx = PLAYLISTS.index(p)
    photos = "".join(img(ph, "" if i else f"{p['name']} — 슬로우타이거가 직접 찍은 사진", cls="ph" + (" on" if i == 0 else ""), eager=(i == 0)) for i, ph in enumerate(p["reel"]))
    body = f"""<div class="tvwrap"><div class="tvbox"><div class="crt" data-ch="{idx}">{photos}<img class="tg" src="/img/tiger-white.png" alt="" width="120" height="32" draggable="false"><span class="chn">CH {idx+1}</span>
<div class="osd"><span class="nm">{e(p['name'])}</span><span class="lead"></span><span>◀ Now playing</span></div><canvas width="120" height="90"></canvas></div></div>
<div class="tvbar"><button class="btn" data-ch-prev>◀ CH</button><button class="btn" data-ch-next>CH ▶</button><span class="sp"></span><a class="btn" data-list href="/playlist/{p['slug']}/">Track List</a><button class="btn def" data-play>▶ Play</button></div></div>
<script type="application/json" id="chans">{chans}</script>"""
    return win("w-tv", f"Slow Tiger TV - CH {idx+1}", "tv", body, x, y, 500, 470, top=top,
               menu=["File", "Channel", "View", "Help"], status=[f"{len(PLAYLISTS)} channels", "On air"])

def pl_window(x, y, hidden):
    rows = "".join(f'<tr><td><a href="/playlist/{p["slug"]}/">{icon("disk",16)}{p["file"]}</a></td><td>{p["n"]} tracks</td><td>{e(p["name"])}</td></tr>' for p in PLAYLISTS)
    body = f'<div class="sunk"><table class="lv"><thead><tr><th>Name</th><th>Size</th><th>Title</th></tr></thead><tbody>{rows}</tbody></table></div>'
    return win("w-pl", "Playlists", "folder", body, x, y, 440, 200, hidden=hidden,
               menu=["File", "Edit", "View", "Help"], status=[f"{len(PLAYLISTS)} object(s)", "Real releases only"])

def ph_window(x, y, hidden=True):
    items = "".join(f'<button type="button" data-photo="{ph}" data-cap="{e(PHOTO_CAP[ph][0])}">{img(ph, PHOTO_CAP[ph][1] + " 플레이리스트에 쓴 사진, " + PHOTO_CAP[ph][0], sizes="120px")}<span>{ph.upper().replace("-", "_")[:8]}.JPG</span></button>' for ph in ALL_PHOTOS)
    body = f'<div class="sunk"><div class="thumbs">{items}</div></div><div class="viewer" hidden><img alt="" draggable="false"><div class="sb" style="margin:0"><span class="vcap"></span><span><a href="#" data-back>Back</a></span></div></div>'
    return win("w-ph", "Photos", "camera", body, x, y, 540, 430, hidden=hidden,
               menu=["File", "Edit", "View", "Help"], status=[f"{len(ALL_PHOTOS)} object(s)", "Shot on Sony A7C"])

ABOUT = f"""<div class="sunk"><div class="note">
{{H}}{BRAND} {BRAND_EN}{{/H}}
<p>직접 찍은 사진에 실제 발매된 곡만 붙여서 플레이리스트를 만들어요. AI 음악은 쓰지 않아요.</p>
<hr>
<p>사진만 올리는 것보다 어울리는 음악을 같이 틀면 더 재미있게 볼 수 있을 것 같아서 시작했어요.</p>
<p>2012년 크리스마스의 뉴욕, 영종도의 노을처럼 직접 다녀온 곳의 사진을 고르고, 그 장면에 맞는 곡을 실제 발매된 음악 안에서 골라요. 티비나 매장에 틀어두면 사진이 음악에 맞춰 한 장씩 바뀌어요.</p>
<p class="h2">협업·촬영 문의</p>
<p>브랜드 협업, 사진 촬영, 사진 사용 문의를 받아요. <a href="{INQUIRY}" rel="noopener">문의 남기기</a></p>
</div></div>"""

def ab_window(x, y, hidden, h1):
    body = ABOUT.replace("{H}", "<h1>" if h1 else '<p class="h1">').replace("{/H}", "</h1>" if h1 else "</p>")
    return win("w-ab", "ABOUT.TXT - Notepad", "note", body, x, y, 380, 360, hidden=hidden, menu=["File", "Edit", "Search", "Help"])

def list_window(p, x, y):
    yt = f"https://www.youtube.com/watch?v={p['youtube']}"
    parts = ""
    for name, sub, ts in p["parts"]:
        if name:
            parts += f'<p class="part-h">{e(name)} — {e(sub)}</p>'
        parts += '<ol class="tl">' + "".join(f'<li><a href="{yt}&t={secs(t)}s" rel="noopener"><span class="t">{t}</span><span>{e(s)}<br><span class="a">{e(a)}</span></span></a></li>' for t, a, s in ts) + "</ol>"
    spotify = f' · <a href="{p["spotify"]}" rel="noopener">Spotify에서 듣기</a>' if p["spotify"] else ""
    body = f"""<div class="sunk"><div class="note">
<h1>{e(p['name'])}</h1>
<p>{e(p['kind'])}, {p['n']}곡 · <a href="{yt}" rel="noopener">유튜브에서 듣기</a>{spotify}</p>
<hr>{''.join('<p>' + e(s) + '</p>' for s in p['story'])}<hr>
<p class="h2">곡 목록 — 곡 이름을 누르면 유튜브에서 그 곡부터 재생돼요</p>{parts}
</div></div>"""
    return win("w-list", f"{p['doc']} - Notepad", "note", body, x, y, 430, 470, top=True, menu=["File", "Edit", "Search", "Help"])

def contact_window(x, y):
    body = f"""<div class="dlg">{icon('mail',32)}<div><p><b>Contact Slow Tiger</b></p><p>브랜드 협업, 사진 촬영, 사진 사용 문의를 받아요.<br>문의 페이지(litt.ly)로 이동할까요?</p></div></div>
<div class="dlg-b"><a class="btn def" href="{INQUIRY}" rel="noopener">OK</a><button class="btn" data-close>Cancel</button></div>"""
    return win("w-ct", "Contact", "mail", body, x, y, 360, 160, hidden=True, can_max=False)

def bin_window(x, y):
    body = '<div class="sunk"><table class="lv"><thead><tr><th>Name</th><th>Original Location</th><th>Date Deleted</th></tr></thead><tbody></tbody></table></div>'
    return win("w-bin", "Recycle Bin", "recycle", body, x, y, 380, 180, hidden=True, menu=["File", "Edit", "View", "Help"], status=["0 object(s)", "0 bytes"])

ICONS = [("w-tv", "Slow Tiger TV", "tv"), ("w-pl", "Playlists", "folder"), ("w-ph", "Photos", "camera"),
         ("w-ab", "About.txt", "note"), ("w-ct", "Contact", "mail"), (YT_CHANNEL, "YouTube", "globe"), ("w-bin", "Recycle Bin", "recycle")]

def desktop_icons():
    out = []
    for target, label, ic in ICONS:
        if target.startswith("w-"):
            out.append(f'<a class="ico" href="#{target}" data-open="{target}">{icon(ic)}<span>{e(label)}</span></a>')
        else:
            out.append(f'<a class="ico" href="{target}" data-href rel="noopener">{icon(ic)}<span>{e(label)}</span></a>')
    return '<nav class="icons" aria-label="Desktop">' + "".join(out) + "</nav>"

def menus():
    items = "".join(f'<li><a href="/playlist/{p["slug"]}/">{icon("disk",24)}{e(p["en"])} — {p["file"]}</a></li>' for p in PLAYLISTS)
    return f"""<div class="menu startmenu" id="startmenu" hidden role="menu"><div class="banner"><b>Slow Tiger</b> 94</div><ul>
<li><a href="#w-tv" data-open="w-tv">{icon("tv",24)}Slow Tiger TV</a></li>{items}
<li><a href="#w-ph" data-open="w-ph">{icon("camera",24)}Photos</a></li>
<li><a href="#w-ab" data-open="w-ab">{icon("note",24)}About Slow Tiger</a></li><li><hr></li>
<li><a href="{YT_CHANNEL}" rel="noopener">{icon("globe",24)}YouTube Channel</a></li>
<li><a href="{INSTA}" rel="noopener">{icon("camera",24)}Instagram</a></li>
<li><a href="{THREADS}" rel="noopener">{icon("note",24)}Threads</a></li>
<li><a href="#w-ct" data-open="w-ct">{icon("mail",24)}Contact...</a></li><li><hr></li>
<li><button data-shutdown>{icon("tv",24)}Shut Down...</button></li></ul></div>
<div class="menu ctx" id="ctx" hidden role="menu"><ul>
<li><button data-arrange>Arrange Icons</button></li><li><button onclick="location.reload()">Refresh</button></li><li><hr></li>
<li><a href="#w-ab" data-open="w-ab">Properties</a></li></ul></div>
<div class="off" id="off" hidden>It's now safe to turn off<br>your computer.<small>Click anywhere to restart Slow Tiger 94</small></div>"""

JS = r"""
(function(){
var Z=10,phone=matchMedia('(max-width:760px)'),still=matchMedia('(prefers-reduced-motion: reduce)').matches;
var wins=[].slice.call(document.querySelectorAll('.desk .win')),tabs=document.querySelector('.tabs'),desk=document.querySelector('.desk');
function topWin(){return wins.filter(function(w){return w.classList.contains('top')&&!w.hidden})[0]}
function focus(w){wins.forEach(function(x){x.classList.toggle('top',x===w)});if(w)w.style.zIndex=++Z;draw();}
function open(id){var w=document.getElementById(id);if(!w)return;var was=!w.hidden;if(!was){id==='w-ct'?SFX.ask():id==='w-bin'?SFX.ding():SFX.open();}w.hidden=false;w.dataset.min='';fit(w);focus(w);}
function close(w){SFX.close();w.hidden=true;w.dataset.min='';var f=w.querySelector('iframe');if(f)f.remove();focus(wins.filter(function(x){return !x.hidden}).sort(function(a,b){return b.style.zIndex-a.style.zIndex})[0]);}
function fit(w){if(phone.matches)return;var W=desk.clientWidth,H=desk.clientHeight;
 if(w.offsetWidth>W-8)w.style.width=(W-8)+'px';if(w.offsetHeight>H-8)w.style.height=(H-8)+'px';
 var l=w.offsetLeft,t=w.offsetTop;if(l+w.offsetWidth>W-4)l=W-w.offsetWidth-4;if(t+w.offsetHeight>H-4)t=H-w.offsetHeight-4;w.style.left=Math.max(4,l)+'px';w.style.top=Math.max(4,t)+'px';}
function draw(){tabs.innerHTML='';wins.forEach(function(w){if(w.hidden&&!w.dataset.min)return;
 var b=document.createElement('button');b.className='btn'+(w.classList.contains('top')&&!w.hidden?' on':'');
 b.innerHTML=w.querySelector('.tb svg').outerHTML+'<span>'+w.dataset.title+'</span>';
 b.onclick=function(){if(w.hidden){SFX.restore();w.hidden=false;w.dataset.min='';focus(w);}else if(w.classList.contains('top')){SFX.min();w.hidden=true;w.dataset.min='1';w.classList.remove('top');draw();}else focus(w);};tabs.appendChild(b);});}
wins.forEach(function(w){
 w.addEventListener('pointerdown',function(){if(!w.classList.contains('top'))focus(w)});
 w.querySelectorAll('[data-close]').forEach(function(b){b.onclick=function(ev){ev.stopPropagation();close(w);}});
 w.querySelector('[data-min]').onclick=function(ev){ev.stopPropagation();SFX.min();w.hidden=true;w.dataset.min='1';w.classList.remove('top');draw();};
 var mx=w.querySelector('[data-max]');if(mx)mx.onclick=function(ev){ev.stopPropagation();w.classList.contains('max')?SFX.unmax():SFX.max();w.classList.toggle('max');};
 var tb=w.querySelector('.tb');
 tb.addEventListener('dblclick',function(ev){if(!ev.target.closest('button')&&mx){w.classList.contains('max')?SFX.unmax():SFX.max();w.classList.toggle('max')}});
 tb.addEventListener('pointerdown',function(ev){if(phone.matches||ev.target.closest('button')||w.classList.contains('max'))return;
  var sx=ev.clientX-w.offsetLeft,sy=ev.clientY-w.offsetTop,W=desk.clientWidth,H=desk.clientHeight;tb.setPointerCapture(ev.pointerId);
  function mv(e){w.style.left=Math.max(40-w.offsetWidth,Math.min(W-40,e.clientX-sx))+'px';w.style.top=Math.max(0,Math.min(H-20,e.clientY-sy))+'px';}
  function up(){tb.removeEventListener('pointermove',mv);tb.removeEventListener('pointerup',up);}
  tb.addEventListener('pointermove',mv);tb.addEventListener('pointerup',up);});
});
// 아이콘: 한 번 클릭 = 선택, 두 번 클릭(또는 Enter) = 열기. 휴대폰은 한 번 탭으로 열기.
var icos=[].slice.call(document.querySelectorAll('.ico'));
function sel(a){icos.forEach(function(x){x.classList.toggle('sel',x===a)})}
function act(a){if(a.dataset.open)open(a.dataset.open);else window.open(a.href,'_blank','noopener');}
icos.forEach(function(a){
 a.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();if(phone.matches||ev.detail===0){act(a);return;}sel(a);});
 a.addEventListener('dblclick',function(ev){ev.preventDefault();act(a);});
 a.addEventListener('focus',function(){sel(a)});
});
desk.addEventListener('pointerdown',function(ev){if(ev.target===desk||ev.target.classList.contains('icons'))sel(null);});
document.querySelectorAll('.menu [data-open]').forEach(function(a){a.addEventListener('click',function(ev){ev.preventDefault();hide();open(a.dataset.open);});});
// 시작 메뉴·우클릭 메뉴
var sm=document.getElementById('startmenu'),cm=document.getElementById('ctx'),sb=document.querySelector('.start');
function hide(){sm.hidden=true;cm.hidden=true;sb.classList.remove('on');sb.setAttribute('aria-expanded','false');}
sb.onclick=function(ev){ev.stopPropagation();var o=sm.hidden;hide();if(o){SFX.menu();sm.hidden=false;sb.classList.add('on');sb.setAttribute('aria-expanded','true');}};
desk.addEventListener('contextmenu',function(ev){if(ev.target!==desk&&!ev.target.classList.contains('icons'))return;ev.preventDefault();hide();SFX.menu();cm.hidden=false;cm.style.left=Math.min(ev.clientX,innerWidth-cm.offsetWidth-2)+'px';cm.style.top=Math.min(ev.clientY,innerHeight-cm.offsetHeight-30)+'px';});
document.addEventListener('pointerdown',function(ev){if(!ev.target.closest('.menu')&&!ev.target.closest('.start'))hide();});
document.addEventListener('keydown',function(ev){if(ev.key==='Escape')hide();if(ev.key==='Enter'){var s=icos.filter(function(x){return x.classList.contains('sel')})[0];if(s&&document.activeElement===s){ev.preventDefault();act(s);}}});
document.querySelector('[data-arrange]').onclick=function(){hide();};
var off=document.getElementById('off');document.querySelector('[data-shutdown]').onclick=function(){hide();SFX.shutdown();document.body.classList.add('wait');setTimeout(function(){off.hidden=false;document.body.classList.remove('wait')},1500);};off.onclick=function(){try{sessionStorage.removeItem('st94-on')}catch(e){}location.href='/';};
// 시계 (영문 표기, 마우스를 올리면 날짜)
var ck=document.getElementById('clock');function tick(){var d=new Date(),h=d.getHours();ck.textContent=((h%12)||12)+':'+('0'+d.getMinutes()).slice(-2)+' '+(h<12?'AM':'PM');ck.title=d.toLocaleDateString('en-US',{weekday:'long',year:'numeric',month:'long',day:'numeric'});}tick();setInterval(tick,10000);
// 사진
var ph=document.getElementById('w-ph');if(ph){var list=ph.querySelector('.sunk'),vw=ph.querySelector('.viewer'),t0=ph.dataset.title;
 ph.querySelectorAll('.thumbs button').forEach(function(b){b.ondblclick=b.onclick=function(){var i=vw.querySelector('img');i.src='/img/'+b.dataset.photo+'-1800.webp';i.alt=b.querySelector('img').alt;vw.querySelector('.vcap').textContent=b.querySelector('span').textContent+' — '+b.dataset.cap;list.hidden=true;vw.hidden=false;ph.dataset.title='Photos - '+b.querySelector('span').textContent;ph.querySelector('.tb .t').textContent=ph.dataset.title;draw();}});
 ph.querySelector('[data-back]').onclick=function(ev){ev.preventDefault();vw.hidden=true;list.hidden=false;ph.dataset.title=t0;ph.querySelector('.tb .t').textContent=t0;draw();};}
// TV
var tv=document.getElementById('w-tv');if(tv){
 var chans=JSON.parse(document.getElementById('chans').textContent),crt=tv.querySelector('.crt'),ch=+crt.dataset.ch,cv=crt.querySelector('canvas'),cx=cv.getContext('2d'),k=0,timer;
 function noise(ms,done){if(still){done();return;}cv.classList.add('on');var s=performance.now();(function f(t){var d=cx.createImageData(120,90);for(var i=0;i<d.data.length;i+=4){var v=Math.random()*255|0;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255;}cx.putImageData(d,0,0);if(t-s<ms)requestAnimationFrame(f);else{cv.classList.remove('on');done();}})(s);}
 function phs(){return crt.querySelectorAll('img.ph')}
 function cycle(){clearInterval(timer);if(still)return;timer=setInterval(function(){var p=phs();if(p.length<2)return;p[k].classList.remove('on');k=(k+1)%p.length;p[k].classList.add('on');},8000);}
 function tune(n){var f=crt.querySelector('iframe');if(f)f.remove();ch=(n+chans.length)%chans.length;var c=chans[ch];
  SFX.static(380);noise(380,function(){phs().forEach(function(x){x.remove()});c.photos.forEach(function(p,i){var im=new Image();im.className='ph'+(i?'':' on');im.src='/img/'+p+'-900.webp';im.alt='';im.draggable=false;crt.insertBefore(im,crt.querySelector('.tg'));});
   k=0;crt.querySelector('.chn').textContent='CH '+(ch+1);crt.querySelector('.nm').textContent=c.name;tv.querySelector('[data-list]').href='/playlist/'+c.slug+'/';
   tv.dataset.title='Slow Tiger TV - CH '+(ch+1);tv.querySelector('.tb .t').textContent=tv.dataset.title;desk.style.backgroundImage='url(/img/'+c.photos[0]+'-1800.webp)';draw();cycle();});}
 tv.querySelector('[data-ch-prev]').onclick=function(){tune(ch-1)};tv.querySelector('[data-ch-next]').onclick=function(){tune(ch+1)};
 tv.querySelector('[data-play]').onclick=function(){if(crt.querySelector('iframe'))return;var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+chans[ch].yt+'?autoplay=1';f.title=chans[ch].name;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;crt.appendChild(f);clearInterval(timer);};
 document.addEventListener('keydown',function(ev){if(!tv.classList.contains('top'))return;if(ev.key==='ArrowRight'||ev.key==='PageUp')tune(ch+1);if(ev.key==='ArrowLeft'||ev.key==='PageDown')tune(ch-1);});
 cycle();}
// 첫 화면 배치: 화면 크기에 맞춰 창 위치 조정
if(phone.matches){var tw=topWin();wins.forEach(function(w){if(!w.hidden&&w!==tw){w.hidden=true;w.dataset.min='1';}});}
else{var W=desk.clientWidth;wins.forEach(function(w){if(w.dataset.side==='right')w.style.left=(W-w.offsetWidth-16)+'px';fit(w);});}
var t=topWin();if(t)t.style.zIndex=++Z;draw();
})();
"""

ORG = {"@type": "Organization", "@id": BASE + "/#org", "name": f"{BRAND} {BRAND_EN}",
       "alternateName": [BRAND, BRAND_EN, "슬로우 타이거", "SlowTiger"], "url": BASE + "/",
       "logo": BASE + "/img/icon-512.png", "sameAs": SAME_AS,
       "description": "직접 찍은 사진에 실제 발매된 곡을 붙여 플레이리스트를 만드는 사진가의 유튜브 채널"}

SFX = "\n// Slow Tiger 94 효과음 — 파일 없이 Web Audio로 직접 합성 (원본 윈도우 사운드 미사용)\nwindow.SFX=(function(){\n var A=window.AudioContext||window.webkitAudioContext,ctx=null,master=null,verb=null,nbuf=null;\n var st={vol:0.7,mute:false};try{var sv=JSON.parse(localStorage.getItem('st94-sound')||'null');if(sv)st=sv;}catch(e){}\n function save(){try{localStorage.setItem('st94-sound',JSON.stringify(st))}catch(e){}}\n function gain(){return st.mute?0:st.vol*2}\n function init(){if(ctx||!A)return ctx;ctx=new A();master=ctx.createGain();master.gain.value=gain();master.connect(ctx.destination);\n  nbuf=ctx.createBuffer(1,ctx.sampleRate,ctx.sampleRate);var d=nbuf.getChannelData(0);for(var i=0;i<d.length;i++)d[i]=Math.random()*2-1;\n  var len=ctx.sampleRate*2.2,ir=ctx.createBuffer(2,len,ctx.sampleRate);for(var c=0;c<2;c++){var x=ir.getChannelData(c);for(var j=0;j<len;j++)x[j]=(Math.random()*2-1)*Math.pow(1-j/len,3);}\n  verb=ctx.createConvolver();verb.buffer=ir;var vg=ctx.createGain();vg.gain.value=0.35;verb.connect(vg);vg.connect(master);return ctx;}\n function ready(){return ctx&&ctx.state==='running'&&gain()>0}\n function env(g,t,a,peak,dec){g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(peak,t+a);g.gain.exponentialRampToValueAtTime(0.0001,t+a+dec);}\n function tone(f,t,a,peak,dec,type,f2,wet){var o=ctx.createOscillator(),g=ctx.createGain();o.type=type||'sine';o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+a+dec);env(g,t,a,peak,dec);o.connect(g);g.connect(master);if(wet)g.connect(verb);o.start(t);o.stop(t+a+dec+0.05);}\n function noise(t,dur,peak,ftype,f,q,f2){var n=ctx.createBufferSource(),b=ctx.createBiquadFilter(),g=ctx.createGain();n.buffer=nbuf;n.loop=true;b.type=ftype;b.frequency.setValueAtTime(f,t);if(f2)b.frequency.exponentialRampToValueAtTime(f2,t+dur);b.Q.value=q||1;env(g,t,0.002,peak,dur);n.connect(b);b.connect(g);g.connect(master);n.start(t,Math.random()*0.5);n.stop(t+dur+0.05);}\n var S={\n  click:function(){if(!ready())return;var t=ctx.currentTime;noise(t,0.012,0.35,'bandpass',3200,2);tone(180,t,0.001,0.12,0.02,'triangle');},\n  up:function(){if(!ready())return;var t=ctx.currentTime;noise(t,0.008,0.2,'bandpass',2400,2);},\n  open:function(){if(!ready())return;var t=ctx.currentTime;tone(520,t,0.004,0.12,0.09,'triangle',880);tone(1040,t+0.04,0.004,0.05,0.08,'sine',1320);S.disk(0.06);},\n  close:function(){if(!ready())return;var t=ctx.currentTime;tone(880,t,0.004,0.1,0.1,'triangle',420);},\n  min:function(){if(!ready())return;var t=ctx.currentTime;noise(t,0.16,0.12,'bandpass',2600,1.2,500);},\n  max:function(){if(!ready())return;var t=ctx.currentTime;noise(t,0.16,0.2,'bandpass',500,1.2,2600);},\n  menu:function(){if(!ready())return;var t=ctx.currentTime;tone(1250,t,0.002,0.07,0.05,'sine',1100);},\n  ding:function(){if(!ready())return;var t=ctx.currentTime;[[988,0.11],[1976,0.04],[2964,0.02]].forEach(function(p){tone(p[0],t,0.003,p[1],0.9,'sine',0,1)});},\n  ask:function(){if(!ready())return;var t=ctx.currentTime;tone(659,t,0.004,0.14,0.35,'sine',0,1);tone(988,t+0.12,0.004,0.14,0.6,'sine',0,1);},\n  disk:function(delay){if(!ready())return;var t=ctx.currentTime+(delay||0),n=3+Math.random()*5|0;for(var i=0;i<n;i++){t+=0.025+Math.random()*0.07;noise(t,0.006,0.16,'bandpass',1800+Math.random()*2400,3);}},\n  static:function(ms){if(!ready())return;var t=ctx.currentTime,d=(ms||380)/1000;noise(t,d,0.12,'highpass',900,0.7);tone(15600,t,0.005,0.015,d,'sine');noise(t+d,0.05,0.25,'lowpass',300,1);},\n  startup:function(){if(!ready())return;var t=ctx.currentTime+0.05;\n   // 슬로우타이거 시작음: 느린 아르페지오 위에 따뜻한 패드 (A Lydian, 직접 작곡)\n   [[220,0],[329.63,0.18],[415.3,0.36],[493.88,0.54],[622.25,0.78],[659.26,1.02]].forEach(function(n,i){tone(n[1]<0?0:n[0],t+n[1],0.03,0.09,1.6+0.3*(5-i),'triangle',0,1);tone(n[0]*2,t+n[1],0.02,0.025,0.9,'sine',0,1);});\n   [110,164.81,277.18].forEach(function(f){var o=ctx.createOscillator(),o2=ctx.createOscillator(),lp=ctx.createBiquadFilter(),g=ctx.createGain();o.type=o2.type='sawtooth';o.frequency.value=f;o2.frequency.value=f*1.006;lp.type='lowpass';lp.frequency.setValueAtTime(300,t);lp.frequency.linearRampToValueAtTime(1400,t+1.6);lp.frequency.linearRampToValueAtTime(500,t+3.6);g.gain.setValueAtTime(0.0001,t);g.gain.linearRampToValueAtTime(0.035,t+0.9);g.gain.linearRampToValueAtTime(0.0001,t+3.8);o.connect(lp);o2.connect(lp);lp.connect(g);g.connect(master);g.connect(verb);o.start(t);o2.start(t);o.stop(t+4);o2.stop(t+4);});},\n  shutdown:function(){if(!ready())return;var t=ctx.currentTime;[[659.26,0],[493.88,0.2],[415.3,0.4],[329.63,0.6],[220,0.85]].forEach(function(n){tone(n[0],t+n[1],0.02,0.09,1.2,'triangle',0,1)});},\n  unlock:function(){init();if(ctx&&ctx.state!=='running')ctx.resume();},\n  state:st,\n  set:function(v,m){st.vol=v;st.mute=m;save();if(master)master.gain.setTargetAtTime(gain(),ctx.currentTime,0.02);}\n };\n\n // 윈도우 95 원본 효과음 (Utopia 사운드 스킴 + 기본 소리). 불러오기 전이거나 실패하면 합성음으로 대신해요.\n var BUF={},MAP={click:'utopia-menu-command',menu:'utopia-menu-popup',open:'utopia-open',close:'utopia-close',min:'utopia-minimize',max:'utopia-maximize',restore:'utopia-restore-up',unmax:'utopia-restore-down',ask:'utopia-question',ding:'ding',chord:'chord',startup:'the-microsoft-sound',shutdown:'tada'},LV={click:2.6,menu:1.8,open:1.2,min:1.2,max:1.2,restore:1,unmax:1.2,startup:0.9,shutdown:0.9};\n function load(){if(load.done||!ctx)return;load.done=1;Object.keys(MAP).forEach(function(k){fetch('/snd/'+MAP[k]+'.wav').then(function(r){return r.arrayBuffer()}).then(function(a){return new Promise(function(ok,no){ctx.decodeAudioData(a,ok,no)})}).then(function(b){BUF[k]=b}).catch(function(){});});}\n function play(k){var b=BUF[k];if(!b)return false;var s=ctx.createBufferSource(),g=ctx.createGain();s.buffer=b;g.gain.value=(LV[k]||0.7)*0.45;s.connect(g);g.connect(master);s.start(ctx.currentTime);return true;}\n ['click','menu','open','close','min','max','ask','ding','startup','shutdown'].forEach(function(k){var f=S[k];S[k]=function(){if(!ready())return;if(play(k)){if(k==='open')S.disk(0.08);return;}f.apply(null,arguments);};});\n S.restore=function(){if(ready()&&!play('restore'))S.max();};S.unmax=function(){if(ready()&&!play('unmax'))S.min();};S.chord=function(){if(ready())play('chord');};\n S.up=function(){};\n var u0=S.unlock;S.unlock=function(){u0();load();};\n document.addEventListener('visibilitychange',function(){if(!ctx)return;if(document.hidden)ctx.suspend();else ctx.resume();});\n return S;})();\n"
HOOKS = "\n// 효과음 연결\n(function(){var S=window.SFX;\n document.addEventListener('pointerdown',function(e){if(e.button!==0&&e.pointerType==='mouse'&&e.button!==2)return;if(e.target.closest('.btn,.tbb,.ico,.menu li>a,.menu li>button,.lv a,.thumbs button,ol.tl a,.mb span,.tray button'))S.click();},true);\n document.addEventListener('pointerup',function(e){if(e.target.closest('.btn,.tbb,.ico'))S.up();},true);\n})();\n"
BOOT_JS = "\n// 부팅 → 로그온 대화상자 (세션당 한 번). OK를 누르는 순간 소리가 켜지고 시작음이 나요.\n(function(){var S=window.SFX,boot=document.getElementById('boot'),logon=document.getElementById('logon'),seen=false;\n try{seen=sessionStorage.getItem('st94-on')==='1'}catch(e){}\n function enter(){S.unlock();S.startup();try{sessionStorage.setItem('st94-on','1')}catch(e){}logon.hidden=true;boot.hidden=true;document.body.classList.remove('booting');}\n if(seen){boot.hidden=true;logon.hidden=true;document.body.classList.remove('booting');\n  var once=function(){S.unlock();document.removeEventListener('pointerdown',once,true);document.removeEventListener('keydown',once,true);};\n  document.addEventListener('pointerdown',once,true);document.addEventListener('keydown',once,true);}\n else{var bar=boot.querySelector('.bar i'),p=0,still=matchMedia('(prefers-reduced-motion: reduce)').matches;\n  var iv=setInterval(function(){p+=still?100:8+Math.random()*14;bar.style.width=Math.min(100,p)+'%';if(p>=100){clearInterval(iv);setTimeout(function(){boot.hidden=true;logon.hidden=false;logon.querySelector('[data-ok]').focus();},still?0:250);}},90);\n  logon.querySelector('[data-ok]').onclick=enter;logon.querySelector('[data-cancel]').onclick=enter;\n  logon.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();enter();}});}\n // 볼륨 (작업 표시줄 스피커)\n var vb=document.getElementById('vol-btn'),vp=document.getElementById('vol'),vr=vp.querySelector('input[type=range]'),vm=vp.querySelector('input[type=checkbox]');\n function paint(){vr.value=Math.round(S.state.vol*100);vm.checked=S.state.mute;vb.classList.toggle('muted',S.state.mute);vb.setAttribute('aria-label',S.state.mute?'Volume (muted)':'Volume');}\n paint();vb.onclick=function(e){e.stopPropagation();S.unlock();vp.hidden=!vp.hidden;if(!vp.hidden)S.menu();};\n vr.oninput=function(){S.set(vr.value/100,vm.checked);paint();};vr.onchange=function(){S.ding();};\n vm.onchange=function(){S.set(vr.value/100,vm.checked);paint();};\n document.addEventListener('pointerdown',function(e){if(!e.target.closest('#vol,#vol-btn'))vp.hidden=true;});\n})();\n"

def page(path, title, desc, og, ld, wall, windows, noindex=False):
    url = BASE + path
    head_link = '<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{head_link}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND} {BRAND_EN}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/img/{og}-1800.webp">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#008080">
<link rel="icon" href="/img/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/galmuri11.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="booting">
<div class="boot" id="boot"><div class="boot-in"><img src="/img/tiger-white.png" alt="" width="240" height="64"><p class="bt"><b>Slow Tiger</b> 94</p><p class="bs">Photos &amp; music, slowly.</p><div class="bar"><i></i></div><p class="bc">Starting Slow Tiger 94...</p></div></div>
<div class="logon" id="logon" hidden><section class="win top" style="position:relative;width:min(400px,94vw);height:auto" role="dialog" aria-label="Welcome to Slow Tiger 94"><div class="tb"><span class="t">Welcome to Slow Tiger 94</span><button class="tbb x" data-cancel aria-label="Close">{SVG_X}</button></div>
<div class="wb"><div class="dlg">{icon('note',32)}<div><p>Type a user name and password to log on to Slow Tiger 94.</p>
<p class="fld"><label for="lg-u"><u>U</u>ser name:</label><input id="lg-u" value="Guest" readonly></p>
<p class="fld"><label for="lg-p"><u>P</u>assword:</label><input id="lg-p" type="password" value="" readonly placeholder=""></p>
<p class="hint">소리와 함께 시작해요. 볼륨은 작업 표시줄 스피커에서 바꿀 수 있어요.</p></div>
<div class="dlg-side"><button class="btn def" data-ok>OK</button><button class="btn" data-cancel>Cancel</button></div></div></div></section></div>
<div class="menu vol" id="vol" hidden role="dialog" aria-label="Volume"><div class="vol-in"><p>Volume</p><input type="range" min="0" max="100" orient="vertical" aria-label="Volume level"><label><input type="checkbox"> <u>M</u>ute</label></div></div>
<main class="desk" style="background-image:url(/img/{wall}-1800.webp)">
{desktop_icons()}
{windows}
<div class="wall-cap" aria-hidden="true"><b>Slow Tiger 94</b>Photos &amp; music, slowly.</div>
</main>
<footer class="task">
<button class="btn start" aria-haspopup="menu" aria-expanded="false" aria-controls="startmenu"><img src="/img/tiger-orange-48.png" alt="" width="34" height="9" draggable="false">Start</button>
<div class="tabs"></div>
<div class="tray"><button id="vol-btn" aria-label="Volume" aria-controls="vol"><svg viewBox="0 0 16 16" shape-rendering="crispEdges"><path fill="#000" d="M2 6h3l4-4h1v12H9l-4-4H2z"/><path fill="#c0c0c0" d="M3 7h2v2H3z"/><path class="wv" fill="#000" d="M11 5h1v1h1v4h-1v1h-1v-1h1V6h-1zM13 3h1v1h1v8h-1v1h-1v-1h1V4h-1z"/><path class="mx" fill="#f00" d="M11 5h1v1h1v1h1V6h1v1h-1v1h1v1h-1v1h-1V9h-1v1h-1V9h1V8h-1z"/></svg></button><a href="{YT_CHANNEL}" rel="noopener" aria-label="YouTube">{icon('globe',16)}</a><span id="clock"></span></div>
</footer>
{menus()}
<script>{SFX}{JS}{HOOKS}{BOOT_JS}</script>
</body>
</html>
"""

def write(path, content):
    fp = os.path.join(OUT, "index.html") if path == "/" else os.path.join(OUT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(content)

def right(html_):  # 오른쪽 정렬로 배치할 창 표시
    return html_.replace('<section class="win', '<section data-side="right" class="win', 1)

def common_hidden(h1_about):
    return ph_window(150, 40) + contact_window(260, 160) + bin_window(220, 120) + (ab_window(180, 70, hidden=True, h1=h1_about))

def build_home():
    p0 = PLAYLISTS[0]
    windows = (tv_window(p0, True, 100, 20) + right(pl_window(0, 20, hidden=False)) + right(ab_window(0, 236, hidden=False, h1=True).replace('style="left:0px;top:236px', 'style="left:0px;top:236px', 1))
               + ph_window(150, 40) + contact_window(260, 160) + bin_window(220, 120))
    ld = {"@context": "https://schema.org", "@graph": [ORG,
          {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": f"{BRAND} {BRAND_EN}", "alternateName": [BRAND, BRAND_EN], "inLanguage": "ko-KR", "publisher": {"@id": BASE + "/#org"}},
          {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{BASE}/playlist/{p['slug']}/", "name": p["title"]} for i, p in enumerate(PLAYLISTS)]}]}
    write("/", page("/", f"{BRAND} {BRAND_EN} | 직접 찍은 사진으로 만드는 플레이리스트",
                    "슬로우타이거(Slow Tiger)는 직접 찍은 사진에 실제 발매된 곡만 붙여 플레이리스트를 만드는 사진가의 유튜브 채널이에요. 크리스마스 플레이리스트, 맥 밀러 & 프랭크 오션, 노을 플레이리스트와 사진첩.",
                    p0["hero"], ld, p0["hero"], windows))

def build_playlist(p):
    path = f"/playlist/{p['slug']}/"
    yt = f"https://www.youtube.com/watch?v={p['youtube']}"
    windows = (tv_window(p, False, 100, 20) + right(list_window(p, 0, 12)) + pl_window(130, 60, hidden=True) + common_hidden(False))
    ld = {"@context": "https://schema.org", "@graph": [ORG,
          {"@type": "MusicPlaylist", "@id": BASE + path + "#playlist", "name": p["title"], "url": BASE + path, "description": p["desc"], "numTracks": p["n"], "inLanguage": "ko-KR",
           "image": f"{BASE}/img/{p['hero']}-1800.webp", "creator": {"@id": BASE + "/#org"}, "sameAs": [yt] + ([p["spotify"]] if p["spotify"] else []),
           "track": [{"@type": "MusicRecording", "name": s, "byArtist": {"@type": "MusicGroup", "name": a}} for _, _, ts in p["parts"] for _, a, s in ts]},
          {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": BRAND, "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": p["kind"], "item": BASE + path}]}]}
    write(path, page(path, f"{p['title']} | {BRAND}", p["desc"], p["hero"], ld, p["hero"], windows))

def build_meta():
    urls = ["/"] + [f"/playlist/{p['slug']}/" for p in PLAYLISTS]
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{x}</loc></url>\n" for x in urls) + "</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    err = win("w-err", "Error", "note", f'<div class="dlg">{icon("note",32)}<div><p><b>File not found</b></p><p>찾는 페이지가 없어요. 주소가 바뀌었거나 없는 파일이에요.</p></div></div><div class="dlg-b"><a class="btn def" href="/">OK</a></div>', 160, 120, 360, 150, top=True, can_max=False)
    open(os.path.join(OUT, "404.html"), "w").write(page("/404", f"File not found | {BRAND}", BRAND, PLAYLISTS[2]["hero"], {"@context": "https://schema.org", **ORG}, PLAYLISTS[2]["hero"], err, noindex=True))
    open(os.path.join(OUT, "vercel.json"), "w").write(json.dumps({"trailingSlash": True, "headers": [
        {"source": "/(img|fonts|snd)/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]}]}, indent=2))

def subset_fonts():
    from fontTools import subset
    text = ""
    for root, _, files in os.walk(OUT):
        for f in files:
            if f.endswith(".html"):
                text += open(os.path.join(root, f)).read()
    text += "".join(chr(c) for c in range(32, 127)) + "◀▶×…—·"
    for src, dst in [("fonts/Galmuri11.woff2", "galmuri11.woff2"), ("fonts/Galmuri11-Bold.woff2", "galmuri11-bold.woff2")]:
        opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["*"]
        font = subset.load_font(src, opts); s = subset.Subsetter(opts); s.populate(text=text); s.subset(font)
        subset.save_font(font, os.path.join(OUT, "fonts", dst), opts)

if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "fonts"))
    shutil.copytree("img", os.path.join(OUT, "img"))
    shutil.copytree("snd", os.path.join(OUT, "snd"))
    build_home()
    for p in PLAYLISTS:
        build_playlist(p)
    build_meta()
    subset_fonts()
    for junk in ["slow-tiger-noback-orange.png", "tiger-256.png", "mac-title-900.webp", "mac-title-1800.webp"]:
        fp = os.path.join(OUT, "img", junk)
        if os.path.exists(fp):
            os.remove(fp)
    print("built", BASE)
