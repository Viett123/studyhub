/** The teaching plan: turns the lesson content that already exists into a class, a drill queue and a study session. */
import type { AppState, Course, Item, Mcq, Micro, Topic, TopicState } from './types';
import { bodyText, cardsFor, mastery, plain, shuffle, tkey, type Card } from './learn';
import { build, type Q } from '../components/Checkpoint';
import { levelOf } from '../components/Exercise';
import { videosOf } from '../components/MicroVideos';

export type Status = 'none' | 'miss' | 'help' | 'alone';
/** Never tried, missed, solved with help, or solved alone. Only the last one counts for the exam. */
export function exStatus(ts: TopicState | undefined, i: number): Status {
  const g = ts?.ex?.[String(i)]; if (g == null) return 'none';
  return g === 0 ? 'miss' : g < 1 || ts?.helped?.[String(i)] ? 'help' : 'alone';
}
export interface Ref { t: Topic; i: number; st: Status; lv: number }
export function allExercises(s: AppState, c: Course): Ref[] {
  return c.topics.flatMap(t => (t.exercises || []).map((e, i) => ({ t, i, st: exStatus(s.topics[tkey(c.id, t.id)], i), lv: levelOf(e) })));
}
/** What to practise next: misses, then "with help", then untried ones in course order. Never two in a row from one lesson if it can be avoided. */
export function drillQueue(s: AppState, c: Course, only?: Status): Ref[] {
  const rank = (r: Ref) => r.st === 'miss' ? 0 : r.st === 'help' ? 1 : 2;
  const xs = allExercises(s, c).filter(r => r.st !== 'alone' && (!only || r.st === only)); const out: Ref[] = [];
  for (const k of [0, 1, 2]) {
    const by = new Map<string, Ref[]>(); for (const r of xs.filter(r => rank(r) === k).sort((a, b) => a.lv - b.lv)) by.set(r.t.id, [...(by.get(r.t.id) || []), r]);
    while (by.size) for (const [id, l] of [...by]) { out.push(l.shift()!); if (!l.length) by.delete(id); }
  }
  return out;
}
export const mcqStatus = (s: AppState, c: string, q: Mcq): 'none' | 'shaky' | 'right' => { const r = s.mcq[c + ':' + q.id]; return !r?.n ? 'none' : r.ok / r.n >= .67 ? 'right' : 'shaky'; };
/** You said "sure" and were wrong, and have not got it right since. */
export function sureButWrong(s: AppState, course: string) {
  const last = new Map<string, NonNullable<AppState['conf']>[0]>(); for (const x of s.conf || []) if (x.course === course) last.set(x.id, x);
  const wrong = (s.conf || []).filter(x => x.course === course && !x.ok && x.c === 2); const seen = new Set<string>();
  return wrong.reverse().filter(x => !last.get(x.id)!.ok && !seen.has(x.id) && seen.add(x.id));
}

/** The next class: the first one not taken yet AFTER the class finished last. Progress is not shared between devices, so whoever continues at S2 on another device goes on with S3 and is not sent back to the start.
 *  Nothing finished yet: the first lesson. End of the course reached: the first one that was left out, then the first one that is not solid yet.
 *  A lesson counts as taken after its class, or when it was studied on the lesson page (mastery 3). */
export function nextLesson(s: AppState, c: Course): Topic | undefined {
  const m = (t: Topic) => mastery(s, c.id, t, cardsFor(c.id, t)), at = (t: Topic) => s.topics[tkey(c.id, t.id)]?.classAt || 0, ts = c.topics.filter(t => !t.tutorial);
  const last = ts.reduce((a, t, i) => at(t) > (a < 0 ? 0 : at(ts[a])) ? i : a, -1), open = (t: Topic) => !at(t) && m(t) < 3;
  return ts.slice(last + 1).find(open) || ts.find(open) || ts.find(t => m(t) < 4);
}

// ---------- a class ----------
export type Phase = 'warm' | 'learn' | 'together' | 'alone' | 'exit';
export type Step = { id: string; ph: Phase; stage?: string } & (
  | { k: 'recall' | 'exit'; qs: Q[] } | { k: 'goal' } | { k: 'watch'; v: Micro } | { k: 'idea' } | { k: 'teach'; items: Item[]; q?: Q; n: number; of: number } | { k: 'see' } | { k: 'example' }
  | { k: 'together'; ex: number } | { k: 'alone'; pool: number[] } | { k: 'mcq'; qs: Mcq[] } | { k: 'trap' } | { k: 'done' });

const STOP = new Set('the and for with that this from are was you your can not then than into one two each what how why when which used use have has its'.split(' '));
const words = (x: string) => new Set((plain(x).toLowerCase().match(/[\p{L}\d]{3,}/gu) || []).filter((w: string) => !STOP.has(w)));

/** The explanation in bites: a new one at every heading, and before a paragraph once a bite is long. */
export function bites(items: Item[] = []): Item[][] {
  const out: Item[][] = []; let cur: Item[] = [], len = 0;
  const push = () => { if (cur.length) out.push(cur); cur = []; len = 0; };
  for (const it of items) {
    const head = it && typeof it === 'object' && it.h, n = bodyText([it]).length;
    if (cur.length && (head || (typeof it === 'string' && len > 700))) push();
    cur.push(it); len += n;
  }
  push();
  // a heading on its own, or a scrap at the end, belongs to its neighbour
  return out.reduce<Item[][]>((a, b) => { const last = a[a.length - 1]; if (last && (last.length === 1 && typeof last[0] === 'object' && last[0].h || bodyText(b).length < 90)) last.push(...b); else a.push(b); return a; }, []);
}
/** The mistakes to warn about: the written list, otherwise the traps from the lesson's videos (those of a walkthrough only make sense next to its exercise). */
export function trapsFor(t: Topic): string[] {
  return t.mistakes?.length ? t.mistakes : (t.videos || []).map(v => v.trap).filter((x): x is string => !!x);
}
export function solvable(t: Topic, i: number) {
  const e = t.exercises![i]; const a = Array.isArray(e.a) ? e.a : [e.a];
  return e.walk?.steps?.length ? e.walk.steps.map(x => ({ t: x.t, b: x.b })) : a.map((b, j) => ({ t: `Step ${j + 1}`, b }));
}

export function planClass(s: AppState, c: Course, t: Topic): Step[] {
  const out: Step[] = [], ts = s.topics[tkey(c.id, t.id)];
  // 1. warm up: only things already taught, from the lessons this one builds on
  const at = c.topics.indexOf(t), back = [...new Set([...(c.prereq[t.id] || []), ...c.topics.slice(Math.max(0, at - 3), at).reverse().map(x => x.id)])]
    .map(id => c.topics.find(x => x.id === id)).filter((x): x is Topic => !!x && !x.tutorial && !!s.topics[tkey(c.id, x.id)]?.opened);
  const old = back.flatMap(x => build(cardsFor(c.id, x), 12).sort((a, b) => (s.cards[a.card.id]?.box ?? 0) - (s.cards[b.card.id]?.box ?? 0)).slice(0, 2)).slice(0, 3);
  if (old.length) out.push({ id: 'recall', ph: 'warm', k: 'recall', qs: old });
  out.push({ id: 'goal', ph: 'warm', k: 'goal', stage: 'goals' });
  // 2. learn: watch, the idea, then the explanation in bites with a question after each
  for (const v of videosOf(t)) out.push({ id: 'watch:' + v.id, ph: 'learn', k: 'watch', v, stage: 'watch' });
  if (t.nutshell) out.push({ id: 'idea', ph: 'learn', k: 'idea', stage: 'intuition' });
  const quiz = build(cardsFor(c.id, t), 40), used = new Set<Q>(), bs = bites(t.explain);
  bs.forEach((items, j) => {
    const w = words(bodyText(items)); let best: Q | undefined, top = 0;
    for (const q of quiz) { if (used.has(q)) continue; const qw = words(q.card.front + ' ' + q.answer); let hit = 0; qw.forEach(x => { if (w.has(x)) hit++; }); const sc = hit / Math.sqrt(qw.size + 1); if (sc > top) { top = sc; best = q; } }
    if (best && top >= .9) used.add(best); else best = undefined;
    out.push({ id: 'teach:' + j, ph: 'learn', k: 'teach', items, q: best, n: j + 1, of: bs.length, stage: 'formal' });
  });
  if (t.visual?.length) out.push({ id: 'see', ph: 'learn', k: 'see', stage: 'visual' });
  // 3. a full example, then one that is half done, then alone
  if (t.example?.length) out.push({ id: 'example', ph: 'together', k: 'example', stage: 'examples' });
  const order = (t.exercises || []).map((e, i) => ({ i, lv: levelOf(e), st: exStatus(ts, i), n: solvable(t, i).length })).sort((a, b) => +(a.st === 'alone') - +(b.st === 'alone') || a.lv - b.lv || a.i - b.i);
  const half = order.find(x => x.n >= 3) || order.find(x => x.n === 2);
  if (half && order.length > 1) out.push({ id: 'together', ph: 'together', k: 'together', ex: half.i });
  if (trapsFor(t).length) out.push({ id: 'trap', ph: 'together', k: 'trap', stage: 'mistakes' });
  const pool = order.filter(x => x !== half || order.length === 1).map(x => x.i);
  if (pool.length) out.push({ id: 'alone', ph: 'alone', k: 'alone', pool, stage: 'check' });
  const mq = shuffle(c.mcq.filter(q => q.topic === t.id)).sort((a, b) => (s.mcq[c.id + ':' + a.id]?.n || 0) - (s.mcq[c.id + ':' + b.id]?.n || 0)).slice(0, 4);
  if (mq.length) out.push({ id: 'mcq', ph: 'alone', k: 'mcq', qs: mq, stage: 'exam' });
  const left = quiz.filter(q => !used.has(q)), exit = [...left, ...used].slice(0, 3);
  if (exit.length) out.push({ id: 'exit', ph: 'exit', k: 'exit', qs: shuffle(exit), stage: 'cards' });
  out.push({ id: 'done', ph: 'exit', k: 'done', stage: 'summary' });
  return out;
}

// ---------- a study session: old things first, mixed across lessons ----------
export function planSession(s: AppState, c: Course) {
  const open = shuffle(c.topics.filter(t => !t.tutorial && s.topics[tkey(c.id, t.id)]?.opened)), now = Date.now(), wrong = new Set(sureButWrong(s, c.id).map(x => x.id));
  const score = (k: Card) => { const x = s.cards[k.id]; return wrong.has(k.id) ? 0 : !x ? 3 : x.due <= now ? 1 + x.box / 10 : 9; };
  const per = open.map(t => build(cardsFor(c.id, t), 20).filter(q => score(q.card) < 9).sort((a, b) => score(a.card) - score(b.card)));
  const qs: Q[] = []; for (let r = 0; qs.length < 6 && r < 6; r++) for (const l of per.slice().sort((a, b) => (a[r] ? score(a[r].card) : 9) - (b[r] ? score(b[r].card) : 9))) if (l[r] && qs.length < 6) qs.push(l[r]);
  const ids = new Set(open.map(t => t.id)), q = drillQueue(s, c).filter(r => ids.has(r.t.id)), ex: Ref[] = [];
  for (const want of [(r: Ref) => r.st === 'miss' || r.st === 'help', (r: Ref) => r.st === 'none', () => true]) { const r = q.find(r => want(r) && !ex.some(x => x.t === r.t && x.i === r.i) && (ex.length === 0 || ex[0].t !== r.t || q.every(z => z.t === r.t))); if (r && ex.length < 2) ex.push(r); }
  const mcq = shuffle(c.mcq.filter(m => ids.has(m.topic) && mcqStatus(s, c.id, m) !== 'right')).sort((a, b) => +(mcqStatus(s, c.id, a) === 'none') - +(mcqStatus(s, c.id, b) === 'none')).slice(0, 4);
  return { qs, ex, mcq };
}
