// Slow Tiger 94 웹 이식 층 (GPL-2.0). 화면·키보드·소리를 JavaScript로 넘겨요.
#include <stdio.h>
#include <string.h>
#include "doomkeys.h"
#include "doomgeneric.h"
#include "doomtype.h"
#include "i_sound.h"
#include "w_wad.h"
#include "z_zone.h"
#define IMP(n) __attribute__((import_module("js"),import_name(n)))
#define EXP(n) __attribute__((export_name(n)))
IMP("frame") void js_frame(void*);
IMP("ms") double js_ms(void);
IMP("sfx") void js_sfx(int ch,int lump,void*d,int len,int rate,int vol,int sep);
IMP("sfxset") void js_sfxset(int ch,int vol,int sep);
IMP("sfxstop") void js_sfxstop(int ch);
IMP("sfxon") int js_sfxon(int ch);
IMP("song") void js_song(void*d,int len);
IMP("mus") void js_mus(int cmd,int v);
static unsigned short q[64]; static int qr,qw;
EXP("key") void web_key(int down,int k){ q[qw]=(down<<8)|k; qw=(qw+1)&63; }
void DG_Init(void){}
void DG_DrawFrame(void){ js_frame(DG_ScreenBuffer); }
void DG_SleepMs(uint32_t ms){}
uint32_t DG_GetTicksMs(void){ return (uint32_t)js_ms(); }
int DG_GetKey(int*p,unsigned char*k){ if(qr==qw) return 0; *p=q[qr]>>8; *k=q[qr]&255; qr=(qr+1)&63; return 1; }
void DG_SetWindowTitle(const char*t){}
EXP("start") void web_start(void){ static char*a[]={"doom","-iwad","/doom1.wad",0}; doomgeneric_Create(3,a); }
EXP("tick") void web_tick(void){ doomgeneric_Tick(); }
// 효과음: DMX 형식(8비트 PCM)
static boolean pre; static boolean sInit(boolean p){ pre=p; return true; } static void nop(void){}
static int sLump(sfxinfo_t*s){ char n[16]; if(s->link) s=s->link; snprintf(n,sizeof n,pre?"ds%s":"%s",s->name); return W_GetNumForName(n); }
static void sSet(int c,int v,int p){ js_sfxset(c,v,p); }
static int sStart(sfxinfo_t*s,int c,int v,int p){ int l=s->lumpnum,len; unsigned char*d; if(l<0) return -1; len=W_LumpLength(l); if(len<40) return -1; d=W_CacheLumpNum(l,PU_CACHE);
 if(d[0]!=3||d[1]!=0) return -1; int rate=d[2]|d[3]<<8, n=d[4]|d[5]<<8|d[6]<<16; if(n>len-8||n<=48) return -1; js_sfx(c,l,d+24,n-32,rate,v,p); return c; }
static void sStop(int c){ js_sfxstop(c); } static boolean sOn(int c){ return js_sfxon(c); } static void sCache(sfxinfo_t*s,int n){}
static snddevice_t dev[]={SNDDEVICE_SB,SNDDEVICE_PAS,SNDDEVICE_GUS,SNDDEVICE_WAVEBLASTER,SNDDEVICE_SOUNDCANVAS,SNDDEVICE_AWE32,SNDDEVICE_ADLIB,SNDDEVICE_GENMIDI};
sound_module_t DG_sound_module={dev,8,sInit,nop,sLump,nop,sSet,sStart,sStop,sOn,sCache};
static boolean mInit(void){ int l=W_CheckNumForName("GENMIDI"); if(l>=0) js_song(W_CacheLumpNum(l,PU_CACHE),-W_LumpLength(l)); return true; }
static void mVol(int v){ js_mus(0,v);} static void mPause(void){ js_mus(1,0);} static void mRes(void){ js_mus(2,0);} static void*mReg(void*d,int n){ js_song(d,n); return (void*)1; }
static void mUn(void*h){} static int playing; static void mPlay(void*h,boolean l){ playing=1; js_mus(3,l);} static void mStop(void){ playing=0; js_mus(4,0);} static boolean mOn(void){ return playing; }
music_module_t DG_music_module={dev,8,mInit,nop,mVol,mPause,mRes,mReg,mUn,mPlay,mStop,mOn,NULL};
int use_libsamplerate=0; float libsamplerate_scale=0.65f;
int main(void){return 0;}
