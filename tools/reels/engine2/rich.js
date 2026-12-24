// Rich strings used everywhere: "plain, *key term* and $\frac{1}{2}$". *...* is cyan; $...$ is TeX and may sit inside *...*.
import { font } from './env.js'; import { tex, drawTex } from './tex.js';
export const INK = '#EDE6D6', CYAN = '#45D4F0';
const uc = new Map();
/** -> words: [{pieces:[{s|T, key}]}], split at spaces outside $...$ */
export function units(str) {
  str = String(str); if (uc.has(str)) return uc.get(str);
  const words = []; let cur = [], buf = '', key = false; const flush = () => { if (buf) { cur.push({ s: buf, key }); buf = ''; } }; const end = () => { flush(); if (cur.length) words.push(cur); cur = []; };
  for (let i = 0; i < str.length; i++) { const c = str[i];
    if (c === '\\' && (str[i + 1] === '*' || str[i + 1] === '$')) { buf += str[++i]; continue; }
    if (c === '$') { const j = str.indexOf('$', i + 1); if (j < 0) throw new Error(`unclosed $ in "${str}"`); flush(); cur.push({ T: tex(str.slice(i + 1, j)), key }); i = j; continue; }
    if (c === '*') { flush(); key = !key; continue; }
    if (c === ' ') { end(); continue; }
    buf += c; }
  end(); if (key) throw new Error(`unclosed * in "${str}"`); uc.set(str, words); return words;
}
const TS = 1.04; // TeX size relative to the text size
const pw = (ctx, p, size) => (p.T ? (p.T.w / 1000) * size * TS : ctx.measureText(p.s).width);
const F = (o) => font(o.size, o.weight ?? 700, o.fam ?? 'Display');
export function lines(ctx, str, o) {
  ctx.font = F(o); const sp = ctx.measureText(' ').width; const out = [[]]; let x = 0; out[0].w = 0;
  for (const u of units(str)) { const w = u.reduce((a, p) => a + pw(ctx, p, o.size), 0); let L = out[out.length - 1];
    if (o.maxw && L.length && L.w + sp + w > o.maxw) { L = []; L.w = 0; out.push(L); }
    const x0 = L.length ? L.w + sp : 0; L.push({ u, x: x0, w }); L.w = x0 + w; }
  return out;
}
export function measure(ctx, str, o) { const L = lines(ctx, str, o); const lh = o.size * (o.lh ?? 1.3); let up = o.size * 0.76, dn = o.size * 0.24; for (const l of L) for (const w of l) for (const p of w.u) if (p.T) { up = Math.max(up, (p.T.h / 1000) * o.size * TS); dn = Math.max(dn, (p.T.d / 1000) * o.size * TS); } return { w: Math.max(0, ...L.map((l) => l.w)), h: up + dn + lh * (L.length - 1), up, dn, n: L.length, L, lh }; }
/** o: {size, weight, fam, color, align, maxw, lh, reveal: (i, n) => 0..1} */
export function draw(ctx, str, x, y, o) {
  const L = lines(ctx, str, o), lh = o.size * (o.lh ?? 1.3), f = F(o); const n = L.reduce((a, l) => a + l.length, 0); let i = 0; const a0 = ctx.globalAlpha;
  ctx.textAlign = 'left';
  L.forEach((l, r) => { const x0 = o.align === 'center' ? x - l.w / 2 : o.align === 'right' ? x - l.w : x;
    for (const w of l) { const k = o.reveal ? o.reveal(i, n) : 1; i++; if (k <= 0) continue; ctx.globalAlpha = a0 * Math.min(1, k * 1.4); let cx = x0 + w.x; const yy = y + r * lh + (o.reveal ? (1 - k) * 14 : 0);
      for (const p of w.u) { const c = p.key ? CYAN : o.color ?? INK; if (p.T) drawTex(ctx, p.T, cx, yy, o.size * TS, c); else { ctx.font = f; ctx.fillStyle = c; ctx.fillText(p.s, cx, yy); } cx += pw(ctx, p, o.size); } } });
  ctx.globalAlpha = a0; ctx.font = f;
}
