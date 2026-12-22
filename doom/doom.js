/* DOOM (1993) for Slow Tiger 94 — GPL-2.0. 소스: https://github.com/wondesignstudio/cbswim/tree/main/src/doom */
(function(){
var WAD=null;
function gun(url,onp){return fetch(url).then(function(r){if(!r.ok)throw Error(r.status);var n=+r.headers.get('content-length')||0,got=0,rd=r.body.getReader();return new Response(new ReadableStream({pull:function(c){return rd.read().then(function(x){if(x.done){c.close();return}got+=x.value.length;onp(n?Math.min(1,got/n):0);c.enqueue(x.value)})}}).pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()}).then(function(b){return new Uint8Array(b)})}
window.SlowDoom=function(o){
 var base='/doom/',mem,ex,dead=false,raf=0,files={},fds={},nf=4,held={},ctx=null,mus=null,mg=null,sg=null,ch=[],bufs={},cv=o.canvas,g=cv.getContext('2d'),im=g.createImageData(320,200),px=new Uint32Array(im.data.buffer),paused=false,t0=performance.now(),lost=0,pt=0,last=0,line='';
 for(var a=0;a<px.length;a++)px[a]=0xff000000;
 try{var sv=JSON.parse(localStorage.getItem('st94-doom')||'{}');for(var k in sv)files[k]=Uint8Array.from(atob(sv[k]),function(c){return c.charCodeAt(0)})}catch(e){}
 function persist(){try{var s={};for(var k in files)if(k!=='doom1.wad'&&files[k].length<400000){var u=files[k],b='';for(var i=0;i<u.length;i+=8192)b+=String.fromCharCode.apply(null,u.subarray(i,i+8192));s[k]=btoa(b)}localStorage.setItem('st94-doom',JSON.stringify(s))}catch(e){}}
 function dv(){return new DataView(mem.buffer)}function u8(p,n){return new Uint8Array(mem.buffer,p,n)}function str(p,n){return new TextDecoder().decode(u8(p,n)).replace(/^(\.?\/)+/,'')}
 var dec=new TextDecoder();
 var W={fd_prestat_get:function(fd,p){if(fd!==3)return 8;dv().setUint32(p,0,true);dv().setUint32(p+4,1,true);return 0},fd_prestat_dir_name:function(fd,p){u8(p,1)[0]=47;return 0},
  fd_fdstat_get:function(fd,p){u8(p,24).fill(0);var v=dv();v.setUint8(p,fd<3?2:fd===3?3:4);v.setBigUint64(p+8,0x1fffffffn,true);v.setBigUint64(p+16,0x1fffffffn,true);return 0},fd_fdstat_set_flags:function(){return 0},
  path_open:function(d,df,p,n,of,r1,r2,fl,out){var f=str(p,n);if(!files[f]){if(!(of&1))return 44;files[f]=new Uint8Array(0)}if(of&8)files[f]=new Uint8Array(0);var fd=nf++;fds[fd]={f:f,p:0,w:!!(of&9)};dv().setUint32(out,fd,true);return 0},
  fd_read:function(fd,io,n,out){var h=fds[fd];if(!h)return 8;var v=dv(),t=0,F=files[h.f];for(var i=0;i<n;i++){var q=v.getUint32(io+i*8,true),l=v.getUint32(io+i*8+4,true),s=F.subarray(h.p,h.p+l);u8(q,l).set(s);h.p+=s.length;t+=s.length;if(s.length<l)break}v.setUint32(out,t,true);return 0},
  fd_write:function(fd,io,n,out){var v=dv(),t=0,h=fds[fd];if(fd>2&&!h)return 8;for(var i=0;i<n;i++){var q=v.getUint32(io+i*8,true),l=v.getUint32(io+i*8+4,true),s=u8(q,l);if(fd<3){line+=dec.decode(s);var L=line.split('\n');line=L.pop();L.forEach(o.print)}else{var F=files[h.f];if(h.p+l>F.length){var N=new Uint8Array(h.p+l);N.set(F);F=files[h.f]=N}F.set(s,h.p);h.p+=l}t+=l}v.setUint32(out,t,true);return 0},
  fd_seek:function(fd,off,wh,out){var h=fds[fd];if(!h)return fd<3?70:8;var b=wh===0?0:wh===1?h.p:files[h.f].length;h.p=b+Number(off);dv().setBigUint64(out,BigInt(h.p),true);return 0},
  fd_close:function(fd){var h=fds[fd];delete fds[fd];if(h&&h.w)persist();return 0},path_create_directory:function(){return 20},path_remove_directory:function(){return 44},
  path_unlink_file:function(d,p,n){var f=str(p,n);if(!files[f])return 44;delete files[f];return 0},path_rename:function(d,p,n,d2,p2,n2){var a=str(p,n),b=str(p2,n2);if(!files[a])return 44;files[b]=files[a];delete files[a];persist();return 0},
  proc_exit:function(c){throw {quit:1,code:c}}};
 function vol(){return o.volume?o.volume():.7}
 function audio(){var A=window.AudioContext||window.webkitAudioContext;if(!A)return Promise.resolve();ctx=new A();mg=ctx.createGain();sg=ctx.createGain();mg.connect(ctx.destination);sg.connect(ctx.destination);ctx.resume();return ctx.audioWorklet?ctx.audioWorklet.addModule(base+'opl.js').then(function(){mus=new AudioWorkletNode(ctx,'opl',{outputChannelCount:[2]});mus.connect(mg)}).catch(function(){}):Promise.resolve()}
 function stop(c){if(ch[c]){try{ch[c].s.stop()}catch(e){}ch[c]=null}}
 function setp(h,v,s){h.g.gain.value=v/127*.8;if(h.p)h.p.pan.value=Math.max(-1,Math.min(1,(s-128)/128))}
 var J={ms:function(){return performance.now()-t0-lost},frame:function(p){var s=new Uint32Array(mem.buffer,p,64000);for(var i=0;i<64000;i++){var c=s[i];px[i]=0xff000000|(c&255)<<16|c&0xff00|c>>>16&255}g.putImageData(im,0,0)},
  sfx:function(c,l,p,n,r,v,s){stop(c);if(!ctx||n<8)return;var b=bufs[l];if(!b){b=bufs[l]=ctx.createBuffer(1,n,Math.max(8000,r));var d=b.getChannelData(0),q=u8(p,n);for(var i=0;i<n;i++)d[i]=(q[i]-128)/128;b.r=r}var h={s:ctx.createBufferSource(),g:ctx.createGain(),p:ctx.createStereoPanner?ctx.createStereoPanner():null};h.s.buffer=b;h.s.connect(h.g);if(h.p){h.g.connect(h.p);h.p.connect(sg)}else h.g.connect(sg);setp(h,v,s);h.s.onended=function(){if(ch[c]===h)ch[c]=null};ch[c]=h;h.s.start()},
  sfxset:function(c,v,s){if(ch[c])setp(ch[c],v,s)},sfxstop:stop,sfxon:function(c){return ch[c]?1:0},
  song:function(p,n){if(!mus)return;var b=u8(p,Math.abs(n)).slice();mus.port.postMessage(n<0?{g:b}:{s:b})},mus:function(c,v){if(mus)mus.port.postMessage({c:c,v:v})}};
 function key(d,c){if(!ex||dead)return;if(d&&held[c])return;held[c]=d?1:0;ex.key(d?1:0,c)}
 function fail(e){if(e&&e.quit){end();o.quit(e.code)}else{console.error(e);end();o.quit(1)}}
 function loop(t){if(dead)return;raf=requestAnimationFrame(loop);if(paused)return;if(t-last<27)return;last=t;if(mg){var v=vol();mg.gain.value=v*.9;sg.gain.value=v*.9}try{ex.tick()}catch(e){fail(e)}}
 function end(){dead=true;cancelAnimationFrame(raf);if(ctx)ctx.close();ctx=null}
 var api={key:key,release:function(){for(var c in held)if(held[c])key(0,+c)},end:end,pause:function(v){if(v===paused||dead)return;paused=v;if(v){api.release();pt=performance.now();if(ctx)ctx.suspend()}else{lost+=performance.now()-pt;if(ctx)ctx.resume()}}};
 api.ready=Promise.all([audio(),WAD||(WAD=gun(base+'doom1.wad.gz',o.progress).catch(function(e){WAD=null;throw e})),fetch(base+'doom.wasm').then(function(r){return r.arrayBuffer()}).then(function(b){return WebAssembly.instantiate(b,{wasi_snapshot_preview1:W,js:J})})]).then(function(r){if(dead)return;files['doom1.wad']=r[1];ex=r[2].instance.exports;mem=ex.memory;ex._initialize();try{ex.start()}catch(e){fail(e);return}raf=requestAnimationFrame(loop)});
 return api}
})();
