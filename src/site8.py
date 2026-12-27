#!/usr/bin/env python3
"""Slow Tiger 94 — Windows 95 시절 데스크톱을 고증한 홈페이지. python3 site4.py [BASE_URL]
UI(아이콘·메뉴·버튼·제목 표시줄)는 영어, 본문(이야기·곡 목록·소개)은 한국어."""
import json, os, sys, html, shutil
from icons7 import icon, sheet, VB, cursor_css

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
    "christmas-2012-new-york": {"ic": "cd", "en": "Christmas", "file": "XMAS2012.PLS", "doc": "XMAS2012.TXT", "where": "New York City, 2012"},
    "mac-miller-frank-ocean": {"ic": "cd2", "en": "Mac & Frank", "file": "MACFRANK.PLS", "doc": "MACFRANK.TXT", "where": "New York City"},
    "sunset-soul-dream-pop": {"ic": "cd3", "en": "Sunset", "file": "SUNSET.PLS", "doc": "SUNSET.TXT", "where": "Yeongjongdo, Incheon"},
}
for p in PLAYLISTS:
    p.update(EXTRA[p["slug"]])
    p["n"] = sum(len(ts) for _, _, ts in p["parts"])
    p["reel"] = [p["hero"]] + p["photos"]
# ── 검색 설정 ─────────────────────────────────────────
UPDATED = "2026-12-24"  # 본문을 실제로 고친 날에만 바꿔요 (사이트맵 lastmod)
# 각 검색엔진에서 받은 소유 확인 코드(content 값)만 넣으면 돼요. 비어 있으면 태그가 안 나가요.
VERIFY = {"google-site-verification": "", "naver-site-verification": "", "msvalidate.01": ""}
INDEXNOW_KEY = open("indexnow.key").read().strip()
PHOTO_ALT = {
    "xmas-liberty": "맑은 겨울 하늘 아래 뉴욕 자유의 여신상",
    "xmas-chandelier": "대형 샹들리에와 크리스마스 리스로 꾸민 뉴욕 극장 로비",
    "xmas-times-square": "크리스마스 시즌 밤, 사람들로 가득한 뉴욕 타임스스퀘어",
    "xmas-street": "노란 택시가 지나는 맑은 겨울날의 뉴욕 거리",
    "xmas-church": "겨울 나무 사이로 보이는 뉴욕의 교회와 고층 빌딩",
    "xmas-skyline": "강 건너에서 본 뉴욕 맨해튼 야경과 구름",
    "nyc-01": "전광판이 켜진 뉴욕의 밤거리",
    "nyc-03": "뉴욕 타임스스퀘어의 밤, 전광판과 사람들",
    "nyc-09": "뉴욕 고가도로 아래를 걷는 사람과 겨울 햇빛",
    "nyc-10": "강 건너에서 본 어두운 톤의 맨해튼 야경",
    "nyc-11": "뉴욕 라디오시티 뮤직홀의 붉은 네온 간판",
    "nyc-12": "브로드웨이 뮤지컬 광고판이 켜진 뉴욕의 밤 교차로",
    "sunset-bridge": "해 질 녘 영종도 바닷가 길과 가로등",
    "sunset-cafe": "영종도 오션뷰 카페 창밖으로 보이는 해 질 녘 바다",
}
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
@font-face{font-family:GalMono;src:url(/fonts/galmurimono11.woff2) format('woff2');font-display:swap}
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
.note .h2{font-size:inherit;font-weight:700;margin-top:16px}
.note p+p{margin-top:8px}
.note hr{border:0;border-top:1px dashed #808080;margin:12px 0}
.note a{color:#00e}
.note figure{margin:0 0 18px}.note figure img{width:100%;height:auto}.note figcaption{margin-top:5px;color:#404040}
ol.tl{list-style:none}
ol.tl a{display:flex;gap:10px;padding:2px 3px;text-decoration:none;color:#000}
ol.tl a:hover,ol.tl a:focus-visible{background:var(--sel);color:#fff;outline:none}
ol.tl .t{width:50px;flex:none;color:#808080}
ol.tl .a{color:#606060}
ol.tl a:hover .t,ol.tl a:hover .a{color:#c0c0ff}
.part-h{margin-top:12px;font-size:inherit;font-weight:700}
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
.boot[hidden]{display:none}
.boot-in img{width:180px;margin:0 auto 14px;image-rendering:pixelated}
.boot .bt{font-size:30px;line-height:1.1}.boot .bs{color:#9a9a9a;margin-top:4px}
.boot .bar{width:220px;height:14px;margin:26px auto 10px;padding:2px;box-shadow:inset 1px 1px #808080,inset -1px -1px #fff}
.boot .bar i{display:block;height:100%;width:0;background:repeating-linear-gradient(90deg,#000080 0 8px,transparent 8px 10px)}
.boot .bc{color:#c0c0c0}
.dlg-side{display:flex;flex-direction:column;gap:6px;flex:none}
.fld{display:flex;align-items:center;gap:8px;margin-top:8px}.fld label{width:72px;flex:none}
.fld input{flex:1;min-width:0;height:21px;padding:0 3px;font:inherit;background:#fff;border:0;box-shadow:inset 1px 1px var(--sh),inset -1px -1px var(--hi),inset 2px 2px var(--dk),inset -2px -2px var(--lt);outline:none}
.tray button{display:flex}
.tray button .mx{display:none}.tray button.muted .mx{display:inline}.tray button.muted .wv{display:none}
.vol{right:4px;bottom:28px}.vol[hidden]{display:none}
.vol-in{display:flex;flex-direction:column;align-items:center;gap:6px;padding:6px 10px 8px}
.vol input[type=range]{writing-mode:vertical-lr;direction:rtl;height:110px;width:24px;accent-color:#000080}

""".replace("/*APP*/","") + open("app.css").read()
CSS = (CSS + cursor_css()).replace("DDARROW", ARROW("down")).replace("UPARROW", ARROW("up")).replace("DOWNARROW", ARROW("down"))

SVG_MIN = '<svg viewBox="0 0 8 7"><rect x="0" y="5" width="6" height="2"/></svg>'
SVG_MAX = '<svg viewBox="0 0 8 7"><path d="M0 0h8v7H0zM1 2v4h6V2z" fill-rule="evenodd"/></svg>'
SVG_X = '<svg viewBox="0 0 8 7"><path d="M0 0h2v1h1v1h2V1h1V0h2v1H7v1H6v1H5v1h1v1h1v1h1v1H6V6H5V5H3v1H2v1H0V6h1V5h1V4h1V3H2V2H1V1H0z"/></svg>'

def img(name, alt="", cls="", sizes="(max-width:760px) 100vw, 560px", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/img/{name}-900.webp" srcset="/img/{name}-900.webp 900w, /img/{name}-1800.webp 1800w" '
            f'sizes="{sizes}" alt="{e(alt)}" {load} draggable="false">')

def win(wid, title, ic, body, x, y, w, h, hidden=True, top=False, menu=None, status=None, can_max=True, kind=None, slug=None, opened=False):
    mb = ('<div class="mb">' + "".join(f'<button data-m="{m}">{u(m)}</button>' for m in menu) + "</div>") if menu else ""
    sb = ('<div class="sb">' + "".join(f"<span>{s}</span>" for s in status) + "</div>") if status else ""
    mx = f'<button class="tbb" data-max aria-label="Maximize">{SVG_MAX}</button>' if can_max else ""
    return f"""<section class="win{'' if can_max else ' dw'}" id="{wid}"{f' data-kind="{kind}"' if kind else ''}{f' data-slug="{slug}"' if slug else ''} data-title="{e(title)}" style="width:{w}px;height:{h}px"{'' if opened else ' hidden'} aria-label="{e(title)}">
<div class="tb">{icon(ic,16)}<span class="t">{e(title)}</span><button class="tbb" data-min aria-label="Minimize">{SVG_MIN}</button>{mx}<button class="tbb x" data-close aria-label="Close">{SVG_X}</button></div>
{mb}<div class="wb">{body}</div>{sb}
</section>"""

def tv_window(p, top, x, y):
    idx = PLAYLISTS.index(p)
    photos = "".join(img(ph, PHOTO_ALT[ph], cls="ph" + (" on" if i == 0 else ""), eager=False) for i, ph in enumerate(p["reel"]))
    body = f"""<div class="tvwrap"><div class="tvbox"><div class="crt" data-ch="{idx}">{photos}<img class="tg" src="/img/tiger-white.png" alt="" width="120" height="32" draggable="false"><span class="chn">CH {idx+1}</span>
<div class="osd"><span class="nm">{e(p['name'])}</span><span class="lead"></span><span>◀ Now showing</span></div><canvas width="120" height="90"></canvas></div></div>
<div class="tvbar"><button class="btn" data-ch-prev>◀ CH</button><button class="btn" data-ch-next>CH ▶</button><span class="sp"></span><a class="btn" data-list href="/playlist/{p['slug']}/">Track List</a><button class="btn def" data-play>▶ Play</button></div></div>"""
    return win("w-tv", f"Slow Tiger TV - CH {idx+1}", "tv", body, x, y, 500, 470, top=top,
               menu=["File", "Channel", "View", "Help"], status=[f"{len(PLAYLISTS)} channels", "On air"])

def pl_window(x, y, hidden):
    rows = "".join(f'<tr class="it" data-slug="{p["slug"]}"><td><a href="/playlist/{p["slug"]}/">{icon(p["ic"],16)}{p["file"]}</a></td><td>{p["n"]} tracks</td><td>{e(p["name"])}</td></tr>' for p in PLAYLISTS)
    big = "".join(f'<a class="it" data-slug="{p["slug"]}" href="/playlist/{p["slug"]}/">{icon(p["ic"],32)}<span>{p["file"]}</span></a>' for p in PLAYLISTS)
    body = f'<div class="sunk"><table class="lv"><thead><tr><th>Name</th><th>Size</th><th>Title</th></tr></thead><tbody>{rows}</tbody></table><div class="lvi">{big}</div></div>'
    return win("w-pl", "Playlists", "folder", body, x, y, 440, 200, hidden=hidden,
               menu=["File", "Edit", "View", "Help"], status=[f"{len(PLAYLISTS)} object(s)", "Real releases only"])

def ph_window(x, y, hidden=True):
    items = "".join(f'<button type="button" class="it" data-photo="{ph}" data-cap="{e(PHOTO_CAP[ph][0])}">{img(ph, PHOTO_ALT[ph], sizes="120px")}<span>{ph.upper().replace("-", "_")[:8]}.JPG</span></button>' for ph in ALL_PHOTOS)
    body = f'<div class="sunk"><div class="thumbs">{items}</div></div><div class="viewer" hidden><div class="vbar"><button class="btn" data-v="back">Back</button><button class="btn" data-v="prev">◀ Prev</button><button class="btn" data-v="next">Next ▶</button><button class="btn" data-v="show">Slide Show</button><button class="btn" data-v="wall">Wallpaper</button></div><div class="pic"><img alt="" draggable="false"></div><div class="sb"><span class="vcap"></span><span class="vnum"></span></div></div>'
    return win("w-ph", "Photos", "camera", body, x, y, 540, 430, hidden=hidden,
               menu=["File", "Edit", "View", "Help"], status=[f"{len(ALL_PHOTOS)} object(s)", "Shot by Slow Tiger"])

ALBUM_LINKS = "<br>".join(f'<a href="/photos/{o["slug"]}/">{e(o["title"])}</a>' for o in ALBUMS)
ABOUT = f"""<div class="sunk"><div class="note">
{{H}}{BRAND} {BRAND_EN}{{/H}}
<p>제가 찍은 사진에 실제 발매된 노래를 골라 붙여요.<br>AI 음악은 안 써요.</p>
<hr>
<p>사진만 올리는 것보다 어울리는 노래랑 같이 보면 더 재밌을 것 같아서 시작했어요.</p>
<p>2012년 크리스마스 뉴욕, 영종도 노을처럼 제가 다녀온 곳에서 찍은 사진을 쓰고, 그 장면에 맞는 노래를 골라요. TV에 틀어두면 노래에 맞춰 사진이 한 장씩 넘어가요.</p>
<p class="h2">사진 모아 보기</p>
<p>{ALBUM_LINKS}</p>
<p class="h2">협업·촬영 문의</p>
<p>브랜드 협업, 촬영, 사진 사용 문의 받아요. <a href="{INQUIRY}" rel="noopener">문의 남기기</a></p>
</div></div>"""

def ab_window(x, y, hidden, h1):
    body = ABOUT.replace("{H}", "<h1>" if h1 else '<p class="h1">').replace("{/H}", "</h1>" if h1 else "</p>")
    return win("w-ab", "ABOUT.TXT - Notepad", "note", body, x, y, 400, 370, kind="note", menu=["File", "Edit", "Search", "Help"])

def guide_html(p):
    import re
    times = {t: f"{a} - {n}" for _, _, ts in p["parts"] for t, a, n in ts}
    def link(m):
        t = m.group(1); assert t in times, (p["slug"], t)
        return f'<a href="https://www.youtube.com/watch?v={p["youtube"]}&t={secs(t)}s" rel="noopener" title="{e(times[t])}">{t}</a>'
    return '<h2 class="h2">골라 듣기</h2>' + "".join(f'<h3 class="part-h">{e(q)}</h3><p>' + re.sub(r"\{([\d:]+)\}", link, e(a)) + "</p>" for q, a in GUIDE[p["slug"]])

def list_window(p, x, y):
    yt = f"https://www.youtube.com/watch?v={p['youtube']}"
    parts = ""
    for name, sub, ts in p["parts"]:
        if name:
            parts += f'<h3 class="part-h">{e(name)} — {e(sub)}</h3>'
        parts += '<ol class="tl">' + "".join(f'<li><a href="{yt}&t={secs(t)}s" rel="noopener"><span class="t">{t}</span><span>{e(s)}<br><span class="a">{e(a)}</span></span></a></li>' for t, a, s in ts) + "</ol>"
    spotify = f' · <a href="{p["spotify"]}" rel="noopener">Spotify에서 듣기</a>' if p["spotify"] else ""
    others = "".join(f'<p><a href="/playlist/{q["slug"]}/">{e(q["title"])}</a></p>' for q in PLAYLISTS if q is not p)
    albums = "".join(f'<p><a href="/photos/{o["slug"]}/">{e(o["title"])}</a></p>' for o in ALBUMS if p["slug"] in o["lists"])
    body = f"""<div class="sunk"><div class="note">
<h1>{e(p['name'])}</h1>
<p>{e(p['kind'])} {p['n']}곡 · <a href="{yt}" rel="noopener">유튜브에서 듣기</a>{spotify}</p>
<hr><p>{e(ANSWER[p['slug']])}</p><hr>{''.join('<p>' + e(s) + '</p>' for s in p['story'])}<hr>
<h2 class="h2">곡 목록 — 곡 이름을 누르면 유튜브에서 그 곡부터 나와요</h2>{parts}
<hr>{guide_html(p)}
<hr><h2 class="h2">사진 더 보기</h2>{albums}
<h2 class="h2">다른 플레이리스트</h2>{others}
<p><a href="{YT_CHANNEL}" rel="noopener">유튜브 채널 {BRAND} 보기</a></p>
</div></div>"""
    return win("w-list-" + p["slug"], f"{p['doc']} - Notepad", "note", body, x, y, 450, 480, kind="note", slug=p["slug"], opened=True, menu=["File", "Edit", "Search", "Help"])

def album_window(al, x, y):
    figs = "".join(f'<figure>{img(ph, PHOTO_ALT[ph], sizes="(max-width:760px) 100vw, 560px", eager=(i == 0))}<figcaption>{e(PHOTO_ALT[ph])}</figcaption></figure>' for i, ph in enumerate(al["photos"]))
    lists = "".join(f'<p><a href="/playlist/{q["slug"]}/">{e(q["title"])}</a></p>' for q in PLAYLISTS if q["slug"] in al["lists"])
    others = "".join(f'<p><a href="/photos/{o["slug"]}/">{e(o["title"])}</a></p>' for o in ALBUMS if o is not al)
    body = f"""<div class="sunk"><div class="note">
<h1>{e(al['name'])}</h1>
<p>{e(al['intro'])}</p>
<hr>{figs}
<hr><h2 class="h2">이 사진으로 만든 플레이리스트</h2>{lists}
<p><a href="{YT_CHANNEL}" rel="noopener">유튜브 채널 {BRAND} 보기</a></p>
<h2 class="h2">다른 사진</h2>{others}
<h2 class="h2">사진 사용 문의</h2><p><a href="{INQUIRY}" rel="noopener">문의 남기기</a></p>
</div></div>"""
    return win("w-photo-" + al["slug"], f"{al['doc']} - Notepad", "camera", body, x, y, 620, 560, kind="note", slug=al["slug"], opened=True, menu=["File", "Edit", "Search", "Help"])

def contact_window(x, y):
    body = f"""<div class="dlg">{icon('mail',32)}<div><p><b>Contact Slow Tiger</b></p><p>브랜드 협업, 촬영, 사진 사용 문의는<br>litt.ly에서 받아요. 이동할까요?</p></div></div>
<div class="dlg-b"><a class="btn def" href="{INQUIRY}" rel="noopener">OK</a><button class="btn" data-close>Cancel</button></div>"""
    return win("w-ct", "Contact", "mail", body, x, y, 360, 160, hidden=True, can_max=False)

def bin_window(x, y):
    body = '<div class="sunk"><table class="lv"><thead><tr><th>Name</th><th>Original Location</th><th>Type</th></tr></thead><tbody></tbody></table></div>'
    return win("w-bin", "Recycle Bin", "recycle", body, x, y, 380, 180, hidden=True, menu=["File", "Edit", "View", "Help"], status=["0 object(s)", ""])

SC = '<svg class="sc" viewBox="0 0 11 11" shape-rendering="crispEdges"><path fill="#fff" d="M0 0h11v11H0z"/><path d="M0 0h11v11H0zM1 1v9h9V1z" fill-rule="evenodd"/><path d="M4 2h5v5H8V6H7V5H6v1H5v1H4v2H3V6h1V5h1V4h1V3H4z"/></svg>'
ICONS = [("com", "My Computer", "computer", "System folder"), ("w-tv", "Slow Tiger TV", "tv", "플레이리스트를 채널로 볼 수 있어요."), ("w-pl", "Playlists", "folder", f"{len(PLAYLISTS)} object(s)"),
         ("w-ph", "Photos", "camera", f"{len(ALL_PHOTOS)} object(s)"), ("w-ab", "About.txt", "note", "Text Document"), ("bbs", "Guestbook", "bbs", "방명록과 신청곡"), ("doom", "DOOM", "doom", "1993 shareware"), ("w-ct", "Contact", "mail", "litt.ly/slowtiger"), ("w-bin", "Recycle Bin", "recycle", "0 object(s)")]

def desktop_icons():
    out = [f'<a class="ico" href="#{t}" data-open="{t}" data-k="{t}" data-ic="{ic}" data-d="{e(d)}">{icon(ic)}<span>{e(l)}</span></a>' for t, l, ic, d in ICONS]
    out += [f'<a class="ico" href="/playlist/{p["slug"]}/" data-slug="{p["slug"]}" data-k="{p["slug"]}" data-ic="{p["ic"]}" data-d="{e(p["name"])}, {p["n"]} songs">{icon(p["ic"])}{SC}<span>{e(p["en"])}</span></a>' for p in PLAYLISTS]
    return '<nav class="icons" aria-label="Desktop">' + "".join(out) + "</nav>"

def menus():
    return """<div class="off" id="off" hidden><div>It's now safe to turn off<br>your computer.<small>Click anywhere to restart Slow Tiger 94</small></div></div>"""

def pinfo(ph):
    from PIL import Image
    f = f"img/{ph}-1800.webp"
    return [*Image.open(f).size, os.path.getsize(f)]

def st_data(here, wall):
    return json.dumps({"home": HOME_TITLE, "here": here, "wall": wall, "vb": VB, "svgMin": SVG_MIN, "svgMax": SVG_MAX, "svgRes": SVG_RES, "svgX": SVG_X,
        "urls": {"yt": YT_CHANNEL, "ig": INSTA, "th": THREADS},
        "photos": [[ph, ph.upper().replace("-", "_")[:8] + ".JPG", PHOTO_CAP[ph][0], *pinfo(ph)] for ph in ALL_PHOTOS],
        "chans": [{"slug": q["slug"], "key": q["file"].split(".")[0].lower(), "file": q["file"], "title": f"{q['title']} | {BRAND}", "name": q["name"], "en": q["en"], "ic": q["ic"], "story": q["story"], "yt": q["youtube"], "photos": q["reel"]} for q in PLAYLISTS],
        "tracks": [[i, a, t, secs(at)] for i, q in enumerate(PLAYLISTS) for _, _, ts in q["parts"] for at, a, t in ts]}, ensure_ascii=False).replace("</", "<\\/")

HOME_TITLE = f"{BRAND} {BRAND_EN} | 직접 찍은 사진으로 만드는 플레이리스트"
SVG_RES = '<svg viewBox="0 0 8 7"><path d="M2 0h6v5H6v2H0V2h2zM3 1v1h3v2h1V1zM1 3v3h4V3z" fill-rule="evenodd"/></svg>'

JS = open("app.js").read().replace("/*AGENT*/", open("agent.js").read().replace("/*AGENTMAP*/null", open("wizard.json").read()))

ORG = {"@type": "Organization", "@id": BASE + "/#org", "name": f"{BRAND} {BRAND_EN}",
       "alternateName": [BRAND, BRAND_EN, "슬로우 타이거", "SlowTiger"], "url": BASE + "/",
       "logo": BASE + "/img/icon-512.png", "sameAs": SAME_AS,
       "description": "직접 찍은 사진에 실제 발매된 곡을 붙여 플레이리스트를 만드는 사진가의 유튜브 채널"}

SFX = "\n// Slow Tiger 94 효과음 — 파일 없이 Web Audio로 직접 합성 (원본 윈도우 사운드 미사용)\nwindow.SFX=(function(){\n var A=window.AudioContext||window.webkitAudioContext,ctx=null,master=null,verb=null,nbuf=null;\n var st={vol:0.7,mute:false};try{var sv=JSON.parse(localStorage.getItem('st94-sound')||'null');if(sv)st=sv;}catch(e){}\n function save(){try{localStorage.setItem('st94-sound',JSON.stringify(st))}catch(e){}}\n function gain(){return st.mute?0:st.vol*2}\n function init(){if(ctx||!A)return ctx;ctx=new A();master=ctx.createGain();master.gain.value=gain();master.connect(ctx.destination);\n  nbuf=ctx.createBuffer(1,ctx.sampleRate,ctx.sampleRate);var d=nbuf.getChannelData(0);for(var i=0;i<d.length;i++)d[i]=Math.random()*2-1;\n  var len=ctx.sampleRate*2.2,ir=ctx.createBuffer(2,len,ctx.sampleRate);for(var c=0;c<2;c++){var x=ir.getChannelData(c);for(var j=0;j<len;j++)x[j]=(Math.random()*2-1)*Math.pow(1-j/len,3);}\n  verb=ctx.createConvolver();verb.buffer=ir;var vg=ctx.createGain();vg.gain.value=0.35;verb.connect(vg);vg.connect(master);return ctx;}\n function ready(){return ctx&&ctx.state==='running'&&gain()>0}\n function env(g,t,a,peak,dec){g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(peak,t+a);g.gain.exponentialRampToValueAtTime(0.0001,t+a+dec);}\n function tone(f,t,a,peak,dec,type,f2,wet){var o=ctx.createOscillator(),g=ctx.createGain();o.type=type||'sine';o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+a+dec);env(g,t,a,peak,dec);o.connect(g);g.connect(master);if(wet)g.connect(verb);o.start(t);o.stop(t+a+dec+0.05);}\n function noise(t,dur,peak,ftype,f,q,f2){var n=ctx.createBufferSource(),b=ctx.createBiquadFilter(),g=ctx.createGain();n.buffer=nbuf;n.loop=true;b.type=ftype;b.frequency.setValueAtTime(f,t);if(f2)b.frequency.exponentialRampToValueAtTime(f2,t+dur);b.Q.value=q||1;env(g,t,0.002,peak,dur);n.connect(b);b.connect(g);g.connect(master);n.start(t,Math.random()*0.5);n.stop(t+dur+0.05);}\n var S={\n  click:function(){if(!ready())return;var t=ctx.currentTime;noise(t,0.012,0.35,'bandpass',3200,2);tone(180,t,0.001,0.12,0.02,'triangle');},\n  up:function(){if(!ready())return;var t=ctx.currentTime;noise(t,0.008,0.2,'bandpass',2400,2);},\n  open:function(){if(!ready())return;var t=ctx.currentTime;tone(520,t,0.004,0.12,0.09,'triangle',880);tone(1040,t+0.04,0.004,0.05,0.08,'sine',1320);S.disk(0.06);},\n  close:function(){if(!ready())return;var t=ctx.currentTime;tone(880,t,0.004,0.1,0.1,'triangle',420);},\n  min:function(){if(!ready())return;var t=ctx.currentTime;noise(t,0.16,0.12,'bandpass',2600,1.2,500);},\n  max:function(){if(!ready())return;var t=ctx.currentTime;noise(t,0.16,0.2,'bandpass',500,1.2,2600);},\n  menu:function(){if(!ready())return;var t=ctx.currentTime;tone(1250,t,0.002,0.07,0.05,'sine',1100);},\n  ding:function(){if(!ready())return;var t=ctx.currentTime;[[988,0.11],[1976,0.04],[2964,0.02]].forEach(function(p){tone(p[0],t,0.003,p[1],0.9,'sine',0,1)});},\n  ask:function(){if(!ready())return;var t=ctx.currentTime;tone(659,t,0.004,0.14,0.35,'sine',0,1);tone(988,t+0.12,0.004,0.14,0.6,'sine',0,1);},\n  disk:function(delay){if(!ready())return;var t=ctx.currentTime+(delay||0),n=3+Math.random()*5|0;for(var i=0;i<n;i++){t+=0.025+Math.random()*0.07;noise(t,0.006,0.16,'bandpass',1800+Math.random()*2400,3);}},\n  static:function(ms){if(!ready())return;var t=ctx.currentTime,d=(ms||380)/1000;noise(t,d,0.12,'highpass',900,0.7);tone(15600,t,0.005,0.015,d,'sine');noise(t+d,0.05,0.25,'lowpass',300,1);},\n  startup:function(){if(!ready())return;var t=ctx.currentTime+0.05;\n   // 슬로우타이거 시작음: 느린 아르페지오 위에 따뜻한 패드 (A Lydian, 직접 작곡)\n   [[220,0],[329.63,0.18],[415.3,0.36],[493.88,0.54],[622.25,0.78],[659.26,1.02]].forEach(function(n,i){tone(n[1]<0?0:n[0],t+n[1],0.03,0.09,1.6+0.3*(5-i),'triangle',0,1);tone(n[0]*2,t+n[1],0.02,0.025,0.9,'sine',0,1);});\n   [110,164.81,277.18].forEach(function(f){var o=ctx.createOscillator(),o2=ctx.createOscillator(),lp=ctx.createBiquadFilter(),g=ctx.createGain();o.type=o2.type='sawtooth';o.frequency.value=f;o2.frequency.value=f*1.006;lp.type='lowpass';lp.frequency.setValueAtTime(300,t);lp.frequency.linearRampToValueAtTime(1400,t+1.6);lp.frequency.linearRampToValueAtTime(500,t+3.6);g.gain.setValueAtTime(0.0001,t);g.gain.linearRampToValueAtTime(0.035,t+0.9);g.gain.linearRampToValueAtTime(0.0001,t+3.8);o.connect(lp);o2.connect(lp);lp.connect(g);g.connect(master);g.connect(verb);o.start(t);o2.start(t);o.stop(t+4);o2.stop(t+4);});},\n  shutdown:function(){if(!ready())return;var t=ctx.currentTime;[[659.26,0],[493.88,0.2],[415.3,0.4],[329.63,0.6],[220,0.85]].forEach(function(n){tone(n[0],t+n[1],0.02,0.09,1.2,'triangle',0,1)});},\n  unlock:function(){init();if(ctx&&ctx.state!=='running')ctx.resume();},\n  state:st,\n  set:function(v,m){st.vol=v;st.mute=m;save();if(master)master.gain.setTargetAtTime(gain(),ctx.currentTime,0.02);}\n };\n\n // 윈도우 95 원본 효과음 (Utopia 사운드 스킴 + 기본 소리). 불러오기 전이거나 실패하면 합성음으로 대신해요.\n var BUF={},MAP={click:'utopia-menu-command',menu:'utopia-menu-popup',open:'utopia-open',close:'utopia-close',min:'utopia-minimize',max:'utopia-maximize',restore:'utopia-restore-up',unmax:'utopia-restore-down',ask:'utopia-question',ding:'ding',chord:'chord',startup:'the-microsoft-sound',shutdown:'tada'},LV={click:2.6,menu:1.8,open:1.2,min:1.2,max:1.2,restore:1,unmax:1.2,startup:0.9,shutdown:0.9};\n function load(){if(load.done||!ctx)return;load.done=1;Object.keys(MAP).forEach(function(k){fetch('/snd/'+MAP[k]+'.wav').then(function(r){return r.arrayBuffer()}).then(function(a){return new Promise(function(ok,no){ctx.decodeAudioData(a,ok,no)})}).then(function(b){BUF[k]=b}).catch(function(){});});}\n function play(k){var b=BUF[k];if(!b)return false;var s=ctx.createBufferSource(),g=ctx.createGain();s.buffer=b;g.gain.value=(LV[k]||0.7)*0.45;s.connect(g);g.connect(master);s.start(ctx.currentTime);return true;}\n ['click','menu','open','close','min','max','ask','ding','startup','shutdown'].forEach(function(k){var f=S[k];S[k]=function(){if(!ready())return;if(play(k)){if(k==='open')S.disk(0.08);return;}f.apply(null,arguments);};});\n S.restore=function(){if(ready()&&!play('restore'))S.max();};S.unmax=function(){if(ready()&&!play('unmax'))S.min();};S.chord=function(){if(ready())play('chord');};\n S.up=function(){};S.modem=function(){if(!ready())return function(){};var g=ctx.createGain(),t=ctx.currentTime+.1,N=[];g.gain.value=.5;g.connect(master);function o(f,a,d,v,ty){var q=ctx.createOscillator(),e=ctx.createGain();q.type=ty||'sine';q.frequency.value=f;e.gain.setValueAtTime(0,a);e.gain.linearRampToValueAtTime(v,a+.008);e.gain.setValueAtTime(v,a+d-.01);e.gain.linearRampToValueAtTime(0,a+d);q.connect(e);e.connect(g);q.start(a);q.stop(a+d+.02);N.push(q)}function h(a,d,f,v,w){var n=ctx.createBufferSource(),b=ctx.createBiquadFilter(),e=ctx.createGain();n.buffer=nbuf;n.loop=true;b.type='bandpass';b.frequency.value=f;b.Q.value=w||1;e.gain.setValueAtTime(v,a);e.gain.setValueAtTime(0,a+d);n.connect(b);b.connect(e);e.connect(g);n.start(a);n.stop(a+d+.02);N.push(n)}o(350,t,.6,.09);o(440,t,.6,.09);t+=.68;[[941,1336],[697,1209],[770,1209],[697,1209],[941,1336]].forEach(function(p){o(p[0],t,.08,.12);o(p[1],t,.08,.12);t+=.13});t+=.25;o(440,t,.7,.06);o(480,t,.7,.06);t+=.95;o(2100,t,.55,.1);t+=.6;o(1200,t,.22,.08);o(2400,t,.22,.08);o(980,t+.22,.2,.08);o(1650,t+.3,.25,.09);t+=.6;h(t,.35,1800,.5,3);o(600,t+.1,.3,.05,'square');t+=.38;h(t,.9,1700,.7,.7);return function(){g.gain.setTargetAtTime(0,ctx.currentTime,.03);setTimeout(function(){N.forEach(function(n){try{n.stop()}catch(e){}})},150)}};S.sparkle=function(){if(!ready())return;var t=ctx.currentTime;for(var i=0;i<16;i++)tone(1500+Math.random()*2600,t+i*.05+Math.random()*.03,.002,.028,.22,'sine',0,1)};S.shutter=function(){if(!ready())return;var t=ctx.currentTime;noise(t,.014,.4,'bandpass',3600,1.5);noise(t+.075,.022,.3,'bandpass',2200,1.5)};S.live=function(){return !!ctx&&ctx.state==='running'};S.has=function(k){return !!BUF[k]};\n var u0=S.unlock;S.unlock=function(){u0();load();};\n document.addEventListener('visibilitychange',function(){if(!ctx)return;if(document.hidden)ctx.suspend();else ctx.resume();});\n return S;})();\n"
HOOKS = ""
BOOT_JS = open("boot.js").read()

def page(path, title, desc, og, ld, wall, windows, noindex=False, here=None):
    url = BASE + path
    head_link = '<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'
    verify = "".join(f'\n<meta name="{k}" content="{e(v)}">' for k, v in VERIFY.items() if v)
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{head_link}{verify}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND} {BRAND_EN}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/img/{og}-og.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(PHOTO_ALT[og])}">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#008080">
<link rel="icon" href="/img/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/galmuri11.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/img/{wall}-1800.webp" as="image" fetchpriority="high">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body{'' if here else ' class="booting"'}>
{sheet()}
<div class="boot" id="boot"{' hidden' if here else ''}><div class="post"><img src="/img/tiger-white.png" alt="" width="120" height="32"><span></span><em>Press any key or click to skip</em></div><div class="boot-in"><img src="/img/tiger-white.png" alt="" width="240" height="64"><p class="bt"><b>Slow Tiger</b> 94</p><p class="bs">Photos &amp; music, slowly.</p><div class="bar"><i></i></div><p class="bc">Starting Slow Tiger 94...</p></div></div>
<div class="menu vol" id="vol" hidden role="dialog" aria-label="Volume"><div class="vol-in"><p>Volume</p><input type="range" min="0" max="100" orient="vertical" aria-label="Volume level"><label><input type="checkbox"> <u>M</u>ute</label></div></div>
<main class="desk" style="background-image:url(/img/{wall}-1800.webp)">
{desktop_icons()}
{windows}
</main>
<footer class="task">
<button class="btn start" data-tip="Click here to begin" aria-haspopup="menu" aria-expanded="false"><img src="/img/tiger-start.png" alt="" width="36" height="10" draggable="false">Start</button>
<div class="tabs"></div>
<div class="tray"><button id="vol-btn" data-tip="Volume" aria-label="Volume" aria-controls="vol"><svg viewBox="0 0 16 16" shape-rendering="crispEdges"><path fill="#000" d="M2 6h3l4-4h1v12H9l-4-4H2z"/><path fill="#c0c0c0" d="M3 7h2v2H3z"/><path class="wv" fill="#000" d="M11 5h1v1h1v4h-1v1h-1v-1h1V6h-1zM13 3h1v1h1v8h-1v1h-1v-1h1V4h-1z"/><path class="mx" fill="#f00" d="M11 5h1v1h1v1h1V6h1v1h-1v1h1v1h-1v1h-1V9h-1v1h-1V9h1V8h-1z"/></svg></button><a href="{YT_CHANNEL}" rel="noopener" aria-label="YouTube" data-tip="YouTube @SlowTigerPhoto">{icon('globe',16)}</a><span id="clock"></span></div>
</footer>
{menus()}
<script type="application/json" id="st-data">{st_data(here, wall)}</script>
<script>{SFX}{JS}{BOOT_JS}</script>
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
    windows = (tv_window(p0, True, 100, 20) + pl_window(0, 0, True) + ab_window(0, 0, True, True)
               + ph_window(150, 40) + contact_window(260, 160) + bin_window(220, 120))
    ld = {"@context": "https://schema.org", "@graph": [ORG,
          {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": f"{BRAND} {BRAND_EN}", "alternateName": ORG["alternateName"], "inLanguage": "ko-KR", "publisher": {"@id": BASE + "/#org"}},
          {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{BASE}/playlist/{p['slug']}/", "name": p["title"]} for i, p in enumerate(PLAYLISTS)]}]}
    write("/", page("/", f"{BRAND} {BRAND_EN} | 직접 찍은 사진으로 만드는 플레이리스트",
                    "슬로우타이거(Slow Tiger)는 직접 찍은 사진에 실제 발매된 노래만 골라 붙이는 사진가의 플레이리스트 유튜브 채널이에요. 크리스마스에 듣기 좋은 노래, 맥 밀러와 프랭크 오션 노래 추천, 노을 볼 때 듣기 좋은 노래를 모았어요.",
                    p0["hero"], ld, p0["hero"], windows))

def build_playlist(p):
    path = f"/playlist/{p['slug']}/"
    yt = f"https://www.youtube.com/watch?v={p['youtube']}"
    windows = (tv_window(p, False, 100, 20) + list_window(p, 0, 0) + pl_window(130, 60, hidden=True) + common_hidden(False))
    ld = {"@context": "https://schema.org", "@graph": [ORG,
          {"@type": "MusicPlaylist", "@id": BASE + path + "#playlist", "name": p["title"], "url": BASE + path, "description": p["desc"], "numTracks": p["n"], "genre": GENRE[p["slug"]], "inLanguage": "ko-KR",
           "image": f"{BASE}/img/{p['hero']}-1800.webp", "creator": {"@id": BASE + "/#org"}, "sameAs": [yt] + ([p["spotify"]] if p["spotify"] else []),
           "track": [{"@type": "MusicRecording", "name": s, "byArtist": {"@type": "MusicGroup", "name": a}, **({"inAlbum": {"@type": "MusicAlbum", "name": ALBUM[s]}} if s in ALBUM else {})} for _, _, ts in p["parts"] for _, a, s in ts]},
          {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": BRAND, "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": p["kind"], "item": BASE + path}]}]}
    write(path, page(path, f"{p['title']} | {BRAND}", p["desc"], p["hero"], ld, p["hero"], windows, here=p["slug"]))

def build_album(al):
    path = f"/photos/{al['slug']}/"
    ph0 = al["photos"][0]
    windows = album_window(al, 120, 10) + tv_window(next(p for p in PLAYLISTS if p["slug"] == al["lists"][0]), False, 100, 20) + pl_window(130, 60, hidden=True) + common_hidden(False)
    ld = {"@context": "https://schema.org", "@graph": [ORG,
          {"@type": "ImageGallery", "@id": BASE + path + "#gallery", "name": al["title"], "url": BASE + path, "description": al["desc"], "inLanguage": "ko-KR", "creator": {"@id": BASE + "/#org"},
           "image": [{"@type": "ImageObject", "contentUrl": f"{BASE}/img/{ph}-1800.webp", "name": PHOTO_ALT[ph], "caption": PHOTO_ALT[ph], "creator": {"@type": "Organization", "name": f"{BRAND} {BRAND_EN}"}, "creditText": f"{BRAND} {BRAND_EN}", "copyrightNotice": f"{BRAND} {BRAND_EN}", "acquireLicensePage": INQUIRY} for ph in al["photos"]]},
          {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": BRAND, "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": al["name"], "item": BASE + path}]}]}
    write(path, page(path, f"{al['title']} | {BRAND}", al["desc"], ph0, ld, ph0, windows, here=al["slug"]))

def build_meta():
    pages = [("/", ALL_PHOTOS)] + [(f"/playlist/{p['slug']}/", p["reel"]) for p in PLAYLISTS] + [(f"/photos/{o['slug']}/", o["photos"]) for o in ALBUMS]
    rows = "".join(f"<url><loc>{BASE}{x}</loc><lastmod>{UPDATED}</lastmod>" + "".join(f"<image:image><image:loc>{BASE}/img/{ph}-1800.webp</image:loc></image:image>" for ph in phs) + "</url>\n" for x, phs in pages)
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + rows + "</urlset>\n")
    open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w").write(INDEXNOW_KEY)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    import re
    L = [f"# {BRAND} {BRAND_EN}", "", "> 직접 찍은 사진에 실제 발매된 노래를 골라 붙이는 사진가의 유튜브 플레이리스트 채널. AI 음악은 쓰지 않아요.", "", f"- 유튜브: {YT_CHANNEL}", f"- 인스타그램: {INSTA}", f"- 문의: {INQUIRY}", ""]
    for p in PLAYLISTS:
        L += [f"## {p['title']}", "", f"{BASE}/playlist/{p['slug']}/", "", ANSWER[p["slug"]], "", *p["story"], ""]
        L += [f"- {q}: " + re.sub(r"\{([\d:]+)\}", r"\1", a) for q, a in GUIDE[p["slug"]]] + [""]
        L += [f"{t} {a} - {n}" for _, _, ts in p["parts"] for t, a, n in ts] + [""]
    for o in ALBUMS:
        L += [f"## {o['title']}", "", f"{BASE}/photos/{o['slug']}/", "", o["intro"], ""] + [f"- {PHOTO_ALT[ph]}: {BASE}/img/{ph}-1800.webp" for ph in o["photos"]] + [""]
    open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(L))
    err = win("w-err", "Error", "note", f'<div class="dlg">{icon("note",32)}<div><p><b>File not found</b></p><p>없는 페이지예요. 주소를 다시 확인해 주세요.</p></div></div><div class="dlg-b"><a class="btn def" href="/">OK</a></div>', 160, 120, 360, 150, top=True, can_max=False)
    open(os.path.join(OUT, "404.html"), "w").write(page("/404", f"File not found | {BRAND}", BRAND, PLAYLISTS[2]["hero"], {"@context": "https://schema.org", **ORG}, PLAYLISTS[2]["hero"], err + tv_window(PLAYLISTS[0], False, 0, 0) + pl_window(0, 0, True) + common_hidden(False), noindex=True))
    open(os.path.join(OUT, "vercel.json"), "w").write(json.dumps({"trailingSlash": True, "headers": [
        {"source": "/(img|fonts|snd|doom)/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]}]}, indent=2))

def build_og():  # 카카오톡·네이버 공유 미리보기용 1200x630 JPG
    from PIL import Image, ImageOps
    for p in PLAYLISTS:
        im = Image.open(f"img/{p['hero']}-1800.webp").convert("RGB")
        ImageOps.fit(im, (1200, 630)).save(os.path.join(OUT, "img", p["hero"] + "-og.jpg"), quality=86)

KS = "".join(bytes([a, b]).decode("euc-kr") for a in range(0xB0, 0xC9) for b in range(0xA1, 0xFF)) + "─│┌┐└┘├┤═♪★☆■▶◀"

def subset_fonts():
    from fontTools import subset
    text = ""
    for root, _, files in os.walk(OUT):
        for f in files:
            if f.endswith(".html"):
                text += open(os.path.join(root, f)).read()
    text += "".join(chr(c) for c in range(32, 127)) + "◀▶×…—·"
    for src, dst in [("fonts/Galmuri11.woff2", "galmuri11.woff2"), ("fonts/Galmuri11-Bold.woff2", "galmuri11-bold.woff2"), ("fonts/GalmuriMono11.woff2", "galmurimono11.woff2")]:
        opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["*"]
        t2 = text + (KS if "Mono" in src else ""); font = subset.load_font(src, opts); s = subset.Subsetter(opts); s.populate(text=t2); s.subset(font)
        subset.save_font(font, os.path.join(OUT, "fonts", dst), opts)

if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "fonts"))
    shutil.copytree("img", os.path.join(OUT, "img"))
    shutil.copytree("snd", os.path.join(OUT, "snd"))
    shutil.copytree("doom", os.path.join(OUT, "doom"))
    shutil.copytree("api", os.path.join(OUT, "api"))
    shutil.copy("package.json", OUT)
    build_home()
    for p in PLAYLISTS:
        build_playlist(p)
    for al in ALBUMS:
        build_album(al)
    build_meta()
    build_og()
    subset_fonts()
    for junk in ["slow-tiger-noback-orange.png", "tiger-256.png", "mac-title-900.webp", "mac-title-1800.webp"]:
        fp = os.path.join(OUT, "img", junk)
        if os.path.exists(fp):
            os.remove(fp)
    # 글꼴·그림은 1년 캐시라서, 글자가 바뀌면 주소도 바뀌게 내용 해시를 붙여요
    import hashlib, re
    ver = lambda m: m.group(0) + "?v=" + hashlib.md5(open(OUT + m.group(0), "rb").read()).hexdigest()[:8]
    for root, _, files in os.walk(OUT):
        for f in files:
            if f.endswith(".html"):
                fp = os.path.join(root, f); t = open(fp).read(); open(fp, "w").write(re.sub(r"/fonts/[a-z0-9-]+\.woff2|/img/wizard-1\.png", ver, t))
    print("built", BASE)
