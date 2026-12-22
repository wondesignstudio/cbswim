"""아이콘 시트: 같은 그림을 한 번만 싣고 <use>로 불러와요."""
import re
import icons
from urllib.parse import quote
K,W,G,D_,T,N,Y,O,L='#000','#fff','#c0c0c0','#808080','#008080','#000080','#ffff00','#ef4509','#dfdfdf'
def R(*r): return "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>' for c,x,y,w,h in r)
MON=[(K,4,2,24,19),(G,5,3,22,17),(W,5,3,22,1),(W,5,3,1,17),(D_,26,4,1,16),(D_,6,19,21,1),(K,7,5,18,13)]
BASE=[(K,2,22,28,8),(G,3,23,26,6),(W,3,23,26,1),(D_,3,28,26,1),(K,19,25,8,1),(D_,5,25,4,2),('#00ff00',5,26,2,1),(K,12,21,8,1)]
NEW={
 'computer':("0 0 32 31",R(*MON,*BASE,(T,8,6,16,11),('#00a0a0',8,6,16,1),(W,10,8,4,1),(W,10,8,1,3))),
 'display':("0 0 32 31",R(*MON,(N,8,6,16,11),(Y,17,8,4,4),('#5b8c3a',8,13,16,4),(O,10,11,5,3),(K,12,21,8,2),(G,13,21,6,2),(K,8,23,16,4),(G,9,24,14,2),(W,9,24,14,1))),
 'floppy':("0 0 32 24",R((K,2,6,28,13),(G,3,7,26,11),(W,3,7,26,1),(D_,3,17,26,1),(K,6,10,20,2),(D_,14,9,4,4),(K,14,12,4,1),('#00ff00',6,14,3,1),(D_,21,14,5,2))),
 'find':("0 0 32 30",R((K,6,2,15,1),(K,5,3,1,24),(K,20,3,1,24),(W,6,3,14,24),(K,6,27,15,1),(D_,8,6,9,1),(D_,8,9,10,1),(D_,8,12,7,1),(K,16,10,7,1),(K,14,12,1,6),(K,24,12,1,6),(K,15,11,1,1),(K,23,11,1,1),(K,15,18,1,1),(K,23,18,1,1),(K,16,19,7,1),('#a0e8ff',16,11,7,8),('#a0e8ff',15,12,9,6),(W,17,12,3,1),(W,16,13,1,3),(K,23,19,3,2),(K,25,21,3,2),(K,27,23,3,3))),
 'help':("0 0 32 30",R((K,6,3,20,24),(N,7,4,18,22),('#4040c0',7,4,2,22),(W,9,25,16,1),(Y,14,8,6,2),(Y,12,9,3,4),(Y,19,9,3,5),(Y,17,13,3,3),(Y,15,15,3,3),(Y,15,20,3,3))),
 'run':("0 0 32 30",R((K,4,6,24,18),(W,5,7,22,16),(N,5,7,22,3),(K,5,10,22,1),(W,23,8,2,1),(D_,7,13,6,1),(D_,7,15,9,1),(D_,7,17,5,1),(K,0,14,3,1),(K,1,17,3,1),(K,0,20,3,1),(O,18,13,6,6),(W,20,14,1,4),(W,21,15,1,2))),
 'power':("0 0 32 31",R(*MON,*BASE,(K,8,6,16,11),('#ff8c00',10,10,12,1),('#ff8c00',12,12,8,1))),
 'clock':("0 0 32 31",R((K,11,3,10,1),(K,8,4,3,1),(K,21,4,3,1),(K,6,6,2,2),(K,24,6,2,2),(K,4,9,1,12),(K,27,9,1,12),(K,5,7,1,2),(K,26,7,1,2),(K,5,21,1,3),(K,26,21,1,3),(K,6,24,2,1),(K,24,24,2,1),(K,8,25,3,1),(K,21,25,3,1),(K,11,26,10,1),(W,11,4,10,22),(W,8,5,16,20),(W,6,8,20,16),(W,5,9,22,12),(T,15,6,2,2),(T,15,22,2,2),(T,7,14,2,2),(T,23,14,2,2),(K,15,9,1,7),(K,16,15,5,1))),
 'key':("0 0 32 28",R((K,3,5,12,1),(K,2,6,1,11),(K,15,6,1,11),(K,3,17,12,1),(Y,3,6,12,11),('#c0a000',3,16,12,1),('#c0a000',14,6,1,11),(K,6,9,5,5),(W,7,10,3,3),(K,16,9,14,1),(K,30,10,1,8),(Y,16,10,14,3),('#c0a000',16,12,14,1),(K,16,13,14,1),(Y,25,13,2,4),(Y,28,13,2,5),(K,24,13,1,4),(K,27,13,1,5),(K,25,17,2,1),(K,28,18,2,1))),
}
VB,INNER={},{}
for n in icons.ART:
    t=icons.svg(n,32); VB[n]=re.search(r'viewBox="([^"]+)"',t).group(1); b=re.search(r'<svg[^>]*>(.*)</svg>',t,re.S).group(1)
    # 같은 줄 같은 색 픽셀을 합쳐 용량을 줄여요
    px={}
    for m in re.finditer(r'<rect x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)" fill="([^"]+)"/>',b): px.setdefault(m[5],[]).append((int(m[2]),int(m[1]),int(m[3])))
    INNER[n]="".join(f'<path fill="{c}" d="'+"".join(f"M{x} {y}h{w}v1h-{w}z" for y,x,w in sorted(v))+'"/>' for c,v in px.items())
for n,(v,b) in NEW.items(): VB[n]=v; INNER[n]=b
def icon(n,px=32): return f'<svg class="ic" width="{px}" viewBox="{VB[n]}" aria-hidden="true"><use href="#i-{n}"/></svg>'
def sheet(): return '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'+"".join(f'<g id="i-{n}" shape-rendering="crispEdges">{b}</g>' for n,b in INNER.items())+'</defs></svg>'
ARROW="""k
kk
kwk
kwwk
kwwwk
kwwwwk
kwwwwwk
kwwwwwwk
kwwwwwwwk
kwwwwwwwwk
kwwwwwkkkkk
kwwkwwk
kwk.kwwk
kk..kwwk
k....kwwk
.....kwwk
......kwwk
......kwwk
.......kk"""
HAND=""".....kk
....kwwk
....kwwk
....kwwk
....kwwkkk
....kwwkwwkkk
....kwwkwwkwwkk
....kwwkwwkwwkwk
kkk.kwwkwwkwwkwwk
kwwkkwwwwwwwwkwwk
kwwwkwwwwwwwwwwwk
.kwwkwwwwwwwwwwwk
..kwkwwwwwwwwwwwk
..kwwwwwwwwwwwwwk
...kwwwwwwwwwwwk
...kwwwwwwwwwwwk
....kwwwwwwwwwk
....kwwwwwwwwwk
.....kwwwwwwwk
.....kwwwwwwwk
.....kkkkkkkkk"""
HOUR="""kkkkkkkkkkkkk
kkkkkkkkkkkkk
.kwwwwwwwwwk
.kwwwwwwwwwk
.kwwwwwwwwwk
.kwwkwkwkwwk
..kwwkwkwwk
...kwwkwwk
....kwkwk
....kwwwk
...kwwkwwk
..kwwwwwwwk
.kwwwwkwwwwk
.kwwwkwkwwwk
.kwwkwkwkwwk
.kwkwkwkwkwk
kkkkkkkkkkkkk
kkkkkkkkkkkkk"""
def cur(art,hx,hy,fb):
    rows=art.split("\n"); w=max(map(len,rows)); h=len(rows); o={'k':'','w':''}
    for y,r in enumerate(rows):
        for m in re.finditer(r'k+|w+',r): o[m[0][0]]+=f"M{m.start()} {y}h{len(m[0])}v1h-{len(m[0])}z"
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" shape-rendering="crispEdges"><path fill="#fff" d="{o["w"]}"/><path d="{o["k"]}"/></svg>'
    return f"url('data:image/svg+xml,{quote(s)}') {hx} {hy},{fb}"
def cursor_css(): return ":root{--cur-arrow:"+cur(ARROW,0,0,"default")+";--cur-hand:"+cur(HAND,5,0,"pointer")+";--cur-wait:"+cur(HOUR,6,9,"wait")+"}\n"
