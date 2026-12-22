// Reel engine core. A reel = spec.json (what to say and show) + timeline.json (when each line is said).
// Pure function of time: window.seek(t) paints frame t. Layout in logical 1920x1080.
import * as M from './lib/motion.js';
import { makeBot, drawBot } from './lib/bot.js';
const { W, H, E, clamp, spring, SPRING, font, rrect } = M;

const [SPEC, TL] = await Promise.all([fetch('spec.json').then((r) => r.json()), fetch('timeline.json').then((r) => r.json())]);
const KIT = SPEC.kit === 'board' ? await import('./kits/board.js') : await import('./kits/wb.js');
let G = null; if (SPEC.kit === 'board') G = await import('./lib/gl.js');
const PAL = { ink: '#EDE6D6', dim: 'rgba(237,230,214,0.55)', cyan: '#45D4F0', dark: '#0B121C', stage: ['#5E86C9', '#8C6FC2', '#D07A4A', '#4FA383', '#C95F78'] };
const colr = (c) => (typeof c === 'number' ? PAL.stage[c % 5] : c || PAL.cyan);
const DUR = TL.duration;

// ------------------------------------------------------------------ events: [fraction of the line, verb, args]
const LINES = SPEC.lines.map((l, i) => ({ ...l, t0: TL.lines[i][0], t1: TL.lines[i][1] }));
const at = (l, f) => l.t0 + f * (l.t1 - l.t0);
const EVENTS = [];
LINES.forEach((l) => (l.do || []).forEach(([f, verb, args = {}]) => EVENTS.push({ t: at(l, f), verb, args })));
// anything in the first 0.4 s is already on screen at frame 0 (no blank first frame)
for (const e of EVENTS) if (e.t < 0.4 && e.verb !== 'card' && e.verb !== 'pulse' && e.verb !== 'comet' && e.verb !== 'bot') e.t = -2;
EVENTS.sort((a, b) => a.t - b.t);
const MODEL = KIT.compile(EVENTS.filter((e) => e.verb !== 'card' && e.verb !== 'bot'));
const BOT = makeBot(SPEC, LINES, EVENTS);
const CARDS = [];
LINES.forEach((l, i) => (l.do || []).forEach(([f, verb, a]) => { if (verb === 'card') CARDS.push({ ...a, a: at(l, f), b: a.until !== undefined ? at(LINES[Math.min(i + (a.span ?? 0), LINES.length - 1)], a.until) : (a.dur ? at(l, f) + a.dur : LINES[Math.min(i + (a.span ?? 0), LINES.length - 1)].t1 + 0.4) }); }));

// headers persist until the next line with a head ({} hides it)
const HEADS = []; LINES.forEach((l) => { if (l.head !== undefined) { if (HEADS.length) HEADS[HEADS.length - 1].b = l.t0 - 0.15; if (l.head && l.head.big) HEADS.push({ ...l.head, a: l.t0 - 0.1, b: DUR }); else HEADS.push({ a: l.t0, b: l.t0 }); } });
if (HEADS.length) HEADS[HEADS.length - 1].b = Math.min(HEADS[HEADS.length - 1].b, TL.lines[TL.lines.length - 1][1] + 0.1);

// captions: chunks of each line's caption text, timed by character share; *word* is a key term (cyan)
const CH = [];
if (SPEC.capWhole) LINES.forEach((l) => { const d = Math.min(1.1, (l.t1 - l.t0) * 0.35); CH.push({ words: (l.cap ?? l.say).split(' '), a: l.t0, b: l.t0 + d, end: l.t1 + 0.45 }); });
else LINES.forEach((l) => {
  const text = l.cap ?? l.say; const words = text.split(' '); const chunks = []; let cur = [];
  for (const w of words) { cur.push(w); if (cur.join(' ').replace(/\*/g, '').length > 22 || /[.,:;?!]\*?$/.test(w)) { chunks.push(cur); cur = []; } }
  if (cur.length) chunks.push(cur);
  const total = text.length; let acc = 0;
  chunks.forEach((c) => { const len = c.join(' ').length + 1; CH.push({ words: c, a: l.t0 + (acc / total) * (l.t1 - l.t0), b: l.t0 + ((acc + len) / total) * (l.t1 - l.t0) }); acc += len; });
});
if (!SPEC.capWhole) CH.forEach((c, i) => { const n = CH[i + 1]; c.end = n && n.a - c.b < 0.6 ? n.a : c.b + 0.35; });

// ------------------------------------------------------------------ overlay
function scrims(ctx) {
  let g = ctx.createLinearGradient(0, 0, 0, 300); g.addColorStop(0, 'rgba(8,13,20,0.9)'); g.addColorStop(1, 'rgba(8,13,20,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 300);
  g = ctx.createLinearGradient(0, H - 230, 0, H); g.addColorStop(0, 'rgba(8,13,20,0)'); g.addColorStop(0.55, 'rgba(8,13,20,0.82)'); g.addColorStop(1, 'rgba(8,13,20,0.95)'); ctx.fillStyle = g; ctx.fillRect(0, H - 230, W, 230);
}
function header(ctx, t) {
  const h = HEADS.find((q) => q.big && t >= q.a && t < q.b + 0.35); if (!h) return;
  const c = colr(h.color), kin = spring(t - h.a, SPRING.snappy), kout = E.inCubic(clamp((t - h.b) / 0.35));
  const x = 96, y = 74;
  ctx.save(); ctx.globalAlpha = clamp(kin) * (1 - kout);
  if (SPEC.headPanel) { ctx.font = font(104, 760, 'Display'); const pw = ctx.measureText(h.big).width; ctx.fillStyle = 'rgba(11,18,28,0.88)'; rrect(ctx, x - 40, y - 34, pw + 76, 226, 20); ctx.fill(); }
  ctx.fillStyle = c; rrect(ctx, x, y, 96 * clamp(kin * 1.1), 10, 5); ctx.fill();
  if (h.small) M.text(ctx, h.small, x, y + 54 + (1 - kin) * 20, font(34, 600, 'UI'), c);
  ctx.save(); ctx.beginPath(); ctx.rect(0, y + 64, W, 130); ctx.clip();
  M.text(ctx, h.big, x - 3, y + 160 + (1 - kin) * 120 - kout * 40, font(104, 760, 'Display'), PAL.ink, 'left', -3);
  ctx.restore(); ctx.restore();
}
function captions(ctx, t) {
  const c = CH.find((q) => t >= q.a - 0.04 && t < q.end); if (!c) return;
  let f = font(58, 700, 'Display'); const y = H - 62; ctx.font = f;
  if (SPEC.capWhole) { const tw = ctx.measureText(c.words.join(' ').replace(/\*/g, '')).width; if (tw > 1420) { f = font(Math.floor(58 * 1420 / tw), 700, 'Display'); ctx.font = f; } }
  const clean = c.words.map((w) => w.replace(/\*/g, '')); const sp = ctx.measureText(' ').width;
  const ws = clean.map((w) => ctx.measureText(w).width); let x = (W - (ws.reduce((p, q) => p + q, 0) + sp * (ws.length - 1))) / 2;
  let inKey = false;
  c.words.forEach((w, i) => {
    const open = w.startsWith('*'), close = /\*[.,:;?!]?$/.test(w); const key = inKey || open; if (open && !close) inKey = true; if (close) inKey = false;
    const k = spring(t - (c.a + (i / c.words.length) * (c.b - c.a)) + 0.06, SPRING.snappy);
    ctx.save(); ctx.globalAlpha = clamp(k * 1.5); ctx.translate(x, y + (1 - k) * 18);
    M.text(ctx, clean[i], 0, 0, f, key ? PAL.cyan : PAL.ink); ctx.restore(); x += ws[i] + sp;
  });
}
// cards: 'note' (a few lines of text in a panel, optional pill) and 'bar' (coloured segments that fill)
function cards(ctx, t) {
  for (const c of CARDS) {
    if (t < c.a - 0.05 || t > c.b + 0.4) continue;
    const kin = spring(t - c.a, SPRING.snappy), kout = clamp((t - c.b) / 0.4);
    ctx.save(); ctx.globalAlpha = clamp(kin) * (1 - kout);
    if (c.type === 'bar') {
      const segs = c.segments, x0 = c.x ?? 360, w = c.w ?? 1200, y = c.y ?? 860, fill = clamp((t - c.a) / (c.fill ?? 1.5)) * segs.length;
      let x = x0; segs.forEach(([label, col, share], i) => { const sw = (share ?? 1 / segs.length) * w; const f = clamp(fill - i);
        ctx.fillStyle = colr(col ?? i); rrect(ctx, x, y, Math.max(0, sw * f - 6), 40, 8); ctx.fill();
        if (f > 0.5 && label) M.text(ctx, label, x + 12, y + 92, font(28, 600, 'UI'), PAL.dim); x += sw; });
      if (c.label && fill >= segs.length - 0.01) M.text(ctx, c.label, x0 + w / 2, y - 22, font(36, 640, 'UI'), PAL.ink, 'center');
    } else {
      const lines = c.lines || []; const size = c.size ?? 44, lh = size * 1.45; ctx.font = font(size, 600, 'UI');
      const w = Math.max(...lines.map((l) => ctx.measureText(l.replace(/\*/g, '')).width), c.pill ? 300 : 0) + 72, h = lines.length * lh + (c.pill ? 96 : 0) + 40;
      const x = c.x ?? (c.side === 'left' ? 96 : W - 96 - w), y = c.y ?? 300;
      ctx.translate(0, (1 - kin) * 24);
      ctx.fillStyle = 'rgba(16,24,36,0.92)'; rrect(ctx, x, y, w, h, 18); ctx.fill(); ctx.strokeStyle = 'rgba(237,230,214,0.12)'; ctx.lineWidth = 2; ctx.stroke();
      lines.forEach((l, i) => { const k = spring(t - c.a - 0.25 * i, SPRING.snappy); ctx.save(); ctx.globalAlpha *= clamp(k); wbRich(ctx, l, x + 36, y + 36 + size + i * lh, font(size, 600, 'UI')); ctx.restore(); });
      if (c.pill) { const k = spring(t - c.a - 0.25 * lines.length, SPRING.bouncy); ctx.globalAlpha *= clamp(k); ctx.fillStyle = colr(c.pillColor ?? '#7CF2A0');
        rrect(ctx, x + 36, y + h - 96, w - 72, 64, 32); ctx.fill(); M.text(ctx, c.pill, x + w / 2, y + h - 52, font(36, 700, 'UI'), PAL.dark, 'center'); }
    }
    ctx.restore();
  }
}
function wbRich(ctx, str, x, y, f) { ctx.font = f; for (const part of String(str).split(/(\*[^*]+\*)/).filter(Boolean)) { const key = part.startsWith('*'); const s = key ? part.slice(1, -1) : part; ctx.fillStyle = key ? PAL.cyan : PAL.ink; ctx.fillText(s, x, y); x += ctx.measureText(s).width; } }
function endCard(ctx, t) {
  const e = SPEC.end || {}; const a = TL.lines[TL.lines.length - 1][1] + 0.2; if (t < a) return;
  const k = clamp((t - a) / 0.6); ctx.fillStyle = `rgba(8,13,20,${0.85 * E.outCubic(k)})`; ctx.fillRect(0, 0, W, H);
  const x = 160, y = H * 0.36; const k1 = spring(t - a - 0.1, SPRING.snappy), k2 = spring(t - a - 0.3, SPRING.snappy), k3 = spring(t - a - 0.8, SPRING.snappy);
  ctx.save();
  ctx.globalAlpha = clamp(k1); M.text(ctx, e.small || '', x, y + (1 - k1) * 30, font(44, 600, 'UI'), PAL.cyan);
  ctx.globalAlpha = clamp(k2); M.text(ctx, e.big || SPEC.title || '', x - 4, y + 140 + (1 - k2) * 60, font(120, 760, 'Display'), PAL.ink, 'left', -3);
  for (let i = 0; i < 5; i++) { ctx.fillStyle = PAL.stage[i]; rrect(ctx, x + i * 130 * k2, y + 190, 116 * clamp(k2), 12, 6); ctx.fill(); }
  ctx.globalAlpha = clamp(k3); if (e.next) M.text(ctx, e.next, x, y + 290 + (1 - k3) * 30, font(42, 600, 'UI'), PAL.ink);
  ctx.restore();
}

// ------------------------------------------------------------------ sound hits (seconds -> beats)
const RAW = [...KIT.hitsFor(EVENTS.filter((e) => e.verb !== 'card' && e.verb !== 'bot')).map(([t, s, o]) => [t, s, s, o]),
  ...CARDS.map((c) => [c.a, 'card', 'pop', { pitch: 'D6' }]),
  ...EVENTS.filter((e) => e.verb === 'bot' && ['cheer', 'wave', 'wow', 'worried'].includes(e.args.mood)).map((e) => [e.t, 'bot ' + e.args.mood, e.args.mood === 'worried' ? 'blip' : 'pop', { pitch: e.args.mood === 'worried' ? 'F4' : 'A5' }]),
  ...HEADS.filter((h) => h.big).map((h) => [h.a + 0.1, 'head', 'tick']),
  [TL.lines[TL.lines.length - 1][1] + 0.3, 'end card', 'bell', { pitch: 'D6' }]];

let SET = null, BMODEL = null;
const period = await fetch('beats.json').then((r) => r.json()).then((b) => b.period);
M.film({
  fonts: [font(100, 760, 'Display'), font(40, 600, 'UI')],
  hits: RAW.map(([t, label, sfx, o]) => [t / period, label, sfx, o || {}]),
  samples: 1,
  async init() { if (SPEC.kit === 'board') { await G.initGL({}); SET = KIT.boardSet(SPEC.layout || {}); } },
  draw(ctx, u, t) {
    if (SPEC.kit === 'board') G.renderSet(ctx, SET, t, u, MODEL); else KIT.drawBoard(ctx, MODEL, t);
    scrims(ctx); header(ctx, t); cards(ctx, t); drawBot(ctx, BOT, t); captions(ctx, t); endCard(ctx, t);
  },
});
