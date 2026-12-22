// Whiteboard kit: 2-D elements that build themselves on a dark board. Pure function of t.
// Elements are created by "add" events and changed by "set", "hl", "move", "rm", "clear", "pulse".
// Coordinates are logical pixels on the 1920x1080 frame; the stage area is x 100-1820, y 250-900.
import * as M from '../lib/motion.js';
const { W, H, E, clamp, lerp, spring, SPRING, bump, font, rrect } = M;

export const PAL = { bg: '#121A26', grid: 'rgba(237,230,214,0.05)', ink: '#EDE6D6', dim: 'rgba(237,230,214,0.45)', cyan: '#45D4F0',
  stage: ['#5E86C9', '#8C6FC2', '#D07A4A', '#4FA383', '#C95F78'], panel: '#1B2533', line: 'rgba(237,230,214,0.16)' };
const col = (c, d = PAL.ink) => (c === undefined || c === null ? d : typeof c === 'number' ? PAL.stage[c % 5] : c === 'key' ? PAL.cyan : c === 'dim' ? PAL.dim : c);

// split "a *key* b" into runs [{s, key}]
export function runs(str) { return String(str).split(/(\*[^*]+\*)/).filter(Boolean).map((s) => (s.startsWith('*') ? { s: s.slice(1, -1), key: true } : { s, key: false })); }
function richText(ctx, str, x, y, f, color, align = 'left', alpha = 1) {
  ctx.font = f; const rs = runs(str); const w = rs.reduce((a, r) => a + ctx.measureText(r.s).width, 0);
  let cx = align === 'center' ? x - w / 2 : align === 'right' ? x - w : x;
  ctx.globalAlpha *= alpha;
  for (const r of rs) { ctx.fillStyle = r.key ? PAL.cyan : color; ctx.fillText(r.s, cx, y); cx += ctx.measureText(r.s).width; }
  return w;
}

// ------------------------------------------------------------------ build the element list from events
// ev: {t, verb, args}; returns elements {id, type, a (added), r (removed), ...args, sets:[{t,...}], hls:[{t,d,...}], moves:[{t,x,y,s}]}
export function compile(events) {
  const els = new Map(); const order = [];
  const zooms = [{ t: -1, x: W / 2, y: H / 2 + 40, s: 1 }];
  const pulses = [];
  for (const e of events) {
    const g = e.args;
    if (e.verb === 'add') { const el = { ...g, a: e.t, r: Infinity, sets: [], hls: [], moves: [] }; els.set(g.id, el); order.push(el); }
    else if (e.verb === 'set') els.get(g.id)?.sets.push({ t: e.t, ...g });
    else if (e.verb === 'hl') els.get(g.id)?.hls.push({ t: e.t, d: g.dur ?? 1.6, ...g });
    else if (e.verb === 'move') els.get(g.id)?.moves.push({ t: e.t, ...g });
    else if (e.verb === 'rm') { for (const id of [].concat(g.id)) { const el = els.get(id); if (el) el.r = e.t; } }
    else if (e.verb === 'clear') { for (const el of order) if (el.r === Infinity && el.a < e.t && !(g.keep || []).includes(el.id)) el.r = e.t; }
    else if (e.verb === 'zoom') zooms.push({ t: e.t, x: g.x ?? W / 2, y: g.y ?? H / 2 + 40, s: g.s ?? 1 });
    else if (e.verb === 'pulse') pulses.push({ t: e.t, d: g.dur ?? 0.8, id: g.id, color: g.color });
  }
  return { order, els, zooms, pulses };
}

// hits for the sound pass
export function hitsFor(events) {
  const h = [];
  for (const e of events) {
    const g = e.args;
    if (e.verb === 'add') {
      if (g.type === 'code') { const n = (g.lines || []).join('').length; h.push([e.t, 'type', { n: Math.min(24, Math.ceil(n / 3)), len: Math.min(2.4, n * 0.03) }]); }
      else h.push([e.t, g.type === 'arrow' || g.type === 'line' ? 'tick' : 'pop', { pitch: ['D5', 'F5', 'A5', 'C6'][h.length % 4] }]);
    } else if (e.verb === 'set') h.push([e.t, 'blip', { pitch: 'A5' }]);
    else if (e.verb === 'hl') h.push([e.t, 'tick']);
    else if (e.verb === 'zoom') h.push([e.t, 'whoosh', { len: 0.5, from: 600, to: 2200 }]);
    else if (e.verb === 'pulse') h.push([e.t, 'whoosh', { len: Math.min(0.8, g.dur ?? 0.8), from: 1200, to: 3200 }]);
    else if (e.verb === 'clear') h.push([e.t, 'whoosh', { len: 0.4, from: 2400, to: 500 }]);
  }
  return h;
}

// ------------------------------------------------------------------ drawing
const latest = (list, t) => { let v = null; for (const s of list) if (s.t <= t) v = s; return v; };
const hlAmt = (el, t, match = () => true) => el.hls.filter(match).reduce((m, h) => Math.max(m, clamp((t - h.t) / 0.15) * clamp((h.t + h.d - t) / 0.3)), 0);

function background(ctx) {
  ctx.fillStyle = PAL.bg; ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = PAL.grid;
  for (let y = 30; y < H; y += 60) for (let x = 30; x < W; x += 60) ctx.fillRect(x - 2, y - 2, 4, 4);
}

function pos(el, t) {
  let x = el.x ?? 0, y = el.y ?? 0, s = el.s ?? 1;
  for (const m of el.moves) { const k = spring(t - m.t, SPRING.gentle); x = lerp(x, m.x ?? x, k); y = lerp(y, m.y ?? y, k); s = lerp(s, m.s ?? s, k); }
  return { x, y, s };
}

const DRAW = {
  text(ctx, el, t, k) {
    const set = latest(el.sets, t); const str = set?.text ?? el.text;
    const size = el.size ?? 56, f = font(size, el.weight ?? (el.font === 'ui' ? 600 : 700), el.font === 'ui' ? 'UI' : 'Display');
    const hl = hlAmt(el, t);
    ctx.save(); ctx.translate(0, (1 - k) * 24);
    if (hl > 0) { ctx.font = f; const w = ctx.measureText(str.replace(/\*/g, '')).width; const x0 = el.align === 'center' ? -w / 2 : el.align === 'right' ? -w : 0;
      ctx.fillStyle = `rgba(69,212,240,${0.16 * hl})`; rrect(ctx, x0 - 14, -size * 0.95, w + 28, size * 1.3, 12); ctx.fill(); }
    richText(ctx, str, 0, 0, f, col(el.color), el.align, clamp(k * 1.4));
    ctx.restore();
  },
  code(ctx, el, t) {
    const size = el.size ?? 40, lh = size * 1.45, f = font(size, 500, 'UI');
    const total = el.lines.join('').length, dur = el.dur ?? Math.min(2.4, Math.max(0.5, total * 0.03));
    let shown = Math.floor(clamp((t - el.a) / dur) * total + 0.001);
    ctx.font = f;
    const w = (el.w ?? Math.max(...el.lines.map((l) => ctx.measureText(l).width)) + 60);
    const hAll = el.lines.length * lh + 40;
    ctx.globalAlpha *= clamp((t - el.a) / 0.2);
    ctx.fillStyle = PAL.panel; rrect(ctx, -30, -size - 20, w, hAll, 14); ctx.fill();
    el.lines.forEach((line, i) => {
      const hl = hlAmt(el, t, (h) => h.line === i);
      if (hl > 0) { ctx.fillStyle = `rgba(69,212,240,${0.18 * hl})`; ctx.fillRect(-30, i * lh - size - 4, w, lh); ctx.fillStyle = PAL.cyan; ctx.fillRect(-30, i * lh - size - 4, 6 * hl, lh); }
      const part = line.slice(0, Math.max(0, shown)); shown -= line.length;
      ctx.fillStyle = PAL.ink; ctx.font = f;
      // comments dim
      const ci = part.indexOf('#') >= 0 ? part.indexOf('#') : part.indexOf('//');
      if (ci >= 0) { ctx.fillText(part.slice(0, ci), 0, i * lh); ctx.fillStyle = PAL.dim; ctx.fillText(part.slice(ci), ctx.measureText(part.slice(0, ci)).width, i * lh); }
      else ctx.fillText(part, 0, i * lh);
    });
  },
  bits(ctx, el, t) {
    const set = latest(el.sets, t); const bits = String(set?.bits ?? el.bits); const prev = set ? String(latestBefore(el, set.t)) : bits;
    const cell = el.cell ?? 64, gap = el.gap ?? 8, group = el.group ?? 0;
    const n = bits.length; const totalW = n * cell + (n - 1) * gap + (group ? Math.floor((n - 1) / group) * 16 : 0);
    let x = el.align === 'center' ? -totalW / 2 : 0;
    for (let i = 0; i < n; i++) {
      if (group && i && i % group === 0) x += 16;
      const pop = spring(t - el.a - i * 0.035, SPRING.bouncy);
      const changed = set && prev[i] !== bits[i];
      const flip = changed ? Math.abs(Math.cos(Math.PI * clamp((t - set.t - i * 0.03) / 0.35))) : 1;
      const ch = changed && (t - set.t - i * 0.03) < 0.175 ? prev[i] : bits[i];
      const hl = hlAmt(el, t, (h) => !h.cells || h.cells.includes(i));
      const one = ch === '1';
      ctx.save(); ctx.translate(x + cell / 2, cell / 2); ctx.scale(pop, pop * flip);
      ctx.fillStyle = one ? col(el.color, PAL.stage[0]) : PAL.panel; rrect(ctx, -cell / 2, -cell / 2, cell, cell, 10); ctx.fill();
      ctx.strokeStyle = hl > 0 ? `rgba(69,212,240,${hl})` : PAL.line; ctx.lineWidth = hl > 0 ? 5 : 2; ctx.stroke();
      ctx.fillStyle = PAL.ink; ctx.font = font(cell * 0.55, 700, 'UI'); ctx.textAlign = 'center'; ctx.fillText(ch, 0, cell * 0.2);
      ctx.restore();
      if (el.under && pop > 0.5) { ctx.fillStyle = PAL.dim; ctx.font = font(28, 600, 'UI'); ctx.textAlign = 'center'; ctx.fillText(String(el.under[i] ?? ''), x + cell / 2, cell + 30); ctx.textAlign = 'left'; }
      x += cell + gap;
    }
    if (el.label) { ctx.fillStyle = PAL.dim; ctx.font = font(36, 600, 'UI'); ctx.textAlign = el.align === 'center' ? 'center' : 'left'; ctx.fillText(el.label, el.align === 'center' ? 0 : 0, -18); ctx.textAlign = 'left'; }
  },
  table(ctx, el, t) {
    const rowh = el.rowh ?? 64, size = el.size ?? 34, rows = el.rows; const nc = Math.max(...rows.map((r) => r.length));
    const colw = el.colw ?? Array(nc).fill(el.w ? el.w / nc : 200);
    const W2 = colw.reduce((a, b) => a + b, 0);
    rows.forEach((row, r) => {
      const k = spring(t - el.a - r * (el.stagger ?? 0.12), SPRING.snappy); if (k <= 0) return;
      ctx.save(); ctx.globalAlpha *= clamp(k); ctx.translate(0, (1 - k) * 16);
      const y = r * rowh;
      const rh = hlAmt(el, t, (h) => h.row === r && h.col === undefined);
      ctx.fillStyle = r === 0 && el.head !== false ? 'rgba(237,230,214,0.08)' : rh > 0 ? `rgba(69,212,240,${0.16 * rh})` : r % 2 ? 'rgba(237,230,214,0.025)' : 'transparent';
      ctx.fillRect(0, y, W2, rowh);
      let x = 0;
      row.forEach((cell, c) => {
        const set = el.sets.filter((s) => s.cell && s.cell[0] === r && s.cell[1] === c && s.t <= t).pop();
        const v = set ? set.val : cell; const fresh = set ? bump(t, set.t + 0.15, 0.5) : 0;
        const ch = hlAmt(el, t, (h) => h.row === r && h.col === c);
        if (ch > 0 || fresh > 0) { ctx.fillStyle = `rgba(69,212,240,${0.22 * Math.max(ch, fresh)})`; ctx.fillRect(x + 2, y + 2, colw[c] - 4, rowh - 4); }
        ctx.save(); ctx.beginPath(); ctx.rect(x, y, colw[c], rowh); ctx.clip();
        richText(ctx, String(v), x + colw[c] / 2, y + rowh / 2 + (r ? el.bsize ?? size : size) * 0.36, font(r ? el.bsize ?? size : size, r === 0 && el.head !== false ? 700 : 500, 'UI'), r === 0 && el.head !== false ? PAL.dim : PAL.ink, 'center');
        ctx.restore();
        x += colw[c];
      });
      ctx.strokeStyle = PAL.line; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(0, y + rowh); ctx.lineTo(W2, y + rowh); ctx.stroke();
      ctx.restore();
    });
  },
  box(ctx, el, t, k) {
    const set = latest(el.sets, t); const v = set?.value ?? el.value; const w = el.w ?? 220, h = el.h ?? 110;
    const fresh = set ? bump(t, set.t + 0.15, 0.6) : 0, hl = Math.max(hlAmt(el, t), fresh);
    ctx.save(); ctx.translate(w / 2, h / 2); ctx.scale(k, k); ctx.translate(-w / 2, -h / 2);
    ctx.fillStyle = PAL.panel; rrect(ctx, 0, 0, w, h, 14); ctx.fill();
    ctx.strokeStyle = hl > 0 ? `rgba(69,212,240,${0.4 + 0.6 * hl})` : col(el.color, PAL.line); ctx.lineWidth = hl > 0 ? 5 : 3; ctx.stroke();
    if (el.label) { ctx.fillStyle = col(el.color, PAL.dim); ctx.font = font(el.ls ?? 26, 600, 'UI'); ctx.fillText(el.label, 14, -12); }
    if (v !== undefined && v !== null) richText(ctx, String(v), w / 2, h / 2 + (el.size ?? 44) * 0.36, font(el.size ?? 44, 700, 'UI'), PAL.ink, 'center');
    ctx.restore();
  },
  arrow(ctx, el, t) { drawPath(ctx, el, t, [el.from, ...(el.via || []), el.to], true); },
  line(ctx, el, t) { drawPath(ctx, el, t, el.pts, false); },
  gate(ctx, el, t) {
    const p = E.outCubic(clamp((t - el.a) / 0.6)); const s = 1; const kind = el.kind;
    const hl = hlAmt(el, t);
    ctx.save(); ctx.lineWidth = 5; ctx.strokeStyle = hl > 0 ? PAL.cyan : col(el.color, PAL.ink); ctx.lineJoin = 'round';
    ctx.beginPath();
    const base = kind.replace(/^n(?!ot)/, ''); // nand -> and, nor -> or, xnor -> xor
    if (base === 'and') { ctx.moveTo(0, -50); ctx.lineTo(50, -50); ctx.arc(50, 0, 50, -Math.PI / 2, Math.PI / 2); ctx.lineTo(0, 50); ctx.closePath(); }
    else if (base === 'or' || base === 'xor') { ctx.moveTo(0, -50); ctx.quadraticCurveTo(70, -50, 105, 0); ctx.quadraticCurveTo(70, 50, 0, 50); ctx.quadraticCurveTo(25, 0, 0, -50); }
    else if (base === 'not' || base === 'buf') { ctx.moveTo(0, -42); ctx.lineTo(80, 0); ctx.lineTo(0, 42); ctx.closePath(); }
    ctx.save(); ctx.globalAlpha *= p; ctx.fillStyle = PAL.panel; ctx.fill(); ctx.restore();
    dashDraw(ctx, p);
    if (base === 'xor') { ctx.beginPath(); ctx.moveTo(-14, -50); ctx.quadraticCurveTo(11, 0, -14, 50); dashDraw(ctx, p); }
    const bubble = kind === 'not' || /^n/.test(kind) || kind === 'xnor';
    const outX = base === 'not' ? 80 : base === 'and' ? 100 : 105;
    if (bubble) { ctx.beginPath(); ctx.arc(outX + 10, 0, 10, 0, M.TAU); dashDraw(ctx, p); }
    if (el.label) { ctx.globalAlpha *= p; ctx.fillStyle = PAL.dim; ctx.font = font(28, 600, 'UI'); ctx.textAlign = 'center'; ctx.fillText(el.label, 50, 90); }
    ctx.restore();
  },
};
function dashDraw(ctx, p) { if (p >= 1) { ctx.stroke(); return; } ctx.setLineDash([2000 * p, 2000]); ctx.stroke(); ctx.setLineDash([]); }
function latestBefore(el, t) { let v = el.bits; for (const s of el.sets) if (s.t < t && s.bits !== undefined) v = s.bits; return v; }
function drawPath(ctx, el, t, pts, head) {
  const dur = el.dur ?? 0.5; const p = E.outCubic(clamp((t - el.a) / dur));
  const L = []; let tot = 0; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(d); tot += d; }
  const hl = hlAmt(el, t);
  ctx.save(); ctx.strokeStyle = hl > 0 ? PAL.cyan : col(el.color, PAL.dim); ctx.lineWidth = el.width ?? 5; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(...pts[0]); let left = tot * p, end = pts[0];
  for (let i = 1; i < pts.length && left > 0; i++) { const f = Math.min(1, left / L[i - 1]); end = [lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f)]; ctx.lineTo(...end); left -= L[i - 1]; }
  ctx.stroke();
  if (head && p > 0.98) { const a = pts[pts.length - 2], b = pts[pts.length - 1]; const ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
    ctx.fillStyle = ctx.strokeStyle; ctx.beginPath(); ctx.moveTo(b[0], b[1]); ctx.lineTo(b[0] - 22 * Math.cos(ang - 0.45), b[1] - 22 * Math.sin(ang - 0.45)); ctx.lineTo(b[0] - 22 * Math.cos(ang + 0.45), b[1] - 22 * Math.sin(ang + 0.45)); ctx.closePath(); ctx.fill(); }
  if (el.label && p > 0.6) { const m = pts[Math.floor((pts.length - 1) / 2)], n = pts[Math.floor((pts.length - 1) / 2) + 1] || m;
    ctx.globalAlpha *= clamp((p - 0.6) / 0.3); richText(ctx, el.label, (m[0] + n[0]) / 2 + (el.lx ?? 0), (m[1] + n[1]) / 2 - 16 + (el.ly ?? 0), font(30, 600, 'UI'), PAL.ink, 'center'); }
  ctx.restore();
}
function pathPoint(pts, f) {
  const L = []; let tot = 0; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(d); tot += d; }
  let left = tot * clamp(f);
  for (let i = 1; i < pts.length; i++) { if (left <= L[i - 1]) { const q = L[i - 1] ? left / L[i - 1] : 0; return [lerp(pts[i - 1][0], pts[i][0], q), lerp(pts[i - 1][1], pts[i][1], q)]; } left -= L[i - 1]; }
  return pts[pts.length - 1];
}

// ------------------------------------------------------------------ frame
export function drawBoard(ctx, model, t) {
  background(ctx);
  // 2-D camera
  let zx = W / 2, zy = H / 2 + 40, zs = 1;
  for (let i = 1; i < model.zooms.length; i++) { const z = model.zooms[i], k = spring(t - z.t, SPRING.gentle); zx = lerp(zx, z.x, k); zy = lerp(zy, z.y, k); zs = lerp(zs, z.s, k); }
  ctx.save(); ctx.translate(W / 2, H / 2 + 40); ctx.scale(zs, zs); ctx.translate(-zx, -zy);
  for (const el of model.order) {
    if (t < el.a) continue;
    const out = clamp((t - el.r) / 0.35); if (out >= 1) continue;
    const k = spring(t - el.a, SPRING.snappy);
    const { x, y, s } = pos(el, t);
    ctx.save(); ctx.globalAlpha = 1 - out; ctx.translate(x, y); ctx.scale(s, s);
    (DRAW[el.type] || DRAW.text)(ctx, el, t, k);
    ctx.restore();
  }
  for (const p of model.pulses) {
    if (t < p.t || t > p.t + p.d + 0.2) continue;
    const el = model.els.get(p.id); if (!el) continue;
    const pts = el.type === 'arrow' ? [el.from, ...(el.via || []), el.to] : el.pts; if (!pts) continue;
    const f = E.inOutSine(clamp((t - p.t) / p.d));
    for (let k = 0; k < 6; k++) { const q = pathPoint(pts, f - k * 0.03); ctx.globalAlpha = (1 - k / 6) * clamp((p.t + p.d + 0.2 - t) / 0.2);
      ctx.fillStyle = col(p.color, PAL.cyan); ctx.beginPath(); ctx.arc(q[0], q[1], 12 - k * 1.5, 0, M.TAU); ctx.fill(); }
    ctx.globalAlpha = 1;
  }
  ctx.restore();
}
