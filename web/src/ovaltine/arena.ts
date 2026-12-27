/** Arena: every question of a course in one endless run. This file decides what comes next; Arena.tsx draws it.
 *  1. One question on every topic first, then everything else, weak topics first.
 *  2. Reviews never pile up: a short chain of up to 3 after every 6 new questions while there is still something new. Once everything has been seen, reviews are all that's left.
 *  3. In a chain, questions you got wrong go first (given up, or right only on a second try), then ones done with a hint, then old right ones that are due by date. A wrong one keeps coming back until it is right at the first try.
 *  4. A boss round of 3 harder questions after every 25. */
import type { AppState, CardState } from '../lib/types';
import type { Deck, Outcome, Q } from './data.ts';

export type Why = 'missed' | 'slip' | 'helped' | 'right'; // slip = wrong first, then right
export interface Turn { id: string; kind: 'new' | 'review' | 'boss' | 'again'; of?: string; why?: Why; ago?: number; days?: number; i?: number; len?: number }
export interface ArenaSave {
  n: number;                                                   // questions answered so far
  fresh: number; boss25: number;                               // new ones since the last chain, answers since the last boss
  soon: Record<string, { at: number; w: 'missed' | 'slip' | 'helped'; n: number; x: number }>; // comes back once n reaches `at`; x = tries in a row that weren't right at once
  skip: Record<string, number>; miss: Record<string, number>;  // question -> hidden until n; topic -> misses in a row
  chain?: { i: number; len: number; all?: 1 }; boss?: { ids: string[]; got: Outcome[] };
  recent: string[]; focus: number[]; won: number; fought: number; chains: number; again?: 1; cur?: Turn; v?: number;
}
export const RULES = { every: 6, chain: 3, late: 5, missed: 5, slip: 6, helped: 14, missedLate: 4, slipLate: 4, helpedLate: 10, asked: 10, skip: 15, boss: 25, bossLen: 3, bossTime: 140 };
export const fresh = (): ArenaSave => ({ n: 0, fresh: 0, boss25: 0, soon: {}, skip: {}, miss: {}, recent: [], focus: [], won: 0, fought: 0, chains: 0 });
const DAY = 864e5, midnight = (t: number) => { const d = new Date(t); d.setHours(0, 0, 0, 0); return d.getTime(); };

// ---------- the deck ----------
export const main = (q: Q) => q.g?.[0] ?? -1;
export const place = (d: Deck, q: Q) => d.tp?.[main(q)]?.c ?? q.c;           // the chapter of its main topic, also for the "Mixed" questions
export const pool = (d: Deck, focus: number[] = []) => d.q.filter(q => !q.d && !d.chapters[q.c].exam && (!focus.length || focus.includes(place(d, q))));
const stem = (id: string) => id.replace(/[a-z]\d*$/, '');
const card = (s: AppState, q: Q): CardState | undefined => s.ov?.[q.id];
/** How the last try went. Older saves have no `o`: a miss is due the moment it happened. */
export const lastTry = (c: CardState): Outcome => c.o || (c.due === c.last ? 'missed' : 'clean');
const whyOf = (c: CardState): Why => { const o = lastTry(c); return o === 'clean' ? 'right' : o === 'helped' && c.w ? 'slip' : o; };
const wrong = (w: Why) => w === 'missed' || w === 'slip';
/** Saves from before v1.27.1 waited too long and forgot which answers were wrong first. Brings those questions forward, once. */
export function upgrade(d: Deck, s: AppState, a: ArenaSave, now = Date.now()) {
  if (a.v === 2) return; a.v = 2;
  for (const id in a.soon) { const x = a.soon[id]; if (x.w === 'helped') x.w = 'slip'; x.at = Math.min(x.at, x.n + RULES[x.w]); }
  for (const q of pool(d)) { const c = card(s, q); if (c && !a.soon[q.id] && c.o === 'helped' && c.due > now && now - c.last < 2 * DAY) a.soon[q.id] = { at: a.n, w: 'slip', n: -1, x: 1 }; }
}

export interface TopicState { i: number; name: string; c: number; all: number; tried: number; right: number; bad: number; st: 'new' | 'started' | 'weak' | 'passed' }
/** Passed = two different questions right on your own (or the only one there is) and nothing missed that you haven't put right. */
export function topics(d: Deck, s: AppState): TopicState[] {
  const t: TopicState[] = (d.tp || []).map((x, i) => ({ i, name: x.n, c: x.c, all: 0, tried: 0, right: 0, bad: 0, st: 'new' }));
  for (const q of pool(d)) { const c = card(s, q), o = c && lastTry(c); (q.g || []).forEach((g, j) => { const x = t[g]; x.all++; if (!o) return; x.tried++; if (o === 'clean') x.right++; else if (o === 'missed' && j === 0) x.bad++; }); }
  for (const x of t) x.st = !x.tried ? 'new' : x.bad ? 'weak' : x.right >= Math.min(2, x.all) ? 'passed' : 'started';
  return t;
}

// ---------- what waits for review ----------
interface Wait { q: Q; w: Why; ago?: number; days?: number; key: number }
/** `all`: you asked for a review now, so what would only come back later counts too. */
function waiting(d: Deck, s: AppState, a: ArenaSave, now: number, all = false): Wait[] {
  const out: Wait[] = [], last = a.recent.slice(all ? -1 : -3);
  for (const q of pool(d, a.focus)) {
    if (last.includes(q.id) || (a.skip[q.id] ?? 0) > a.n) continue; const x = a.soon[q.id], c = card(s, q);
    if (x) { if (all || x.at <= a.n) out.push({ q, w: x.w, ago: x.n < 0 ? undefined : a.n - x.n, days: c && Math.round((midnight(now) - midnight(c.last)) / DAY), key: x.at }); continue; }
    if (c && c.due <= now) { const w = whyOf(c); if (all && w === 'right') continue; out.push({ q, w, days: Math.round((midnight(now) - midnight(c.last)) / DAY), key: c.due / 1e9 }); }
  }
  return out.sort((x, y) => x.key - y.key);
}
/** What the learner sees: how many wrong or half-right questions wait, and after how many questions the next chain starts. */
export function status(d: Deck, s: AppState, a: ArenaSave, now = Date.now()): { n: number; next: number } {
  const l = Object.entries(a.soon), by = new Map(pool(d, a.focus).map(q => [q.id, q])), mine = l.filter(([id]) => by.has(id)).map(x => x[1]), old = [...by.values()].filter(q => { const c = card(s, q); return !!c && !a.soon[q.id] && c.due <= now && lastTry(c) !== 'clean'; }), n = mine.length + old.length; if (!n) return { n, next: 0 };
  const bad = [...mine.filter(x => wrong(x.w)).map(x => x.at - a.n), ...old.filter(q => wrong(whyOf(card(s, q)!))).map(() => 0)], soft = mine.map(x => x.at - a.n).concat(old.map(() => 0));
  return { n, next: Math.max(1, Math.min(bad.length ? Math.max(RULES.every - a.fresh, Math.min(...bad)) : 99, Math.max(RULES.every * 2 - a.fresh, Math.min(...soft)))) };
}
/** Slots 1 and 2 of a chain belong to questions you got wrong (slot 2 now and then to one from an earlier day), slot 3 to hinted ones and to old right ones in turn. */
function pick(w: Wait[], slot: number, a: ArenaSave, by: Map<string, Q>): Wait {
  const bad = (x: Wait) => wrong(x.w), is = (o: Why) => (x: Wait) => x.w === o, prev = by.get(a.recent.at(-1) || ''), third = slot % 3 === 2 && w.filter(bad).length < 4;
  const order = third ? (a.chains % 2 ? [is('helped'), is('right'), bad] : [is('right'), is('helped'), bad]) : slot % 3 === 1 && a.chains % 2 ? [(x: Wait) => bad(x) && !!x.days, bad, is('helped'), is('right')] : [bad, is('helped'), is('right')];
  for (const o of order) { const l = w.filter(o); if (l.length) return l.find(x => !prev || main(x.q) !== main(prev)) || l[0]; }
  return w[0];
}
/** The same idea with other numbers: an unseen part of the same exercise, or else an unseen question on the same main topic. */
export function twin(d: Deck, s: AppState, a: ArenaSave, q: Q): Q | undefined {
  const free = pool(d, a.focus).filter(x => x !== q && !card(s, x) && !x.p === !q.p && (a.skip[x.id] ?? 0) <= a.n);
  return free.find(x => stem(x.id) === stem(q.id)) || (q.g ? free.filter(x => main(x) === main(q)).sort((x, y) => Math.abs(x.t - q.t) - Math.abs(y.t - q.t))[0] : undefined);
}

// ---------- the next question ----------
export function unseen(d: Deck, s: AppState, a: ArenaSave) { return pool(d, a.focus).filter(q => !card(s, q)); }
export function next(d: Deck, s: AppState, a: ArenaSave, now = Date.now(), rnd = Math.random): Turn | null {
  const by = new Map(d.q.map(q => [q.id, q]));
  if (a.boss) { const i = a.boss.got.length; return { id: a.boss.ids[i], kind: 'boss', i, len: a.boss.ids.length }; }
  const open = unseen(d, s, a), notSkipped = open.filter(q => (a.skip[q.id] ?? 0) <= a.n), news = notSkipped.length ? notSkipped : open, w = waiting(d, s, a, now, !!a.chain?.all);
  const review = (): Turn => {
    const x = pick(w, a.chain!.i, a, by), other = x.w === 'right' || (x.w === 'helped' && x.days && x.ago === undefined) ? twin(d, s, a, x.q) : undefined;
    return { id: (other || x.q).id, kind: 'review', ...(other ? { of: x.q.id } : {}), why: x.w, ago: x.ago, days: x.days, i: a.chain!.i, len: a.chain!.len };
  };
  if (a.chain) { if (a.chain.i < a.chain.len && w.length) return review(); a.chain = undefined; }
  if (a.boss25 >= RULES.boss) { const b = boss(d, s, a, rnd); if (b.length === RULES.bossLen) { a.boss = { ids: b.map(q => q.id), got: [] }; return { id: b[0].id, kind: 'boss', i: 0, len: b.length }; } }
  if (news.length) {
    if (w.length && a.fresh >= RULES.every && (w.some(x => wrong(x.w)) || w.filter(x => x.w === 'helped').length > 2 || a.fresh >= RULES.every * 2)) { a.chain = { i: 0, len: Math.min(RULES.chain, w.length) }; a.fresh = 0; a.chains++; return review(); }
    return { id: choose(d, s, a, news, by, rnd).id, kind: 'new' };
  }
  if (w.length) { a.chain = { i: 0, len: Math.min(RULES.late, w.length) }; a.chains++; return review(); }
  const last = a.recent.slice(-1), early = Object.entries(a.soon).filter(([id]) => by.has(id) && !last.includes(id) && (!a.focus.length || a.focus.includes(place(d, by.get(id)!)))).sort((x, y) => x[1].at - y[1].at)[0];
  if (early) return { id: early[0], kind: 'review', why: early[1].w, ago: a.n - early[1].n, i: 0, len: 1 };
  if (!a.again) return null;
  const old = pool(d, a.focus).filter(q => !a.recent.includes(q.id)).sort((x, y) => (card(s, x)?.box ?? 0) - (card(s, y)?.box ?? 0) || (card(s, x)?.last ?? 0) - (card(s, y)?.last ?? 0))[0];
  return old ? { id: old.id, kind: 'again' } : null;
}
/** Round 1: the question that opens the most untouched topics. Round 2: weak topics and chapters that lag behind. Never the same chapter or exercise twice in a row if it can be helped. */
function choose(d: Deck, s: AppState, a: ArenaSave, list: Q[], by: Map<string, Q>, rnd: () => number): Q {
  const t = topics(d, s), prev = a.recent.slice(-10).map(id => by.get(id)).filter(Boolean).reverse() as Q[], untouched = (q: Q) => (q.g || []).filter(g => t[g].st === 'new').length;
  const first = list.some(untouched), part: Record<number, [number, number]> = {}; if (!first) for (const q of pool(d, a.focus)) { const p = part[place(d, q)] ||= [0, 0]; p[1]++; if (card(s, q)) p[0]++; }
  let best = list[0], top = -1e9;
  for (const q of list) {
    const c = place(d, q), m = main(q); let v = rnd() * .35 + (q.p ? .15 : 0);
    if (prev[0] && place(d, prev[0]) === c) v -= .9; if (prev[1] && place(d, prev[1]) === c) v -= .4; if (prev.some(p => stem(p.id) === stem(q.id))) v -= 1.2;
    if (first) { const u = untouched(q); v += u ? Math.min(3, u) + (t[m]?.st === 'new' ? .6 : 0) - q.t / 400 : -4; }
    else { if (prev.slice(0, 3).some(p => main(p) === m)) v -= 1.5; const st = t[m]?.st; v += st === 'weak' ? 1.6 : st === 'started' ? 1 : 0; const p = part[c]; v += 1.4 * (1 - p[0] / p[1]); }
    if (v > top) { top = v; best = q; }
  }
  return best;
}
/** Three longer questions on topics you have met, new ones if possible. */
function boss(d: Deck, s: AppState, a: ArenaSave, rnd: () => number): Q[] {
  const t = topics(d, s), hard = pool(d, a.focus).filter(q => q.p && !q.m && !a.recent.includes(q.id) && !a.soon[q.id] && (q.t >= RULES.bossTime || (q.g?.length ?? 0) > 2) && (t[main(q)]?.st ?? 'started') !== 'new');
  const rank = (q: Q) => (card(s, q) ? 0 : 3) + (t[main(q)]?.st === 'passed' ? 1 : 0) + Math.min(2.4, q.t / 100) + (q.g?.length ?? 1) * .3 + rnd(), sorted = hard.map(q => [rank(q), q] as const).sort((x, y) => y[0] - x[0]).map(x => x[1]), out: Q[] = [];
  for (const q of sorted) { if (out.length === RULES.bossLen) break; if (!out.some(o => main(o) === main(q))) out.push(q); }
  return out;
}

// ---------- after an answer ----------
/** Call after record(), which has already planned the question's next date. Returns the finished boss round, if this was its last question. */
export function settle(d: Deck, s: AppState, a: ArenaSave, turn: Turn, o: Outcome, now = Date.now(), slip = false): Outcome[] | null {
  const q = d.q.find(x => x.id === turn.id)!, more = unseen(d, s, a).length > 0, was = a.soon[q.id], tomorrow = midnight(now) + DAY + 12 * 36e5; let done: Outcome[] | null = null;
  a.n++; a.cur = undefined; a.recent = [...a.recent, q.id].slice(-30); delete a.skip[q.id];
  const w = o === 'helped' && slip ? 'slip' : o, x = (was?.x || 0) + 1;
  if (w === 'missed' || w === 'slip' || (w === 'helped' && x < 4)) a.soon[q.id] = { at: a.n + RULES[more ? w : `${w}Late` as const], w, n: a.n, x };
  else { delete a.soon[q.id]; const c = s.ov?.[q.id]; if (was && c && c.due > tomorrow) c.due = midnight(tomorrow); } // put right today: once more tomorrow
  if (turn.of) { // the original gets the credit of its twin; a miss moves to the twin
    delete a.soon[turn.of]; const c = s.ov?.[turn.of], t = s.ov?.[q.id];
    if (c && t) { c.last = now; c.reps++; if (o === 'clean') { c.box = Math.min(6, c.box + 1); c.due = Math.max(t.due, midnight(now) + [1, 1, 3, 7, 14, 30, 60][c.box] * DAY); c.o = 'clean'; } else c.due = midnight(now) + DAY; }
  }
  const m = String(main(q)); if (o === 'missed') a.miss[m] = (a.miss[m] || 0) + 1; else if (o === 'clean') delete a.miss[m];
  if (turn.kind === 'boss' && a.boss) { a.boss.got.push(o); if (a.boss.got.length >= a.boss.ids.length) { done = a.boss.got; a.boss = undefined; a.boss25 = 0; a.fought++; if (done.every(x => x === 'clean')) a.won++; } }
  else { a.boss25++; if (turn.kind === 'review' && a.chain) a.chain.i++; else if (turn.kind === 'new') a.fresh++; }
  return done;
}
export function skip(a: ArenaSave, turn: Turn) {
  a.cur = undefined; a.skip[turn.id] = a.n + RULES.skip; if (turn.of) a.skip[turn.of] = a.n + RULES.skip; if (a.soon[turn.id]) a.soon[turn.id].at = a.n + RULES.skip;
  if (turn.kind === 'review' && a.chain) a.chain.i++;
}
/** "Review now": up to 10 waiting questions in a row, wrong ones first, whatever the pace says. */
export function reviewNow(d: Deck, s: AppState, a: ArenaSave) { const n = status(d, s, a).n; if (!n || a.boss) return; a.cur = undefined; a.chain = { i: 0, len: Math.min(RULES.asked, n), all: 1 }; a.fresh = 0; a.chains++; }
export function setFocus(a: ArenaSave, focus: number[]) { a.focus = focus; a.cur = a.chain = a.boss = undefined; a.again = undefined; }
