/** Arena: every question of a course in one endless run, all kinds mixed. This file decides what comes next; Arena.tsx draws it.
 *  1. The basics of each topic (b in the deck) come up most: most of the new questions at the start, every second one once you have met many topics. The rest are harder questions on topics you have met.
 *  2. Basics come back up to three more times later in the run (once on tiny topics).
 *  3. Reviews are mixed in one at a time. Questions you got wrong go first (given up, or right only on a second try), then ones done with a hint, then old right ones that are due by date. A wrong one keeps coming back until it is right at the first try.
 *  4. About every tenth question is a boss: a harder one, one try, no hints.
 *  5. A deck can ask for a mix of kinds (deck.mix), for example more multiple choice and written questions because the final has only these. The kind that is furthest behind comes next, never the same one twice in a row.
 *  6. Topics you leave out never come up and count nowhere.
 *  7. New topics come first: until you have met every topic, basics come back more slowly and bosses are rarer. If the deck knows what is on the final (deck.ex), those topics come first and then take half of the new questions. */
import type { AppState, CardState } from '../lib/types';
import { kindOf, type Deck, type KindId, type Outcome, type Q } from './data.ts';

export type Why = 'missed' | 'slip' | 'helped' | 'right'; // slip = wrong first, then right
export interface Turn { id: string; kind: 'new' | 'basic' | 'review' | 'boss' | 'again'; of?: string; why?: Why; ago?: number; days?: number; i?: number; len?: number }
export interface ArenaSave {
  n: number;                                                   // questions answered so far
  fresh: number; boss25: number;                               // questions since the last review, and since the last boss
  soon: Record<string, { at: number; w: 'missed' | 'slip' | 'helped'; n: number; x: number }>; // comes back once n reaches `at`; x = tries in a row that weren't right at once
  skip: Record<string, number>; miss: Record<string, number>;  // question -> hidden until n; topic -> misses in a row
  base?: Record<string, { at: number; k: number }>; based?: number; // topic -> its basics come back once n reaches `at` (k = times so far); n of the last time that happened
  out?: number[];                                              // topics left out
  chain?: { i: number; len: number; all?: 1 };                 // only for "Review now"
  recent: string[]; focus: number[]; won: number; fought: number; chains: number; again?: 1; cur?: Turn; v?: number;
}
export const RULES = { gap: 2, calm: 4, old: 8, basics: .5, back: [18, 45, 110], backGap: 3, backMin: 4, missed: 5, slip: 6, helped: 14, missedLate: 4, slipLate: 4, helpedLate: 10, asked: 10, skip: 15, boss: 9, bossTime: 140, exFirst: .8, exThen: .55 };
export const fresh = (): ArenaSave => ({ n: 0, fresh: 0, boss25: 0, soon: {}, skip: {}, miss: {}, recent: [], focus: [], won: 0, fought: 0, chains: 0 });
const DAY = 864e5, midnight = (t: number) => { const d = new Date(t); d.setHours(0, 0, 0, 0); return d.getTime(); };

// ---------- the deck ----------
export const main = (q: Q) => q.g?.[0] ?? -1;
export const place = (d: Deck, q: Q) => d.tp?.[main(q)]?.c ?? q.c;           // the chapter of its main topic, also for the "Mixed" questions
export const pool = (d: Deck, focus: number[] = [], out: number[] = []) => d.q.filter(q => !q.d && !d.chapters[q.c].exam && (!focus.length || focus.includes(place(d, q))) && !out.includes(main(q)));
const mine = (d: Deck, a: ArenaSave) => pool(d, a.focus, a.out);
const stem = (id: string) => id.replace(/[a-z]\d*$/, '');
const card = (s: AppState, q: Q): CardState | undefined => s.ov?.[q.id];
/** How the last try went. Older saves have no `o`: a miss is due the moment it happened. */
export const lastTry = (c: CardState): Outcome => c.o || (c.due === c.last ? 'missed' : 'clean');
const whyOf = (c: CardState): Why => { const o = lastTry(c); return o === 'clean' ? 'right' : o === 'helped' && c.w ? 'slip' : o; };
const wrong = (w: Why) => w === 'missed' || w === 'slip';
/** Brings older saves up to date, once each. v2 (v1.27.1): wrong answers waited too long. v3 (v1.30.0): no more rounds, chains or boss rounds. */
export function upgrade(d: Deck, s: AppState, a: ArenaSave, now = Date.now()) {
  if ((a.v || 0) < 2) {
    for (const id in a.soon) { const x = a.soon[id]; if (x.w === 'helped') x.w = 'slip'; x.at = Math.min(x.at, x.n + RULES[x.w]); }
    for (const q of pool(d)) { const c = card(s, q); if (c && !a.soon[q.id] && c.o === 'helped' && c.due > now && now - c.last < 2 * DAY) a.soon[q.id] = { at: a.n, w: 'slip', n: -1, x: 1 }; }
  }
  if ((a.v || 0) < 3) {
    delete (a as unknown as { boss?: unknown }).boss; if (a.chain && !a.chain.all) a.chain = undefined; if (a.cur && !a.chain) { if (a.cur.kind === 'boss') a.cur = undefined; else delete a.cur.len; }
    a.boss25 = Math.min(a.boss25, RULES.boss - 1); a.base ||= {}; let j = 0; // basics you already know start coming back too, spread out
    for (const [t, l] of basicsOf(d)) if (l.some(q => { const c = card(s, q); return c && lastTry(c) === 'clean'; })) a.base[t] ||= { at: a.n + 8 + 5 * j++, k: 0 };
  }
  a.v = 3;
}
const size = (d: Deck, t: number) => pool(d).filter(q => main(q) === t).length;
/** The basics of each topic, by main topic. */
function basicsOf(d: Deck): Map<number, Q[]> { const m = new Map<number, Q[]>(); for (const q of pool(d)) if (q.b) m.set(main(q), [...(m.get(main(q)) || []), q]); return m; }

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
  for (const q of mine(d, a)) {
    if (last.includes(q.id) || (a.skip[q.id] ?? 0) > a.n) continue; const x = a.soon[q.id], c = card(s, q);
    if (x) { if (all || x.at <= a.n) out.push({ q, w: x.w, ago: x.n < 0 ? undefined : a.n - x.n, days: c && Math.round((midnight(now) - midnight(c.last)) / DAY), key: x.at }); continue; }
    if (c && c.due <= now) { const w = whyOf(c); if (all && w === 'right') continue; out.push({ q, w, days: Math.round((midnight(now) - midnight(c.last)) / DAY), key: c.due / 1e9 }); }
  }
  return out.sort((x, y) => x.key - y.key);
}
/** What the learner sees: how many wrong or half-right questions wait, and in how many questions the next one comes. */
export function status(d: Deck, s: AppState, a: ArenaSave, now = Date.now()): { n: number; next: number } {
  const by = new Map(mine(d, a).map(q => [q.id, q])), l = Object.entries(a.soon).filter(([id]) => by.has(id)).map(x => x[1]), old = [...by.values()].filter(q => { const c = card(s, q); return !!c && !a.soon[q.id] && c.due <= now && lastTry(c) !== 'clean'; }), n = l.length + old.length; if (!n) return { n, next: 0 };
  const bad = [...l.filter(x => wrong(x.w)).map(x => x.at - a.n), ...old.filter(q => wrong(whyOf(card(s, q)!))).map(() => 0)], soft = l.map(x => x.at - a.n).concat(old.map(() => 0));
  return { n, next: Math.max(1, Math.min(bad.length ? Math.max(RULES.gap - a.fresh, Math.min(...bad)) : 99, Math.max(RULES.calm - a.fresh, Math.min(...soft)))) };
}
/** Two reviews out of three are questions you got wrong (now and then one from an earlier day), the third a hinted one or an old right one in turn. */
function pick(w: Wait[], a: ArenaSave, by: Map<string, Q>): Wait {
  const slot = a.chains, bad = (x: Wait) => wrong(x.w), is = (o: Why) => (x: Wait) => x.w === o, prev = by.get(a.recent.at(-1) || ''), third = slot % 3 === 2 && w.filter(bad).length < 4;
  const order = third ? (slot % 2 ? [is('helped'), is('right'), bad] : [is('right'), is('helped'), bad]) : slot % 6 === 1 ? [(x: Wait) => bad(x) && !!x.days, bad, is('helped'), is('right')] : [bad, is('helped'), is('right')];
  for (const o of order) { const l = w.filter(o); if (l.length) return l.find(x => !prev || main(x.q) !== main(prev)) || l[0]; }
  return w[0];
}
/** The same idea with other numbers: an unseen part of the same exercise, or else an unseen question on the same main topic. */
export function twin(d: Deck, s: AppState, a: ArenaSave, q: Q): Q | undefined {
  const free = mine(d, a).filter(x => x !== q && !card(s, x) && !x.p === !q.p && (a.skip[x.id] ?? 0) <= a.n);
  return free.find(x => stem(x.id) === stem(q.id)) || (q.g ? free.filter(x => main(x) === main(q)).sort((x, y) => Math.abs(x.t - q.t) - Math.abs(y.t - q.t))[0] : undefined);
}

// ---------- the next question ----------
export function unseen(d: Deck, s: AppState, a: ArenaSave) { return mine(d, a).filter(q => !card(s, q)); }
export function next(d: Deck, s: AppState, a: ArenaSave, now = Date.now(), rnd = Math.random): Turn | null {
  const by = new Map(d.q.map(q => [q.id, q])), open = unseen(d, s, a), notSkipped = open.filter(q => (a.skip[q.id] ?? 0) <= a.n), news = notSkipped.length ? notSkipped : open, w = waiting(d, s, a, now, !!a.chain?.all);
  const review = (): Turn => {
    const x = pick(w, a, by), other = x.w === 'right' || (x.w === 'helped' && x.days && x.ago === undefined) ? twin(d, s, a, x.q) : undefined;
    return { id: (other || x.q).id, kind: 'review', ...(other ? { of: x.q.id } : {}), why: x.w, ago: x.ago, days: x.days, ...(a.chain ? { i: a.chain.i, len: a.chain.len } : {}) };
  };
  if (a.chain) { if (a.chain.i < a.chain.len && w.length) return review(); a.chain = undefined; }
  if (news.length) {
    const bad = w.filter(x => wrong(x.w)).length;
    if (w.length && a.fresh >= (bad > 5 ? 1 : bad ? RULES.gap : w.some(x => x.w === 'helped') ? RULES.calm : RULES.old)) return review();
    const unmet = topics(d, s).some(x => x.st === 'new' && x.all > 0 && !a.out?.includes(x.i) && (!a.focus.length || a.focus.includes(x.c)) && news.some(q => main(q) === x.i)), slow = unmet ? 2 : 1;
    if (a.boss25 >= RULES.boss * slow) { const b = boss(d, s, a, rnd); if (b) return { id: b.id, kind: 'boss' }; }
    const k = behind(d, a, news, by); if (k) return { id: choose(d, s, a, news.filter(q => kindOf(q) === k), by, rnd, true).id, kind: 'new' };
    if (a.n - (a.based ?? -99) >= RULES.backGap * (unmet ? 3 : 1)) { const b = back(d, s, a, now); if (b) return b; }
    return { id: choose(d, s, a, news, by, rnd).id, kind: 'new' };
  }
  if (w.length) return review();
  const last = a.recent.slice(-1), early = Object.entries(a.soon).filter(([id]) => by.has(id) && !last.includes(id) && mine(d, a).some(q => q.id === id)).sort((x, y) => x[1].at - y[1].at)[0];
  if (early) return { id: early[0], kind: 'review', why: early[1].w, ago: a.n - early[1].n };
  const b = back(d, s, a, now); if (b) return b;
  if (!a.again) return null;
  const old = mine(d, a).filter(q => !a.recent.includes(q.id)).sort((x, y) => (card(s, x)?.box ?? 0) - (card(s, y)?.box ?? 0) || (card(s, x)?.last ?? 0) - (card(s, y)?.last ?? 0))[0];
  return old ? { id: old.id, kind: 'again' } : null;
}
/** The kind that is furthest behind its share among the last 20 questions, if it is at least half a question behind. */
function behind(d: Deck, a: ArenaSave, news: Q[], by: Map<string, Q>): KindId | undefined {
  if (!d.mix) return; const l = a.recent.slice(-19).map(id => by.get(id)).filter(Boolean).map(q => kindOf(q!)), prev = l.at(-1); let best: KindId | undefined, top = .5;
  for (const [k, share] of Object.entries(d.mix) as [KindId, number][]) { const gap = share * (l.length + 1) - l.filter(x => x === k).length; if (k !== prev && gap >= top && news.some(q => kindOf(q) === k)) { top = gap; best = k; } }
  return best;
}
/** A topic whose basics are due again: one of them you haven't seen yet, or else the one you did longest ago. */
function back(d: Deck, s: AppState, a: ArenaSave, now: number): Turn | null {
  const ok = new Set(mine(d, a).map(q => q.id)), basics = basicsOf(d), prev = a.recent.slice(-3);
  for (const [t, x] of Object.entries(a.base || {}).filter(x => x[1].at <= a.n).sort((x, y) => x[1].at - y[1].at)) {
    const l = (basics.get(+t) || []).filter(q => ok.has(q.id) && !a.soon[q.id] && !prev.includes(q.id) && (a.skip[q.id] ?? 0) <= a.n), fresh = l.find(q => !card(s, q)); if (fresh) return { id: fresh.id, kind: 'new' };
    const q = l.sort((p, r) => card(s, p)!.last - card(s, r)!.last)[0]; if (!q) continue; const c = card(s, q)!, i = a.recent.lastIndexOf(q.id);
    return { id: q.id, kind: 'basic', why: whyOf(c), ago: i < 0 ? undefined : a.recent.length - i, days: Math.round((midnight(now) - midnight(c.last)) / DAY) };
  }
  return null;
}
/** A new question. Basics: nearly all at the start, every second one once half the topics are met, and topics you haven't met go first. Paced so that all basics, and with them every topic, are done by the halfway point. Harder ones only come from topics whose basics you have met. Never the same chapter or exercise twice in a row if it can be helped. */
function choose(d: Deck, s: AppState, a: ArenaSave, list: Q[], by: Map<string, Q>, rnd: () => number, any = false): Q {
  const t = topics(d, s), prev = a.recent.slice(-10).map(id => by.get(id)).filter(Boolean).reverse() as Q[], easy = list.filter(q => q.b), waits = new Set(easy.map(main)), hard = list.filter(q => !q.b && (t[main(q)]?.st !== 'new' || !waits.has(main(q))));
  const its = t.filter(x => (!a.focus.length || a.focus.includes(x.c)) && !a.out?.includes(x.i)), met = its.filter(x => x.st !== 'new').length / Math.max(its.length, 1), pl = mine(d, a), half = pl.length * .45 - pl.filter(q => card(s, q)).length, share = Math.max(RULES.basics + .4 * Math.max(0, 1 - met / .5), half > 0 ? Math.min(.95, easy.length / half) : easy.length ? .9 : 0);
  let from = any ? list : easy.length && (!hard.length || rnd() < share) ? easy : hard.length ? hard : list;
  if (d.ex && !any) { // topics on the final first, then about every second new question
    const on = (q: Q) => d.ex!.includes(main(q)), yes = from.filter(on), no = from.filter(q => !on(q)), first = d.ex.some(i => t[i]?.st === 'new' && list.some(q => main(q) === i));
    if (yes.length && no.length) from = rnd() < (first ? RULES.exFirst : RULES.exThen) ? yes : no;
  }
  const part: Record<number, [number, number]> = {}; for (const q of mine(d, a)) { const p = part[place(d, q)] ||= [0, 0]; p[1]++; if (card(s, q)) p[0]++; }
  let best = from[0], top = -1e9;
  for (const q of from) {
    const c = place(d, q), m = main(q), st = t[m]?.st, p = part[c]; let v = rnd() * .35 + (q.p ? .15 : 0) + 2 * (1 - p[0] / p[1]) + (t[m] ? 1.6 * (1 - t[m].tried / t[m].all) : 0) + (st === 'new' ? 5 : st === 'weak' ? 1.4 : st === 'started' ? 1 : 0) - .7 * prev.filter(x => main(x) === m).length;
    if (prev[0] && place(d, prev[0]) === c) v -= .9; if (prev[1] && place(d, prev[1]) === c) v -= .4; if (prev.some(x => stem(x.id) === stem(q.id))) v -= 1.2; if (prev.slice(0, 3).some(x => main(x) === m)) v -= 1.5;
    if (v > top) { top = v; best = q; }
  }
  return best;
}
/** A longer question on a topic you have met, a new one if possible. */
function boss(d: Deck, s: AppState, a: ArenaSave, rnd: () => number): Q | undefined {
  const t = topics(d, s), hard = mine(d, a).filter(q => q.p && !q.m && !q.b && !a.recent.includes(q.id) && !a.soon[q.id] && (a.skip[q.id] ?? 0) <= a.n && (q.t >= RULES.bossTime || (q.g?.length ?? 0) > 2) && (t[main(q)]?.st ?? 'started') !== 'new');
  const rank = (q: Q) => (card(s, q) ? 0 : 3) + (t[main(q)]?.st === 'passed' ? 1 : 0) + Math.min(2.4, q.t / 100) + (q.g?.length ?? 1) * .3 + rnd();
  return hard.map(q => [rank(q), q] as const).sort((x, y) => y[0] - x[0])[0]?.[1];
}

// ---------- after an answer ----------
/** Call after record(), which has already planned the question's next date. */
export function settle(d: Deck, s: AppState, a: ArenaSave, turn: Turn, o: Outcome, now = Date.now(), slip = false) {
  const q = d.q.find(x => x.id === turn.id)!, more = unseen(d, s, a).length > 0, was = a.soon[q.id], tomorrow = midnight(now) + DAY + 12 * 36e5;
  a.n++; a.cur = undefined; a.recent = [...a.recent, q.id].slice(-30); delete a.skip[q.id];
  const w = o === 'helped' && slip ? 'slip' : o, x = (was?.x || 0) + 1;
  if (w === 'missed' || w === 'slip' || (w === 'helped' && x < 4)) a.soon[q.id] = { at: a.n + RULES[more ? w : `${w}Late` as const], w, n: a.n, x };
  else { delete a.soon[q.id]; const c = s.ov?.[q.id]; if (was && c && c.due > tomorrow) c.due = midnight(tomorrow); } // put right today: once more tomorrow
  if (turn.of) { // the original gets the credit of its twin; a miss moves to the twin
    delete a.soon[turn.of]; const c = s.ov?.[turn.of], t = s.ov?.[q.id];
    if (c && t) { c.last = now; c.reps++; if (o === 'clean') { c.box = Math.min(6, c.box + 1); c.due = Math.max(t.due, midnight(now) + [1, 1, 3, 7, 14, 30, 60][c.box] * DAY); c.o = 'clean'; } else c.due = midnight(now) + DAY; }
  }
  const m = String(main(q)); if (o === 'missed') a.miss[m] = (a.miss[m] || 0) + 1; else if (o === 'clean') delete a.miss[m];
  if (turn.kind === 'boss') { a.boss25 = 0; a.fought++; if (o === 'clean') a.won++; } else a.boss25++;
  if (turn.kind === 'review') { a.fresh = 0; a.chains++; if (a.chain) a.chain.i++; } else a.fresh++;
  if (q.b) { // its basics come back later in the run
    a.base ||= {}; const b = a.base[m], most = size(d, main(q)) >= RULES.backMin ? RULES.back.length : 1, again = turn.kind === 'basic' || (!!b && b.at <= a.n), k = (b?.k ?? 0) + (again && o === 'clean' ? 1 : 0); if (again) a.based = a.n;
    if (k >= most) a.base[m] = { at: 1e9, k }; else if (!b || again) a.base[m] = { at: a.n + RULES.back[k], k };
  }
}
export function skip(a: ArenaSave, turn: Turn, m: number) {
  a.cur = undefined; a.skip[turn.id] = a.n + RULES.skip; if (turn.of) a.skip[turn.of] = a.n + RULES.skip; if (a.soon[turn.id]) a.soon[turn.id].at = a.n + RULES.skip;
  if (turn.kind === 'review') { a.fresh = 0; if (a.chain) a.chain.i++; } if (turn.kind === 'boss') a.boss25 = 0; const b = a.base?.[String(m)]; if (turn.kind === 'basic' && b) b.at = a.n + RULES.skip;
}
/** Leaves a topic out of the run, or brings it back. What you answered stays. */
export function leave(d: Deck, a: ArenaSave, topic: number, out = true) {
  a.out = [...(a.out || []).filter(x => x !== topic), ...(out ? [topic] : [])]; const q = a.cur && d.q.find(x => x.id === a.cur!.id); if (out && q && main(q) === topic) a.cur = undefined;
}
/** "Review now": up to 10 waiting questions in a row, wrong ones first, whatever the pace says. */
export function reviewNow(d: Deck, s: AppState, a: ArenaSave) { const n = status(d, s, a).n; if (!n) return; a.cur = undefined; a.chain = { i: 0, len: Math.min(RULES.asked, n), all: 1 }; }
export function setFocus(a: ArenaSave, focus: number[]) { a.focus = focus; a.cur = a.chain = undefined; a.again = undefined; }
