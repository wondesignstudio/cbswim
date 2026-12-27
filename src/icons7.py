"""32x32 격자에 직접 찍은 아이콘. PIL로 픽셀을 찍고 색별 path로 바꿔요."""
from PIL import Image, ImageDraw
from math import cos,sin,pi
import icons6 as I6
K='#000000';W='#ffffff';G='#c0c0c0';D='#808080';L='#dfdfdf';N='#000080';T='#008080';C='#00ffff';Y='#ffff00';O='#808000';R='#ff0000';M='#800000';V='#008000';B='#0000ff';TG='#ef4509';CR='#ffe08a';AM='#f0b428'
def new(): i=Image.new('RGBA',(32,32)); return i,ImageDraw.Draw(i)
def box(d,x0,y0,x1,y1,f=G,o=K,hi=W,sh=D):
    d.rectangle((x0,y0,x1,y1),fill=f,outline=o); d.line((x0+1,y1-1,x0+1,y0+1,x1-1,y0+1),fill=hi); d.line((x0+2,y1-1,x1-1,y1-1,x1-1,y0+2),fill=sh)
A={}
def monitor(d,scr):
    box(d,4,2,27,20); d.rectangle((7,5,24,17),fill=scr,outline=D); d.line((7,17,24,17),fill=W); d.line((24,5,24,17),fill=W); d.line((7,5,24,5),fill=K); d.line((7,5,7,17),fill=K)
def case(d):
    d.rectangle((11,21,20,22),fill=D,outline=K); box(d,1,23,30,30); d.line((17,26,27,26),fill=K); d.line((17,27,27,27),fill=W); d.point([(4,26),(5,26)],fill='#00ff00'); d.line((4,28,9,28),fill=D)
i,d=new(); monitor(d,T); case(d); d.line((9,8,9,12),fill=C); d.line((9,8,14,8),fill=C); A['computer']=i
i,d=new(); monitor(d,N); d.rectangle((8,6,23,16),fill='#3a86d8'); d.rectangle((8,13,23,16),fill=V); d.rectangle((17,8,19,10),fill=Y); d.rectangle((11,10,14,15),fill=TG); d.line((12,9,13,9),fill=TG); d.rectangle((12,21,19,24),fill=G,outline=K); box(d,8,25,23,28); A['display']=i
i,d=new(); monitor(d,K); case(d)
for y,a,b in((9,10,20),(11,12,18),(13,14,16)): d.line((a,y,b,y),fill='#ff8c00')
A['power']=i
# TV
i,d=new(); d.line((10,1,15,7),fill=K); d.line((22,1,17,7),fill=K); d.rectangle((9,0,10,1),fill=D); d.rectangle((22,0,23,1),fill=D)
box(d,2,7,29,27,'#b5793f',K,'#dca56c','#7a4a20'); d.rectangle((5,10,21,24),fill=K); d.rectangle((6,11,20,23),fill='#3a86d8'); d.rectangle((6,19,20,23),fill='#5b8c3a'); d.rectangle((9,14,16,18),fill=TG); d.rectangle((8,16,8,18),fill=TG); d.point([(11,15),(13,16),(15,15),(10,17),(14,18)],fill=K); d.line((7,12,11,12),fill=W); d.line((7,12,7,14),fill=W)
for y in(12,17): d.ellipse((24,y,27,y+3),fill=L,outline=K); d.point((25,y+1),fill=W)
for y in(22,24): d.line((24,y,27,y),fill=K)
d.rectangle((6,28,8,29),fill=K); d.rectangle((23,28,25,29),fill=K); A['tv']=i
# 폴더
i,d=new(); d.polygon([(2,8),(4,6),(12,6),(14,8),(28,8),(28,25),(2,25)],fill=CR,outline=K); d.line((3,24,3,9,5,7,11,7,13,9,27,9),fill='#fff6d0'); d.line((4,24,27,24,27,10),fill=AM); d.line((3,12,27,12),fill='#c89018'); d.line((4,13,26,13),fill='#fff6d0'); d.line((3,26,29,26,29,9),fill=D); A['folder']=i
# 메모장
i,d=new(); d.rectangle((6,4,26,29),fill=W,outline=K); d.rectangle((7,5,25,8),fill='#3a6ea5'); d.line((7,9,25,9),fill=K)
for x in range(8,26,3): d.line((x,2,x,6),fill=K); d.point((x+1,3),fill=L)
for y,e in((12,23),(15,21),(18,23),(21,18),(24,22)): d.line((9,y,e,y),fill='#3a6ea5')
d.line((27,6,27,30,8,30),fill=D); A['note']=i
# 봉투
i,d=new(); box(d,2,7,29,25,W,K,W,G); d.line((3,8,15,17),fill=D); d.line((28,8,16,17),fill=D); d.line((3,24,11,16),fill=G); d.line((28,24,20,16),fill=G); d.rectangle((14,15,17,18),fill=R,outline=M); d.line((3,26,30,26,30,9),fill=D); A['mail']=i
# 카메라
i,d=new(); d.rectangle((11,5,20,9),fill=D,outline=K); d.rectangle((13,6,18,7),fill=C); box(d,2,9,29,26,'#404040',K,D,'#202020'); d.rectangle((3,10,28,13),fill=G); d.line((3,10,28,10),fill=W); d.rectangle((5,7,8,8),fill=R,outline=K); d.rectangle((23,11,26,12),fill=Y)
d.ellipse((9,11,22,24),fill=G,outline=K); d.ellipse((11,13,20,22),fill=N,outline=K); d.ellipse((13,15,18,20),fill='#3a86d8'); d.rectangle((13,15,14,16),fill=W); d.rectangle((26,16,27,22),fill=TG); A['camera']=i
# CD (플레이리스트마다 라벨 색이 달라요)
def cd(lbl,hi):
    i,d=new(); d.ellipse((2,2,29,29),fill=L,outline=K)
    for a,c in((-70,C),(-58,'#a0ffa0'),(-46,Y),(-34,'#ffb0ff'),(110,C),(122,'#a0ffa0'),(134,Y),(146,'#ffb0ff')): d.pieslice((3,3,28,28),a,a+12,fill=c)
    d.ellipse((8,8,23,23),fill=lbl,outline=D); d.arc((9,9,22,22),180,290,fill=hi); d.ellipse((12,12,19,19),fill=G,outline=K); d.ellipse((14,14,17,17),fill=K); return i
A['cd']=cd('#c01818','#ff8080'); A['cd2']=cd('#1c3f94','#8fb0ff'); A['cd3']=cd('#f07820','#ffd090')
# 드라이브
i,d=new(); d.polygon([(4,12),(7,9),(29,9),(29,19),(26,22),(4,22)],fill=D,outline=K); box(d,2,12,26,22); d.line((5,17,16,17),fill=K); d.line((5,18,16,18),fill=W); d.rectangle((21,18,23,19),fill='#00ff00'); d.line((4,14,12,14),fill=D); A['hdd']=i
i=i.copy(); d=ImageDraw.Draw(i); d.rectangle((4,14,24,20),fill=G); d.line((4,17,18,17),fill=K); d.rectangle((9,16,13,18),fill=D,outline=K); d.rectangle((21,18,23,19),fill='#00ff00'); A['floppy']=i
i=A['hdd'].copy(); d=ImageDraw.Draw(i); d.rectangle((4,14,24,20),fill=G); d.ellipse((9,2,22,11),fill=L,outline=K); d.line((11,5,14,4),fill=C); d.line((18,9,20,8),fill=Y); d.rectangle((14,6,17,7),fill=K); d.rectangle((4,15,20,16),fill=D,outline=K); d.rectangle((21,18,23,19),fill='#00ff00'); A['cdrom']=i
# 휴지통
def rbin(full):
    i,d=new()
    if full: d.polygon([(8,8),(12,2),(16,6),(20,1),(23,8)],fill=W,outline=K); d.line((13,4,14,7),fill=D); d.line((19,4,18,7),fill=D)
    d.polygon([(6,9),(25,9),(23,30),(8,30)],fill='#e8e8e8',outline=K); d.rectangle((5,7,26,9),fill=G,outline=K); d.line((6,8,24,8),fill=W)
    for x0,x1 in((10,11),(14,14),(17,17),(21,20)): d.line((x0,11,x1,28),fill=G)
    d.line((8,11,9,28),fill=W); d.line((23,11,22,28),fill=D)
    d.polygon([(15,13),(18,16),(12,16)],fill=V); d.polygon([(10,24),(10,19),(13,22)],fill=V); d.polygon([(21,24),(21,19),(18,22)],fill=V); d.line((12,24,19,24),fill=V); d.line((13,17,11,19),fill=V); d.line((17,17,20,19),fill=V); return i
A['recycle']=rbin(0); A['recyclef']=rbin(1)
# 지구본
i,d=new(); d.ellipse((3,3,28,28),fill='#2a5fd0',outline=K); d.polygon([(7,8),(13,5),(17,7),(15,11),(12,13),(13,17),(10,18),(7,13)],fill='#30a040'); d.polygon([(18,14),(24,11),(27,15),(24,22),(20,25),(19,19)],fill='#30a040'); d.polygon([(9,21),(14,21),(14,26),(11,26)],fill='#30a040'); d.arc((5,5,26,26),190,265,fill='#a0c8ff'); d.arc((4,4,27,27),10,80,fill=N); A['globe']=i
# 찾기
i,d=new(); d.polygon([(4,2),(17,2),(22,7),(22,28),(4,28)],fill=W,outline=K); d.line((17,2,17,7,22,7),fill=K)
for y,e in((7,13),(10,18),(13,14),(16,12),(24,12)): d.line((7,y,e,y),fill=D)
d.line((24,23,29,28),fill=K,width=3); d.line((25,24,28,27),fill=AM); d.ellipse((13,12,25,24),fill='#b8f0ff',outline=K); d.arc((14,13,24,23),0,360,fill=G); d.line((17,15,16,17),fill=W); d.point([(18,15),(16,18)],fill=W); A['find']=i
# 도움말
i,d=new(); d.polygon([(5,5),(8,2),(27,2),(27,26),(24,29),(5,29)],fill='#5050d0',outline=K); d.polygon([(6,27),(9,25),(26,25),(24,28),(6,28)],fill=W); d.line((6,28,24,28),fill=D); d.rectangle((6,5,8,24),fill=N); d.line((9,3,26,3),fill='#9090ff')
for r in((13,7,20,8),(12,8,14,10),(19,8,21,12),(17,12,19,13),(16,13,18,16),(16,19,18,21)): d.rectangle(r,fill=Y)
A['help']=i
i,d=new(); box(d,7,5,29,24,W); d.rectangle((8,6,28,9),fill=N); d.rectangle((25,7,27,8),fill=G); d.line((8,10,28,10),fill=K); d.rectangle((20,14,25,19),fill=TG,outline=K); d.line((11,13,17,13),fill=D); d.line((11,16,16,16),fill=D); d.line((11,19,17,19),fill=D)
for y,a,b in((12,1,5),(16,0,5),(20,2,5)): d.line((a,y,b,y),fill=K)
A['run']=i
# 설정(톱니)
i,d=new()
for a in range(8):
    x,y=15.5+11.5*cos(a*pi/4),15.5+11.5*sin(a*pi/4); d.rectangle((x-2.5,y-2.5,x+2.5,y+2.5),fill=G,outline=K)
d.ellipse((5,5,26,26),fill=G,outline=K); 
for a in range(8):
    x,y=15.5+9.6*cos(a*pi/4),15.5+9.6*sin(a*pi/4); d.rectangle((x-1.4,y-1.4,x+1.4,y+1.4),fill=G)
d.arc((7,7,24,24),180,280,fill=W); d.arc((7,7,24,24),0,95,fill=D); d.ellipse((11,11,20,20),fill=T,outline=K); d.point([(13,13),(14,13),(13,14)],fill=C); A['gear']=i
# DOS
i,d=new(); box(d,2,4,29,27); d.rectangle((3,5,28,8),fill=N); d.rectangle((25,6,27,7),fill=G); d.rectangle((4,10,27,25),fill=K)
for r in((6,13,8,13),(6,13,6,17),(6,17,8,17),(10,14,10,14),(10,16,10,16),(12,13,12,13),(13,14,13,15),(14,16,14,17),(17,17,20,17)): d.rectangle(r,fill=L)
A['dos']=i
# 시계
i,d=new(); d.ellipse((2,2,29,29),fill=G,outline=K); d.arc((3,3,28,28),180,300,fill=W); d.arc((3,3,28,28),0,110,fill=D); d.ellipse((6,6,25,25),fill=W,outline=K)
for x,y in((15,8),(15,22),(8,15),(22,15)): d.rectangle((x,y,x+1,y+1),fill=T)
d.line((15,16,15,10),fill=K); d.line((16,16,16,10),fill=K); d.line((15,16,20,16),fill=K); A['clock']=i
# 둠: 검은 모니터 속 불꽃
i,d=new(); box(d,2,3,29,28,'#3a0a0a',K,'#a03030','#1a0000'); d.rectangle((5,6,26,25),fill=K)
d.polygon([(8,25),(7,19),(10,15),(11,18),(13,11),(15,7),(17,12),(18,16),(21,12),(24,19),(23,25)],fill='#c01808'); d.polygon([(11,25),(11,20),(14,14),(16,18),(19,17),(21,21),(20,25)],fill='#f07818'); d.polygon([(13,25),(14,21),(16,19),(18,22),(18,25)],fill=Y)
A['doom']=i
# 모뎀 단말기
i,d=new(); box(d,3,2,28,19); d.rectangle((6,5,25,16),fill='#0000a8',outline=K)
for y,e,c in((7,20,W),(9,16,Y),(11,22,C),(13,14,W)): d.line((8,y,e,y),fill=c)
box(d,2,22,29,29,'#404040',K,D,'#202020')
for x,c in((5,'#ff3030'),(8,'#ff3030'),(11,'#00ff00'),(14,'#ff3030')): d.rectangle((x,25,x+1,26),fill=c)
d.line((20,25,26,25),fill=D); A['bbs']=i
# 마법사 모자
i,d=new(); d.polygon([(20,1),(22,3),(21,8),(25,22),(7,22),(12,10),(16,4)],fill='#6b2f96',outline=K); d.line((13,11,9,21),fill='#9a5fc8'); d.line((14,9,16,6),fill='#9a5fc8'); d.line((20,9,23,21),fill='#4a1c70')
d.ellipse((1,20,30,28),fill='#6b2f96',outline=K); d.ellipse((6,20,25,25),fill='#4a1c70',outline=K); d.polygon([(8,21),(24,21),(23,17),(9,17)],fill='#6b2f96'); d.line((4,25,12,27),fill='#9a5fc8')
d.point([(16,11),(15,13),(16,13),(17,13),(14,13),(18,13),(16,12),(15,14),(16,14),(17,14),(14,15),(18,15)],fill=Y); d.point([(20,18),(19,19),(20,19),(21,19),(20,20)],fill=Y); d.point([(11,18),(10,19),(11,19),(12,19),(11,20)],fill=Y); A['wiz']=i
VB={k:'0 0 32 32' for k in A}; INNER={}
for k,i in A.items():
    rows={}; p=i.load()
    for y in range(32):
        x=0
        while x<32:
            c=p[x,y]
            if not c[3]: x+=1; continue
            s=x
            while x<32 and p[x,y]==c: x+=1
            rows.setdefault('#%02x%02x%02x'%c[:3],[]).append(f'M{s} {y}h{x-s}v1h-{x-s}z')
    INNER[k]=''.join(f'<path fill="{c}" d="{"".join(v)}"/>' for c,v in rows.items())
def icon(n,px=32): return f'<svg class="ic" width="{px}" height="{px}" viewBox="0 0 32 32" aria-hidden="true"><use href="#i-{n}"/></svg>'
def sheet():
    dz='<filter id="dz" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feFlood flood-color="#000080" x="0" y="0" width="1" height="1" result="a"/><feFlood flood-color="#000080" x="1" y="1" width="1" height="1" result="b"/><feMerge x="0" y="0" width="2" height="2" result="m"><feMergeNode in="a"/><feMergeNode in="b"/></feMerge><feTile in="m" result="t"/><feComposite in="t" in2="SourceAlpha" operator="in" result="c"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="c"/></feMerge></filter>'
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'+dz+''.join(f'<g id="i-{n}" shape-rendering="crispEdges">{b}</g>' for n,b in INNER.items())+'</defs></svg>'
cursor_css=I6.cursor_css
if __name__=='__main__':
    n=list(A); s=Image.new('RGB',(8*140,((len(n)+7)//8)*170),'#c8d8e8')
    for j,k in enumerate(n):
        x,y=(j%8)*140,(j//8)*170; b=A[k].resize((128,128),0); s.paste(b,(x+6,y+6),b); s.paste(A[k],(x+6,y+136),A[k]); q=A[k].resize((16,16),0); s.paste(q,(x+50,y+144),q)
    s.save('/home/claude/p6/ic.png'); print(n,sum(map(len,INNER.values())))
