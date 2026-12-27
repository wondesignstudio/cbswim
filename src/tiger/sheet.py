"""gcc -O3 -march=native -ffast-math -fopenmp t3d.c -o t3d2 -lm 후 python3 sheet.py
호랑이 도우미 스프라이트 시트: 3D 모델(t3d.c)을 128x128, 공용 팔레트, 딱 끊긴 외곽선으로 굽는다."""
from spr import *
import math, random, json
import math, random, io, os
YAW=-.16
def tip(x,y,z,a):
    d=np.array([math.sin(-a),math.cos(a),.10]); d/=np.linalg.norm(d); p=np.array([x,y,z+.055])+d*1.09
    c,s=math.cos(YAW),math.sin(YAW); R=lambda v:np.array([c*v[0]+s*v[2],v[1],-s*v[0]+c*v[2]])
    ro=np.array([0,2.05,11.5]); ta=np.array([-.02,1.62,0]); f=(ta-ro)/np.linalg.norm(ta-ro); up=np.array([0,-f[2],f[1]])
    v=p-R(ro); dz=v@R(f); return 64+64*(v@R(np.array([1.,0,0])))/dz/.147, 64-64*(v@R(up))/dz/.147
E=lambda t:(lambda q:q*q*(3-2*q))(max(0,min(1,t)))
TAIL=[0,.2,.35,.2,0,-.2,-.35,-.2]; poses={}; anims={}
random.seed(94)
def add(name,frames): anims[name]=frames            # frame: (pose, ms, effects)
PH=dict(hat=0,phone=1); CAM=dict(cam=1,wx=-.36,lx=.36,wy=1.0,ly=1.0,wz=.78,lz=.78)
add('rest',[(dict(tail=t),200,[]) for t in TAIL])
add('blink',[(dict(blink=.5),50,[]),(dict(blink=1),120,[]),(dict(blink=.5),50,[])])
add('look',[(dict(hy=-.2,gx=-.02),100,[]),(dict(hy=-.38,gx=-.035),900,[]),(dict(hy=-.38,gx=-.035,blink=1),110,[]),(dict(hy=-.38,gx=-.035),700,[]),(dict(hy=-.2,gx=-.02),100,[])])
add('tilt',[(dict(ht=.07,gy=.02),100,[]),(dict(ht=.13,hx=-.05,gy=.035),1100,[]),(dict(ht=.07),100,[])])
add('show',[({},100,[('rise',(i+1)/8)]) for i in range(9)]+[({},100,[('fall',)]),({},100,[('fall',)])])
add('hide',[({},100,[('sink',(i+1)/8)]) for i in range(9)]+[({},100,[('gone',),('fall',)]),({},100,[('gone',)])])
w=[]
for i in range(16):
    a=E((i+1)/4)*E((16-i)/4); s=[0,1,0,-1][i%4] if 3<=i<=12 else 0
    w.append((dict(lx=.80+a*.18+s*.10,ly=.72+a*.74,lz=.40+a*.06,ht=-.05*a-.02*s,tail=TAIL[i%8]),100,[]))
add('wave',w)
m=[]
for i in range(17):
    g1=E((i+1)/2)*E((17-i)/2); g=E((i-1)/3)*E((15-i)/3); ph=(i-5)/7*2*math.pi if 5<=i<=12 else 0
    k=dict(hy=-.22*g,wx=-.80+g1*.10-g*.24+.10*math.sin(ph)*g,wy=.72+g1*.16+g*.22+.14*math.sin(2*ph)*g,wz=.40+g*.12,wa=.10+.25*g+.38*math.sin(ph)*g,wand=1 if 1<=i<=15 else 0,tail=TAIL[i%8])
    m.append((k,100,[('trail',tip(k['wx'],k['wy'],k['wz'],k['wa']))] if 4<=i<=13 else [('fall',)]))
add('magic',m)
pt=[]
for a in (.4,1,1,1,.4): pt.append((dict(hy=-.45*a,gx=-.03*a,wx=-.80-.25*a,wy=.72+.55*a,wz=.40-.1*a),100 if len(pt)in(0,4) else 500,[]))
add('point',pt)
add('yawn',[(dict(blink=.6,open=.3,hx=-.04),150,[]),(dict(blink=1,open=.7,hx=-.09,ly=1.0,lx=.68,lz=.55),150,[]),(dict(blink=1,open=1,hx=-.13,ly=1.25,lx=.55,lz=.7),900,[]),(dict(blink=1,open=.6,hx=-.08,ly=1.0,lx=.68,lz=.55),150,[]),(dict(blink=.7,hx=.02),300,[]),(dict(blink=1,hx=.12,ht=.05),200,[])])
add('sleep',[(dict(blink=1,hx=.22+.02*math.sin(i*math.pi/4),ht=.10,bob=.012*math.sin(i*math.pi/4)),260,[('zz',i)]) for i in range(8)])
add('wake',[(dict(blink=.4,hx=.1),80,[]),(dict(hx=-.08,ly=1.3,lx=.95,wy=1.2,wx=-.95,bob=.05,open=.45),350,[]),(dict(hx=-.03,ly=1.0,wy=1.0),100,[]),({},100,[])])
add('held',[(dict(lx=.95,ly=1.65,wx=-.95,wy=1.65,ht=.07*s,tail=.5*s),140,[]) for s in (1,.3,-1,-.3)])
def swap(a,b): return [(a,100,[('puff',0)]),(a,100,[('puff',1)]),(b,100,[('puff',2)]),(b,100,[('puff',1)]),(b,100,[('fall',)]),(b,100,[('fall',)])]
add('toPhone',swap({},PH)); add('fromPhone',swap(PH,{})); add('toCam',swap({},CAM)); add('fromCam',swap(CAM,{}))
add('phone',[(dict(**PH,ht=.10*math.sin(i*math.pi/4),hx=.03+.05*abs(math.cos(i*math.pi/4)),blink=1 if i<5 else 0,tail=TAIL[i],bob=.015*abs(math.sin(i*math.pi/4))),150,[]) for i in range(8)])
add('cam',[(dict(**CAM,tail=t),200,[]) for t in TAIL])
add('snap',[({**CAM,'camy':1.2,'wy':1.18,'ly':1.18},80,[]),({**CAM,'camy':1.38,'wy':1.36,'ly':1.36,'hx':.05},160,[]),({**CAM,'camy':1.38,'wy':1.36,'ly':1.36,'hx':.05},90,[('flash',)]),({**CAM,'camy':1.38,'wy':1.36,'ly':1.36,'hx':.05},250,[]),({**CAM,'camy':1.2,'wy':1.18,'ly':1.18},80,[])])
cache={}
for fs in anims.values():
    for k,_,_ in fs:
        q=tuple(sorted(k.items()))
        if q not in cache: cache[q]=raw(**k)
print('poses',len(cache))
al=np.concatenate([v[v[...,3]>0][:,:3] for v in cache.values()]); n=len(al)//400*400
pal=Image.fromarray(al[:n].reshape(-1,400,3)).quantize(232,method=Image.Quantize.MEDIANCUT,kmeans=2)
rng=np.random.default_rng(3); noise=rng.random((128,128)); WH=[(255,255,255),(255,251,240)]
cells=[]; key={}; out={}
def dot(f,x,y):
    x,y=int(x),int(y)
    if 0<=x<128 and 0<=y<128: f[y,x]=(*WH[x%2],255)
ZG=["11111","00010","00100","01000","11111"]
for name,fs in anims.items():
    dust=[]; prev=None; out[name]=[]
    for k,ms,fx in fs:
        f=cache[tuple(sorted(k.items()))].copy(); f[...,:3]=np.asarray(Image.fromarray(f[...,:3]).quantize(palette=pal,dither=0).convert('RGB'))
        for e in fx:
            if e[0] in('rise','sink'):
                t=e[1] if e[0]=='rise' else 1-e[1]; yy=np.arange(128)[:,None]; f[...,3]=np.where(noise<np.clip((yy/128-(1-t*1.35))*3.2,0,1),f[...,3],0)
                for _ in range(130):
                    y=128-128*(t*1.25+random.uniform(-.32,.06)); a=random.uniform(0,6.28); r=random.gauss(36,5)
                    dust.append([64+r*math.cos(a),y+7*math.sin(a),random.uniform(-.5,.5),random.uniform(.3,1.6),random.choice([1,1,2])])
            if e[0]=='gone': f[...,3]=0
            if e[0]=='trail':
                x1,y1=e[1]; x0,y0=prev or e[1]; prev=e[1]
                for _ in range(34): u=random.random(); dust.append([x0+(x1-x0)*u+random.gauss(0,2.6),y0+(y1-y0)*u+random.gauss(0,2.6),random.uniform(-.7,.7),random.uniform(.6,2.4),random.choice([2,3,4,5])])
            if e[0]=='puff':
                for _ in range([90,190,240][e[1]]): a=random.uniform(0,6.28); r=random.gauss([14,24,30][e[1]],7); dust.append([66+r*math.cos(a)*1.1,52+r*math.sin(a),math.cos(a)*1.6,math.sin(a)*1.2+.4,random.choice([1,2])])
            if e[0]=='flash':
                yy,xx=np.mgrid[0:128,0:128]; cx,cy=66,73; dx,dy=abs(xx-cx),abs(yy-cy); s=(dx*dy<26)&(dx+dy<46)|(dx*dx+dy*dy<90); f[s]=(255,255,255,255)
            if e[0]=='zz':
                for j in range(2):
                    t=((e[1]+j*4)%8)/8; X=int(88+t*18+3*math.sin(t*6)); Y=int(40-t*30)
                    if t>.9: continue
                    for o in((-1,0),(1,0),(0,-1),(0,1),(0,0)):
                        for yy,row in enumerate(ZG):
                            for xx,c in enumerate(row):
                                if c=='1' and 0<=Y+yy+o[1]<128 and X+xx+o[0]<128: f[Y+yy+o[1],X+xx+o[0]]=(0,0,0,255) if o!=(0,0) else (255,255,255,255)
        for d in dust: dot(f,d[0],d[1]); d[0]+=d[2]; d[1]+=d[3]; d[4]-=1
        dust=[d for d in dust if d[4]>0]
        f[f[...,3]==0]=0; h=f.tobytes()
        if h not in key: key[h]=len(cells); cells.append(f)
        out[name].append([key[h],ms])
C=12; R=-(-len(cells)//C); S=np.zeros((R*128,C*128,4),np.uint8)
for i,f in enumerate(cells): S[i//C*128:i//C*128+128,i%C*128:i%C*128+128]=f
cols=np.unique(S[S[...,3]>0][:,:3],axis=0); print('cells',len(cells),'colors',len(cols))
lut={tuple(c):i+1 for i,c in enumerate(cols)}; code=(S[...,0].astype(int)<<16)|(S[...,1].astype(int)<<8)|S[...,2]
cc=(cols[:,0].astype(int)<<16)|(cols[:,1].astype(int)<<8)|cols[:,2]; ix=np.searchsorted(cc,code).clip(0,len(cc)-1)+1; ix[S[...,3]==0]=0
P=Image.fromarray(ix.astype(np.uint8),'P'); P.putpalette([0,0,0]+cols.flatten().tolist()); P.save('wizard.png',transparency=0,optimize=True)
json.dump({'c':C,'a':out},open('wizard.json','w'),separators=(',',':'))
v=Image.new('RGB',S.shape[1::-1],(0,128,128)); a=P.convert('RGBA'); v.paste(a,(0,0),a); v.save('wizard_view.png')
