import type { AppState, CardState, Course, Topic, Item } from './types';

declare global { interface Window { LR: any; VIZ: any; } }
export const LR = () => window.LR;
export const plain = (s: any) => (window.LR ? window.LR.plain(String(s ?? '')) : String(s ?? '')).trim();
export const fmt = (s: any) => (window.LR ? window.LR.fmt(String(s ?? '')) : String(s ?? ''));
// Cached per item list: a re-render must hand React the same HTML, otherwise step-through widgets are rebuilt (and reset) on the first click.
const bodyCache = new WeakMap<object, string>();
export const bodyHTML = (items?: Item[]) => {
  if (!window.LR) return '';
  const key: object | null = items && items.length === 1 && typeof items[0] === 'object' ? (items[0] as object) : items || null;
  if (key && bodyCache.has(key)) return bodyCache.get(key)!;
  const html = window.LR.bodyHTML(items || []);
  if (key) bodyCache.set(key, html);
  return html;
};
export const bodyText = (items?: Item[]) => (window.LR ? window.LR.bodyText(items || []) : '');

export const DAY = 86400000;
export function today() { const d = new Date(); d.setHours(0, 0, 0, 0); return d.getTime(); }
export function daysUntil(iso: string) { const [y, m, d] = iso.split('-').map(Number); return Math.round((new Date(y, m - 1, d).getTime() - today()) / DAY); }
export const tkey = (c: string, t: string) => `${c}:${t}`;

function hash(s: string) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0).toString(36); }

// ---------- flashcards ----------
export interface Card { id: string; course: string; topic: string; front: string; back: string; hint?: string; why?: string; kind: 'term' | 'cloze' | 'table' | 'problem'; }

function sentences(s: string) { return s.split(/(?<=[.!?])\s+(?=[A-Z(*“"])/).map(x => x.trim()).filter(Boolean)
  .reduce<string[]>((l, x) => { const p = l[l.length - 1]; if (p && (p.match(/\*\*/g) || []).length % 2) l[l.length - 1] = p + ' ' + x; else l.push(x); return l; }, []); } // never cut inside **bold**
const short = (s: string, n: number) => plain(s).length <= n;

export function cardsFor(course: string, t: Topic): Card[] {
  if (t.tutorial) return [];
  const out: Card[] = []; const seen = new Set<string>();
  const add = (front: string, back: string, kind: Card['kind'], hint?: string, why?: string) => {
    const f = front.trim(), b = back.trim(); if (!f || !b || seen.has(f)) return; seen.add(f);
    out.push({ id: hash(course + t.id + f), course, topic: t.id, front: f, back: b, kind, hint, why: why || contextFor(t, f + ' ' + b, b) });
  };
  (t.cards || []).forEach(([f, b, w]) => add(f, b, 'term', undefined, w));
  // cloze from the nutshell: hide one bold term per sentence
  if (t.nutshell) {
    let n = 0;
    for (const s of sentences(t.nutshell)) {
      const bolds = s.match(/\*\*([^*]{1,70})\*\*/g) || []; if (!bolds.length || bolds.length > 3 || n >= 4) continue;
      const m = s.match(/\*\*([^*]{1,70})\*\*/)!;
      const front = s.replace(m[0], ' [ ? ] ');
      if (plain(front).length < 35 || plain(s).length > 260) continue; add(front, m[1], 'cloze', t.title, 'Full sentence from the lesson: ' + s + (contextFor(t, m[1], s) ? '\n' + contextFor(t, m[1], s) : '')); n++;
    }
  }
  // two-column tables in the explanation
  let tn = 0;
  for (const it of (t.explain || []).concat(t.example || [])) {
    if (!it || typeof it !== 'object' || !it.table || !it.table.rows) continue;
    const head: string[] = it.table.head || [];
    for (const r of it.table.rows as string[][]) {
      if (tn >= 10 || r.length < 2 || !short(r[0], 60) || !plain(r[1]) || /^[\d\s.,−-]+$/.test(plain(r[0]))) continue; // a row that starts with a bare number is a step of a calculation, not a fact
      const back = r.slice(1).map((c, i) => (head[i + 1] && r.length > 2 ? `**${plain(head[i + 1])}:** ` : '') + c).join('\n');
      add(r[0], back, 'table', head[1] ? `${plain(head[0] || '')} → ${plain(head.slice(1).join(', '))}` : undefined, 'From the lesson table (' + head.map(plain).join(' | ') + '): ' + r.map((c, i) => (head[i] ? plain(head[i]) + ' = ' : '') + c).join('; ') + '.'); tn++;
    }
  }
  // the first two exercises become problem cards
  (t.exercises || []).slice(0, 2).forEach(e => add(e.q, (Array.isArray(e.a) ? e.a : [e.a]).map((x: any) => typeof x === 'string' ? x : x?.code?.text ? '`' + x.code.text.split('\n').join('` / `') + '`' : '').join('\n'), 'problem', undefined, (e.key || []).filter(x => typeof x === 'string').join('\n') || undefined));
  return out;
}

export function pairsFor(t: Topic): [string, string][] {
  if (t.tutorial) return [];
  const out: [string, string][] = [...(t.pairs || [])]; const L = new Set(out.map(p => plain(p[0]))), R = new Set(out.map(p => plain(p[1])));
  if (out.length >= 5) return out;
  for (const it of (t.explain || []).concat(t.example || [])) {
    if (!it || typeof it !== 'object' || !it.table) continue;
    for (const r of it.table.rows as string[][]) {
      if (r.length < 2) continue; const a = plain(r[0]), b = plain(r[1]);
      if (!a || !b || a.length > 42 || b.length > 110 || b.length < 4 || !/[a-zA-Z\u00C0-\u1EF9]{3}/.test(b) || /^[\d\s.,()\-−+]*$/.test(b) || a === b || L.has(a) || R.has(b)) continue;
      L.add(a); R.add(b); out.push([r[0], r[1]]);
    }
  }
  return out;
}

// ---------- lesson scaffolding (12 parts) ----------
export function objectivesFor(t: Topic): string[] {
  if (t.objectives?.length) return t.objectives;
  const hs = (t.explain || []).filter((x: any) => x && x.h).map((x: any) => plain(x.h)).slice(0, 5);
  const o = hs.map(h => /^(how|why|what|when|which)/i.test(h) ? `Answer: ${h.replace(/\?*$/, '?')}` : `Explain and use: ${h}`);
  if (t.exercises?.length) o.push(`Solve ${t.exercises.length} practice question${t.exercises.length > 1 ? 's' : ''} in exam format without looking at the solution`);
  return o.length ? o : [`Explain ${plain(t.title)} in your own words`];
}
export function mistakesFor(t: Topic): string[] {
  if (t.mistakes?.length) return t.mistakes;
  const out: string[] = [];
  const scan = (items?: Item[]) => (items || []).forEach((x: any) => {
    const s = typeof x === 'string' ? x : x?.note; if (!s) return;
    if (/mistake|trap|careful|don['’]t|do not|not the same|confus|common error|watch out|wrong|never|forget/i.test(s)) out.push(s);
  });
  scan(t.explain); scan(t.example); return out.slice(0, 6);
}
export function summaryFor(t: Topic): string[] {
  if (t.summary?.length) return t.summary;
  const out = t.nutshell ? sentences(t.nutshell).slice(0, 4) : [];
  (t.explain || []).filter((x: any) => x && x.h).slice(0, 4).forEach((x: any) => out.push(`**${plain(x.h)}**`));
  return out;
}

// ---------- spaced repetition ----------
export const INTERVALS = [0, 1, 3, 7, 14, 30, 60];
export type Grade = 'again' | 'hard' | 'good' | 'easy';
export function schedule(c: CardState | undefined, g: Grade): CardState {
  const now = Date.now(), t0 = today(); const s: CardState = c ? { ...c } : { box: 0, due: t0, reps: 0, lapses: 0, last: 0 };
  s.reps++; s.last = now;
  if (g === 'again') { s.lapses++; s.box = s.box > 0 ? 1 : 0; s.due = now; }
  else if (g === 'hard') { s.box = Math.max(1, s.box); s.due = t0 + Math.max(1, Math.round(INTERVALS[s.box] / 2)) * DAY; }
  else { s.box = Math.min(INTERVALS.length - 1, s.box + (g === 'easy' ? 2 : 1)); s.due = t0 + INTERVALS[s.box] * DAY; }
  return s;
}
export const isDue = (c?: CardState) => !c || c.due <= Date.now();
export function nextIntervalLabel(c: CardState | undefined, g: Grade) {
  const s = schedule(c, g); if (g === 'again') return 'now'; const d = Math.round((s.due - today()) / DAY); return d <= 0 ? 'today' : d === 1 ? '1 d' : d < 30 ? `${d} d` : `${Math.round(d / 30)} mo`;
}

// ---------- mastery 0–5 ----------
export const SECTIONS = ['goals', 'prereq', 'intuition', 'formal', 'visual', 'examples', 'mistakes', 'real', 'check', 'summary', 'cards', 'match'] as const;
export const MASTERY_NAMES = ['Not seen', 'Recognises', 'Explains with notes', 'Solves standard', 'Exam-ready', 'Can teach it'];
export function exScore(ts: any, n: number) {
  const ex = ts?.ex || {}; const ks = Object.keys(ex); if (!ks.length) return { done: 0, score: 0 };
  const sum = ks.reduce((a, k) => a + (ex[k] ?? 0), 0); return { done: ks.length, score: sum / Math.max(ks.length, Math.min(3, n)) };
}
export function mastery(s: AppState, course: string, t: Topic, cards?: Card[]): number {
  const ts = s.topics[tkey(course, t.id)]; if (!ts?.opened) return 0;
  const seen = Object.keys(ts.seen || {}).length; let m = seen >= 6 ? 2 : 1;
  const n = t.exercises?.length || 0; const { done, score } = exScore(ts, n);
  const cs = (cards || []).map(c => s.cards[c.id]).filter(Boolean) as CardState[];
  const box = cs.length ? cs.reduce((a, c) => a + c.box, 0) / Math.max(cs.length, (cards || []).length * 0.6) : 0;
  const mq = Object.entries(s.mcq).filter(([k]) => k.startsWith(course + ':')); // course-level MCQ is not per topic here
  void mq;
  if (n === 0) { if (m === 2 && box >= 2) m = 3; if (m >= 3 && box >= 3) m = 4; if (m >= 4 && box >= 4.5) m = 5; return m; }
  if (m === 2 && done >= Math.min(3, n) && score >= 0.7) m = 3;
  if (m === 3 && score >= 0.85 && (box >= 3 || (ts.matchBest ?? 0) > 0 && done >= n)) m = 4;
  if (m === 4 && score >= 0.9 && box >= 4) m = 5;
  return m;
}

/** When the exam is over (start time + length), local time. */
export function examOver(c: { exam: string; time: string; len: number }) {
  const [y, m, d] = c.exam.split('-').map(Number), [h, mi] = c.time.split(':').map(Number);
  return Date.now() > new Date(y, m - 1, d, h, mi).getTime() + c.len * 60000;
}
/** A course moves to Past subjects by itself once its exam is over, unless the person chose otherwise. */
export function isPast(s: AppState, c: Course) { return s.past?.[c.id] ?? examOver(c); }
export function courseStats(s: AppState, c: Course) {
  let sum = 0, started = 0;
  const ts = c.topics.filter(t => !t.tutorial);
  for (const t of ts) { const m = mastery(s, c.id, t, cardsFor(c.id, t)); sum += m; if (m > 0) started++; }
  return { avg: ts.length ? sum / ts.length : 0, started, total: ts.length, pct: ts.length ? sum / (ts.length * 5) : 0 };
}
export function dueCards(s: AppState, c: Course) {
  const out: Card[] = [];
  for (const t of c.topics) { const ts = s.topics[tkey(c.id, t.id)]; if (!ts?.opened) continue; for (const k of cardsFor(c.id, t)) { const st = s.cards[k.id]; if (st && st.due <= Date.now()) out.push(k); } }
  return out;
}
export function newCards(s: AppState, c: Course) {
  const out: Card[] = [];
  for (const t of c.topics) { const ts = s.topics[tkey(c.id, t.id)]; if (!ts?.opened) continue; for (const k of cardsFor(c.id, t)) if (!s.cards[k.id]) out.push(k); }
  return out;
}
export function shuffle<T>(a: T[]): T[] { const b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; }


const STOP = new Set('the a an of to in is are and or for on with by it its that this be as at from into which what how why does do when one two not than then so if you your we they each per use used'.split(' '));
const words = (x: string) => plain(x).toLowerCase().match(/[a-z0-9$]{3,}/g)?.filter((w: string) => !STOP.has(w)) || [];
/** The lesson sentence (or two) that best explains a card: used as its key. */
export function contextFor(t: Topic, query: string, exclude = ''): string | undefined {
  const want = new Set<string>(words(query)); if (!want.size) return undefined;
  const pool: string[] = [];
  const take = (x: any) => { if (typeof x === 'string') pool.push(...sentences(x)); else if (x && typeof x === 'object') { if (x.note) pool.push(...sentences(x.note)); if (x.ul) x.ul.forEach(take); if (x.ol) x.ol.forEach(take); } };
  [t.nutshell, ...(t.explain || []), ...(t.example || [])].forEach(take);
  const ex = plain(exclude).trim();
  let best = '', score = 0;
  for (const sn of pool) {
    const p = plain(sn).trim(); if (p.length < 25 || p.length > 320 || (ex && p === ex)) continue;
    const ws = new Set(words(sn)); let hit = 0; want.forEach(w => { if (ws.has(w)) hit++; });
    const sc = hit / Math.sqrt(ws.size + 4); if (sc > score) { score = sc; best = sn; }
  }
  return score >= 0.35 ? 'Why: ' + best.trim() : undefined;
}
