#!/usr/bin/env python3
"""슬로우타이거 홈페이지 v3 — 'Slow Tiger 94' 데스크톱. python3 site3.py [BASE_URL]"""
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
    "christmas-2012-new-york": {"short": "크리스마스", "file": "2012_뉴욕_크리스마스", "where": "New York City, 2012"},
    "mac-miller-frank-ocean": {"short": "맥 밀러 & 프랭크 오션", "file": "mac_miller_frank_ocean", "where": "New York City"},
    "sunset-soul-dream-pop": {"short": "노을", "file": "해가_진_뒤에도_조금_더", "where": "Yeongjongdo, Incheon"},
}
for p in PLAYLISTS:
    p.update(EXTRA[p["slug"]])
    p["n"] = sum(len(ts) for _, _, ts in p["parts"])
    p["reel"] = [p["hero"]] + p["photos"]

PHOTO_CAP = {}
for p in PLAYLISTS:
    for ph in p["reel"]:
        PHOTO_CAP.setdefault(ph, (p["where"], p["name"]))

e = html.escape

CSS = r"""
@font-face{font-family:Galmuri;src:url(/fonts/galmuri11.woff2) format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:Galmuri;src:url(/fonts/galmuri11-bold.woff2) format('woff2');font-weight:700;font-display:swap}
:root{--face:#c3c3c3;--hi:#ffffff;--lo:#808080;--dk:#0a0a0a;--lt:#dfdfdf;--title:#ef4509;--title2:#f6a04d;--sel:#1f3f8f;--desk:#2b3a3a}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{font:12px/1.6 Galmuri,"Apple SD Gothic Neo",sans-serif;color:#000;background:var(--desk);-webkit-font-smoothing:none;font-smooth:never;word-break:keep-all;overflow-wrap:break-word}
a{color:inherit}
img{display:block;max-width:100%}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
:focus-visible{outline:1px dotted #000;outline-offset:-4px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
/* 바탕화면 */
.desk{position:fixed;inset:0 0 34px 0;overflow:hidden}
.wall{position:absolute;inset:0;background:#2b3a3a center/cover no-repeat;transition:background-image .2s}
.wall::after{content:"";position:absolute;inset:0;background:rgba(10,14,14,.38)}
.icons{position:absolute;top:14px;left:10px;display:grid;grid-auto-flow:row;gap:6px;z-index:1}
.ico{display:flex;flex-direction:column;align-items:center;gap:4px;width:84px;padding:4px 2px;color:#fff;text-decoration:none;text-align:center;line-height:1.3;text-shadow:1px 1px 0 #000}
.ico svg{width:34px;height:auto;filter:drop-shadow(1px 1px 0 rgba(0,0,0,.5))}
.ico span{padding:0 2px}
.ico:hover span,.ico:focus-visible span{background:var(--sel);text-shadow:none}
.ico:focus-visible{outline:none}
.mark{position:absolute;right:18px;bottom:14px;z-index:1;color:#fff;text-align:right;text-shadow:1px 1px 0 #000;line-height:1.4;pointer-events:none}
.mark b{display:block;font-size:24px;letter-spacing:-.5px}
/* 창 */
.win{position:absolute;background:var(--face);padding:3px;box-shadow:inset -1px -1px var(--dk),inset 1px 1px var(--lt),inset -2px -2px var(--lo),inset 2px 2px var(--hi),4px 6px 0 rgba(0,0,0,.25);display:flex;flex-direction:column;max-width:calc(100vw - 20px)}
.win[hidden]{display:none}
.tb{display:flex;align-items:center;gap:6px;height:22px;padding:0 3px 0 5px;background:linear-gradient(90deg,var(--title),var(--title2));color:#fff;font-weight:700;user-select:none;cursor:default;flex:none}
.win:not(.top) .tb{background:linear-gradient(90deg,#808080,#b5b5b5);color:#dcdcdc}
.tb .t{flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tb svg{width:16px;height:auto;flex:none}
.tbb{display:grid;place-items:center;width:18px;height:16px;background:var(--face);color:#000;font-weight:700;line-height:1;box-shadow:inset -1px -1px var(--dk),inset 1px 1px var(--hi),inset -2px -2px var(--lo),inset 2px 2px var(--lt)}
.tbb:active{box-shadow:inset 1px 1px var(--dk),inset -1px -1px var(--hi),inset 2px 2px var(--lo)}
.menu{display:flex;gap:14px;padding:3px 6px;flex:none}
.menu a{text-decoration:none}
.menu a:hover{background:var(--sel);color:#fff}
.body{flex:1;min-height:0;overflow:auto}
.sunk{background:#fff;box-shadow:inset 1px 1px var(--lo),inset -1px -1px var(--hi),inset 2px 2px var(--dk),inset -2px -2px var(--lt);padding:12px 14px}
.status{display:flex;gap:3px;margin-top:3px;flex:none}
.status span{flex:1;padding:1px 6px;box-shadow:inset 1px 1px var(--lo),inset -1px -1px var(--hi);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-width:74px;height:24px;padding:0 12px;background:var(--face);color:#000;text-decoration:none;box-shadow:inset -1px -1px var(--dk),inset 1px 1px var(--hi),inset -2px -2px var(--lo),inset 2px 2px var(--lt)}
.btn:active,.btn[aria-pressed=true]{box-shadow:inset 1px 1px var(--dk),inset -1px -1px var(--hi),inset 2px 2px var(--lo),inset -2px -2px var(--lt);padding-top:2px}
.btn.def{outline:1px solid #000;outline-offset:-1px}
/* TV */
.tv{background:#2a2622;padding:12px;box-shadow:inset 1px 1px var(--lo),inset -1px -1px var(--hi),inset 2px 2px var(--dk)}
.crt{position:relative;aspect-ratio:4/3;border-radius:6%/8%;overflow:hidden;background:#000;box-shadow:0 0 0 3px #111,0 0 22px rgba(0,0,0,.6) inset}
.crt img.ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity 1.6s ease}
.crt img.ph.on{opacity:1}
.crt .tg{position:absolute;left:50%;top:6%;width:16%;transform:translateX(-50%);opacity:.9;z-index:2}
.crt::before{content:"";position:absolute;inset:0;z-index:3;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 1px,transparent 1px 3px)}
.crt::after{content:"";position:absolute;inset:0;z-index:3;pointer-events:none;border-radius:inherit;box-shadow:inset 0 0 60px rgba(0,0,0,.75),inset 0 0 8px rgba(0,0,0,.9);background:radial-gradient(ellipse at 30% 20%,rgba(255,255,255,.08),transparent 55%)}
.crt canvas{position:absolute;inset:0;width:100%;height:100%;z-index:4;opacity:0;pointer-events:none}
.crt canvas.on{opacity:1}
.crt .osd{position:absolute;left:5%;right:5%;bottom:5%;z-index:2;display:flex;align-items:baseline;gap:8px;color:#fff;text-shadow:1px 1px 0 #000;font-size:12px}
.crt .osd .lead{flex:1;border-bottom:2px dotted rgba(255,255,255,.55);transform:translateY(-4px)}
.crt .chn{position:absolute;right:5%;top:5%;z-index:2;color:#7CFF6B;font-size:24px;font-weight:700;text-shadow:2px 2px 0 #000;letter-spacing:1px}
.crt iframe{position:absolute;inset:0;width:100%;height:100%;border:0;z-index:5}
.tvbar{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:8px}
.tvbar .sp{flex:1}
.led{display:inline-block;width:8px;height:8px;background:#ef4509;box-shadow:0 0 6px #ef4509;margin-right:4px}
/* 목록 보기(폴더) */
table.files{width:100%;border-collapse:collapse;background:#fff}
.files th{text-align:left;font-weight:400;padding:1px 8px;background:var(--face);box-shadow:inset -1px -1px var(--lo),inset 1px 1px var(--hi);white-space:nowrap}
.files td{padding:3px 8px;white-space:nowrap}
.files td:first-child{white-space:normal}
.files a{display:flex;align-items:center;gap:6px;text-decoration:none}
.files a svg{width:16px;flex:none}
.files tr:hover td{background:var(--sel);color:#fff}
/* 사진첩 */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:12px 8px;background:#fff;padding:10px}
.grid button{display:flex;flex-direction:column;align-items:center;gap:4px;text-align:center}
.grid img{width:100%;aspect-ratio:4/3;object-fit:cover;border:1px solid #000}
.grid button:hover span,.grid button:focus-visible span{background:var(--sel);color:#fff}
.viewer{background:#000;display:grid;place-items:center}
.viewer img{max-height:56vh;width:auto}
.viewer p{color:#ddd;padding:8px 10px;width:100%;background:#111}
/* 문서(메모장) */
.doc{font-size:12px;line-height:1.75;max-width:62ch}
.doc h1,.doc h2{font-size:24px;font-weight:700;line-height:1.3;letter-spacing:-.5px}
.doc h2.s{font-size:12px;margin-top:20px}
.doc p+p{margin-top:10px}
.doc .lede{margin-top:8px}
.doc .rule{border:0;border-top:1px dashed #808080;margin:16px 0}
ol.tl{list-style:none}
ol.tl a{display:flex;gap:10px;align-items:baseline;padding:3px 4px;text-decoration:none}
ol.tl a:hover,ol.tl a:focus-visible{background:var(--sel);color:#fff;outline:none}
ol.tl .t{width:52px;flex:none;color:#666}
ol.tl a:hover .t{color:#cfd8ff}
ol.tl .a{color:#555}
ol.tl a:hover .a{color:#cfd8ff}
.part-h{margin-top:16px;padding:2px 4px;background:#eee;font-weight:700}
/* 작업 표시줄 */
.task{position:fixed;left:0;right:0;bottom:0;height:34px;z-index:900;background:var(--face);box-shadow:inset 0 1px var(--lt),inset 0 2px var(--hi);display:flex;align-items:center;gap:4px;padding:3px 4px}
.start{font-weight:700;height:26px;padding:0 8px 0 6px}
.start img{width:44px}
.tabs{flex:1;display:flex;gap:3px;min-width:0;overflow:hidden}
.tabs .btn{justify-content:flex-start;min-width:0;width:170px;flex:0 1 auto;overflow:hidden;white-space:nowrap}
.tabs .btn svg{width:16px;flex:none}
.tabs .btn span{overflow:hidden;text-overflow:ellipsis}
.tray{margin-left:auto;height:26px;display:flex;align-items:center;gap:8px;padding:0 10px;box-shadow:inset 1px 1px var(--lo),inset -1px -1px var(--hi)}
.tray a{display:flex}
.tray svg{width:16px}
.startmenu{position:fixed;left:4px;bottom:34px;z-index:950;display:flex;background:var(--face);padding:3px;box-shadow:inset -1px -1px var(--dk),inset 1px 1px var(--lt),inset -2px -2px var(--lo),inset 2px 2px var(--hi)}
.startmenu[hidden]{display:none}
.startmenu .side{width:26px;background:linear-gradient(0deg,var(--title),#7a2204);color:#fff;font-weight:700;writing-mode:vertical-rl;transform:rotate(180deg);padding:8px 0;text-align:right;font-size:14px}
.startmenu ul{list-style:none;min-width:210px}
.startmenu a,.startmenu button{display:flex;align-items:center;gap:10px;width:100%;padding:6px 14px 6px 8px;text-decoration:none;text-align:left}
.startmenu a:hover,.startmenu button:hover,.startmenu a:focus-visible,.startmenu button:focus-visible{background:var(--sel);color:#fff;outline:none}
.startmenu svg{width:24px}
.startmenu hr{border:0;border-top:1px solid var(--lo);border-bottom:1px solid var(--hi);margin:3px 2px}
/* 모바일: 창을 위에서 아래로 쌓는다 */
@media (max-width:900px){
 .desk{position:relative;inset:auto;min-height:100vh;padding:12px 10px 60px;overflow:visible}
 .wall{position:fixed}
 .icons{position:relative;top:0;left:0;grid-auto-flow:column;grid-template-rows:auto;overflow-x:auto;justify-content:start;margin-bottom:14px}
 .ico{width:76px}
 .win{position:relative!important;left:auto!important;top:auto!important;width:100%!important;height:auto!important;max-width:none;margin-bottom:14px}
 .win .body{max-height:none!important}
 .mark{display:none}
 .tabs{display:none}
 .tb{cursor:default}
}
@media (prefers-reduced-motion:reduce){.crt img.ph{transition:none}}
"""

def img(name, alt="", cls="", sizes="(max-width:900px) 100vw, 560px", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/img/{name}-900.webp" srcset="/img/{name}-900.webp 900w, /img/{name}-1800.webp 1800w" '
            f'sizes="{sizes}" alt="{e(alt)}" {load}>')

def win(wid, title, ic, body, x, y, w, h=None, hidden=False, top=False, menu="", status=""):
    hs = f"height:{h}px;" if h else ""
    return f"""<section class="win{' top' if top else ''}" id="{wid}" data-title="{e(title)}" data-icon="{ic}" style="left:{x}px;top:{y}px;width:{w}px;{hs}"{' hidden' if hidden else ''} aria-label="{e(title)}">
<div class="tb">{icon(ic,16)}<span class="t">{e(title)}</span><button class="tbb" data-min aria-label="최소화">_</button><button class="tbb" data-close aria-label="닫기">×</button></div>
{('<nav class="menu">' + menu + '</nav>') if menu else ''}
<div class="body">{body}</div>
{('<div class="status">' + status + '</div>') if status else ''}
</section>"""

ICONS = [  # (id, label, icon, target window or href)
    ("tv", "Slow Tiger TV", "tv", "#w-tv"),
    ("pl", "플레이리스트", "folder", "#w-pl"),
    ("ph", "사진첩", "camera", "#w-ph"),
    ("ab", "소개.txt", "note", "#w-ab"),
    ("ml", "문의하기", "mail", INQUIRY),
    ("yt", "YouTube", "globe", YT_CHANNEL),
]

def tv_window(p, top=True, x=150, y=40):
    chans = json.dumps([{"slug": q["slug"], "name": q["name"], "short": q["short"], "yt": q["youtube"],
                         "photos": q["reel"]} for q in PLAYLISTS], ensure_ascii=False)
    idx = PLAYLISTS.index(p)
    photos = "".join(img(ph, "" if i else f"{p['name']} — 슬로우타이거가 직접 찍은 사진", cls="ph" + (" on" if i == 0 else ""), eager=(i == 0))
                     for i, ph in enumerate(p["reel"]))
    body = f"""<div class="tv">
<div class="crt" data-ch="{idx}">{photos}<img class="tg" src="/img/tiger-white.png" alt="" width="120" height="32"><span class="chn">CH {idx+1}</span>
<div class="osd"><span class="nm">{e(p['name'])}</span><span class="lead"></span><span>◀ Now playing</span></div><canvas width="160" height="120"></canvas></div>
</div>
<div class="tvbar"><button class="btn" data-ch-prev aria-label="이전 채널">◀ CH</button><button class="btn" data-ch-next aria-label="다음 채널">CH ▶</button><span class="sp"></span><a class="btn" data-list href="/playlist/{p['slug']}/">곡 목록</a><button class="btn def" data-play>▶ 영상 재생</button></div>
<script type="application/json" id="chans">{chans}</script>"""
    return win("w-tv", f"Slow Tiger TV - CH {idx+1} {p['short']}", "tv", body, x, y, 520, top=top,
               status=f'<span><i class="led"></i>방송 중</span><span>{len(PLAYLISTS)}개 채널</span>')

def pl_window(x, y, w=430, top=False, hidden=False):
    rows = "".join(f'<tr><td><a href="/playlist/{p["slug"]}/">{icon("disk",16)}{e(p["file"])}.pls</a></td><td>{p["n"]}곡</td><td>{e(p["kind"])}</td></tr>' for p in PLAYLISTS)
    body = f'<table class="files"><thead><tr><th>이름</th><th>곡 수</th><th>종류</th></tr></thead><tbody>{rows}</tbody></table>'
    return win("w-pl", "플레이리스트", "folder", body, x, y, w, top=top, hidden=hidden,
               status=f"<span>개체 {len(PLAYLISTS)}개</span><span>전부 실제 발매곡</span>")

def ph_window(x, y, w=520, h=None, hidden=True):
    allp = []
    for p in PLAYLISTS:
        for ph in p["reel"]:
            if ph not in allp:
                allp.append(ph)
    items = "".join(f'<button type="button" data-photo="{ph}" data-cap="{e(PHOTO_CAP[ph][0])}">{img(ph, PHOTO_CAP[ph][1] + " 플레이리스트에 쓴 사진, " + PHOTO_CAP[ph][0], sizes="140px")}<span>{ph}.jpg</span></button>' for ph in allp)
    body = f'<div class="grid">{items}</div><div class="viewer" hidden><img alt=""><p></p></div>'
    return win("w-ph", "사진첩 - 직접 찍은 사진", "camera", body, x, y, w, h=h, hidden=hidden,
               menu='<a href="#" data-back>목록으로</a>', status=f"<span>사진 {len(allp)}장</span><span>Sony A7C · AI 이미지 없음</span>")

ABOUT_BODY = f"""<div class="sunk doc">
<h1>{BRAND} {BRAND_EN}</h1>
<p class="lede">직접 찍은 사진에 실제 발매된 곡만 붙여서 플레이리스트를 만들어요. AI 음악은 쓰지 않아요.</p>
<hr class="rule">
<p>사진만 올리는 것보다 어울리는 음악을 같이 틀면 더 재미있게 볼 수 있을 것 같아서 시작했어요.</p>
<p>2012년 크리스마스의 뉴욕, 영종도의 노을처럼 직접 다녀온 곳의 사진을 고르고, 그 장면에 맞는 곡을 실제 발매된 음악 안에서 골라요. 티비나 매장에 틀어두면 사진이 음악에 맞춰 한 장씩 바뀌어요.</p>
<h2 class="s">협업·촬영 문의</h2>
<p>브랜드 협업, 사진 촬영, 사진 사용 문의를 받아요. <a href="{INQUIRY}" rel="noopener">문의 남기기</a></p>
</div>"""

def ab_window(x, y, w=360, top=False, hidden=False, h1=True):
    body = ABOUT_BODY if h1 else ABOUT_BODY.replace("<h1>", '<p style="font-size:24px;font-weight:700;line-height:1.3">').replace("</h1>", "</p>")
    return win("w-ab", "소개.txt - 메모장", "note", body, x, y, w, top=top, hidden=hidden,
               menu='<a href="#">파일</a><a href="#">편집</a><a href="#">도움말</a>')

def list_window(p, x, y, w=440, h=560):
    yt = f"https://www.youtube.com/watch?v={p['youtube']}"
    parts = ""
    for name, sub, ts in p["parts"]:
        if name:
            parts += f'<div class="part-h">{e(name)} — {e(sub)}</div>'
        parts += '<ol class="tl">' + "".join(
            f'<li><a href="{yt}&t={secs(t)}s" rel="noopener"><span class="t">{t}</span><span><span>{e(s)}</span><br><span class="a">{e(a)}</span></span></a></li>'
            for t, a, s in ts) + "</ol>"
    spotify = f' <a href="{p["spotify"]}" rel="noopener">Spotify에서 듣기</a>' if p["spotify"] else ""
    body = f"""<div class="sunk doc">
<h1>{e(p['name'])}</h1>
<p class="lede">{e(p['kind'])}, {p['n']}곡. <a href="{yt}" rel="noopener">유튜브에서 듣기</a>{spotify}</p>
<hr class="rule">
{''.join('<p>' + e(s) + '</p>' for s in p['story'])}
<hr class="rule">
<h2 class="s">곡 목록 (곡 이름을 누르면 유튜브에서 그 곡부터 재생돼요)</h2>
{parts}
</div>"""
    return win("w-list", f"{p['file']}.txt - 메모장", "note", body, x, y, w, h=h, top=True,
               menu='<a href="#">파일</a><a href="#">편집</a><a href="#">도움말</a>')

def desktop_icons():
    out = []
    for iid, label, ic, target in ICONS:
        if target.startswith("#"):
            out.append(f'<a class="ico" href="{target}" data-open="{target[1:]}">{icon(ic)}<span>{e(label)}</span></a>')
        else:
            out.append(f'<a class="ico" href="{target}" rel="noopener">{icon(ic)}<span>{e(label)}</span></a>')
    return '<nav class="icons" aria-label="바탕화면">' + "".join(out) + "</nav>"

def startmenu():
    items = "".join(f'<li><a href="/playlist/{p["slug"]}/">{icon("disk",24)}{e(p["name"])}</a></li>' for p in PLAYLISTS)
    return f"""<div class="startmenu" id="startmenu" hidden><div class="side">Slow Tiger 94</div><ul>
<li><a href="#w-tv" data-open="w-tv">{icon("tv",24)}Slow Tiger TV</a></li>{items}
<li><a href="#w-ph" data-open="w-ph">{icon("camera",24)}사진첩</a></li>
<li><a href="#w-ab" data-open="w-ab">{icon("note",24)}소개</a></li><li><hr></li>
<li><a href="{YT_CHANNEL}" rel="noopener">{icon("globe",24)}YouTube 채널</a></li>
<li><a href="{INSTA}" rel="noopener">{icon("camera",24)}Instagram</a></li>
<li><a href="{THREADS}" rel="noopener">{icon("note",24)}Threads</a></li>
<li><a href="{INQUIRY}" rel="noopener">{icon("mail",24)}협업·촬영 문의</a></li>
</ul></div>"""

JS = r"""
(function(){
var Z=10,mobile=matchMedia('(max-width:900px)'),still=matchMedia('(prefers-reduced-motion: reduce)').matches;
var wins=[].slice.call(document.querySelectorAll('.win')),tabs=document.querySelector('.tabs');
function focus(w){wins.forEach(function(x){x.classList.toggle('top',x===w)});w.style.zIndex=++Z;draw();}
function open(id){var w=document.getElementById(id);if(!w)return;w.hidden=false;w.dataset.min='';focus(w);if(mobile.matches)w.scrollIntoView({behavior:'smooth',block:'start'});}
function draw(){if(!tabs)return;tabs.innerHTML='';wins.forEach(function(w){if(w.hidden&&!w.dataset.min)return;
 var b=document.createElement('button');b.className='btn';b.setAttribute('aria-pressed',w.classList.contains('top')&&!w.hidden);
 b.innerHTML=w.querySelector('.tb svg').outerHTML+'<span>'+w.dataset.title+'</span>';
 b.onclick=function(){if(w.hidden){w.hidden=false;w.dataset.min='';focus(w);}else if(w.classList.contains('top')){w.hidden=true;w.dataset.min='1';w.classList.remove('top');draw();}else focus(w);};tabs.appendChild(b);});}
wins.forEach(function(w){
 w.addEventListener('pointerdown',function(){focus(w)});
 w.querySelector('[data-close]').onclick=function(ev){ev.stopPropagation();w.hidden=true;w.dataset.min='';var f=w.querySelector('iframe');if(f)f.remove();draw();};
 w.querySelector('[data-min]').onclick=function(ev){ev.stopPropagation();w.hidden=true;w.dataset.min='1';w.classList.remove('top');draw();};
 var tb=w.querySelector('.tb');
 tb.addEventListener('pointerdown',function(ev){if(mobile.matches||ev.target.closest('button'))return;
  var sx=ev.clientX-w.offsetLeft,sy=ev.clientY-w.offsetTop;tb.setPointerCapture(ev.pointerId);
  function mv(e){w.style.left=Math.max(-w.offsetWidth+80,Math.min(innerWidth-80,e.clientX-sx))+'px';w.style.top=Math.max(0,Math.min(innerHeight-70,e.clientY-sy))+'px';}
  function up(){tb.removeEventListener('pointermove',mv);tb.removeEventListener('pointerup',up);}
  tb.addEventListener('pointermove',mv);tb.addEventListener('pointerup',up);});
});
document.querySelectorAll('[data-open]').forEach(function(a){a.addEventListener('click',function(ev){ev.preventDefault();menu(false);open(a.dataset.open);});});
document.querySelectorAll('.menu a[href="#"]').forEach(function(a){a.addEventListener('click',function(ev){ev.preventDefault()})});
// 시작 메뉴
var sm=document.getElementById('startmenu'),sb=document.querySelector('.start');
function menu(on){sm.hidden=!on;sb.setAttribute('aria-pressed',on);sb.setAttribute('aria-expanded',on);}
sb.onclick=function(ev){ev.stopPropagation();menu(sm.hidden);};
document.addEventListener('click',function(ev){if(!sm.hidden&&!sm.contains(ev.target))menu(false)});
document.addEventListener('keydown',function(ev){if(ev.key==='Escape')menu(false)});
// 시계
var ck=document.getElementById('clock');function tick(){var d=new Date(),h=d.getHours(),m=('0'+d.getMinutes()).slice(-2);ck.textContent=(h<12?'오전 ':'오후 ')+((h%12)||12)+':'+m;}tick();setInterval(tick,15000);
// 사진첩
var ph=document.getElementById('w-ph');if(ph){var grid=ph.querySelector('.grid'),vw=ph.querySelector('.viewer');
 grid.querySelectorAll('button').forEach(function(b){b.onclick=function(){vw.querySelector('img').src='/img/'+b.dataset.photo+'-1800.webp';vw.querySelector('img').alt=b.querySelector('img').alt;vw.querySelector('p').textContent=b.dataset.photo+'.jpg — '+b.dataset.cap;grid.hidden=true;vw.hidden=false;}});
 ph.querySelector('[data-back]').onclick=function(ev){ev.preventDefault();vw.hidden=true;grid.hidden=false;};}
// TV
var tv=document.getElementById('w-tv');if(tv){
 var chans=JSON.parse(document.getElementById('chans').textContent),crt=tv.querySelector('.crt'),ch=+crt.dataset.ch,cv=crt.querySelector('canvas'),cx=cv.getContext('2d');
 var k=0,timer;
 function noise(ms,done){if(still){done();return;}cv.classList.add('on');var t0=performance.now();(function f(t){var id=cx.createImageData(160,120);for(var i=0;i<id.data.length;i+=4){var v=Math.random()*255|0;id.data[i]=id.data[i+1]=id.data[i+2]=v;id.data[i+3]=255;}cx.putImageData(id,0,0);if(t-t0<ms)requestAnimationFrame(f);else{cv.classList.remove('on');done();}})(t0);}
 function photos(){return crt.querySelectorAll('img.ph')}
 function cycle(){clearInterval(timer);if(still)return;timer=setInterval(function(){var ps=photos();if(ps.length<2)return;ps[k].classList.remove('on');k=(k+1)%ps.length;ps[k].classList.add('on');},8000);}
 function tune(n){var f=crt.querySelector('iframe');if(f)f.remove();ch=(n+chans.length)%chans.length;var c=chans[ch];
  noise(380,function(){photos().forEach(function(x){x.remove()});c.photos.forEach(function(p,i){var im=new Image();im.className='ph'+(i?'':' on');im.src='/img/'+p+'-900.webp';im.alt='';crt.insertBefore(im,crt.firstChild.nextSibling||null);crt.insertBefore(im,crt.querySelector('.tg'));});
   k=0;crt.querySelector('.chn').textContent='CH '+(ch+1);crt.querySelector('.nm').textContent=c.name;tv.querySelector('[data-list]').href='/playlist/'+c.slug+'/';
   tv.dataset.title='Slow Tiger TV - CH '+(ch+1)+' '+c.short;tv.querySelector('.tb .t').textContent=tv.dataset.title;
   var w=chans[ch].photos[0];document.querySelector('.wall').style.backgroundImage='url(/img/'+w+'-1800.webp)';draw();cycle();});}
 tv.querySelector('[data-ch-prev]').onclick=function(){tune(ch-1)};tv.querySelector('[data-ch-next]').onclick=function(){tune(ch+1)};
 tv.querySelector('[data-play]').onclick=function(){if(crt.querySelector('iframe'))return;var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+chans[ch].yt+'?autoplay=1';f.title=chans[ch].name;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;crt.appendChild(f);clearInterval(timer);};
 document.addEventListener('keydown',function(ev){if(ev.target.closest('input,textarea'))return;if(ev.key==='ArrowRight'&&tv.classList.contains('top'))tune(ch+1);if(ev.key==='ArrowLeft'&&tv.classList.contains('top'))tune(ch-1);});
 cycle();}
if(!mobile.matches){var W=innerWidth,H=innerHeight-34;wins.forEach(function(w){var l=w.offsetLeft;if(W<1440){l=l>=600?W-w.offsetWidth-Math.round((1440-l-w.offsetWidth)*Math.max(0,W-1100)/340):Math.round(100+(l-100)*W/1440);}l=Math.max(100,Math.min(l,W-w.offsetWidth-12));if(w.offsetWidth>W-110){l=100;w.style.width=(W-114)+'px';}w.style.left=l+'px';var b=w.querySelector('.body');if(w.style.height){var hh=Math.min(parseInt(w.style.height),H-w.offsetTop-12);w.style.height=hh+'px';}});}
 var t=wins.filter(function(w){return w.classList.contains('top')})[0];if(t)t.style.zIndex=++Z;draw();
})();
"""

ORG = {"@type": "Organization", "@id": BASE + "/#org", "name": f"{BRAND} {BRAND_EN}",
       "alternateName": [BRAND, BRAND_EN, "슬로우 타이거", "SlowTiger"], "url": BASE + "/",
       "logo": BASE + "/img/icon-512.png", "sameAs": SAME_AS,
       "description": "직접 찍은 사진에 실제 발매된 곡을 붙여 플레이리스트를 만드는 사진가의 유튜브 채널"}

def page(path, title, desc, og, ld, wall, windows):
    url = BASE + path
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND} {BRAND_EN}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/img/{og}-1800.webp">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#c3c3c3">
<link rel="icon" href="/img/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/galmuri11.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<main class="desk">
<div class="wall" style="background-image:url(/img/{wall}-1800.webp)"></div>
{desktop_icons()}
{windows}
<div class="mark" aria-hidden="true"><b>Slow Tiger 94</b>사진과 음악, 천천히</div>
</main>
<footer class="task">
<button class="btn start" aria-haspopup="true" aria-expanded="false" aria-controls="startmenu"><img src="/img/tiger-orange-48.png" alt="" width="44" height="12">시작</button>
<div class="tabs"></div>
<div class="tray"><a href="{YT_CHANNEL}" rel="noopener" aria-label="YouTube">{icon('globe',16)}</a><a href="{INQUIRY}" rel="noopener" aria-label="문의">{icon('mail',16)}</a><span id="clock"></span></div>
</footer>
{startmenu()}
<script>{JS}</script>
</body>
</html>
"""

def write(path, content):
    fp = os.path.join(OUT, "index.html") if path == "/" else os.path.join(OUT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(content)

def build_home():
    p0 = PLAYLISTS[0]
    windows = (tv_window(p0, top=True, x=130, y=34) + pl_window(x=690, y=52) + ab_window(x=700, y=250) + ph_window(x=200, y=80))
    ld = {"@context": "https://schema.org", "@graph": [ORG,
          {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": f"{BRAND} {BRAND_EN}",
           "alternateName": [BRAND, BRAND_EN], "inLanguage": "ko-KR", "publisher": {"@id": BASE + "/#org"}},
          {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1,
            "url": f"{BASE}/playlist/{p['slug']}/", "name": p["title"]} for i, p in enumerate(PLAYLISTS)]}]}
    write("/", page("/", f"{BRAND} {BRAND_EN} | 직접 찍은 사진으로 만드는 플레이리스트",
                    "슬로우타이거(Slow Tiger)는 직접 찍은 사진에 실제 발매된 곡만 붙여 플레이리스트를 만드는 사진가의 유튜브 채널이에요. 크리스마스 플레이리스트, 맥 밀러 & 프랭크 오션, 노을 플레이리스트와 사진첩.",
                    p0["hero"], ld, p0["hero"], windows))

def build_playlist(p):
    path = f"/playlist/{p['slug']}/"
    yt = f"https://www.youtube.com/watch?v={p['youtube']}"
    windows = (tv_window(p, top=False, x=120, y=34) + list_window(p, x=660, y=24) +
               pl_window(x=150, y=470, hidden=True) + ab_window(x=200, y=90, hidden=True, h1=False) + ph_window(x=180, y=60))
    ld = {"@context": "https://schema.org", "@graph": [ORG,
          {"@type": "MusicPlaylist", "@id": BASE + path + "#playlist", "name": p["title"], "url": BASE + path,
           "description": p["desc"], "numTracks": p["n"], "inLanguage": "ko-KR", "image": f"{BASE}/img/{p['hero']}-1800.webp",
           "creator": {"@id": BASE + "/#org"}, "sameAs": [yt] + ([p["spotify"]] if p["spotify"] else []),
           "track": [{"@type": "MusicRecording", "name": s, "byArtist": {"@type": "MusicGroup", "name": a}}
                     for _, _, ts in p["parts"] for _, a, s in ts]},
          {"@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": BRAND, "item": BASE + "/"},
              {"@type": "ListItem", "position": 2, "name": p["kind"], "item": BASE + path}]}]}
    write(path, page(path, f"{p['title']} | {BRAND}", p["desc"], p["hero"], ld, p["hero"], windows))

def build_meta():
    urls = ["/"] + [f"/playlist/{p['slug']}/" for p in PLAYLISTS]
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    err = win("w-err", "오류", "note", f'<div class="sunk doc"><p style="font-size:24px;font-weight:700">찾는 페이지가 없어요</p><p>주소가 바뀌었거나 없는 파일이에요.</p><p style="margin-top:14px"><a class="btn def" href="/">처음으로</a></p></div>', 160, 120, 360, top=True)
    html404 = page("/404", f"페이지를 찾을 수 없어요 | {BRAND}", BRAND, PLAYLISTS[2]["hero"], {"@context": "https://schema.org", **ORG}, PLAYLISTS[2]["hero"], err)
    html404 = html404.replace(f'<link rel="canonical" href="{BASE}/404">', '<meta name="robots" content="noindex">')
    open(os.path.join(OUT, "404.html"), "w").write(html404)
    open(os.path.join(OUT, "vercel.json"), "w").write(json.dumps({"trailingSlash": True, "headers": [
        {"source": "/(img|fonts)/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]}]}, indent=2))

def subset_fonts():
    from fontTools import subset
    text = ""
    for root, _, files in os.walk(OUT):
        for f in files:
            if f.endswith(".html"):
                text += open(os.path.join(root, f)).read()
    text += "".join(chr(c) for c in range(32, 127)) + "오전후시작방송중개채널◀▶×…—·"
    for src, dst in [("fonts/Galmuri11.woff2", "galmuri11.woff2"), ("fonts/Galmuri11-Bold.woff2", "galmuri11-bold.woff2")]:
        opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["*"]
        font = subset.load_font(src, opts); s = subset.Subsetter(opts); s.populate(text=text); s.subset(font)
        subset.save_font(font, os.path.join(OUT, "fonts", dst), opts)

if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "fonts"))
    shutil.copytree("img", os.path.join(OUT, "img"))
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
