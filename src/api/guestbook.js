// 슬로우텔 방명록. 글 하나가 저장소의 파일 하나예요. 내용은 파일 이름에 담아서 목록 한 번으로 다 읽어요.
import { createHash, randomBytes } from 'node:crypto';
const MAX = 9999999999999, KEEP = 200;
const enc = (o) => Buffer.from(JSON.stringify(o)).toString('base64url');
const dec = (s) => JSON.parse(Buffer.from(s, 'base64url').toString());
const json = (o, status = 200, h = {}) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...h } });
const local = './_file.js'; // 로컬 확인용
const store = process.env.GB_FILE ? await import(local).catch(() => null) : null;

async function all() {
  if (store) return store.list();
  const { list } = await import('@vercel/blob');
  let out = [], cursor;
  do { const r = await list({ prefix: 'gb/', limit: 1000, cursor }); out.push(...r.blobs.map((b) => b.pathname)); cursor = r.hasMore ? r.cursor : undefined; } while (cursor);
  return out;
}
async function save(p) {
  if (store) return store.put(p);
  const { put } = await import('@vercel/blob');
  await put(p, '1', { access: process.env.GB_ACCESS || 'private', addRandomSuffix: false, contentType: 'text/plain' });
}
function rows(paths) {
  return paths.sort().map((p) => { try { const [, k, body] = p.split('/'); const [t, , who] = k.split('-'); const o = dec(body); return { t: MAX - Number(t), who, n: o.n, m: o.m, s: o.s || '' }; } catch { return null; } }).filter(Boolean);
}
const pub = ({ who, ...r }) => r;
const clean = (v, n) => [...String(v ?? '').normalize('NFC').replace(/[\p{C}\p{Zl}\p{Zp}]/gu, ' ').replace(/\s+/g, ' ').trim()].slice(0, n).join('');
const BAD = /(씨발|시발|씨바|ㅅㅂ|ㅆㅂ|병신|ㅂㅅ|좆|존나|지랄|개새끼|새끼|느금|니애미|창녀|보지|자지|섹스|야동|카지노|바카라|토토|대출|fuck|shit|bitch|porn|casino|viagra)/i;
const LINK = /(https?:|www\.|\b[a-z0-9-]+\.(com|net|org|kr|io|me|ly|xyz|shop|top|site|ru|cn)\b)/i;
const PHONE = /\d{2,4}[-.\s]?\d{3,4}[-.\s]?\d{4}/;

export async function GET() {
  try { const r = rows(await all()); return json({ total: r.length, items: r.slice(0, KEEP).map(pub) }, 200, { 'cache-control': 'public, max-age=0, s-maxage=1800' }); }
  catch (e) { console.error(e); return json({ error: 'offline' }, 503); }
}
export async function POST(req) {
  try {
    const o = new URL(req.url).host, from = req.headers.get('origin');
    if (from && new URL(from).host !== (req.headers.get('x-forwarded-host') || req.headers.get('host') || o)) return json({ error: '이 사이트에서만 남길 수 있어요.' }, 403);
    const raw = await req.text(); if (raw.length > 2000) return json({ error: '글이 너무 길어요.' }, 413);
    const b = JSON.parse(raw), n = clean(b.n, 10), m = clean(b.m, 60), s = clean(b.s, 40), t = `${n} ${m} ${s}`;
    if (!n || !m) return json({ error: '이름과 한마디를 적어 주세요.' }, 400);
    if (LINK.test(t)) return json({ error: '링크는 남길 수 없어요.' }, 400);
    if (PHONE.test(t)) return json({ error: '전화번호 같은 개인정보는 남길 수 없어요.' }, 400);
    if (BAD.test(t.replace(/[\s.*_~-]/g, '')) ) return json({ error: '이 말은 남길 수 없어요. 조금만 바꿔 주세요.' }, 400);
    const now = Date.now(), ip = (req.headers.get('x-forwarded-for') || '').split(',')[0];
    // IP는 저장하지 않고, 하루만 유효한 짧은 해시로 도배만 막아요
    const who = createHash('sha256').update(ip + new Date(now).toISOString().slice(0, 10) + (process.env.BLOB_READ_WRITE_TOKEN || process.env.BLOB_STORE_ID || 'local')).digest('hex').slice(0, 8);
    const r = rows(await all()), me = r.filter((q) => q.who === who && now - q.t < 6e5);
    if (me.length >= 3) return json({ error: '조금 쉬었다가 다시 남겨 주세요.' }, 429);
    if (r.slice(0, 20).some((q) => q.m === m && q.n === n)) return json({ error: '방금 남긴 글이에요.' }, 409);
    await save(`gb/${MAX - now}-${randomBytes(3).toString('hex')}-${who}/${enc(s ? { n, m, s } : { n, m })}`);
    return json({ item: { t: now, n, m, s } }, 201);
  } catch (e) { console.error(e); return json({ error: '등록하지 못했어요. 잠시 뒤에 다시 해 주세요.' }, 500); }
}
