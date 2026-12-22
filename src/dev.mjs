// 로컬 확인용 서버: 정적 파일 + /api/guestbook (파일 저장)
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
process.env.GB_FILE='1'; const R=path.resolve('dist'); const F='/tmp/gb.json';
fs.writeFileSync(R+'/api/_file.js',`import fs from 'node:fs';const F='${F}';export const list=async()=>fs.existsSync(F)?JSON.parse(fs.readFileSync(F)):[];export const put=async p=>fs.writeFileSync(F,JSON.stringify([...(await list()),p]));`);
const api=await import(R+'/api/guestbook.js?'+Date.now()); fs.unlinkSync(R+'/api/_file.js');
const T={html:'text/html; charset=utf-8',js:'text/javascript',wasm:'application/wasm',webp:'image/webp',png:'image/png',woff2:'font/woff2',wav:'audio/wav'};
http.createServer(async(q,s)=>{const u=new URL(q.url,'http://localhost:8765');if(u.pathname.startsWith('/api/guestbook')){let b='';for await(const c of q)b+=c;const r=await api[q.method](new Request(u,{method:q.method,headers:q.headers,body:q.method==='POST'?b:undefined}));s.writeHead(r.status,Object.fromEntries(r.headers));s.end(await r.text());return}
let f=path.join(R,decodeURIComponent(u.pathname));if(!f.startsWith(R)){s.writeHead(403).end();return}if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f+='/index.html';if(!fs.existsSync(f)){s.writeHead(404);s.end();return}const d=fs.readFileSync(f);s.writeHead(200,{'content-type':T[f.split('.').pop()]||'application/octet-stream','content-length':d.length});s.end(d)}).listen(8765,()=>console.log('up'));
