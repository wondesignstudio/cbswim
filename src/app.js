(function(){
var D=document,$=function(s,r){return (r||D).querySelector(s)},$$=function(s,r){return [].slice.call((r||D).querySelectorAll(s))};
var DATA=JSON.parse($('#st-data').textContent),PH=DATA.photos,CH=DATA.chans,TR=DATA.tracks,VB=DATA.vb,URL_=DATA.urls;
var Z=10,phone=matchMedia('(max-width:760px)'),still=matchMedia('(prefers-reduced-motion: reduce)').matches;
var desk=$('.desk'),tabs=$('.tabs'),wins=[];
function store(k,v){try{if(v===undefined)return JSON.parse(localStorage.getItem(k)||'null');localStorage.setItem(k,JSON.stringify(v))}catch(e){return null}}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function ic(n,px){return '<svg class="ic" width="'+px+'" viewBox="'+VB[n]+'" aria-hidden="true"><use href="#i-'+n+'"/></svg>'}
function ext(u){window.open(u,'_blank','noopener')}
function busy(ms){D.body.classList.add('wait');setTimeout(function(){D.body.classList.remove('wait')},ms)}
function setTitle(w,t){w.dataset.title=t;$('.tb .t',w).textContent=t;w.setAttribute('aria-label',t);draw()}
function visible(){return wins.filter(function(w){return !w.hidden})}
function topWin(){return visible().filter(function(w){return w.classList.contains('top')})[0]}
function nextTop(){focus(visible().sort(function(a,b){return b.style.zIndex-a.style.zIndex})[0])}

/* ---------- 창 관리 ---------- */
function focus(w){wins.forEach(function(x){x.classList.toggle('top',x===w)});if(w)w.style.zIndex=++Z;draw()}
function fit(w){if(phone.matches)return;var W=desk.clientWidth,H=desk.clientHeight;
 if(w.offsetWidth>W-8)w.style.width=(W-8)+'px';if(w.offsetHeight>H-8)w.style.height=(H-8)+'px';
 w.style.left=Math.max(4,Math.min(w.offsetLeft,W-w.offsetWidth-4))+'px';w.style.top=Math.max(4,Math.min(w.offsetTop,H-w.offsetHeight-4))+'px'}
var cas=0;
function place(w){if(w.dataset.placed||phone.matches)return;w.dataset.placed=1;var W=desk.clientWidth,H=desk.clientHeight;
 if(w.classList.contains('dw')){w.style.left=Math.round((W-w.offsetWidth)/2)+'px';w.style.top=Math.round((H-w.offsetHeight)*.42)+'px';return}
 var x=Math.max(170,Math.round((W-w.offsetWidth)/2-90))+cas*24,y=22+cas*24;cas=(cas+1)%6;w.style.left=x+'px';w.style.top=y+'px'}
function show(w,snd){var was=!w.hidden,min=w.dataset.min;w.hidden=false;w.dataset.min='';place(w);fit(w);focus(w);if(!was){if(min){SFX.restore()}else (SFX[snd||'open']||SFX.open)()}}
function close(w){if(w._end){w._end();w._end=null}if(w.id==='w-tv'&&!still&&!w._off&&!w.hidden){w._off=1;crt.classList.add('poff');setTimeout(function(){crt.classList.remove('poff');close(w);w._off=0},260);return}if(w.dataset.modal){var d=$('.dither');if(d)d.remove();D.body.classList.remove('modal')}SFX.close();w.hidden=true;w.dataset.min='';w.classList.remove('top');var f=$('iframe',w);if(f){f.remove();if(w.id==='w-tv')cycle()}
 if(w.dataset.slug&&location.pathname.indexOf(w.dataset.slug)>0){history.replaceState(null,'','/');D.title=DATA.home}
 if(w.dataset.dyn){w.remove();wins.splice(wins.indexOf(w),1)}nextTop()}
function rect(el){var r=el.getBoundingClientRect();return [r.left,r.top,r.width]}
function zoom(a,b,t){if(still||!a||!b)return;var z=D.createElement('div');z.className='zoomer';z.textContent=t;D.body.appendChild(z);
 function f(r){return {left:r[0]+'px',top:r[1]+'px',width:r[2]+'px'}}z.animate([f(a),f(b)],{duration:190}).onfinish=function(){z.remove()}}
function tabOf(w){return $$('.btn',tabs).filter(function(b){return b._w===w})[0]}
function minimize(w){var a=rect(w);SFX.min();w.hidden=true;w.dataset.min='1';w.classList.remove('top');nextTop();var t=tabOf(w);if(t)zoom(a,rect(t),w.dataset.title)}
function restore(w){var t=tabOf(w),a=t&&rect(t);show(w);zoom(a,rect(w),w.dataset.title)}
function toggleMax(w){if(phone.matches||w.classList.contains('dw'))return;var a=rect(w),m=w.classList.contains('max');m?SFX.unmax():SFX.max();w.classList.toggle('max');var b=$('[data-max]',w);if(b){b.innerHTML=m?DATA.svgMax:DATA.svgRes;b.setAttribute('aria-label',m?'Maximize':'Restore')}zoom(a,rect(w),w.dataset.title)}
function draw(){var any=false;tabs.textContent='';wins.forEach(function(w){if((w.hidden&&!w.dataset.min)||w.dataset.notab)return;any=true;
 var b=D.createElement('button');b._w=w;b.className='btn'+(w.classList.contains('top')&&!w.hidden?' on':'');b.dataset.tip=w.dataset.title;
 b.innerHTML=$('.tb svg',w).outerHTML+'<span>'+esc(w.dataset.title)+'</span>';
 b.onclick=function(){w.hidden?restore(w):w.classList.contains('top')?minimize(w):focus(w)};
 b.oncontextmenu=function(e){e.preventDefault();popup(sysItems(w),e.clientX,e.clientY,{up:1})};tabs.appendChild(b)});if(any)begun=true}
function sysItems(w){var mx=w.classList.contains('max'),dw=w.classList.contains('dw');return [{t:'Restore',off:!(w.hidden||mx),f:function(){w.hidden?restore(w):toggleMax(w)}},{t:'Minimize',off:w.hidden||!$('[data-min]',w),f:function(){minimize(w)}},{t:'Maximize',off:mx||dw||w.hidden,f:function(){toggleMax(w)}},0,{t:'Close',k:'Alt+F4',f:function(){close(w)}}]}
function ghost(w,ev,calc){var W=desk.clientWidth,H=desk.clientHeight,g=null,r=[w.offsetLeft,w.offsetTop,w.offsetWidth,w.offsetHeight],o=r.slice(),x=ev.clientX,y=ev.clientY,el=ev.currentTarget;el.setPointerCapture(ev.pointerId);
 function mv(e){var dx=e.clientX-x,dy=e.clientY-y;if(!g){if(Math.abs(dx)+Math.abs(dy)<3)return;g=D.createElement('div');g.className='ghost';desk.appendChild(g)}r=calc(o,dx,dy,W,H);g.style.cssText='left:'+r[0]+'px;top:'+r[1]+'px;width:'+r[2]+'px;height:'+r[3]+'px'}
 function up(){el.removeEventListener('pointermove',mv);el.removeEventListener('pointerup',up);el.removeEventListener('pointercancel',up);if(!g)return;g.remove();w.style.left=r[0]+'px';w.style.top=r[1]+'px';if(!w.classList.contains('dw')){w.style.width=r[2]+'px';w.style.height=r[3]+'px'}}
 el.addEventListener('pointermove',mv);el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up)}
function reg(w){wins.push(w);var tb=$('.tb',w),s=$('.tb svg',w);
 w.addEventListener('pointerdown',function(){if(!w.classList.contains('top'))focus(w)});
 $$('[data-close]',w).forEach(function(b){b.onclick=function(){close(w)}});
 var mn=$('[data-min]',w),mx=$('[data-max]',w);if(mn)mn.onclick=function(){minimize(w)};if(mx)mx.onclick=function(){toggleMax(w)};
 if(s){var sy=D.createElement('span');sy.className='sys';s.replaceWith(sy);sy.appendChild(s);sy.onclick=function(){var r=w.getBoundingClientRect();popup(sysItems(w),r.left+3,r.top+21)};sy.ondblclick=function(e){e.stopPropagation();hideMenus();close(w)}}
 tb.addEventListener('dblclick',function(e){if(!e.target.closest('button,.sys'))toggleMax(w)});
 tb.addEventListener('contextmenu',function(e){e.preventDefault();popup(sysItems(w),e.clientX,e.clientY)});
 tb.addEventListener('pointerdown',function(e){if(e.button||phone.matches||e.target.closest('button,.sys')||w.classList.contains('max'))return;ghost(w,e,function(o,dx,dy,W,H){return [Math.max(40-o[2],Math.min(W-40,o[0]+dx)),Math.max(0,Math.min(H-20,o[1]+dy)),o[2],o[3]]})});
 if(!w.classList.contains('dw'))['n','s','w','e','nw','ne','sw','se'].forEach(function(d){var h=D.createElement('div');h.className='rz';h.dataset.d=d;w.appendChild(h);h.addEventListener('pointerdown',function(e){if(e.button)return;ghost(w,e,function(o,dx,dy){var r=o.slice(),mw=260,mh=150;
   if(d.indexOf('e')>=0)r[2]=Math.max(mw,o[2]+dx);if(d.indexOf('s')>=0)r[3]=Math.max(mh,o[3]+dy);if(d.indexOf('w')>=0){r[2]=Math.max(mw,o[2]-dx);r[0]=o[0]+o[2]-r[2]}if(d.indexOf('n')>=0){r[3]=Math.max(mh,o[3]-dy);r[1]=Math.max(0,o[1]+o[3]-r[3])}return r})})});
 $$('.mb button',w).forEach(function(b){function go(){var it=(MENUS[w.dataset.kind||w.id]||function(){return {}})(w)[b.dataset.m];if(!it)return;var r=b.getBoundingClientRect();hideMenus();popup(it,r.left,r.bottom,{bar:b})}
  b.onclick=function(){b.classList.contains('on')?hideMenus():go()};b.onpointerenter=function(e){if(e.pointerType==='mouse'&&$('.mb button.on',w)&&!b.classList.contains('on'))go()}});
}
function make(o){var w=D.createElement('section');w.className='win'+(o.dw===false?'':' dw');w.id=o.id||'d'+(++Z);w.dataset.title=o.title;w.dataset.dyn=1;if(o.kind)w.dataset.kind=o.kind;if(o.modal)w.dataset.modal=1;if(o.notab)w.dataset.notab=1;w.setAttribute('aria-label',o.title);
 if(o.w)w.style.width=o.w+'px';if(o.h)w.style.height=o.h+'px';
 w.innerHTML='<div class="tb">'+ic(o.ic||'computer',16)+'<span class="t">'+esc(o.title)+'</span>'+(o.dw===false?'<button class="tbb" data-min aria-label="Minimize">'+DATA.svgMin+'</button><button class="tbb" data-max aria-label="Maximize">'+DATA.svgMax+'</button>':'')+'<button class="tbb x" data-close aria-label="Close">'+DATA.svgX+'</button></div>'+(o.menu?'<div class="mb">'+o.menu.map(function(m){return '<button data-m="'+m+'"><u>'+m[0]+'</u>'+m.slice(1)+'</button>'}).join('')+'</div>':'')+'<div class="wb">'+o.html+'</div>';
 desk.appendChild(w);reg(w);if(o.init)o.init(w);show(w,o.snd);return w}
function msg(title,icon,html,btns,snd){return make({title:title,ic:icon,snd:snd||'ding',notab:1,html:'<div class="dlg">'+ic(icon,32)+'<div>'+html+'</div></div><div class="dlg-b">'+(btns||[['OK']]).map(function(b,i){return '<button class="btn'+(i?'':' def')+'">'+b[0]+'</button>'}).join('')+'</div>',init:function(w){$$('.dlg-b .btn',w).forEach(function(b,i){b.onclick=function(){close(w);var f=(btns||[['OK']])[i][1];if(f)f()}});setTimeout(function(){var b=$('.dlg-b .btn',w);if(b)b.focus()},30)}})}
function once(id,f){var w=D.getElementById(id);w?(w.hidden?restore(w):focus(w)):f()}

/* ---------- 메뉴 ---------- */
var hov,pops=[],CK='<svg class="ck" viewBox="0 0 9 9"><path d="M1 4h1v1h1v1h1V5h1V4h1V3h1V2h1v2H7v1H6v1H5v1H4v1H3V7H2V6H1z"/></svg>',DOT='<svg class="ck" viewBox="0 0 9 9"><path d="M3 2h3v1h1v3H6v1H3V6H2V3h1z"/></svg>',AR='<svg class="ar" viewBox="0 0 5 9"><path d="M0 0h1v1h1v1h1v1h1v1h1v1H4v1H3v1H2v1H1v1H0z"/></svg>';
var sb=$('.start');
function hideMenus(){pops.forEach(function(p){p.remove()});pops=[];$$('.mb button.on').forEach(function(b){b.classList.remove('on')});sb.classList.remove('on');sb.setAttribute('aria-expanded','false')}
function popup(items,x,y,o){o=o||{};if(!o.lv)hideMenus();var p=D.createElement('div'),lv=o.lv||0;p.className='menu pop'+(o.start?' smenu big':o.ics?' ics':'');p.setAttribute('role','menu');
 var ul=D.createElement('ul');if(o.start)p.innerHTML='<div class="banner"><b>Slow Tiger</b> 94</div>';p.appendChild(ul);
 items.forEach(function(it){var li=D.createElement('li');ul.appendChild(li);if(!it){li.innerHTML='<hr>';return}
  var b=D.createElement('button');li.appendChild(b);b.setAttribute('role','menuitem');b.innerHTML=(it.ck?CK:it.dot?DOT:'')+(it.ic?ic(it.ic,16):'')+'<span>'+esc(it.t)+'</span>'+(it.k?'<span class="k">'+it.k+'</span>':'')+(it.sub?AR:'');if(it.off)b.disabled=true;
  function sub(){pops.splice(lv+1).forEach(function(q){q.remove()});$$('button.op',p).forEach(function(q){q.classList.remove('op')});if(it.sub){b.classList.add('op');var r=b.getBoundingClientRect(),n=popup(it.sub,r.right-3,r.top-2,{lv:lv+1,ics:it.sub.some(function(s){return s&&s.ic}),from:r});return n}}
  b._sub=it.sub?sub:null;b.onpointerenter=function(e){if(e.pointerType!=='mouse')return;clearTimeout(hov);if(b.classList.contains('op'))return;if(pops[lv+1])hov=setTimeout(function(){if(b.isConnected)sub()},320);else sub()};
  b.onclick=function(){if(it.sub){sub();return}hideMenus();if(it.f)it.f()}});
 D.body.appendChild(p);pops[lv]=p;var W=innerWidth,H=innerHeight-(o.start||lv?0:0),w=p.offsetWidth,h=p.offsetHeight;
 if(o.up||y+h>H-2)y=o.from?Math.max(2,H-28-h):Math.max(2,(o.up?Math.min(y,H-26):y)-h);if(x+w>W-2)x=o.from&&o.from.left-w>0?o.from.left-w+3:Math.max(2,W-w-2);
 if(o.start){x=2;y=H-26-h}p.style.left=x+'px';p.style.top=y+'px';if(o.bar)o.bar.classList.add('on');if(!lv)SFX.menu();return p}
D.addEventListener('pointerdown',function(e){if(!e.target.closest('.menu,.start,.mb button'))hideMenus()});
function menuKey(e){var p=pops[pops.length-1];if(!p)return false;var bs=$$('button:not([disabled])',p),i=bs.indexOf(D.activeElement);
 if(e.key==='ArrowDown'||e.key==='ArrowUp'){(bs[(i+(e.key==='ArrowDown'?1:-1)+bs.length)%bs.length]||bs[0]).focus()}
 else if(e.key==='ArrowRight'){if(i>=0&&bs[i]._sub){var n=bs[i]._sub();$('button:not([disabled])',n).focus()}}
 else if(e.key==='ArrowLeft'){if(pops.length>1){var q=pops.pop();q.remove();var b=$('button.op',pops[pops.length-1]);if(b)b.focus()}}
 else if(e.key==='Escape'){hideMenus()}else return false;e.preventDefault();return true}

/* ---------- 프로그램 ---------- */
var A={
 'w-list':function(slug){openList(slug)},
 com:function(){once('w-com',function(){busy(250);make({id:'w-com',dw:false,title:'My Computer',ic:'computer',w:400,h:220,kind:'com',menu:['File','View','Help'],html:'<div class="sunk mycom">'+[['a','floppy','3½ Floppy (A:)'],['w-pl','hdd','Playlists (C:)'],['w-ph','cdrom','Photos (D:)'],['disp','display','Display'],['time','clock','Date/Time']].map(function(i){return '<a class="it" href="#" data-act="'+i[0]+'">'+ic(i[1],32)+'<span>'+i[2]+'</span></a>'}).join('')+'</div><div class="sb"><span>5 object(s)</span><span>'+PH.length+' photos, '+TR.length+' songs</span></div>',init:items})})},
 a:function(){SFX.disk();busy(900);setTimeout(function(){SFX.disk();msg('3½ Floppy (A:)','floppy','<p>A:\\ is not accessible.</p><p>The device is not ready.</p>',[['Retry',A.a],['Cancel']],'chord')},900)},
 about:function(){msg('About Slow Tiger 94','computer','<p><b>Slow Tiger 94</b></p><p>Version 4.00.1994</p><p style="margin-top:8px">1994년에 태어난 사진가의 컴퓨터예요.<br>사진도 제가 찍고, 노래도 제가 골라요.</p><p style="margin-top:8px">This product is licensed to: Guest</p>')},
 help:function(){once('w-help',function(){make({id:'w-help',dw:false,title:'Slow Tiger 94 Help',ic:'help',w:360,h:330,html:'<div class="sunk"><div class="note"><p class="h1">이렇게 쓰면 돼요</p><p><b>열기</b><br>아이콘을 두 번 클릭해요. 휴대폰은 한 번만 누르면 돼요.</p><p><b>노래 듣기</b><br>Slow Tiger TV를 열고 ▶ Play를 눌러요. 창을 최소화해도 계속 나와요.</p><p><b>호랑이 마법사</b><br>누르면 말을 걸고, 고르면 창을 열어 줘요. 끌어서 옮길 수 있어요. 우클릭하면 숨길 수 있고, 휴대폰은 길게 눌러요. 다시 부르려면 Start 메뉴의 Programs에서 Tiger Wizard를 눌러요.</p><p><b>아이콘 버리기</b><br>휴지통으로 끌면 버려져요. 휴지통에서 두 번 클릭하면 돌아와요.</p><p><b>방명록</b><br>Guestbook을 열면 전화가 걸려요. 연결되면 W를 누르고 한마디 남겨 주세요.</p><p><b>노래 찾기</b><br>Start 메뉴의 Find에서 곡이나 가수 이름으로 찾아요.</p><p><b>바탕화면 바꾸기</b><br>바탕화면을 우클릭하고 Properties를 눌러요. 제가 찍은 사진 중에 고를 수 있어요.</p><p><b>틀어두기</b><br>TV 메뉴의 View에서 Full Screen을 눌러요.</p></div></div>'})})},
 run:function(){once('w-run',function(){make({id:'w-run',title:'Run',ic:'run',w:346,html:'<div class="dlg">'+ic('run',32)+'<div><p>Type the name of a program, folder, or document, and Slow Tiger will open it for you.</p></div></div><div class="row" style="padding:4px 12px 4px"><label for="rn"><u>O</u>pen:</label><input class="in" id="rn" style="flex:1;min-width:0" autocomplete="off" spellcheck="false"></div><div class="dlg-b" style="justify-content:flex-end;padding-right:12px"><button class="btn def" data-go>OK</button><button class="btn" data-close>Cancel</button></div>',init:function(w){var i=$('#rn',w);function go(){var q=i.value.trim().toLowerCase().replace(/\.(exe|txt|pls)$/,'');if(!q)return;var m={tv:'w-tv',christmas:'w-pl',photos:'w-ph',photo:'w-ph',playlists:'w-pl',playlist:'w-pl',about:'w-ab',notepad:'w-ab',contact:'w-ct',mail:'w-ct',display:'disp',explorer:'com',winver:'about',help:'help',find:'find',youtube:'yt',guestbook:'bbs',bbs:'bbs',telnet:'bbs',doom:'doom',command:'dos',cmd:'dos',dos:'dos',wizard:'wiz',tiger:'wiz'},c=CH.filter(function(c){return c.key===q})[0];if(m[q]||c){close(w);c?openList(c.slug):run(m[q])}else msg(i.value,'note',"<p>Cannot find the file '"+esc(i.value)+"' (or one of its components).</p><p>Make sure the path and filename are correct.</p>",0,'chord')}$('[data-go]',w).onclick=go;i.onkeydown=function(e){if(e.key==='Enter')go()};setTimeout(function(){i.focus()},40)}})})},
 find:function(){once('w-find',function(){make({id:'w-find',dw:false,title:'Find: Songs',ic:'find',w:460,h:330,html:'<div class="row" style="padding:8px 6px"><label for="fq"><u>N</u>amed:</label><input class="in" id="fq" style="flex:1;min-width:0" autocomplete="off" spellcheck="false" placeholder=""><button class="btn def" data-go>Find Now</button></div><div class="sunk"><table class="lv"><thead><tr><th>Name</th><th>Artist</th><th>In Folder</th></tr></thead><tbody></tbody></table></div><div class="sb"><span class="n"></span><span>Double-click to play</span></div>',init:function(w){var i=$('#fq',w),tb=$('tbody',w);function go(){var q=i.value.trim().toLowerCase(),r=TR.filter(function(t){return !q||(t[1]+' '+t[2]).toLowerCase().indexOf(q)>=0});tb.innerHTML=r.map(function(t){var c=CH[t[0]];return '<tr class="it" data-tr="'+TR.indexOf(t)+'"><td><a href="https://www.youtube.com/watch?v='+c.yt+'&t='+t[3]+'s">'+ic('note',16)+esc(t[2])+'</a></td><td>'+esc(t[1])+'</td><td>'+esc(c.file)+'</td></tr>'}).join('');$('.n',w).textContent=r.length+' song(s) found';items(w)}$('[data-go]',w).onclick=function(){SFX.disk();go()};i.oninput=go;i.onkeydown=function(e){if(e.key==='Enter')go()};go();if(!phone.matches)setTimeout(function(){i.focus()},40)}})})},
 dos:dosWin,doom:doom,bbs:bbs,disp:display,time:datetime,shut:shutdown,
 yt:function(){ext(URL_.yt)}
};
function run(id){if(A[id]){A[id]();return}var w=D.getElementById(id);if(!w)return;if(w.hidden&&!w.dataset.min){busy(280)}if(id==='w-tv'&&w.hidden&&!w.dataset.min)powerOn();if(w.hidden&&w.dataset.min)restore(w);else show(w,id==='w-ct'?'ask':'open')}
function openList(slug){var id='w-list-'+slug,w=D.getElementById(id);function done(w){run(id);history.replaceState(null,'','/playlist/'+slug+'/');D.title=CH.filter(function(c){return c.slug===slug})[0].title}
 if(w){done(w);return}D.body.classList.add('wait');SFX.disk();fetch('/playlist/'+slug+'/').then(function(r){return r.text()}).then(function(t){D.body.classList.remove('wait');if(D.getElementById(id))return;w=D.importNode(new DOMParser().parseFromString(t,'text/html').getElementById(id),true);desk.appendChild(w);reg(w);done(w)}).catch(function(){location.href='/playlist/'+slug+'/'})}

/* 목록 항목: 한 번 = 선택, 두 번 = 열기 (휴대폰은 한 번) */
function items(root){$$('.it',root).forEach(function(a){if(a._i)return;a._i=1;if(!a.hasAttribute('href')&&a.tagName!=='BUTTON')a.tabIndex=0;
 function pick(){$$('.it.sel',root).forEach(function(x){x.classList.remove('sel')});a.classList.add('sel');stat(root)}
 function go(){if(a.dataset.act)run(a.dataset.act);else if(a.dataset.slug)openList(a.dataset.slug);else if(a.dataset.tr){var t=TR[a.dataset.tr];ext('https://www.youtube.com/watch?v='+CH[t[0]].yt+'&t='+t[3]+'s')}else if(a.dataset.photo)viewPhoto(a.dataset.photo)}
 a._go=go;if(a.dataset.photo)a.addEventListener('contextmenu',function(e){e.preventDefault();pick();var p=PH.filter(function(q){return q[0]===a.dataset.photo})[0];popup([{t:'Open',f:go},{t:'Set As Wallpaper',f:function(){wallpaper(p[0])}},{t:'Slide Show',f:function(){saver('photos',PH.indexOf(p))}},0,{t:'Properties',f:function(){prop(p[1],'camera',[['Type','Photograph'],['Location',p[2]],['Dimensions',p[3]+' x '+p[4]],['Size',Math.round(p[5]/1024)+' KB']])}}],e.clientX,e.clientY)});else if(a.dataset.slug)a.addEventListener('contextmenu',function(e){e.preventDefault();pick();popup([{t:'Open',f:go},{t:'Play on TV',f:function(){onTV(a.dataset.slug)}},0,{t:'Properties',f:function(){plProp(a.dataset.slug)}}],e.clientX,e.clientY)});a.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey)return;e.preventDefault();pick();if(phone.matches||e.detail===0)go()});a.addEventListener('dblclick',function(e){e.preventDefault();if(!phone.matches)go()});
 a.addEventListener('keydown',function(e){if(e.key==='Enter'&&a.tagName==='TR'){e.preventDefault();go()}});a.addEventListener('focusin',pick)})}
function stat(root){var s=$('.sb span',root);if(!s||!root.id)return;if(!s._t)s._t=s.textContent;var n=$$('.it.sel',root).filter(function(x){return x.offsetParent}),x=n[0];if(!x){s.textContent=s._t;return}var p=x.dataset.photo&&PH.filter(function(q){return q[0]===x.dataset.photo})[0];s.textContent='1 object(s) selected'+(p?'  ('+p[2]+')':'')}
D.addEventListener('pointerdown',function(e){var s=e.target.closest&&e.target.closest('.sunk');if(s&&!e.target.closest('.it,th')&&e.offsetX<s.clientWidth){var w=s.closest('.win');$$('.it.sel',w).forEach(function(x){x.classList.remove('sel')});stat(w)}});
/* 열 제목을 누르면 정렬 */
D.addEventListener('click',function(e){var h=e.target.closest&&e.target.closest('table.lv th');if(!h)return;var t=h.closest('table'),i=h.cellIndex,b=$('tbody',t),d=h._d=!h._d;$$('tr',b).sort(function(x,y){var c=x.cells[i].textContent.localeCompare(y.cells[i].textContent,'ko',{numeric:true});return d?c:-c}).forEach(function(q){b.appendChild(q)});SFX.click()});
function prop(name,icon,rows){make({title:name+' Properties',ic:icon,w:310,snd:'open',html:'<div style="padding:8px 6px 0"><div class="tabsh"><button class="on">General</button></div><div class="tabp"><div class="row" style="gap:14px">'+ic(icon,32)+'<b>'+esc(name)+'</b></div><div class="hr"></div><dl class="pr">'+rows.map(function(q){return '<dt>'+q[0]+':</dt><dd>'+esc(q[1])+'</dd>'}).join('')+'</dl></div></div><div class="dlg-b" style="justify-content:flex-end;padding:8px 6px"><button class="btn def" data-close>OK</button></div>'})}
function chan(s){return CH.filter(function(c){return c.slug===s})[0]}
function plProp(s){var c=chan(s),t=TR.filter(function(q){return CH[q[0]]===c});prop(c.file,c.ic,[['Type','Playlist'],['Title',c.name],['Contains',t.length+' songs, '+c.photos.length+' photos'],['Location','C:\\PLAYLIST']])}
function onTV(s){var i=CH.indexOf(chan(s));run('w-tv');i===ch?play():tune(i,play)}
function picked(w){return $('.it.sel',w)}

/* 사진 */
var ph=D.getElementById('w-ph'),cur=0,vw=$('.viewer',ph);
function viewPhoto(n){cur=typeof n==='number'?(n+PH.length)%PH.length:PH.findIndex(function(p){return p[0]===n});var p=PH[cur],i=$('.pic img',vw);i.classList.remove('scan');i.src='/img/'+p[0]+'-1800.webp';i.alt=p[2];SFX.disk();if(!still){i.style.visibility='hidden';var go=function(){if(PH[cur]!==p)return;i.style.visibility='';void i.offsetWidth;i.classList.add('scan')};i.decode?i.decode().then(go,go):go()}$('.vcap',vw).textContent=p[1]+' — '+p[2]+', '+p[3]+' x '+p[4];$('.vnum',vw).textContent=(cur+1)+' / '+PH.length;$('.sunk',ph).hidden=true;$('.sunk',ph).style.display='none';vw.hidden=false;$('#w-ph>.sb').style.display='none';setTitle(ph,p[1]+' - Photos')}
function backPhoto(){vw.hidden=true;$('.sunk',ph).style.display='';$('.sunk',ph).hidden=false;$('#w-ph>.sb').style.display='';setTitle(ph,'Photos')}
$$('[data-v]',vw).forEach(function(b){b.onclick=function(){({prev:function(){viewPhoto(cur-1)},next:function(){viewPhoto(cur+1)},back:backPhoto,wall:function(){wallpaper(PH[cur][0]);SFX.ding()},show:function(){saver('photos',cur)}})[b.dataset.v]()}});
(function(){var x=0,p=$('.pic',vw);p.addEventListener('pointerdown',function(e){x=e.clientX});p.addEventListener('pointerup',function(e){var d=e.clientX-x;if(Math.abs(d)>40)viewPhoto(cur+(d<0?1:-1))});p.style.touchAction='pan-y'})();

/* TV */
var tv=D.getElementById('w-tv'),crt=$('.crt',tv),ch=+crt.dataset.ch,cv=$('canvas',crt),cx=cv.getContext('2d'),k=0,timer;
function noise(ms,done){if(still){done();return}cv.classList.add('on');var s=performance.now();(function f(t){var d=cx.createImageData(120,90);for(var i=0;i<d.data.length;i+=4){var v=Math.random()*255|0;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}cx.putImageData(d,0,0);if(t-s<ms)requestAnimationFrame(f);else{cv.classList.remove('on');done()}})(s)}
function phs(){return $$('img.ph',crt)}
function cycle(){clearInterval(timer);if(still)return;timer=setInterval(function(){if(tv.hidden)return;var p=phs();if(p.length<2)return;p[k].classList.remove('on');k=(k+1)%p.length;p[k].classList.add('on')},8000)}
function powerOn(){if(still)return;crt.classList.remove('pon');void crt.offsetWidth;crt.classList.add('pon')}
function tune(n,then){var f=$('iframe',crt);if(f)f.remove();ch=(n+CH.length)%CH.length;var c=CH[ch];SFX.static(380);noise(380,function(){phs().forEach(function(x){x.remove()});c.photos.forEach(function(p,i){var im=new Image();im.className='ph'+(i?'':' on');im.src='/img/'+p+'-900.webp';im.alt='';im.draggable=false;crt.insertBefore(im,$('.tg',crt))});
 k=0;$('.chn',crt).textContent='CH '+(ch+1);$('.nm',crt).textContent=c.name;setTitle(tv,'Slow Tiger TV - CH '+(ch+1));cycle();if(then)then()})}
function play(){if($('iframe',crt))return;var f=D.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+CH[ch].yt+'?autoplay=1';f.title=CH[ch].name;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;crt.appendChild(f);clearInterval(timer)}
$('[data-ch-prev]',tv).onclick=function(){tune(ch-1)};$('[data-ch-next]',tv).onclick=function(){tune(ch+1)};$('[data-play]',tv).onclick=play;$('[data-list]',tv).onclick=function(e){e.preventDefault();openList(CH[ch].slug)};cycle();
function full(){var b=$('.tvbox',tv);(b.requestFullscreen||b.webkitRequestFullscreen||function(){toggleMax(tv)}).call(b)}

/* 바탕화면·화면 보호기 */
var disp=store('st94-disp')||{w:null,s:'tigers',m:2};
function wallpaper(n){disp.w=n;store('st94-disp',disp);paint()}
function paint(){desk.style.backgroundImage=disp.w==='none'?'none':'url(/img/'+(disp.w||DATA.wall)+'-1800.webp)'}
if(disp.w)paint();
var tig=new Image();tig.src='/img/tiger-white.png';
function tigers(c){var x=c.getContext('2d'),W,H,S=[],on=true;function size(){W=c.width=c.clientWidth;H=c.height=c.clientHeight}size();for(var i=0;i<26;i++)S.push([Math.random()*2-1,Math.random()*2-1,Math.random()]);
 (function f(){if(!on||!c.isConnected)return;x.fillStyle='#000';x.fillRect(0,0,W,H);S.forEach(function(s){s[2]-=.0045;if(s[2]<.03){s[0]=Math.random()*2-1;s[1]=Math.random()*2-1;s[2]=1}var z=s[2],px=W/2+s[0]*W*.32/z,py=H/2+s[1]*H*.32/z,w=Math.min(W*.3,W*.018/z);x.globalAlpha=Math.min(1,(1-z)*1.6);if(tig.naturalWidth)x.drawImage(tig,px-w/2,py,w,w*tig.naturalHeight/tig.naturalWidth)});x.globalAlpha=1;requestAnimationFrame(f)})();return function(){on=false}}
var sv=null;
function saver(kind,start){if(sv)return;var el=D.createElement('div'),stop=function(){},t0=Date.now();el.className='saver';D.body.appendChild(el);sv=el;
 if(kind==='photos'){var i=start||0,a=null;var nx=function(){var im=new Image();im.src='/img/'+PH[i%PH.length][0]+'-1800.webp';im.alt='';i++;el.appendChild(im);im.onload=function(){requestAnimationFrame(function(){im.className='on'});if(a){var o=a;o.className='';setTimeout(function(){o.remove()},1500)}a=im}};nx();var tm=setInterval(nx,6000);stop=function(){clearInterval(tm)}}
 else{var c=D.createElement('canvas');el.appendChild(c);stop=tigers(c)}
 function end(e){if(e.type==='pointermove'&&(Date.now()-t0<800||Math.abs(e.movementX)+Math.abs(e.movementY)<4))return;e.preventDefault();e.stopPropagation();stop();el.remove();sv=null;['pointerdown','pointermove','keydown'].forEach(function(n){removeEventListener(n,end,true)});idle=Date.now()}
 ['pointerdown','keydown'].concat(start===undefined?['pointermove']:[]).forEach(function(n){addEventListener(n,end,true)})}
var idle=Date.now();['pointerdown','pointermove','keydown'].forEach(function(n){addEventListener(n,function(){idle=Date.now()},{passive:true})});
setInterval(function(){if(!sv&&!still&&disp.s!=='none'&&!D.hidden&&!$('iframe',crt)&&!D.body.classList.contains('booting')&&$('#off').hidden&&Date.now()-idle>disp.m*60000)saver(disp.s)},5000);
function display(){once('w-disp',function(){var d={w:disp.w||DATA.wall,s:disp.s,m:disp.m},stop=function(){};
 make({id:'w-disp',title:'Display Properties',ic:'display',w:340,html:'<div style="padding:8px 6px 0"><div class="tabsh"><button class="on">Background</button><button>Screen Saver</button></div><div class="tabp"><div class="mon"><div class="scr"></div></div><div class="gb"><b>Wallpaper</b><div class="lb"></div></div></div><div class="tabp" hidden><div class="mon"><div class="scr" style="background:#000"></div></div><div class="gb"><b>Screen Saver</b><div class="row"><select class="in" style="flex:1" aria-label="Screen Saver"><option value="none">(None)</option><option value="tigers">Flying Tigers</option><option value="photos">Photo Slide Show</option></select><button class="btn" data-pv>Preview</button></div><div class="row" style="margin-top:8px"><label for="wt">Wait:</label><input class="in" id="wt" type="number" min="1" max="60" style="width:56px"> minutes</div></div></div></div><div class="dlg-b" style="justify-content:flex-end;padding:8px 6px"><button class="btn def" data-ok>OK</button><button class="btn" data-close>Cancel</button><button class="btn" data-ap>Apply</button></div>',init:function(w){
  var P=$$('.tabp',w),T=$$('.tabsh button',w),s1=$$('.scr',w)[0],s2=$$('.scr',w)[1],lb=$('.lb',w),sel=$('select',w),wt=$('#wt',w);
  T.forEach(function(b,i){b.onclick=function(){T.forEach(function(x,j){x.classList.toggle('on',i===j);P[j].hidden=i!==j});if(i)pv()}});
  function pw(){s1.style.backgroundImage=d.w==='none'?'none':'url(/img/'+d.w+'-900.webp)';$$('button',lb).forEach(function(b){b.classList.toggle('on',b.dataset.n===d.w)})}
  function pv(){stop();s2.innerHTML='';if(d.s==='tigers'){var c=D.createElement('canvas');s2.appendChild(c);stop=tigers(c)}else if(d.s==='photos')s2.innerHTML='<img alt="" src="/img/'+PH[0][0]+'-900.webp">'}
  lb.innerHTML='<button data-n="none">(None)</button>'+PH.map(function(p){return '<button data-n="'+p[0]+'">'+p[1]+'</button>'}).join('');$$('button',lb).forEach(function(b){b.onclick=function(){d.w=b.dataset.n;pw()}});
  sel.value=d.s;wt.value=d.m;sel.onchange=function(){d.s=sel.value;pv()};$('[data-pv]',w).onclick=function(){if(d.s!=='none')setTimeout(function(){saver(d.s)},150)};
  function ap(){d.m=Math.max(1,Math.min(60,+wt.value||2));disp={w:d.w,s:d.s,m:d.m};store('st94-disp',disp);paint()}
  $('[data-ap]',w).onclick=ap;$('[data-ok]',w).onclick=function(){ap();stop();close(w)};pw()}})})}
function datetime(){once('w-time',function(){var M=['January','February','March','April','May','June','July','August','September','October','November','December'],n=new Date(),y=n.getFullYear(),m=n.getMonth();
 make({id:'w-time',title:'Date/Time Properties',ic:'clock',w:380,html:'<div style="padding:12px 10px 4px" class="row dtw"><div class="gb" style="margin:0"><b>Date</b><div class="row" style="margin-bottom:6px"><select class="in" style="width:96px" aria-label="Month">'+M.map(function(a,i){return '<option value="'+i+'">'+a+'</option>'}).join('')+'</select><input class="in" type="number" aria-label="Year" style="width:60px"></div><div class="cal"></div></div><div class="gb" style="margin:0;flex:1;align-self:stretch;text-align:center"><b>Time</b><svg viewBox="-50 -50 100 100" style="width:112px;max-width:100%"></svg><p class="dt"></p></div></div><div class="dlg-b" style="justify-content:flex-end;padding-right:10px"><button class="btn def" data-close>OK</button></div>',init:function(w){var s=$('select',w),yr=$('input',w),c=$('.cal',w),sg=$('svg[viewBox^="-50"]',w);s.value=m;yr.value=y;
  function cal(){var h='SMTWTFS'.split('').map(function(a){return '<i>'+a+'</i>'}).join(''),f=new Date(yr.value,s.value,1).getDay(),L=new Date(yr.value,+s.value+1,0).getDate();for(var i=0;i<42;i++){var q=i-f+1;h+='<b'+(q===n.getDate()&&+s.value===m&&+yr.value===y?' class="now"':'')+'>'+(q>0&&q<=L?q:'')+'</b>'}c.innerHTML=h}
  s.onchange=yr.oninput=cal;cal();function tk(){if(!w.isConnected)return;var t=new Date(),h='';for(var i=0;i<60;i++){var a=i*6*Math.PI/180,r=i%5?1:2.4;h+='<rect x="'+(Math.sin(a)*43-r/2)+'" y="'+(-Math.cos(a)*43-r/2)+'" width="'+r+'" height="'+r+'" fill="'+(i%5?'#808080':'#008080')+'"/>'}
   function hd(a,l,b,f){return '<path d="M0 -'+l+'L'+b+' 0L0 '+b*2+'L-'+b+' 0z" fill="'+f+'" stroke="#000" stroke-width=".6" transform="rotate('+a+')"/>'}
   sg.innerHTML=h+hd(t.getHours()*30+t.getMinutes()/2,24,3.4,'#008080')+hd(t.getMinutes()*6,36,2.8,'#008080')+'<path d="M0 8V-38" stroke="#000" transform="rotate('+t.getSeconds()*6+')"/>';$('.dt',w).textContent=t.toLocaleTimeString('en-US');setTimeout(tk,1000-t.getMilliseconds())}tk()}})})}
function shutdown(){if($('.dither'))return;var d=D.createElement('div');d.className='dither';desk.appendChild(d);D.body.classList.add('modal');
 var w=make({title:'Shut Down Slow Tiger',ic:'power',snd:'ask',modal:1,notab:1,w:330,html:'<div class="dlg">'+ic('power',32)+'<div><p>Are you sure you want to:</p><div style="margin-top:6px"><label class="rad"><input type="radio" name="sd" value="off" checked><span><u>S</u>hut down the computer?</span></label><label class="rad"><input type="radio" name="sd" value="re"><span><u>R</u>estart the computer?</span></label><label class="rad"><input type="radio" name="sd" value="dos"><span>Restart in <u>D</u>OS mode?</span></label></div></div></div><div class="dlg-b"><button class="btn def" data-yes>Yes</button><button class="btn" data-close>No</button></div>',init:function(w){$('[data-yes]',w).onclick=function(){var v=$('input:checked',w).value;d.remove();D.body.classList.remove('modal');w.remove();wins.splice(wins.indexOf(w),1);visible().forEach(function(x){x.hidden=true});D.body.classList.add('wait');SFX.shutdown();try{sessionStorage.removeItem('st94-on');if(v==='dos')sessionStorage.setItem('st94-on','1')}catch(e){}
  setTimeout(function(){D.body.classList.remove('wait');if(v==='off')$('#off').hidden=false;else if(v==='dos')dosFull();else location.href='/'},1500)}}});w.style.zIndex=8950}
$('#off').onclick=function(){location.href='/'};

/* ---------- 창 메뉴 내용 ---------- */
function closeItem(w,t){return {t:t||'Close',f:function(){close(w)}}}
var aboutIt={t:'About Slow Tiger 94',f:A.about},helpIt={t:'Help Topics',f:A.help};
function openPick(w){return {t:'Open',off:!picked(w),f:function(){picked(w)._go()}}}
function findDlg(w){make({title:'Find',ic:'find',notab:1,w:320,html:'<div class="row" style="padding:12px 10px"><label>Fi<u>n</u>d what:</label><input class="in" style="flex:1;min-width:0"><button class="btn def">Find Next</button></div>',init:function(x){var i=$('input',x),at=0;function go(){var q=i.value.toLowerCase();if(!q)return;var tw=D.createTreeWalker($('.note',w),NodeFilter.SHOW_TEXT),n,hits=[];while(n=tw.nextNode()){var p=-1;while((p=n.data.toLowerCase().indexOf(q,p+1))>=0)hits.push([n,p])}if(!hits.length){msg('Notepad','note','<p>Cannot find "'+esc(i.value)+'"</p>');return}var h=hits[at++%hits.length],r=D.createRange();r.setStart(h[0],h[1]);r.setEnd(h[0],h[1]+q.length);var s=getSelection();s.removeAllRanges();s.addRange(r);h[0].parentElement.scrollIntoView({block:'center'})}$('.btn',x).onclick=go;i.oninput=function(){at=0};i.onkeydown=function(e){if(e.key==='Enter')go()};setTimeout(function(){i.focus()},40)}})}
function notepad(w){return {File:[{t:'New',off:1},{t:'Open...',f:function(){run('w-pl')}},{t:'Save',off:1}].concat(w.dataset.slug?[0,{t:'Play on Slow Tiger TV',f:function(){onTV(w.dataset.slug)}},{t:'Watch on YouTube',f:function(){ext('https://www.youtube.com/watch?v='+CH.filter(function(c){return c.slug===w.dataset.slug})[0].yt)}}]:[]).concat([0,closeItem(w,'Exit')]),
 Edit:[{t:'Undo',k:'Ctrl+Z',off:1},0,{t:'Cut',k:'Ctrl+X',off:1},{t:'Copy',k:'Ctrl+C',off:!String(getSelection()),f:function(){try{navigator.clipboard.writeText(String(getSelection()))}catch(e){}}},{t:'Paste',k:'Ctrl+V',off:1},0,{t:'Select All',f:function(){getSelection().selectAllChildren($('.note',w))}},0,{t:'Word Wrap',ck:!w.classList.contains('nowrap'),f:function(){w.classList.toggle('nowrap')}}],
 Search:[{t:'Find...',f:function(){findDlg(w)}}],Help:[helpIt,0,aboutIt]}}
var MENUS={
 'w-tv':function(w){return {File:[{t:$('iframe',crt)?'Playing':'Play',off:!!$('iframe',crt),f:play},{t:'Stop',off:!$('iframe',crt),f:function(){$('iframe',crt).remove();cycle()}},0,{t:'Track List',f:function(){openList(CH[ch].slug)}},{t:'Watch on YouTube',f:function(){ext('https://www.youtube.com/watch?v='+CH[ch].yt)}},0,closeItem(w,'Exit')],Channel:CH.map(function(c,i){return {t:(i+1)+'  '+c.en,dot:i===ch,f:function(){tune(i)}}}).concat([0,{t:'Previous',k:'←',f:function(){tune(ch-1)}},{t:'Next',k:'→',f:function(){tune(ch+1)}}]),View:[{t:'Full Screen',f:full},{t:'Maximize',ck:w.classList.contains('max'),off:phone.matches,f:function(){toggleMax(w)}}],Help:[helpIt,0,aboutIt]}},
 'w-pl':function(w){var a=w.classList.contains('asicons');return {File:[openPick(w),0,closeItem(w)],Edit:[{t:'Find Song...',f:A.find}],View:[{t:'Large Icons',dot:a,f:function(){w.classList.add('asicons')}},{t:'Details',dot:!a,f:function(){w.classList.remove('asicons')}}],Help:[helpIt,0,aboutIt]}},
 'w-ph':function(w){var v=!vw.hidden;return {File:[v?{t:'Back to Folder',f:backPhoto}:openPick(w),{t:'Set As Wallpaper',off:!v&&!picked(w),f:function(){wallpaper(v?PH[cur][0]:picked(w).dataset.photo)}},0,closeItem(w)],Edit:[{t:'Previous Photo',off:!v,k:'←',f:function(){viewPhoto(cur-1)}},{t:'Next Photo',off:!v,k:'→',f:function(){viewPhoto(cur+1)}}],View:[{t:'Slide Show',f:function(){saver('photos',v?cur:0)}}],Help:[helpIt,0,aboutIt]}},
 'w-bin':function(w){var p=picked(w);return {File:[{t:'Restore',off:!p,f:function(){unbin([picked(w).dataset.rs])}},{t:'Restore All',off:!bin.length,f:function(){unbin(bin.slice())}},0,closeItem(w)],Edit:[{t:'Undo Delete',off:!bin.length,f:function(){unbin([bin[bin.length-1]])}}],View:[{t:'Details',dot:1}],Help:[helpIt,0,aboutIt]}},
 com:function(w){return {File:[openPick(w),0,closeItem(w)],View:[{t:'Large Icons',dot:1}],Help:[helpIt,0,aboutIt]}},
 doom:function(w){return {File:[{t:'Restart',f:function(){w._again()}},0,closeItem(w,'Exit')],View:[{t:'Full Screen',f:function(){w._full()}},{t:'Maximize',ck:w.classList.contains('max'),off:phone.matches,f:function(){toggleMax(w)}}],Help:[{t:'About DOOM',f:function(){msg('About DOOM','doom','<p><b>DOOM</b> (1993) Shareware Episode</p><p>Game data (C) 1993 id Software.</p><p style="margin-top:8px">원본 C 소스를 브라우저용으로 빌드했어요.<br>Engine: doomgeneric, GPL-2.0. <a href="https://github.com/wondesignstudio/cbswim/tree/main/src/doom" target="_blank" rel="noopener">Source code</a></p>')}}]}},
 bbs:function(w){return {File:[{t:'Write',f:function(){$('[data-b=w]',w).click()}},0,closeItem(w,'Hang Up')],View:[{t:'Refresh',f:function(){w._reload()}}],Help:[helpIt,0,aboutIt]}},
 note:notepad};
function startItems(){return [{t:'Programs',ic:'folder',sub:[{t:'Slow Tiger TV',ic:'tv',f:function(){run('w-tv')}},{t:'Photos',ic:'camera',f:function(){run('w-ph')}},{t:'Notepad',ic:'note',f:function(){run('w-ab')}},{t:'Guestbook',ic:'bbs',f:A.bbs},{t:'DOOM',ic:'doom',f:A.doom},{t:'DOS Prompt',ic:'dos',f:A.dos},AG.item()]},
 {t:'Documents',ic:'note',sub:CH.map(function(c){return {t:c.file,ic:c.ic,f:function(){openList(c.slug)}}})},
 {t:'Settings',ic:'gear',sub:[{t:'Display',ic:'display',f:display},{t:'Date/Time',ic:'clock',f:datetime}]},
 {t:'Find',ic:'find',f:A.find},
 {t:'Online',ic:'globe',sub:[{t:'YouTube',ic:'globe',f:A.yt},{t:'Instagram',ic:'camera',f:function(){ext(URL_.ig)}},{t:'Threads',ic:'note',f:function(){ext(URL_.th)}},{t:'Contact...',ic:'mail',f:function(){run('w-ct')}}]},
 {t:'Help',ic:'help',f:A.help},{t:'Run...',ic:'run',f:A.run},0,{t:'Shut Down...',ic:'power',f:shutdown}]}
sb.onclick=function(){var o=sb.classList.contains('on');hideMenus();if(!o){popup(startItems(),2,0,{start:1});sb.classList.add('on');sb.setAttribute('aria-expanded','true')}};

/* ---------- 바탕화면 아이콘 ---------- */
var icos=$$('.ico'),pos=store('st94-icons')||{};
function sel(l){icos.forEach(function(x){x.classList.toggle('sel',l.indexOf(x)>=0)})}
function act(a){if(a.dataset.slug)openList(a.dataset.slug);else run(a.dataset.open)}
function lay(){icos.forEach(function(a){var p=!phone.matches&&pos[a.dataset.k];if(p){a._x=p[0];a._y=p[1];a.style.transform='';var W=desk.clientWidth,H=desk.clientHeight,l=a.offsetLeft,t=a.offsetTop;a._x=Math.max(-l,Math.min(W-l-76,a._x));a._y=Math.max(-t,Math.min(H-t-56,a._y));a.style.transform='translate('+a._x+'px,'+a._y+'px)'}else{a._x=a._y=0;a.style.transform=''}})}
lay();
icos.forEach(function(a){a.draggable=false;var moved=false;
 a.addEventListener('pointerdown',function(e){if(e.button||phone.matches)return;moved=false;if(!a.classList.contains('sel'))sel([a]);var x=e.clientX,y=e.clientY,g=icos.filter(function(i){return i.classList.contains('sel')});a.setPointerCapture(e.pointerId);
  function mv(v){var dx=v.clientX-x,dy=v.clientY-y;if(!moved&&Math.abs(dx)+Math.abs(dy)<5)return;moved=true;g.forEach(function(i){i.classList.add('drag');i.style.transform='translate('+(i._x+dx)+'px,'+(i._y+dy)+'px)';i._n=[i._x+dx,i._y+dy]})}
  function up(v){a.removeEventListener('pointermove',mv);a.removeEventListener('pointerup',up);g.forEach(function(i){i.classList.remove('drag');if(moved&&i._n)pos[i.dataset.k]=i._n});if(moved){var bn=D.elementsFromPoint(v.clientX,v.clientY).filter(function(q){return q.closest&&q.closest('.ico')&&q.closest('.ico').dataset.k==='w-bin'})[0];if(bn&&a.dataset.k!=='w-bin'){g.forEach(function(i){delete pos[i.dataset.k]});lay();toBin(g)}store('st94-icons',pos);lay()}}
  a.addEventListener('pointermove',mv);a.addEventListener('pointerup',up)});
 a.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey)return;e.preventDefault();if(moved)return;sel([a]);if(phone.matches||e.detail===0)act(a)});
 a.addEventListener('dblclick',function(e){e.preventDefault();if(!phone.matches)act(a)});
 a.addEventListener('contextmenu',function(e){e.preventDefault();sel([a]);popup([{t:'Open',f:function(){act(a)}}].concat(a.dataset.slug?[{t:'Play on TV',f:function(){onTV(a.dataset.slug)}}]:[],[0,{t:'Delete',f:function(){toBin([a])}},0,{t:'Properties',f:function(){a.dataset.slug?plProp(a.dataset.slug):prop($('span',a).textContent,a.dataset.ic,[['Type',a.dataset.d],['Location','Desktop']])}}]),e.clientX,e.clientY)});
 a.addEventListener('focus',function(){if(!a.classList.contains('sel'))sel([a])})});
function bare(e){return e.target===desk||e.target.classList.contains('icons')}
desk.addEventListener('pointerdown',function(e){if(!bare(e)||e.button)return;sel([]);focus(null);if(phone.matches)return;var b=null,x=e.clientX,y=e.clientY;
 function mv(v){if(!b){b=D.createElement('div');b.className='band';desk.appendChild(b)}var l=Math.min(x,v.clientX),t=Math.min(y,v.clientY),r=Math.max(x,v.clientX),m=Math.max(y,v.clientY);b.style.cssText='left:'+l+'px;top:'+t+'px;width:'+(r-l)+'px;height:'+(m-t)+'px';sel(icos.filter(function(i){var q=i.getBoundingClientRect();return q.left<r&&q.right>l&&q.top<m&&q.bottom>t}))}
 function up(){removeEventListener('pointermove',mv);removeEventListener('pointerup',up);if(b)b.remove()}addEventListener('pointermove',mv);addEventListener('pointerup',up)});
desk.addEventListener('contextmenu',function(e){if(!bare(e))return;e.preventDefault();popup([{t:'Arrange Icons',f:function(){pos={};store('st94-icons',pos);lay()}},{t:'Refresh',f:function(){busy(200);SFX.disk()}},0,{t:'Next Wallpaper',f:function(){var i=PH.findIndex(function(p){return p[0]===(disp.w||DATA.wall)});wallpaper(PH[(i+1)%PH.length][0])}},0,{t:'Properties',f:display}],e.clientX,e.clientY)});

/* 휴지통 */
var bin=store('st94-bin')||[],bw=D.getElementById('w-bin');
function binPaint(){icos.forEach(function(a){a.style.display=bin.indexOf(a.dataset.k)>=0?'none':''});var u=$('.ico[data-k="w-bin"] use');if(u)u.setAttribute('href','#i-recycle'+(bin.length?'f':''));if(!bw)return;
 $('tbody',bw).innerHTML=bin.map(function(k){var a=icos.filter(function(i){return i.dataset.k===k})[0];return a?'<tr class="it" data-rs="'+k+'"><td><a>'+ic(a.dataset.ic,16)+esc($('span',a).textContent)+'</a></td><td>Desktop</td><td>'+(a.dataset.slug?'Shortcut':'Program')+'</td></tr>':''}).join('');items(bw);var s=$('.sb span',bw);s._t=bin.length+' object(s)';s.textContent=s._t;lay()}
function unbin(l){bin=bin.filter(function(k){return l.indexOf(k)<0});store('st94-bin',bin);SFX.restore();binPaint()}
function toBin(g){var no=g.filter(function(a){return /^(com|w-bin)$/.test(a.dataset.k)})[0],n=$('span',g[0]).textContent;if(no){msg('Error Deleting File','computer','<p>Cannot delete '+esc($('span',no).textContent)+': Access is denied.</p><p>This item is required by Slow Tiger 94.</p>',0,'chord');return}
 msg('Confirm File Delete','recycle','<p>Are you sure you want to send '+(g.length>1?'these '+g.length+' items':"'"+esc(n)+"'")+' to the Recycle Bin?</p>',[['Yes',function(){g.forEach(function(a){if(bin.indexOf(a.dataset.k)<0)bin.push(a.dataset.k)});store('st94-bin',bin);SFX.disk();SFX.close();binPaint()}],['No']],'ask')}
if(bw)bw.addEventListener('dblclick',function(e){var t=e.target.closest('[data-rs]');if(t)unbin([t.dataset.rs])});

/* 작업 표시줄 우클릭: 창 정렬 */
function open_(){return visible().filter(function(w){return !w.classList.contains('dw')}).sort(function(a,b){return a.style.zIndex-b.style.zIndex})}
function tile(v){var l=open_(),W=desk.clientWidth,H=desk.clientHeight,n=l.length;if(!n)return;SFX.max();var c=v?Math.ceil(Math.sqrt(n)):Math.floor(Math.sqrt(n)),rw=Math.ceil(n/c);l.reverse().forEach(function(w,i){w.classList.remove('max');var q=Math.floor(i/rw),inC=Math.min(rw,n-q*rw);w.style.left=Math.round(q*W/c)+'px';w.style.width=Math.round(W/c)+'px';w.style.top=Math.round((i%rw)*H/inC)+'px';w.style.height=Math.round(H/inC)+'px'})}
$('.task').addEventListener('contextmenu',function(e){e.preventDefault();if(e.target.closest('.tabs .btn,.start'))return;var n=open_().length;popup([{t:'Cascade',off:!n||phone.matches,f:function(){SFX.max();open_().forEach(function(w,i){w.classList.remove('max');w.style.left=100+i*26+'px';w.style.top=8+i*26+'px';w.style.width=Math.min(560,desk.clientWidth-240)+'px';w.style.height=Math.min(440,desk.clientHeight-140)+'px';w.style.zIndex=++Z;fit(w)})}},{t:'Tile Horizontally',off:!n||phone.matches,f:function(){tile(0)}},{t:'Tile Vertically',off:!n||phone.matches,f:function(){tile(1)}},0,{t:'Minimize All Windows',off:!visible().length,f:function(){SFX.min();visible().forEach(function(w){if(w.dataset.notab)return;w.hidden=true;w.dataset.min='1';w.classList.remove('top')});draw()}},0,{t:'Adjust Date/Time',f:datetime},{t:'Properties',f:display}],e.clientX,e.clientY,{up:1})});

/* DOS */
function term(el,bye){var out=D.createElement('div'),ln=D.createElement('div'),dir='C:\\',hist=[],hi=0;el.classList.add('dos');ln.className='ln';ln.innerHTML='<span></span><input autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="DOS command">';el.appendChild(out);el.appendChild(ln);var i=$('input',ln);
 function p(t){out.appendChild(D.createTextNode(t+'\n'));el.scrollTop=1e6}
 function pr(){$('span',ln).textContent=dir+'>'}function pad(s,n){s=String(s);while(s.length<n)s+=' ';return s}function lp(s,n){s=String(s);while(s.length<n)s=' '+s;return s}function num(n){return String(n).replace(/\B(?=(\d{3})+$)/g,',')}
 function f8(f){var q=f.split('.');return pad(q[0],9)+pad(q[1]||'',4)}
 var C={help:function(){p('DIR          List files\nCD PHOTOS    Open the photo directory\nTYPE name    Read a text file      (TYPE XMAS2012)\nPLAY name    Play on Slow Tiger TV (PLAY SUNSET)\nVIEW name    Open a photo          (VIEW XMAS_LIB)\nBBS          Sign the guestbook\nDOOM         You know what this does\nTIGER        Meet the tiger\nVER  DATE  TIME  CLS  EXIT')},
 dir:function(){var n=0,b=0;p('\n Volume in drive C is SLOWTIGER\n Directory of '+dir+'\n');if(dir==='C:\\PHOTOS'){PH.forEach(function(q){p(f8(q[1])+lp(num(q[5]),12)+'  '+q[3]+'x'+q[4]);n++;b+=q[5]})}else{p(pad('PHOTOS',13)+lp('<DIR>',12)+'  '+PH.length+' photos');CH.forEach(function(c,k){var t=TR.filter(function(q){return q[0]===k}).length;p(f8(c.key.toUpperCase()+'.TXT')+lp(t+' songs',12)+'  '+c.name);n++});p(f8('ABOUT.TXT'));n++}
  p(lp(n,9)+' file(s)'+(b?lp(num(b),13)+' bytes':''))},
 cd:function(q){q=q.replace(/\\/g,'');if(!q){p(dir);return}if(q==='..'){dir='C:\\'}else if(q==='photos')dir='C:\\PHOTOS';else p('Invalid directory')},
 type:function(q){q=q.replace(/\.txt$/,'');if(q==='about'){p($('#w-ab .note').innerText.trim());return}var k=CH.findIndex(function(c){return c.key===q});if(k<0){p(q?'File not found - '+q.toUpperCase():'Required parameter missing');return}p('\n'+CH[k].name+'\n\n'+CH[k].story.join('\n')+'\n');TR.filter(function(t){return t[0]===k}).forEach(function(t){p(' '+lp(Math.floor(t[3]/60),2)+':'+('0'+t[3]%60).slice(-2)+'  '+t[1]+' - '+t[2])})},
 play:function(q){var c=CH.filter(function(c,k){return c.key===q.replace(/\..*/,'')||String(k+1)===q})[0];if(!c){p('Usage: PLAY '+CH.map(function(c){return c.key.toUpperCase()}).join(' | '));return}p('Now playing '+c.name+'...');if(bye.full){location.href='/playlist/'+c.slug+'/'}else onTV(c.slug)},
 view:function(q){q=q.replace(/\..*/,'').toUpperCase();var n=PH.findIndex(function(x){return x[1].split('.')[0]===q});if(n<0){p('File not found');return}if(bye.full)saver('photos',n);else{run('w-ph');viewPhoto(n)}},
 tiger:function(){p('\n      /\\_/\\\n     ( o.o )  어흥.\n      > ^ <   천천히 듣고 가세요.\n')},
 ver:function(){p('\nSlow Tiger 94. [Version 4.00.1994]\n')},date:function(){p('Current date is '+new Date().toLocaleDateString('en-US',{weekday:'short',month:'2-digit',day:'2-digit',year:'numeric'}))},time:function(){p('Current time is '+new Date().toLocaleTimeString('en-US'))},
 cls:function(){out.textContent=''},exit:function(){bye()},win:function(){bye()},doom:function(){if(bye.full){p('This program requires Slow Tiger 94. Type EXIT first.');return}p('Loading DOOM...');doom()},bbs:function(){if(bye.full){p('This program requires Slow Tiger 94. Type EXIT first.');return}p('Dialing...');bbs()},format:function(){p('호랑이가 드라이브 위에 누워 있어서 포맷할 수 없어요.')}};C.ls=C.dir;
 i.addEventListener('keydown',function(e){e.stopPropagation();if(e.key==='Enter'){var v=i.value,q=v.trim().toLowerCase(),c=q.split(/\s+/)[0],r=q.slice(c.length).trim();i.value='';p($('span',ln).textContent+v);if(q){hist.push(v);hi=hist.length;if(/^cd[.\\]/.test(c)){r=c.slice(2)+r;c='cd'}C[c]?C[c](r):p('Bad command or file name')}pr();el.scrollTop=1e6}
  else if(e.key==='ArrowUp'||e.key==='ArrowDown'){e.preventDefault();hi=Math.max(0,Math.min(hist.length,hi+(e.key==='ArrowUp'?-1:1)));i.value=hist[hi]||''}else if(e.key==='Escape')i.value=''});
 el.addEventListener('click',function(){if(!String(getSelection()))i.focus()});p('Slow Tiger 94\n(C)Copyright Slow Tiger 1994.\n\nType HELP to begin.\n');pr();setTimeout(function(){i.focus()},50)}
function dosWin(){once('w-dos',function(){make({id:'w-dos',dw:false,title:'DOS Prompt',ic:'dos',w:560,h:350,html:'<div></div>',init:function(w){term($('.wb>div',w),function(){close(w)})}})})}
function dosFull(){var f=D.createElement('div');f.className='dosfull';D.body.appendChild(f);function bye(){location.href='/'}bye.full=1;term(f,bye)}

/* DOOM (1993). 창을 열 때만 내려받아요 */
function doom(){once('w-doom',function(){make({id:'w-doom',dw:false,title:'DOOM',ic:'doom',kind:'doom',w:654,h:548,menu:['File','View','Help'],html:'<div class="dm" tabindex="0"><canvas width="320" height="200"></canvas><pre></pre><div class="tp"><div class="pad">'+[['▲','173','u'],['◀','172','l'],['▶','174','r'],['▼','175','d']].map(function(k){return '<button data-c="'+k[1]+'" class="k'+k[2]+'">'+k[0]+'</button>'}).join('')+'</div><div class="act"><button data-c="27">Esc</button><button data-c="13">Enter</button><button data-c="162">Open</button><button data-c="163" class="fire">Fire</button></div></div></div><div class="sb"><span>Arrows/WASD move, Ctrl or click fire, Space open, Shift run</span><span>Shareware</span></div>',init:function(w){
 var el=$('.dm',w),pre=$('pre',w),cv=$('canvas',w),g=null,L=[],K={ArrowUp:173,ArrowDown:175,ArrowLeft:172,ArrowRight:174,Control:163,' ':162,Shift:182,Alt:184,Enter:13,Escape:27,Tab:9,Backspace:127,PageUp:0,F1:187,F2:188,F3:189,F4:190,F5:191,F6:192,F7:193,F8:194,F9:195,F10:196,F11:215},WA={KeyW:173,KeyS:175,KeyA:160,KeyD:161};
 function say(t){pre.textContent=L.concat(t||[]).slice(-22).join('\n')}
 function go(){L=['C:\\GAMES\\DOOM>doom',''];cv.style.visibility='hidden';pre.hidden=false;say();var ln=[];g=SlowDoom({canvas:cv,volume:function(){var s=SFX.state;return s.mute?0:s.vol},progress:function(p){if(p)say('Loading DOOM1.WAD  '+Math.round(p*100)+'%')},print:function(s){ln.push(s.slice(0,76))},quit:function(){g=null;if(w.isConnected)close(w)}});w._g=g;
  g.ready.then(function(){L.push('Loading DOOM1.WAD  100%');var i=0,q=g;q.pause(true);(function f(){if(g!==q)return;if(i<ln.length){L.push(ln[i++]);say();setTimeout(f,38)}else setTimeout(function(){if(g!==q)return;pre.hidden=true;cv.style.visibility='';q.pause(!live());el.focus()},350)})()},function(){L.push('','인터넷 연결을 확인하고 다시 열어 주세요.');say();g=null})}
 function live(){return !w.hidden&&w.classList.contains('top')&&!D.hidden}
 var iv=setInterval(function(){if(g&&pre.hidden)g.pause(!live())},150);
 function kd(e,d){if(!g||!live()||/INPUT|SELECT/.test(e.target.tagName)||pops.length||e.metaKey)return;var c=K[e.key],b=WA[e.code];if(!c&&e.key.length===1&&e.key.charCodeAt(0)<127)c=e.key.toLowerCase().charCodeAt(0);if(!c&&!b)return;e.preventDefault();if(c)g.key(d,c);if(b)g.key(d,b)}
 var a=function(e){kd(e,1)},b=function(e){kd(e,0)},bl=function(){if(g)g.release()};D.addEventListener('keydown',a);D.addEventListener('keyup',b);addEventListener('blur',bl);
 cv.addEventListener('pointerdown',function(e){if(g&&e.pointerType==='mouse'){var q=g,t=Date.now();q.key(1,163);el.focus();addEventListener('pointerup',function u(){removeEventListener('pointerup',u);setTimeout(function(){q.key(0,163)},Math.max(0,90-(Date.now()-t)))})}});cv.addEventListener('contextmenu',function(e){e.preventDefault()});
 $$('.tp button',w).forEach(function(q){var c=+q.dataset.c;q.addEventListener('pointerdown',function(e){e.preventDefault();q.setPointerCapture(e.pointerId);if(g)g.key(1,c)});['pointerup','pointercancel'].forEach(function(n){q.addEventListener(n,function(){if(g)g.key(0,c)})});q.addEventListener('contextmenu',function(e){e.preventDefault()})});
 w._end=function(){clearInterval(iv);D.removeEventListener('keydown',a);D.removeEventListener('keyup',b);removeEventListener('blur',bl);if(g)g.end();g=null};w._full=function(){(el.requestFullscreen||el.webkitRequestFullscreen||function(){toggleMax(w)}).call(el)};
 w._again=function(){if(g)g.end();go()};
 if(window.SlowDoom)setTimeout(go,60);else{var s=D.createElement('script');s.src='/doom/doom.js';s.onload=go;D.head.appendChild(s)}
}})})}

/* 슬로우텔: PC통신처럼 전화를 걸어 접속하는 방명록 */
var called=false;
function bbs(){once('w-bbs',function(){make({id:'w-bbs',dw:false,title:'SlowTel - Guestbook',ic:'bbs',kind:'bbs',w:600,h:490,menu:['File','View','Help'],html:'<div class="vbar"><button class="btn" data-b="w">Write</button><button class="btn" data-b="p">◀ Prev</button><button class="btn" data-b="n">Next ▶</button><button class="btn" data-b="x">Hang Up</button></div><div class="dos tel"><div></div><div class="ln"><span></span><input autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="명령어" enterkeyhint="enter"></div></div><div class="sb"><span>Offline</span><span>14400 bps</span></div>',init:function(w){
 var el=$('.tel',w),out=el.firstChild,lb=$('.ln span',w),i=$('.ln input',w),st=$('.sb span',w),data=null,pg=0,PER=5,mode='dial',dr={},hush=function(){},T=[];
 function add(t,c){var d=D.createElement('div');if(c)d.className=c;d.textContent=t||' ';out.appendChild(d);el.scrollTop=1e6;return d}
 function ask(t,m,max){mode=m;$('[data-b=w]',w).textContent=/^[nmsy]$/.test(m)?'Enter':'Write';lb.textContent=t;i.maxLength=max||20;i.value='';el.scrollTop=1e6;if(!phone.matches)i.focus()}
 function wd(s){var n=0;for(var k=0;k<s.length;k++)n+=s.charCodeAt(k)>255?2:1;return n}
 function when(t){var d=new Date(t);return (d.getMonth()+1)+'/'+d.getDate()+' '+('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2)}
 function rule(){var d=add('','hr1');return d}
 function list(){out.textContent='';add('슬로우텔  방명록','ti');add('다녀간 흔적이나 듣고 싶은 노래를 남겨 주세요.','dim');rule();
  if(!data.items.length)add('아직 아무도 다녀가지 않았어요. 첫 번째로 남겨 보세요.');
  data.items.slice(pg*PER,pg*PER+PER).forEach(function(q,k){var h=add('','hd');h.innerHTML='<b></b><i></i><em></em>';h.children[0].textContent=data.total-pg*PER-k;h.children[1].textContent=q.n;h.children[2].textContent=when(q.t);add(q.m,'bd');if(q.s)add('♪ 신청곡: '+q.s,'sg')});
  rule();add('W 글쓰기   P 이전   N 다음   X 종료      '+(pg+1)+' / '+pages()+' 쪽','dim');ask('선택 > ','cmd')}
 function pages(){return Math.max(1,Math.ceil(data.items.length/PER))}
 function mine(){return store('st94-gb')||[]}
 function load(){return fetch('/api/guestbook/').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){var have={};j.items.forEach(function(q){have[q.t]=1});mine().forEach(function(q){if(!have[q.t]&&Date.now()-q.t<72e5){j.items.unshift(q);j.total++}});j.items.sort(function(a,b){return b.t-a.t});data=j;pg=0;list()}).catch(function(){st.textContent='Offline';add('');add('NO CARRIER','er');add('지금은 연결이 안 돼요. 잠시 뒤에 다시 걸어 주세요.');ask('다시 걸기 R, 종료 X > ','dead')})}
 function on(){T.forEach(clearTimeout);T=[];hush();mode='wait';called=true;st.textContent='Connected';add('CONNECT 14400','ok');add('');add('슬로우텔에 접속하고 있어요...');lb.textContent='';load()}
 function dial(){out.textContent='';st.textContent='Dialing 01410...';mode='dial';lb.textContent='';hush=called?function(){}:SFX.modem();var S=called||still?[[0,'ATDT 01410'],[500]]:[[0,'ATZ'],[250,'OK'],[600,'ATDT 01410'],[1100,'(아무 키나 누르면 바로 접속해요)','dim'],[4900]];S.forEach(function(s){T.push(setTimeout(function(){s[1]?add(s[1],s[2]):on()},s[0]))})}
 function post(){mode='wait';lb.textContent='';add('등록하고 있어요...','dim');fetch('/api/guestbook/',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(dr)}).then(function(r){return r.json().then(function(j){if(!r.ok)throw j.error||'등록하지 못했어요. 잠시 뒤에 다시 해 주세요.';return j})}).then(function(j){var m=mine();m.unshift(j.item);store('st94-gb',m.slice(0,10));data.items.unshift(j.item);data.total++;pg=0;SFX.ding();list();add('남겨 주셔서 고마워요.','ok')}).catch(function(e){SFX.chord();add(typeof e==='string'?e:'등록하지 못했어요. 잠시 뒤에 다시 해 주세요.','er');ask('선택 > ','cmd')})}
 function cmd(v){v=v.trim();var k=v.toLowerCase()[0]||'';
  if(mode==='dial'){on();return}if(mode==='wait')return;
  if(mode==='dead'){k==='x'?close(w):dial();return}
  if(mode==='cmd'){if(k==='w'||k==='ㅈ'){dr={};out.textContent='';add('글쓰기','ti');add('전화번호나 주소 같은 개인정보는 적지 말아 주세요. 취소는 Esc예요.','dim');rule();ask('이름 (10자) > ','n',10)}else if((k==='n'||k==='ㅜ')&&pg<pages()-1){pg++;list()}else if((k==='p'||k==='ㅔ')&&pg>0){pg--;list()}else if(k==='x'||k==='ㅌ')close(w);else i.value='';return}
  if(mode==='n'){if(!v)return;dr.n=v;add('이름   '+v);ask('한마디 (60자) > ','m',60)}
  else if(mode==='m'){if(!v)return;dr.m=v;add('한마디 '+v);ask('신청곡 (없으면 Enter) > ','s',40)}
  else if(mode==='s'){dr.s=v;if(v)add('신청곡 '+v);add('');ask('등록할까요? (Y/N) > ','y',1)}
  else if(mode==='y'){if(k==='y'||k==='ㅛ')post();else if(k==='n'||k==='ㅜ')list();else i.value=''}}
 i.addEventListener('keydown',function(e){e.stopPropagation();if(mode==='dial'){e.preventDefault();on();return}if(e.isComposing||e.keyCode===229)return;if(e.key==='Enter')cmd(i.value);else if(e.key==='Escape'&&/^[nmsy]$/.test(mode))list()});
 el.addEventListener('click',function(){if(mode==='dial')on();else if(!String(getSelection()))i.focus()});
 $$('[data-b]',w).forEach(function(b){b.onclick=function(){var k=b.dataset.b;if(k==='x'){close(w);return}if(mode==='dial'){on();return}if(/^[nmsy]$/.test(mode)){if(k==='w'){cmd(i.value||(mode==='y'?'y':''));return}list()}if(mode==='cmd'){cmd(k);if(k==='w')i.focus()}}});
 w._end=function(){T.forEach(clearTimeout);hush()};w._reload=function(){if(mode==='cmd'){lb.textContent='';load()}};
 setTimeout(function(){dial();i.focus()},120)}})})}

/* ---------- 키보드·시계·말풍선 ---------- */
D.addEventListener('keydown',function(e){if(sv||menuKey(e))return;var w=topWin();if(w&&w.id==='w-doom')return;var inp=/INPUT|SELECT/.test(e.target.tagName);
 if(e.key==='Delete'&&!w&&!inp){var g=icos.filter(function(x){return x.classList.contains('sel')});if(g.length)toBin(g)}
 if(e.key==='Escape'&&w&&w.classList.contains('dw')){close(w);return}
 if(w===tv&&!inp){if(e.key==='ArrowRight')tune(ch+1);if(e.key==='ArrowLeft')tune(ch-1)}
 if(w===ph&&!vw.hidden){if(e.key==='ArrowRight')viewPhoto(cur+1);if(e.key==='ArrowLeft')viewPhoto(cur-1);if(e.key==='Escape')backPhoto()}});
var ck=$('#clock');function tick(){var d=new Date(),h=d.getHours();ck.textContent=((h%12)||12)+':'+('0'+d.getMinutes()).slice(-2)+' '+(h<12?'AM':'PM');ck.dataset.tip=d.toLocaleDateString('en-US',{weekday:'long',year:'numeric',month:'long',day:'numeric'})}tick();setInterval(tick,5000);
ck.ondblclick=datetime;ck.onclick=function(){if(phone.matches)datetime()};
var tp,tt;D.addEventListener('pointerover',function(e){if(e.pointerType!=='mouse')return;clearTimeout(tt);if(tp){tp.remove();tp=null}var el=e.target.closest&&e.target.closest('[data-tip]');if(!el)return;tt=setTimeout(function(){if(!el.isConnected)return;tp=D.createElement('div');tp.className='tip';tp.textContent=el.dataset.tip;D.body.appendChild(tp);var r=el.getBoundingClientRect();tp.style.left=Math.max(2,Math.min(e.clientX,innerWidth-tp.offsetWidth-4))+'px';tp.style.top=(r.top-tp.offsetHeight-3)+'px'},650)});
D.addEventListener('pointerdown',function(){clearTimeout(tt);if(tp){tp.remove();tp=null}});
addEventListener('resize',function(){lay();visible().forEach(fit)});

/* 95의 "Click here to begin": 아무 창도 없을 때만 시작 버튼으로 미끄러져 와요 */
var begun=false;
window.ST={begin:function(){if(begun||visible().length)return;var b=D.createElement('div');b.className='begin';b.innerHTML='<svg viewBox="0 0 7 9"><path d="M6 0h1v9H6V8H5V7H4V6H3V5H2V4h1V3h1V2h1V1h1z"/></svg>'+(phone.matches?'Tap':'Click')+' here to begin';tabs.appendChild(b);
 var x=Math.max(60,tabs.clientWidth-b.offsetWidth);b.style.width='max-content';if(!still)b.animate([{transform:'translateX('+x+'px)'},{transform:'translateX(0)',offset:.62,easing:'ease-out'},{transform:'translateX(26px)',offset:.74,easing:'ease-in'},{transform:'translateX(0)',offset:.85,easing:'ease-out'},{transform:'translateX(9px)',offset:.92,easing:'ease-in'},{transform:'translateX(0)'}],{duration:2600});
 setTimeout(function(){if(b.isConnected)b.remove()},12000)}};

/*AGENT*/
$$('.desk .win').forEach(reg);wins.forEach(items);draw();binPaint();
if(DATA.here){var h=icos.filter(function(a){return a.dataset.slug===DATA.here})[0];if(h)sel([h]);var lw=D.getElementById('w-list-'+DATA.here)||D.getElementById('w-photo-'+DATA.here);if(lw)show(lw)}
if(D.getElementById('w-err')){show(D.getElementById('w-err'),'chord')}
})();
