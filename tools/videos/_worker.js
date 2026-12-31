// Study Hub videos. Cloudflare Pages always sends a whole file; Safari and jumping to a chapter need parts of it (HTTP 206).
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (!url.pathname.endsWith('.mp4') || (request.method !== 'GET' && request.method !== 'HEAD')) return env.ASSETS.fetch(request);
    const whole = await env.ASSETS.fetch(new Request(url.origin + url.pathname));
    if (whole.status !== 200) return whole;
    const head = new Headers({ 'content-type': 'video/mp4', 'accept-ranges': 'bytes', 'cache-control': 'public, max-age=86400', 'x-robots-tag': 'noindex' });
    const etag = whole.headers.get('etag'); if (etag) head.set('etag', etag);
    const range = request.headers.get('range'), ifRange = request.headers.get('if-range');
    const m = range && (!ifRange || ifRange === etag) ? /^bytes=(\d*)-(\d*)$/.exec(range.trim()) : null;
    if (!m || (m[1] === '' && m[2] === '')) {
      const len = whole.headers.get('content-length'); if (len) head.set('content-length', len);
      return new Response(request.method === 'HEAD' ? null : whole.body, { status: 200, headers: head });
    }
    const data = await whole.arrayBuffer(), size = data.byteLength;
    let a = m[1] === '' ? Math.max(0, size - Number(m[2])) : Number(m[1]), b = m[1] === '' || m[2] === '' ? size - 1 : Math.min(Number(m[2]), size - 1);
    if (a >= size || a > b) { head.set('content-range', `bytes */${size}`); return new Response(null, { status: 416, headers: head }); }
    head.set('content-range', `bytes ${a}-${b}/${size}`); head.set('content-length', String(b - a + 1));
    return new Response(request.method === 'HEAD' ? null : new Uint8Array(data, a, b - a + 1), { status: 206, headers: head });
  }
};
