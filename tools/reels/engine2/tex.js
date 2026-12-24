// TeX -> glyph paths (MathJax, no fonts needed at draw time). tex(str) returns {w, h, d, items} in 1000 units per em,
// y down, baseline at 0. Parts named with \cssId{name}{...} can be found again (part boxes, highlights).
import { need, NC } from './env.js';
const { mathjax } = need('mathjax-full/js/mathjax.js'); const { TeX } = need('mathjax-full/js/input/tex.js'); const { SVG } = need('mathjax-full/js/output/svg.js');
const { liteAdaptor } = need('mathjax-full/js/adaptors/liteAdaptor.js'); const { RegisterHTMLHandler } = need('mathjax-full/js/handlers/html.js'); const { AllPackages } = need('mathjax-full/js/input/tex/AllPackages.js');
const ad = liteAdaptor(); RegisterHTMLHandler(ad);
const doc = mathjax.document('', { InputJax: new TeX({ packages: AllPackages.filter((p) => p !== 'bussproofs'), macros: { R: '\\mathbb{R}', Z: '\\mathbb{Z}', N: '\\mathbb{N}', Q: '\\mathbb{Q}', lra: '\\Leftrightarrow', ra: '\\Rightarrow', T: '\\mathsf{T}', F: '\\mathsf{F}' } }), OutputJax: new SVG({ fontCache: 'none' }) });
const NAMED = { red: '#F0808F', blue: '#7FB0FF', green: '#7CE0AE', orange: '#F2A46B', violet: '#B79CF0', cyan: '#45D4F0', yellow: '#F2D36B', gray: 'rgba(237,230,214,0.5)' };
const mul = (a, b) => [a[0] * b[0] + a[2] * b[1], a[1] * b[0] + a[3] * b[1], a[0] * b[2] + a[2] * b[3], a[1] * b[2] + a[3] * b[3], a[0] * b[4] + a[2] * b[5] + a[4], a[1] * b[4] + a[3] * b[5] + a[5]];
function parseT(s) { let m = [1, 0, 0, 1, 0, 0]; for (const [, f, v] of String(s || '').matchAll(/(\w+)\(([^)]*)\)/g)) { const n = v.split(/[ ,]+/).map(Number); m = mul(m, f === 'translate' ? [1, 0, 0, 1, n[0], n[1] || 0] : f === 'scale' ? [n[0], 0, 0, n[1] ?? n[0], 0, 0] : f === 'matrix' ? n : [1, 0, 0, 1, 0, 0]); } return m; }
const box = (b, m) => { const p = [[b[0], b[1]], [b[2], b[1]], [b[0], b[3]], [b[2], b[3]]].map(([x, y]) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]]); return [Math.min(...p.map((q) => q[0])), Math.min(...p.map((q) => q[1])), Math.max(...p.map((q) => q[0])), Math.max(...p.map((q) => q[1]))]; };
// \color{c}{x} colours only x: wrap it, or MathJax colours everything after it too.
export function scopeColor(s) { let out = '', i = 0; while (i < s.length) { const j = s.indexOf('\\color{', i); if (j < 0) return out + s.slice(i); const close = (k) => { let d = 0; for (; k < s.length; k++) { if (s[k] === '\\') { k++; continue; } if (s[k] === '{') d++; else if (s[k] === '}' && !--d) return k; } return -1; }; const a = close(j + 6); if (a < 0 || s[a + 1] !== '{') { out += s.slice(i, a < 0 ? s.length : a + 1); i = a < 0 ? s.length : a + 1; continue; } const b = close(a + 1); if (b < 0) return out + s.slice(i); out += s.slice(i, j) + '{' + s.slice(j, a + 1) + '{' + scopeColor(s.slice(a + 2, b)) + '}}'; i = b + 1; } return out; }
const cache = new Map(); const dcache = new Map();
export function tex(str, display = false) {
  const key = (display ? 'D' : 'I') + str; if (cache.has(key)) return cache.get(key);
  const node = doc.convert(scopeColor(str), { display, em: 16, ex: 8, containerWidth: 100000 }); const svg = ad.firstChild(node);
  const html = ad.outerHTML(svg); const err = /data-mjx-error="([^"]*)"/.exec(html); if (err) throw new Error(`TeX error in "${str}": ${err[1]}`);
  const vb = ad.getAttribute(svg, 'viewBox').split(' ').map(Number); const items = [];
  const cut = (it, c) => { if (c) { it.clip = c; it.b = [Math.max(it.b[0], c[0]), Math.max(it.b[1], c[1]), Math.min(it.b[2], c[2]), Math.min(it.b[3], c[3])]; } items.push(it); };
  const walk = (n, m, fill, parts, clip) => {
    const k = ad.kind(n); if (k === '#text' || k === '#comment') return;
    const g = (a) => ad.getAttribute(n, a); let f = g('fill'); f = f && f !== 'currentColor' ? NAMED[f] || f : fill;
    const id = g('id'); const ps = id && !/^mjx|^MJX/.test(id) ? [...parts, id] : parts; let mm = g('transform') ? mul(m, parseT(g('transform'))) : m;
    if (k === 'path') { const d = g('d'); if (!d) return; let P = dcache.get(d); if (!P) { const path = new NC.Path2D(d); P = { path, b: path.getBounds() }; dcache.set(d, P); } cut({ path: P.path, m: mm, fill: f, parts: ps, b: box(P.b, mm) }, clip); return; }
    if (k === 'rect') { const x = +g('x') || 0, y = +g('y') || 0, w = +g('width') || 0, h = +g('height') || 0; if (!w || !h) return; const path = new NC.Path2D(); path.rect(x, y, w, h); cut({ path, m: mm, fill: f, parts: ps, b: box([x, y, x + w, y + h], mm) }, clip); return; }
    if (k === 'line') { const x1 = +g('x1') || 0, y1 = +g('y1') || 0, x2 = +g('x2') || 0, y2 = +g('y2') || 0; const path = new NC.Path2D(); path.rect(Math.min(x1, x2) - 20, Math.min(y1, y2) - 20, Math.abs(x2 - x1) + 40, Math.abs(y2 - y1) + 40); cut({ path, m: mm, fill: f, parts: ps, b: box([x1, y1, x2, y2], mm) }, clip); return; }
    if (k === 'svg' && n !== svg) { const v = (g('viewBox') || '0 0 1 1').split(' ').map(Number); const w = parseFloat(g('width')), h = parseFloat(g('height')); mm = mul(mm, [1, 0, 0, 1, (+g('x') || 0), (+g('y') || 0)]); clip = box([0, 0, w, h], mm); mm = mul(mm, [w / v[2] || 1, 0, 0, h / v[3] || 1, 0, 0]); mm = mul(mm, [1, 0, 0, 1, -v[0], -v[1]]); }
    if (k === 'text' && !ad.textContent(n).trim()) return;
    if (k === 'text') throw new Error(`TeX "${str}": a character has no maths glyph (${ad.textContent(n)}); put words in \\text{} with plain letters only`);
    for (const c of ad.childNodes(n)) walk(c, mm, f, ps, clip);
  };
  walk(svg, [1, 0, 0, 1, 0, 0], null, []);
  const r = { w: vb[2], h: -vb[1], d: vb[3] + vb[1], items }; cache.set(key, r); return r;
}
export function drawTex(ctx, T, x, y, size, color, opt = {}) {
  const k = size / 1000; ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.lineJoin = 'round';
  const a0 = ctx.globalAlpha;
  for (const it of T.items) {
    let al = 1; if (opt.partAlpha) for (const p of it.parts) if (opt.partAlpha[p] !== undefined) al *= opt.partAlpha[p]; if (al <= 0) continue;
    ctx.save(); ctx.globalAlpha = a0 * al; if (it.clip) { ctx.beginPath(); ctx.rect(it.clip[0], it.clip[1], it.clip[2] - it.clip[0], it.clip[3] - it.clip[1]); ctx.clip(); } ctx.transform(...it.m); const c = it.fill || color; ctx.fillStyle = c; ctx.fill(it.path); ctx.strokeStyle = c; ctx.lineWidth = 16; ctx.stroke(it.path); ctx.restore();
  }
  ctx.restore();
}
export function partBox(T, id) { const b = T.items.filter((i) => i.parts.includes(id)).map((i) => i.b); if (!b.length) return null; return [Math.min(...b.map((q) => q[0])), Math.min(...b.map((q) => q[1])), Math.max(...b.map((q) => q[2])), Math.max(...b.map((q) => q[3]))]; }
export function partIds(T) { return [...new Set(T.items.flatMap((i) => i.parts))]; }
