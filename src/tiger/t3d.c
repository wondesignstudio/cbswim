// 슬로우 타이거 마법사: SDF 레이마칭 렌더러. 사용: t3d 출력.rgba 크기 키=값 ...
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct{float x,y,z;}V;
#define V3(a,b,c) ((V){a,b,c})
static inline V add(V a,V b){return V3(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return V3(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return V3(a.x*s,a.y*s,a.z*s);} static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline float len(V a){return sqrtf(dot(a,a));} static inline V nrm(V a){return mul(a,1/len(a));}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;} static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline float mix(float a,float b,float t){return a+(b-a)*t;} static inline V mixv(V a,V b,float t){return add(mul(a,1-t),mul(b,t));}
static inline float smin(float a,float b,float k){float h=fmaxf(k-fabsf(a-b),0)/k;return fminf(a,b)-h*h*k*.25f;}
static inline float smax(float a,float b,float k){return -smin(-a,-b,k);}
static float ell(V p,V r){V a=V3(p.x/r.x,p.y/r.y,p.z/r.z);float k0=len(a);V b=V3(a.x/r.x,a.y/r.y,a.z/r.z);float k1=len(b);return k1<1e-6?-fminf(r.x,r.y):k0*(k0-1)/k1;}
static float cap(V p,V a,V b,float ra,float rb){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-mix(ra,rb,h);}
static V ry(V p,float a){float c=cosf(a),s=sinf(a);return V3(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);} static V rz(V p,float a){float c=cosf(a),s=sinf(a);return V3(c*p.x-s*p.y,s*p.x+c*p.y,p.z);} static V rx(V p,float a){float c=cosf(a),s=sinf(a);return V3(p.x,c*p.y-s*p.z,s*p.y+c*p.z);}
enum{FUR=1,ROBE,GOLD,HAT,EYE,NOSE,WOOD,LID,METAL,LENS,MOUTH,CUP,DARK,PAW,INNER,STAR};
// 자세
static float P_hy=.0f,P_ht=.0f,P_hx=0,P_blink=0,P_wx=-.98f,P_wy=1.12f,P_wz=.50f,P_wa=.28f,P_lx=.95f,P_ly=1.22f,P_lz=.42f,P_tail=0,P_bob=0,P_yaw=-.22f,P_mouth=.5f,P_gx=0,P_gy=0,P_wand=0,P_hat=1,P_phone=0,P_cam=0,P_camy=1.02f,P_open=0,HS=.80f;
static float star2(float x,float y,float r,float rf){const float k1x=.809016994f,k1y=-.587785252f;x=fabsf(x);float d=2*fmaxf(k1x*x+k1y*y,0);x-=d*k1x;y-=d*k1y;d=2*fmaxf(-k1x*x+k1y*y,0);x-=d*-k1x;y-=d*k1y;x=fabsf(x);y-=r;float bx=rf*-k1y,by=rf*k1x-1;float h=cl((x*bx+y*by)/(bx*bx+by*by),0,r);float dx=x-bx*h,dy=y-by*h;return sqrtf(dx*dx+dy*dy)*((y*bx-x*by)>0?1:-1);}
#define HC V3(0,1.95f+P_bob,.02f)
static V headp(V p){p=mul(sub(p,V3(0,1.50f+P_bob,.04f)),1/HS);p=ry(p,-P_hy);p=rz(p,-P_ht);p=rx(p,-P_hx);return add(p,V3(0,1.55f,0));}
static V hatp(V h){V q=sub(h,V3(0,2.36f,-.06f));q=rx(q,.16f);q=rz(q,-.07f);return q;}
static _Thread_local int M;
#define U(e,m) {float t_=(e);if(t_<d){d=t_;M=m;}}
static float robeR(float y){float t=cl((y-.12f)/1.35f,0,1);return mix(.80f,.36f,t*t*.55f+t*.45f);}
static float map(V p){
  float d=1e9f;
  V h=headp(p); float ax=fabsf(h.x); V hm=V3(ax,h.y,h.z);
  // 머리
  if(len(sub(h,V3(0,2.2f,0)))<1.75f){
    float f=ell(sub(h,V3(0,1.96f,0)),V3(.68f,.57f,.56f));
    f=smin(f,ell(sub(hm,V3(.40f,1.78f,.13f)),V3(.31f,.26f,.33f)),.16f);           // 볼
    f=smin(f,ell(sub(hm,V3(.150f,1.775f,.50f)),V3(.20f,.155f,.19f)),.07f);        // 주둥이
    f=smin(f,ell(sub(h,V3(0,1.625f,.42f)),V3(.17f,.10f,.17f)),.08f);              // 턱
    f=smin(f,ell(sub(h,V3(0,1.94f,.50f)),V3(.12f,.12f,.2f)),.12f);                // 콧등
    float mo=len(V3(h.x,(h.y-1.685f)*1.0f,h.z-.60f));                             // 입
    { float my=1.695f+(ax>.12f?4.2f:1.8f)*(ax-.12f)*(ax-.12f); float g=fabsf(h.y-my-(-.03f))-.010f; if(ax<.27f&&h.z>.3f) f=smax(f,-fmaxf(g,-(h.z-.45f)),.02f);} (void)mo;
    f=smax(f,-ell(sub(hm,V3(.225f,2.02f,.53f)),V3(.150f,.170f,.15f)),.05f);       // 눈구멍
    // 귀
    V e=sub(hm,V3(.63f,2.27f,-.05f)); e=rz(e,.62f); float er=ell(e,V3(.215f,.235f,.10f)); er=smax(er,-ell(sub(e,V3(0,-.01f,.10f)),V3(.145f,.165f,.075f)),.03f); f=smin(f,er,.06f);
    U(f,FUR)
    U(ell(sub(e,V3(0,-.01f,.015f)),V3(.150f,.165f,.05f)),INNER)
    // 눈
    V ec=sub(hm,V3(.215f,2.015f,.405f)); float eb=ell(ec,V3(.150f,.175f,.15f)); U(eb,EYE)
    float cut=ec.y-mix(.118f,-.17f,P_blink)-(ax-.2f)*-.10f; U(smax(ell(ec,V3(.170f,.193f,.172f)),-cut,.012f),LID)
    U(smin(cap(hm,V3(.135f,2.262f,.505f),V3(.225f,2.282f,.482f),.017f,.024f),cap(hm,V3(.225f,2.282f,.482f),V3(.325f,2.255f,.42f),.024f,.016f),.02f),DARK)        // 눈썹
    U(ell(sub(h,V3(0,1.875f,.685f)),V3(.098f,.066f,.062f)),NOSE)
    if(P_hat>.5f){
    // 모자
    V q=hatp(h); float rr=sqrtf(q.x*q.x+q.z*q.z);
    float wav=.055f*cosf(2*atan2f(q.z,q.x))*ss(.45f,1.0f,rr); float by=q.y-wav-.05f;
    float br=sqrtf(powf(fmaxf(rr-.80f,0),2)+by*by)-.034f; U(br*.9f,HAT)
    float ty=cl(q.y/1.18f,0,1); V c=q; c.x-=.34f*ty*ty*ty; c.z+=.16f*ty*ty; float cr=mix(.575f,.045f,powf(ty,.80f));
    float fold=.018f*sinf(q.y*17+q.x*3)*ss(.35f,.6f,ty)*(1-ss(.9f,1.f,ty)); float co=(sqrtf(c.x*c.x+c.z*c.z)-cr-fold)*.78f; co=smax(co,q.y-1.18f,.05f); co=smax(co,.055f-q.y,.01f); U(smin(co,1e3f,.01f),HAT)
    }
    if(P_phone>.5f){ V c=sub(h,V3(0,2.02f,.12f)); float rr=sqrtf(c.x*c.x+c.y*c.y); float a=smax(sqrtf(powf(rr-.735f,2)+powf(fmaxf(fabsf(c.z)-.05f,0),2))-.034f,-c.y-.02f,.02f); U(a,DARK)
      V k=sub(hm,V3(.70f,1.99f,.12f)); float q=sqrtf(k.y*k.y+k.z*k.z*1.1f)-.215f; U(smax(q,fabsf(k.x)-.085f,.05f),CUP) U(smax(q+.075f,fabsf(k.x-.05f)-.062f,.02f),METAL) }
    if(P_open>.02f) U(ell(sub(h,V3(0,1.655f-.03f*P_open,.55f)),V3(.115f*P_open+.02f,.125f*P_open,.13f)),MOUTH)
    d*=HS; } else d=fminf(d,(len(sub(h,V3(0,2.2f,0)))-1.5f)*HS);
  V b=p; b.y-=P_bob*.5f;
  // 로브
  { float a=atan2f(b.x,b.z),r=sqrtf(b.x*b.x+b.z*b.z*1.12f); float lo=1-ss(.15f,1.0f,b.y); float R=robeR(b.y)+.040f*cosf(a*7+.6f)*lo; float f=(r-R)*.80f; f=smax(f,b.y-1.50f,.22f); f=smax(f,.10f-b.y,.05f); U(f,ROBE)
  }
  // 팔: 소매와 발
  { V s=V3(-.36f,1.20f,.04f),w=V3(P_wx,P_wy,P_wz); V m=mixv(s,w,.76f); m.y-=.05f; float sl=cap(b,s,m,.21f,.255f); V dir=nrm(sub(w,s)); float ct=dot(sub(b,mixv(s,w,.80f)),dir); sl=smax(sl,ct,.04f); sl=smax(sl,-smax(cap(b,mixv(s,w,.6f),w,.15f,.215f),-ct-.18f,.02f),.03f); U(sl*.95f,ROBE)
    float f=cap(b,mixv(s,w,.5f),w,.10f,.11f); f=smin(f,ell(sub(b,w),V3(.155f,.150f,.150f)),.05f);
    V wd=V3(sinf(-P_wa),cosf(P_wa),.10f); wd=nrm(wd); V side=nrm(V3(wd.y,-wd.x,0));
    for(int i=0;i<3;i++){V k=add(w,add(mul(wd,(i-1)*.088f),V3(.02f,0,.125f)));f=smin(f,ell(sub(b,k),V3(.085f,.054f,.062f)),.022f);} (void)side;
    U(f,PAW)
    if(P_wand>.5f){V w0=add(w,V3(0,0,.055f)); V A=sub(w0,mul(wd,.26f)),B=add(w0,mul(wd,.92f)); U(cap(b,A,B,.034f,.026f),WOOD) U(len(sub(b,A))-.050f,GOLD) U(cap(b,sub(B,mul(wd,.08f)),B,.044f,.044f),GOLD)
    V q=sub(b,add(B,mul(wd,.17f))); q=rz(q,P_wa*.6f); q=ry(q,.18f); float st=star2(q.x,q.y,.235f,.48f); float th=.085f*cl(1.f+st*4.2f,0,1); (void)th; float e=smax(st*.9f,fabsf(q.z)-.020f-.30f*fmaxf(-st,0),.03f)*.8f; U(e-.018f,STAR)} }
  { V s=V3(.36f,1.20f,.04f),w=V3(P_lx,P_ly,P_lz); V m=mixv(s,w,.76f); m.y-=.05f; float sl=cap(b,s,m,.21f,.255f); V dir=nrm(sub(w,s)); float ct=dot(sub(b,mixv(s,w,.80f)),dir); sl=smax(sl,ct,.04f); sl=smax(sl,-smax(cap(b,mixv(s,w,.6f),w,.15f,.215f),-ct-.18f,.02f),.03f); U(sl*.95f,ROBE)
    float f=cap(b,mixv(s,w,.5f),w,.10f,.11f); f=smin(f,ell(sub(b,w),V3(.140f,.150f,.095f)),.05f);
    for(int i=0;i<4;i++){float a=(i-1.5f)*.52f-(i==0?.45f:0)+.12f;float fl=ss(.95f,1.15f,P_ly)*2-1;V u=V3(sinf(a),cosf(a)*fl,.12f+.25f*(fl<0));f=smin(f,cap(b,add(w,mul(u,.10f)),add(w,mul(u,i==0?.20f:.235f)),.050f,.056f),.028f);}
    U(f,PAW) }
  if(P_cam>.5f){ V c=sub(b,V3(0,P_camy,.80f)); V q=V3(fmaxf(fabsf(c.x)-.285f,0),fmaxf(fabsf(c.y)-.165f,0),fmaxf(fabsf(c.z)-.085f,0)); U(len(q)-.030f,DARK)
    V t=V3(fmaxf(fabsf(c.x)-.292f,0),fmaxf(fabsf(c.y-.125f)-.050f,0),fmaxf(fabsf(c.z)-.092f,0)); U(len(t)-.026f,METAL) V pz=sub(c,V3(0,.225f,0)); V pq=V3(fmaxf(fabsf(pz.x)-.095f,0),fmaxf(fabsf(pz.y)-.045f,0),fmaxf(fabsf(pz.z)-.07f,0)); U(len(pq)-.022f,METAL)
    float lr=sqrtf(c.x*c.x+(c.y+.035f)*(c.y+.035f)); U(smax(lr-.145f,fabsf(c.z-.17f)-.10f,.02f),METAL) U(smax(lr-.112f,fabsf(c.z-.18f)-.11f,.01f),LENS) }
  // 발
  { V f=V3(fabsf(p.x),p.y,p.z); float e=ell(sub(f,V3(.29f,.115f,.50f)),V3(.215f,.135f,.27f)); for(int i=0;i<3;i++) e=smin(e,len(sub(f,V3(.17f+.12f*i,.095f,.70f-.02f*fabsf(i-1.f))))-.082f,.03f); e=smax(e,-p.y,.02f); U(e,PAW) }
  // 꼬리
  { float f=1e9f; V a=V3(.30f,.30f,-.45f); for(int i=1;i<=9;i++){float t=i/9.f; float x=.30f+.88f*sinf(t*1.75f)-.10f*t*t+P_tail*t*t*.35f, y=.30f+(-.10f*sinf(t*3.1f))+1.02f*t*t; V c=V3(x,y,-.45f+.18f*t); f=smin(f,cap(p,a,c,.095f,.095f+(i==9?.02f:0)),.03f); a=c;} U(f,FUR+100) }
  return d;
}
static float fbm(V p){return sinf(p.x*61+3*sinf(p.y*23))*sinf(p.y*47+2*sinf(p.z*31))*sinf(p.z*53+p.x*17);}
static V furcol(V p,int tail){
  V o=V3(.80f,.27f,.045f),cr=V3(.86f,.76f,.60f),k=V3(.030f,.016f,.012f);
  if(tail){ float t=ss(1.18f,1.22f,p.y); float s=sinf(p.y*13.5f-1.0f+p.x*5); V c=mixv(o,k,ss(.45f,.62f,s)*(p.y>.25f||p.x>.7f)); return mixv(c,k,t);}
  V h=headp(p); float ax=fabsf(h.x),y=h.y; V c=o;
  c=mixv(c,V3(.72f,.24f,.03f),ss(-.05f,-.4f,h.z)*.5f);
  float m=fminf(ell(sub(V3(ax,y,h.z),V3(.15f,1.755f,.53f)),V3(.25f,.185f,.3f)),ell(sub(h,V3(0,1.62f,.42f)),V3(.30f,.14f,.3f))); c=mixv(c,cr,ss(.03f,-.02f,m));
  float ey=ell(sub(V3(ax,y,h.z),V3(.235f,2.09f,.45f)),V3(.205f,.235f,.3f)); c=mixv(c,cr,ss(.02f,-.02f,ey)*.95f);
  float ck=ell(sub(V3(ax,y,h.z),V3(.50f,1.66f,.12f)),V3(.26f,.16f,.35f)); c=mixv(c,cr,ss(.05f,-.03f,ck)*.9f);
  float st=0; for(int i=0;i<3;i++){float y0=2.03f-.155f*i; float w=.040f*ss(.40f,.62f,ax-(i==1?.02f:0)); float dd=fabsf(y-(y0+.30f*(ax-.6f)*(1-i)))-w; if(ax>.40f) st=fmaxf(st,ss(.012f,-.004f,dd)*(w>.004f));}
  for(int i=-1;i<=1;i++){float w=.030f*ss(2.16f,2.36f,y); float dd=fabsf(h.x-i*.135f*(1+.6f*(y-2.2f)))-w; if(y>2.16f&&h.z>0) st=fmaxf(st,ss(.012f,-.004f,dd)*(w>.003f));}
  float dt=1; for(int i=0;i<3;i++){float a=ax-.20f-.045f*(i%2),b=y-1.80f+.040f*i; dt=fminf(dt,sqrtf(a*a+b*b));} if(h.z>.5f) st=fmaxf(st,ss(.015f,.008f,dt)*.8f);
  return mixv(c,k,st);
}
static void rob(V p,V*c,float*sp){ *c=V3(.135f,.036f,.285f); *sp=.35f; float a=atan2f(p.x,p.z); // 로브 위 금색 별
  for(int i=0;i<7;i++){float aa=(float[]){-.55f,.50f,.02f,-1.05f,1.02f,-.22f,.42f}[i],yy=(float[]){.42f,.62f,.32f,.72f,.34f,.86f,1.08f}[i],r=(float[]){.135f,.140f,.120f,.12f,.12f,.105f,.10f}[i]; if(r<=0)continue; float R=robeR(yy); V sp_=rz(V3((a-aa)*R,p.y-yy,0),.35f*(i%3-1)); float s=star2(sp_.x,sp_.y,r,.45f); if(s<.0f&&fabsf(p.x)<.95f&&p.z>-.2f){*c=V3(.66f,.48f,.075f);*sp=.8f;} } }
int main(int n,char**v){
  int S=atoi(v[2]); struct{const char*k;float*p;}K[]={{"hy",&P_hy},{"ht",&P_ht},{"hx",&P_hx},{"blink",&P_blink},{"wx",&P_wx},{"wy",&P_wy},{"wz",&P_wz},{"wa",&P_wa},{"lx",&P_lx},{"ly",&P_ly},{"lz",&P_lz},{"tail",&P_tail},{"bob",&P_bob},{"yaw",&P_yaw},{"gx",&P_gx},{"gy",&P_gy},{"wand",&P_wand},{"hat",&P_hat},{"phone",&P_phone},{"cam",&P_cam},{"camy",&P_camy},{"open",&P_open}};
  for(int i=3;i<n;i++){char*e=strchr(v[i],'=');*e=0;for(unsigned j=0;j<sizeof K/sizeof*K;j++)if(!strcmp(K[j].k,v[i]))*K[j].p=atof(e+1);}
  unsigned char*o=calloc(S*S,4); V ro=V3(0,2.05f,11.5f),ta=V3(-.02f,1.62f,0); V fw=nrm(sub(ta,ro)),ri=V3(1,0,0),up=V3(0,-fw.z,fw.y); up=nrm(up); if(up.y<0)up=mul(up,-1);
  V L=nrm(V3(-.62f,.80f,.62f)),L2=nrm(V3(.9f,.15f,.45f)),Rm=nrm(V3(.55f,.55f,-.8f));
  ro=ry(ro,P_yaw);fw=ry(fw,P_yaw);ri=ry(ri,P_yaw);up=ry(up,P_yaw);L=ry(L,P_yaw);L2=ry(L2,P_yaw);Rm=ry(Rm,P_yaw);
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<S;y++)for(int x=0;x<S;x++){
    float u=(x+.5f)/S*2-1,w=1-(y+.5f)/S*2; V rd=nrm(add(fw,add(mul(ri,u*.147f),mul(up,w*.147f)))); float t=9; int hit=0,m=0;
    for(int i=0;i<150&&t<14;i++){float d;
      d=map(add(ro,mul(rd,t))); if(d<.0009f){hit=1;break;} t+=d*.82f; }
    if(!hit)continue; V p=add(ro,mul(rd,t)); map(p); m=M;
    float e=.0015f; V N=nrm(V3(map(add(p,V3(e,0,0)))-map(sub(p,V3(e,0,0))),map(add(p,V3(0,e,0)))-map(sub(p,V3(0,e,0))),map(add(p,V3(0,0,e)))-map(sub(p,V3(0,0,e)))));
    V c=V3(1,0,1); float sp=.25f,sh=24,em=0;
    if(m==FUR){c=furcol(p,0);sp=.16f;sh=14;} else if(m==FUR+100){c=furcol(p,1);sp=.16f;sh=14;} else if(m==PAW){c=V3(.80f,.27f,.045f);sp=.16f;sh=14;}
    else if(m==INNER){c=V3(.95f,.62f,.50f);sp=.1f;} else if(m==LID){c=V3(.62f,.20f,.03f);sp=.1f;} else if(m==DARK){c=V3(.035f,.02f,.015f);sp=.3f;}
    else if(m==METAL){c=V3(.50f,.51f,.54f);sp=.5f;} else if(m==LENS){V k=sub(p,V3(-.04f,P_camy,.9f));c=len(V3(k.x,k.y,0))<.035f?V3(.9f,.95f,1.f):V3(.02f,.05f,.16f);sp=1.f;} else if(m==MOUTH){c=V3(.22f,.03f,.04f);sp=.05f;} else if(m==CUP){c=V3(.03f,.06f,.30f);sp=.4f;}
    else if(m==NOSE){c=V3(.86f,.22f,.27f);sp=.9f;sh=40;} else if(m==WOOD){c=V3(.36f,.16f,.05f);sp=.5f;sh=40;} else if(m==GOLD){c=V3(.92f,.58f,.09f);sp=1.f;sh=36;} else if(m==STAR){c=V3(1.f,.76f,.13f);sp=1.f;sh=40;em=.16f;}
    else if(m==HAT){c=V3(.135f,.036f,.285f);sp=.40f;sh=20; V q=hatp(headp(p)); float yy[3]={.42f,.66f,.34f},aa[3]={-.35f,.35f,.75f},rr[3]={.150f,.105f,.11f}; if(q.y>.25f){float a=atan2f(q.x-.34f*powf(q.y/1.18f,3),q.z);for(int i=0;i<3;i++){float R=mix(.575f,.045f,powf(yy[i]/1.18f,.8f)); if(star2((a-aa[i])*R,q.y-yy[i],rr[i],.45f)<0){c=V3(.66f,.48f,.075f);sp=.8f;}}}}
    else if(m==ROBE)rob(p,&c,&sp);
    else if(m==EYE){V h=headp(p);float s=h.x<0?-1:1;V g=V3(h.x-s*.200f-P_gx,h.y-1.995f-P_gy,h.z-.405f);float r=sqrtf(g.x*g.x+g.y*g.y*.86f);c=V3(.98f,.98f,.96f);if(r<.094f)c=mixv(V3(.80f,.52f,.06f),V3(.35f,.17f,.02f),ss(.05f,.094f,r));if(r<.060f)c=V3(.012f,.010f,.012f);sp=1.4f;sh=130; float qx=g.x+.034f,qy=g.y-.045f; if(sqrtf(qx*qx+qy*qy)<.026f){c=V3(1,1,1);em=.8f;}}
    float sha=1,tt=.03f; for(int i=0;i<44&&tt<3;i++){float d=map(add(p,add(mul(N,.006f),mul(L,tt))));sha=fminf(sha,9*d/tt);if(sha<.01f)break;tt+=cl(d,.015f,.15f);} sha=ss(0,1,cl(sha,0,1));
    float ao=0,sc=1; for(int i=1;i<=5;i++){float hh=.02f+.075f*i;ao+=(hh-map(add(p,mul(N,hh))))*sc;sc*=.72f;} ao=cl(1-ao*1.15f,.12f,1);
    float df=fmaxf(dot(N,L),0)*sha,d2=fmaxf(dot(N,L2),0),rm=powf(cl(1+dot(N,rd),0,1),2.6f)*fmaxf(dot(N,Rm)*.6f+.4f,0); V H=nrm(sub(L,rd)); float s=powf(fmaxf(dot(N,H),0),sh)*sp*(sha*.85f+.15f);
    (void)rm;(void)d2; float am=.12f+.10f*(.5f+.5f*N.y); float g=(m==EYE||m==STAR||m==GOLD||m==NOSE)?.35f:.10f; float l=1.22f*df+am*mix(.55f,1,ao)+.10f*d2*ao;
    V col=add(mul(c,l),V3(s*g,s*g,s*g)); col=add(col,mul(c,em*.3f));
    float q[3]={col.x,col.y,col.z}; for(int i=0;i<3;i++){float a=q[i]*.80f; o[(y*S+x)*4+i]=(unsigned char)(255*powf(cl(a,0,1),1/2.2f)+.5f);} o[(y*S+x)*4+3]=255;
  }
  FILE*f=fopen(v[1],"wb");fwrite(o,4,S*S,f);fclose(f);return 0;
}
