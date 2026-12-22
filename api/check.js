import { POST } from './guestbook.js';
import { list, del } from '@vercel/blob';
export async function GET() {
  try {
    const r = await POST(new Request('https://x.test/api/guestbook/', { method: 'POST', body: JSON.stringify({ n: '점검', m: '쓰기 점검이에요', s: 'Beach House - Space Song' }) }));
    const body = await r.text(); const a = (await list({ prefix: 'gb/' })).blobs.map((b) => b.pathname);
    if (a.length) await del(a.filter((p) => JSON.parse(Buffer.from(p.split('/')[2], 'base64url')).n === '점검'));
    return Response.json({ status: r.status, body, wrote: a.length, left: (await list({ prefix: 'gb/' })).blobs.length });
  } catch (e) { return Response.json({ err: String(e) }); }
}
