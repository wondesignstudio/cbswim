
/* ---------- 호랑이 마법사 (90년대 오피스 도우미처럼 화면 위에 서서 말을 걸어요) ---------- */
var AG=(function(){
 var M=/*AGENTMAP*/null,AN=M.a,PX=128,me=store('st94-agent')||{},el,hit,cv,x,img,bal=null,tl,on=false,fit_='hat',want='hat',asleep=false,held=false,casting=false,q=[],cur=null,i=0,tm,S=128,cover=false,last='',seen=0,songT,auto=false,TO={phone:'toPhone',cam:'toCam'},FROM={phone:'fromPhone',cam:'fromCam'};
 var SONG=[['mac-miller-frank-ocean','맥 밀러랑 프랭크 오션'],['sunset-soul-dream-pop','노을 볼 때 듣는 노래'],['christmas-2012-new-york','크리스마스 노래']];
 function ses(k,v){try{if(v===undefined)return sessionStorage.getItem('st94-ag-'+k);sessionStorage.setItem('st94-ag-'+k,v)}catch(e){return null}}
 function playing(){return !!$('iframe',crt)}
 /* 도트가 뭉개지지 않게 화면 배율에 맞는 정수배로만 키워요 */
 function size(){var r=devicePixelRatio||1,k=Math.max(1,Math.round(phone.matches?r*.75:r));S=PX*k/r;cv.style.width=cv.style.height=el.style.width=el.style.height=S+'px'}
 function lay_(){if(!el)return;size();var W=desk.clientWidth,H=desk.clientHeight,r=me.r===undefined||phone.matches?(phone.matches?4:18):me.r,b=me.b===undefined||phone.matches?0:me.b;
  el._x=Math.round(Math.max(0,Math.min(W-S,W-S-r)));el._y=Math.round(Math.max(0,Math.min(H-S,H-S-b)));el.style.left=el._x+'px';el.style.top=el._y+'px';layBal()}
 function layBal(){if(!bal)return;var W=desk.clientWidth,H=desk.clientHeight,w=bal.offsetWidth,h=bal.offsetHeight,ax=el._x+S*.54,l,t=el._y-h-4+S*.02,side=t<4;
  if(side){l=el._x-w-2;if(l<4)l=Math.min(W-w-4,el._x+S+2);t=Math.max(4,Math.min(H-h-4,el._y+S*.2))}else l=Math.max(4,Math.min(W-w-6,ax-w*.78));
  bal.style.left=Math.round(l)+'px';bal.style.top=Math.round(t)+'px';tl.style.display=side?'none':'';tl.style.left=Math.round(Math.max(14,Math.min(w-40,ax-l-24)))+'px'}
 function paint_(n){x.clearRect(0,0,PX,PX);x.drawImage(img,n%M.c*PX,(n/M.c|0)*PX,PX,PX,0,0,PX,PX)}
 /* 동작 재생 */
 function pick_(){var r=Math.random();
  if(held)return 'held';
  if(want!==fit_){if(fit_!=='hat'){var f=FROM[fit_];fit_='hat';return f}fit_=want;return TO[want]}
  if(fit_!=='hat')return fit_;if(asleep)return 'sleep';
  if(!bal&&!visible().length&&Date.now()-idle>60000){asleep=true;return 'yawn'}
  return r<.34?'blink':r<.42?'look':r<.48?'tilt':'rest'}
 function step(){clearTimeout(tm);if(!on)return;
  if(!cur||i>=cur.fr.length){var d=cur&&cur.done;cur=null;if(d)d();if(!on)return;var n=q.shift();if(!n)n={n:pick_(),idle:1};n.fr=AN[n.n];cur=n;i=0}
  var f=cur.fr[i];paint_(f[0]);if(cur.at&&cur.at[i])cur.at[i]();i++;tm=setTimeout(step,f[1])}
 function go(n,done,at){if(still){if(at)Object.keys(at).forEach(function(k){at[k]()});if(n==='hide')x.clearRect(0,0,PX,PX);else paint_(AN[fit_==='hat'?'rest':fit_][0][0]);if(done)done();return}q.push({n:n,done:done,at:at});if(!cur||cur.idle){cur=null;step()}}
 function bare_(){if(fit_!=='hat'&&!still){go(FROM[fit_])}fit_='hat'}
 /* 말풍선 */
 function hush_(){if(!bal)return;clearInterval(bal._t);clearTimeout(bal._o);bal.remove();bal=null;auto=false}
 function say(t,opts,o){o=o||{};hush_();if(!on||cover)return;var b=D.createElement('div'),W=[],n=0;b.className='abal';b.setAttribute('role','group');b.setAttribute('aria-label','호랑이 마법사');
  var p=D.createElement('p');p.setAttribute('aria-live','polite');t.split('\n').forEach(function(l){var s=D.createElement('span');s.className='l';l.split(' ').forEach(function(w,k){var a=D.createElement('span');a.textContent=(k?' ':'')+w;W.push(a);s.appendChild(a)});p.appendChild(s)});b.appendChild(p);
  var ul=D.createElement('div');ul.className='o';(opts||[]).forEach(function(q){var k=D.createElement('button');k.type='button';k.textContent=q[0];k.onclick=function(){SFX.click();hush_();if(q[1])q[1]()};ul.appendChild(k)});if(opts&&opts.length)b.appendChild(ul);
  tl=D.createElement('i');tl.className='tl';tl.innerHTML='<svg width="26" height="17" viewBox="0 0 26 17" shape-rendering="crispEdges"><path d="M1 0L23 15L15 0z" fill="#ffffe1"/><path d="M1 1L23 15.5L15.5 1" fill="none" stroke="#000"/><path d="M2 0h13v1H2z" fill="#ffffe1"/></svg>';b.appendChild(tl);
  D.body.appendChild(b);bal=b;auto=!!o.auto;layBal();
  function all(){clearInterval(b._t);W.forEach(function(a){a.style.visibility=''});ul.style.visibility=''}
  if(!still){W.forEach(function(a){a.style.visibility='hidden'});ul.style.visibility='hidden';b._t=setInterval(function(){if(n<W.length)W[n++].style.visibility='';else all()},95);p.onclick=all}
  if(o.ms)b._o=setTimeout(function(){if(bal===b){hush_();if(o.then)o.then()}},o.ms)}
 /* 지팡이를 휘두르면 창이 열려요 */
 function cast(f){hush_();asleep=false;casting=true;bare_();go('magic',function(){casting=false;sync()},{3:function(){SFX.sparkle()},10:f})}
 function songs(){say('어떤 노래로 틀까요?',SONG.map(function(s){return [s[1],function(){cast(function(){onTV(s[0])})}]}).concat([['처음으로',function(){menu()}]]))}
 function photos(){cast(function(){run('w-ph')})}
 function guest(){cast(function(){A.bbs()})}
 var MAIN=[['노래 틀기',songs],['사진 구경하기',photos],['방명록 남기기',guest]],NO=['괜찮아요'];
 function menu(t,o){
  if(!t&&playing()){say('노래 잘 나와요?\n바꾸고 싶으면 말씀해 주세요.',[['다른 노래 고르기',songs],['신청곡 남기기',guest],['사진 구경하기',photos]]);return}
  if(!t&&!ph.hidden){say('사진 보고 계셨네요.\n노래도 틀어드릴까요?',[[vw.hidden?'노래 고르기':'이 사진에 붙인 노래 듣기',vw.hidden?songs:mine],['방명록 남기기',guest],NO]);return}
  say(t||'뭐부터 꺼내 드릴까요?',MAIN,o)}
 function mine(){var c=CH.filter(function(c){return c.photos.indexOf(PH[cur_()][0])>=0})[0]||CH[0];cast(function(){onTV(c.slug)})}
 function cur_(){return window.ST._p||0}
 function askSong(){if(ses('song')||bal||casting)return;ses('song','1');say((playing()?'노래 어때요?':'노래 어땠어요?')+'\n듣고 싶은 곡이 있으면 적어 주세요.',[['신청곡 남기기',guest],NO],{ms:40000})}
 function askPhoto(){if(ses('photo')||bal||casting||playing())return;ses('photo','1');say('이 사진에 붙인 노래도 있어요.\n같이 들어볼래요?',[['같이 듣기',mine],NO],{ms:40000})}
 function hello(){var h=new Date().getHours(),old=me.met,late=h>=23||h<5;if(ses('hi')){go('tilt');return}ses('hi','1');me.met=1;store('st94-agent',me);
  go('wave');menu(late?'늦은 시간에 오셨네요.\n조용한 노래 하나 틀까요?':old?'또 오셨네요.\n오늘은 뭐부터 볼까요?':'어서 오세요.\n여긴 슬로우 타이거예요.\n뭐부터 꺼내 드릴까요?',{auto:1,ms:45000})}
 function here(){if(ses('here')||playing()){return}ses('here','1');go('wave');if(D.getElementById('w-err')){menu('여긴 없는 페이지예요.\n다른 데로 안내해 드릴까요?',{ms:45000});return}
  say(D.getElementById('w-photo-'+DATA.here)?'이 사진에 붙인 노래가 있어요.\n같이 들어볼래요?':'이 노래들, 지금 틀어드릴까요?',[['지금 듣기',function(){cast(function(){run('w-tv');play()})}],NO],{ms:45000})}
 /* 창 상태에 맞춰 옷을 갈아입고, 창이 화면을 다 덮으면 잠깐 비켜요 */
 function sync(){if(!on)return;var v=visible(),tv_=v.indexOf(tv)>=0,c=(phone.matches&&v.length>0)||v.some(function(w){return w.classList.contains('max')})||D.body.classList.contains('modal');
  want=playing()?'phone':v.indexOf(ph)>=0?'cam':'hat';if(want!=='hat')asleep=false;
  if(tv_&&playing())last='tv';else if(v.indexOf(ph)>=0&&seen)last='ph';
  if(auto&&v.length)hush_();if(c)hush_();
  if(c!==cover){cover=c;el.style.visibility=c?'hidden':'';if(!c&&phone.matches){var l=last;last='';setTimeout(function(){if(cover||!on)return;if(l==='tv')askSong();else if(l==='ph')askPhoto();else if(!ses('hi'))hello()},900)}}
  if(playing()){if(!songT)songT=setTimeout(function(){if(playing()&&!cover)askSong()},90000)}else{clearTimeout(songT);songT=0}
  if(still&&want!==fit_&&!casting){fit_=want;paint_(AN[fit_==='hat'?'rest':fit_][0][0])}}
 function snap(n){window.ST._p=n;seen++;if(!on||cover||fit_!=='cam'||still){return}go('snap',function(){if(seen>=3)askPhoto()},{2:function(){SFX.shutter()}})}
 /* 나타나기·숨기기 */
 function build(){el=D.createElement('div');el.className='agent';cv=D.createElement('canvas');cv.width=cv.height=PX;x=cv.getContext('2d');hit=D.createElement('button');hit.type='button';hit.setAttribute('aria-label','호랑이 마법사에게 말 걸기');el.appendChild(cv);el.appendChild(hit);D.body.appendChild(el);
  var lp;
  hit.addEventListener('pointerdown',function(e){if(e.button)return;var sx=e.clientX,sy=e.clientY,ox=el._x,oy=el._y;hit._m=false;clearTimeout(lp);if(e.pointerType!=='mouse')lp=setTimeout(function(){hit._m=true;ctx_(sx,sy)},550);
   function mv(v){var dx=v.clientX-sx,dy=v.clientY-sy;if(!held){if(hit._m||Math.abs(dx)+Math.abs(dy)<6)return;clearTimeout(lp);if(phone.matches)return;hit._m=held=true;asleep=false;hush_();if(cur&&cur.idle&&!still){cur=null;step()}}
    el._x=Math.max(0,Math.min(desk.clientWidth-S,ox+dx));el._y=Math.max(0,Math.min(desk.clientHeight-S,oy+dy));el.style.left=el._x+'px';el.style.top=el._y+'px'}
   function up(){clearTimeout(lp);hit.removeEventListener('pointermove',mv);hit.removeEventListener('pointerup',up);hit.removeEventListener('pointercancel',up);if(held){held=false;me.r=Math.round(desk.clientWidth-S-el._x);me.b=Math.round(desk.clientHeight-S-el._y);store('st94-agent',me);if(cur&&cur.n==='held'){cur=null;step()}}}
   hit.setPointerCapture(e.pointerId);hit.addEventListener('pointermove',mv);hit.addEventListener('pointerup',up);hit.addEventListener('pointercancel',up)});
  hit.addEventListener('click',function(){if(hit._m){hit._m=false;return}if(casting)return;if(bal){hush_();return}SFX.menu();if(asleep){asleep=false;go('wake',function(){menu('앗, 깜빡 잠들었네요.\n뭐 꺼내 드릴까요?')});return}menu()});
  hit.addEventListener('contextmenu',function(e){e.preventDefault();if(e.pointerType==='touch')return;ctx_(e.clientX,e.clientY)})}
 function ctx_(a,b){popup([{t:'Talk',f:function(){asleep=false;menu()}},{t:'Do Magic',f:function(){cast(function(){})}},{t:'Move to Corner',f:function(){delete me.r;delete me.b;store('st94-agent',me);lay_()}},0,{t:'Hide',f:bye}],a,b)}
 function ready_(f){if(img){f();return}var m=new Image();m.onload=function(){img=m;f()};m.src='/img/wizard-1.png'}
 function come(then){if(on)return;ready_(function(){if(on)return;if(!el)build();on=true;fit_='hat';want='hat';asleep=false;q=[];cur=null;cover=false;el.hidden=false;el.style.visibility='';lay_();sync();if(!cover)SFX.sparkle();go('show',function(){if(then&&!cover)then()})})}
 function bye(){if(!on||casting)return;me.hid=1;store('st94-agent',me);asleep=false;bare_();function out(){hush_();SFX.sparkle();go('hide',function(){on=false;clearTimeout(tm);el.hidden=true})}say('다시 부르려면\nStart 메뉴에서 찾아 주세요.',null,{ms:2600,then:out});if(!bal)out()}
 function call(){hideMenus();if(on){asleep=false;menu();return}me.hid=0;store('st94-agent',me);come(function(){go('wave');menu('부르셨어요?\n뭐 꺼내 드릴까요?')})}
 var d0=draw,p0=play,v0=viewPhoto;draw=function(){d0();sync()};play=function(){p0();sync()};viewPhoto=function(n){v0(n);snap(cur)};
 $('[data-play]',tv).onclick=function(){play()};addEventListener('resize',function(){lay_();sync()});
 return {start:function(){if(!me.hid)come(DATA.here||D.getElementById('w-err')?here:hello)},call:call,item:function(){return on?{t:'Hide Tiger Wizard',ic:'wiz',f:bye}:{t:'Tiger Wizard',ic:'wiz',f:call}},_:function(){return {on:on,fit:fit_,asleep:asleep,cur:cur&&cur.n,bal:!!bal,cover:cover}}}
})();
A.wiz=function(){AG.call()};
var beg0=window.ST.begin,agt=0;window.ST.begin=function(){beg0();if(!agt){agt=1;setTimeout(AG.start,1700)}};window.ST.agent=AG._;
if(!D.body.classList.contains('booting'))setTimeout(AG.start,2600);
