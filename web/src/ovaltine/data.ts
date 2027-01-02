import { useEffect, useState } from 'react';
import type { AppState, CardState } from '../lib/types';
import { schedule, today, DAY, shuffle } from '../lib/learn';
import { getState, update } from '../lib/store';
import type { Part } from './check.ts';

export interface Q { id: string; c: number; q: string; a: string; e: string[]; h?: number; p?: Part[]; m?: 1; k?: number[]; s?: string; t: number; d?: string; g?: number[]; r?: number; b?: 1; /** written answer: one line per mark */ w?: string[]; /** places on the cheat sheet: page, title, position, group, tip */ cs?: [number, string, string, string, string?][]; /** what the cheat sheet does not have */ csx?: string; /** exam papers: heading of the part this question belongs to */ pt?: string; /** video id, if not the topic's */ v?: string; /** the articles it is about: keys in Deck.laws */ law?: string[] }
export interface Deck { course: string; chapters: { name: string; exam?: 1; n: number; /** minutes, if not the deck's */ min?: number }[]; skills: string[]; q: Q[]; tp?: { n: string; c: number; v?: string; l?: string; /** how to start, for "I'm stuck" */ h?: string; /** the whole group of articles */ law?: string[] }[]; /** law texts: citation, name, text */ laws?: Record<string, [string, string, string]>; /** minutes for a practice paper */ min?: number; /** topics the lecturer listed for the final */ ex?: number[]; /** Arena: share of new questions that each of these kinds should have */ mix?: Partial<Record<KindId, number>> }
export const COURSES = { algebra: { name: 'Algebra', mono: 'Σ', hue: 'violet' }, calc: { name: 'Calculus', mono: '∫', hue: 'teal' }, ics: { name: 'Intro CS', mono: 'CS', hue: 'amber' }, law: { name: 'Law', mono: '§', hue: 'rose' } } as const;
export type CourseId = keyof typeof COURSES;
export const isCourse = (x?: string): x is CourseId => !!x && x in COURSES;

const cache: Record<string, Promise<Deck>> = {};
export const loadDeck = (c: CourseId) => cache[c] ||= fetch(`content/ovaltine/${c}.json`).then(r => { if (!r.ok) throw new Error('missing'); return r.json(); }).catch(e => { delete cache[c]; throw e; });
export function useDeck(c: CourseId) {
  const [d, set] = useState<Deck | null>(null), [err, setErr] = useState(false);
  useEffect(() => { let on = true; set(null); setErr(false); loadDeck(c).then(x => { if (!on) return; renew(c, x); set(x); }).catch(() => on && setErr(true)); return () => { on = false; }; }, [c]);
  return { deck: d, err };
}

// ---------- progress ----------
/** Some questions were completed later and ask more now (r = their revision). What was saved for the older, shorter version is dropped, for those questions only. */
function renew(course: CourseId, d: Deck) {
  const old = (s: AppState) => d.q.filter(q => q.r && !q.d && s.ov?.[q.id] && (s.ov[q.id].r || 0) < q.r).map(q => q.id);
  if (!old(getState()).length) return;
  update(s => { const a = s.arena?.[course]; for (const id of old(s)) { delete s.ov![id]; if (a) { delete a.soon[id]; delete a.skip[id]; if (a.cur && (a.cur.id === id || a.cur.of === id) && a.cur.kind === 'review') a.cur = undefined; } } });
}
export const key = (q: Q) => q.d || q.id;
export const stateOf = (s: AppState, q: Q): CardState | undefined => s.ov?.[key(q)];
export const isSolid = (c?: CardState) => !!c && c.box >= 3;
export const due = (c?: CardState) => !!c && c.due <= Date.now();
/** clean = right without help; helped = right after a hint, a miss or a partly right self-check; missed = not yet */
export type Outcome = 'clean' | 'helped' | 'missed';

export function record(course: CourseId, q: Q, o: Outcome, exam?: string, slip = false) {
  update(s => {
    s.ov ||= {}; const n = schedule(s.ov[key(q)], o === 'clean' ? 'good' : o === 'helped' ? 'hard' : 'again');
    // never plan the next review for after the exam
    if (exam && o !== 'missed') { const [y, m, d] = exam.split('-').map(Number), last = new Date(y, m - 1, d).getTime() - DAY; if (last > today() && n.due > last) n.due = last; }
    n.o = o; if (q.r) n.r = q.r; delete n.w; if (slip && o === 'helped') { n.w = 1; n.box = 1; n.lapses++; n.due = Date.now(); } // wrong first, then right: it waits like a miss until it is right at once
    s.ov[key(q)] = n; s.log.push({ at: Date.now(), course, kind: 'ov', ok: o === 'clean' ? 1 : o === 'helped' ? .5 : 0 });
  });
}
export const answeredToday = (s: AppState, course?: CourseId) => { const t = today(); let n = 0; for (let i = s.log.length - 1; i >= 0 && s.log[i].at >= t; i--) if (s.log[i].kind === 'ov' && (!course || s.log[i].course === course)) n++; return n; };
export const GOAL = 20;

export function dispute(q: Q, course: CourseId, given: string) { update(s => { s.ovFlags = [...(s.ovFlags || []).filter(f => f.id !== q.id), { id: q.id, course, given, at: Date.now() }].slice(-200); }); }
export const undispute = (id: string) => update(s => { s.ovFlags = (s.ovFlags || []).filter(f => f.id !== id); });

// ---------- what to practise ----------
const fill = (list: Q[], sec: number, out: Q[] = []) => { let t = out.reduce((a, q) => a + q.t, 0); const has = new Set(out.map(key)); for (const q of list) { if (t >= sec) break; if (has.has(key(q))) continue; has.add(key(q)); out.push(q); t += q.t; } return out; };
/** One chapter: due and new questions in the deck's order; everything again once it is all done. */
export function chapter(d: Deck, c: number): Q[] { const s = getState(), all = d.q.filter(q => q.c === c); const open = all.filter(q => { const x = stateOf(s, q); return !x || due(x); }); return open.length ? open : all; }

// ---------- mistakes, topics, similar questions ----------
/** Missed and not yet put right. One right answer takes it off the list (the normal review still follows). */
export const isMistake = (c?: CardState) => !!c && c.lapses > 0 && c.box <= 1 && due(c);
export function mistakes(d: Deck, s = getState()): Q[] { return d.q.filter(q => !q.d && isMistake(stateOf(s, q))).sort((a, b) => stateOf(s, b)!.last - stateOf(s, a)!.last); }
export interface Weak { k: number; name: string; miss: number; tries: number }
/** Topics where at least a quarter of the tries went wrong, worst first. */
export function weakTopics(d: Deck, s: AppState): Weak[] {
  const m = new Map<number, Weak & { seen: number }>();
  for (const q of d.q) { const c = !q.d && stateOf(s, q); if (!c) continue; for (const k of q.k || []) { const w = m.get(k) || { k, name: d.skills[k], miss: 0, tries: 0, seen: 0 }; w.seen++; w.miss += c.lapses; w.tries += c.reps; m.set(k, w); } }
  return [...m.values()].filter(w => w.seen > 1 && w.miss > 1 && w.miss / w.tries >= .25).sort((a, b) => b.miss / b.tries - a.miss / a.tries || b.miss - a.miss).slice(0, 5);
}
/** One topic: open questions first, about ten minutes' worth. Past-paper questions stay unseen. */
export function topic(d: Deck, k: number, tile = false): Q[] { const s = getState(), all = d.q.filter(q => !q.d && !d.chapters[q.c].exam && (tile ? q.g : q.k)?.includes(k)), open = all.filter(q => { const x = stateOf(s, q); return !x || due(x); }); return fill(shuffle(open.length ? open : all), 600); }
// ---------- kinds of questions (Intro CS, Law) ----------
export const KINDS = { mcq: 'Multiple choice', tf: 'True or false', multi: 'Multiple select', fill: 'Fill in the blank', match: 'Nối từ and ordering', play: 'Circuits, bits and tables', short: 'Short and written answers' } as const;
export type KindId = keyof typeof KINDS;
export function kindOf(q: Q): KindId { const s = q.p?.[0].s; if (!s) return 'short'; return s.t === 'pick' ? s.o[0] === 'True' && s.o.length === 2 ? 'tf' : 'mcq' : s.t === 'many' ? 'multi' : s.t === 'match' || s.t === 'ord' ? 'match' : ['bits', 'tt', 'circ', 'wave', 'mat'].includes(s.t) ? 'play' : 'fill'; }
/** One kind of question from every chapter: open ones first, about 15 at a time. */
/** The multiple-choice set "Final Exam Prep" (ids fp-). */
export const isPrep = (q: Q) => q.id.startsWith('fp-');
export function prep(d: Deck): Q[] { const s = getState(), all = d.q.filter(isPrep), open = all.filter(q => { const x = stateOf(s, q); return !x || due(x); }); return shuffle(open.length ? open : all).slice(0, 15); }
export function ofKind(d: Deck, k: string): Q[] { const s = getState(), all = d.q.filter(q => !q.d && !d.chapters[q.c].exam && kindOf(q) === k), open = all.filter(q => { const x = stateOf(s, q); return !x || due(x); }); return shuffle(open.length ? open : all).slice(0, 15); }
/** Another question on the same idea: the same exercise with other numbers, then the same main topic, then its neighbour in the deck. */
export function similar(d: Deck, q: Q, skip: string[]): Q | undefined {
  const s = getState(), no = new Set(skip), stem = (x: string) => x.replace(/[a-z]$/, ''), at = d.q.indexOf(q); let best: Q | undefined, top = -1e9;
  d.q.forEach((x, i) => {
    if (x === q || x.d || d.chapters[x.c].exam || no.has(x.id) || !x.p !== !q.p) return;
    const same = (x.k || []).filter(k => q.k?.includes(k)).length, kin = stem(x.id) === stem(q.id);
    if (q.k ? !same : x.c !== q.c || (!kin && Math.abs(i - at) > 12)) return; // must share a topic, or sit right next to it where topics are missing
    const v = (kin ? 6 : 0) + (q.g && x.g?.[0] === q.g[0] ? 12 : 0) + (x.c === q.c ? 5 : 0) + same * 2 + (q.k && x.k?.[0] === q.k[0] ? 2 : 0) - (x.k ? (x.k.length - same) * .5 : 0) - (stateOf(s, x) ? 3 : 0) - Math.min(1, Math.abs(i - at) / 100);
    if (v > top) { top = v; best = x; }
  });
  return best;
}
/** Sprint: quick questions with one blank. */
export const quick = (d: Deck) => { const s = getState(); return shuffle(d.q.filter(q => !q.d && !q.m && q.p?.length === 1 && q.t <= 90 && !/<img/.test(q.q) && !d.chapters[q.c].exam && !['mat', 'none', 'txt', 'match', 'ord', 'tt', 'circ', 'wave'].includes(q.p[0].s.t))).sort((a, b) => +!!stateOf(s, a) - +!!stateOf(s, b)); };
