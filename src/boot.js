// 효과음 연결
(function(){var S=window.SFX;
 document.addEventListener('pointerdown',function(e){if(e.button)return;if(e.target.closest('.btn,.tbb,.ico,.it,.menu li>button,.mb button,ol.tl a,.tray button,.lb button,.tabsh button'))S.click();},true);
})();
// 부팅: POST → 스플래시 → 바탕화면 (세션당 한 번, 누르면 건너뛰어요)
(function(){var S=window.SFX,D=document,boot=D.getElementById('boot'),post=boot.querySelector('.post'),ptx=post.querySelector('span'),seen=false,still=matchMedia('(prefers-reduced-motion: reduce)').matches,T=[],due=false,EV=['pointerdown','pointerup','click','keydown','touchend'];
 try{seen=sessionStorage.getItem('st94-on')==='1'}catch(e){}
 try{fetch('/snd/the-microsoft-sound.wav')}catch(e){}
 // 브라우저는 방문자가 한 번 누르기 전엔 소리를 막아요. 그래서 첫 클릭 때 시작음을 울려요.
 function ring(){if(!due)return;due=false;var n=0;(function w(){if(S.has('startup')||n++>25)S.startup();else setTimeout(w,60)})();}
 function wake(){S.unlock();setTimeout(function(){if(S.live()){EV.forEach(function(e){D.removeEventListener(e,wake,true)});ring()}},30);}
 EV.forEach(function(e){D.addEventListener(e,wake,true)});
 function desk(){if(!D.body.classList.contains('booting'))return;T.forEach(clearTimeout);boot.hidden=true;D.body.classList.remove('booting');}
 function start(){if(!D.body.classList.contains('booting'))return;desk();try{sessionStorage.setItem('st94-on','1')}catch(e){}due=true;if(S.live())ring();setTimeout(function(){window.ST.begin()},700);}
 if(!D.body.classList.contains('booting')){try{sessionStorage.setItem('st94-on','1')}catch(e){}}
 else if(seen){desk();setTimeout(function(){window.ST.begin()},400);}
 else if(still)start();
 else{var L=['Slow Tiger BIOS v4.00.94\nCopyright (C) 1994, Slow Tiger\n\n','Memory Test :  ','\n\nDetecting Primary Master   ... PLAYLISTS\n','Detecting Primary Slave    ... PHOTOS\n','Detecting Floppy Drive A:  ... 1.44M, 3.5 in.\n','\nStarting Slow Tiger 94...'],t=0;
  ptx.textContent=L[0]+L[1];for(var i=1;i<=8;i++)(function(i){T.push(setTimeout(function(){ptx.textContent=L[0]+L[1]+(i*2048)+'K'+(i===8?' OK':'')},i*55));})(i);
  t=560;L.slice(2).forEach(function(l){T.push(setTimeout(function(){ptx.textContent+=l},t));t+=170;});
  t+=260;T.push(setTimeout(function(){post.hidden=true},t));T.push(setTimeout(start,t+1500));
  boot.addEventListener('click',start);D.addEventListener('keydown',function k(){D.removeEventListener('keydown',k);start();});}
 // 볼륨
 var vb=D.getElementById('vol-btn'),vp=D.getElementById('vol'),vr=vp.querySelector('input[type=range]'),vm=vp.querySelector('input[type=checkbox]');
 function paint(){vr.value=Math.round(S.state.vol*100);vm.checked=S.state.mute;vb.classList.toggle('muted',S.state.mute);vb.setAttribute('aria-label',S.state.mute?'Volume (muted)':'Volume');}
 paint();vb.onclick=function(e){e.stopPropagation();S.unlock();vp.hidden=!vp.hidden;if(!vp.hidden)S.menu();};
 vr.oninput=function(){S.set(vr.value/100,vm.checked);paint();};vr.onchange=function(){S.ding();};vm.onchange=function(){S.set(vr.value/100,vm.checked);paint();};
 D.addEventListener('pointerdown',function(e){if(!e.target.closest('#vol,#vol-btn'))vp.hidden=true;});
})();
