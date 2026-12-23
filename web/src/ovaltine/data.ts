import { useEffect, useState } from 'react';
import type { AppState, CardState } from '../lib/types';
import { schedule, today, DAY, shuffle } from '../lib/learn';
import { getState, update } from '../lib/store';
import type { Part } from './check.ts';

export interface Q { id: string; c: number; q: string; a: string; e: string[]; h?: number; p?: Part[]; m?: 1; k?: number[]; s?: string; t: number; d?: string }
export interface Deck { course: string; chapters: { name: string; exam?: 1; n: number }[]; skills: string[]; q: Q[] }
export const COURSES = { algebra: { name: 'Algebra', mono: 'Σ', hue: 'violet' }, calc: { name: 'Calculus', mono: '∫', hue: 'teal' } } as const;
export type CourseId = keyof typeof COURSES;
export const isCourse = (x?: string): x is CourseId => x === 'algebra' || x === 'calc';

const cache: Record<string, Promise<Deck>> = {};
export const loadDeck = (c: CourseId) => cache[c] ||= fetch(`content/ovaltine/${c}.json`).then(r => { if (!r.ok) throw new Error('missing'); return r.json(); }).catch(e => { delete cache[c]; throw e; });
export function useDeck(c: CourseId) {
  const [d, set] = useState<Deck | null>(null), [err, setErr] = useState(false);
  useEffect(() => { let on = true; set(null); setErr(false); loadDeck(c).then(x => on && set(x)).catch(() => on && setErr(true)); return () => { on = false; }; }, [c]);
  return { deck: d, err };
}

// ---------- progress ----------
export const key = (q: Q) => q.d || q.id;
export const stateOf = (s: AppState, q: Q): CardState | undefined => s.ov?.[key(q)];
export const isSolid = (c?: CardState) => !!c && c.box >= 3;
export const due = (c?: CardState) => !!c && c.due <= Date.now();
/** clean = right without help; helped = right after a hint, a miss or a partly right self-check; missed = not yet */
export type Outcome = 'clean' | 'helped' | 'missed';

export function record(course: CourseId, q: Q, o: Outcome, exam?: string) {
  update(s => {
    s.ov ||= {}; const n = schedule(s.ov[key(q)], o === 'clean' ? 'good' : o === 'helped' ? 'hard' : 'again');
    // never plan the next review for after the exam
    if (exam && o !== 'missed') { const [y, m, d] = exam.split('-').map(Number), last = new Date(y, m - 1, d).getTime() - DAY; if (last > today() && n.due > last) n.due = last; }
    s.ov[key(q)] = n; s.log.push({ at: Date.now(), course, kind: 'ov', ok: o === 'clean' ? 1 : o === 'helped' ? .5 : 0 });
  });
}
export const answeredToday = (s: AppState, course?: CourseId) => { const t = today(); let n = 0; for (let i = s.log.length - 1; i >= 0 && s.log[i].at >= t; i--) if (s.log[i].kind === 'ov' && (!course || s.log[i].course === course)) n++; return n; };
export const GOAL = 20;

export function dispute(q: Q, course: CourseId, given: string) { update(s => { s.ovFlags = [...(s.ovFlags || []).filter(f => f.id !== q.id), { id: q.id, course, given, at: Date.now() }].slice(-200); }); }
export const undispute = (id: string) => update(s => { s.ovFlags = (s.ovFlags || []).filter(f => f.id !== id); });

// ---------- what to practise ----------
const fill = (list: Q[], sec: number, out: Q[] = []) => { let t = out.reduce((a, q) => a + q.t, 0); const has = new Set(out.map(key)); for (const q of list) { if (t >= sec) break; if (has.has(key(q))) continue; has.add(key(q)); out.push(q); t += q.t; } return out; };
/** Reviews first (weakest first, at most 70% of the time), then new questions taken in turn from every chapter. */
export function mix(d: Deck, minutes: number): Q[] {
  const s = getState(), sec = minutes * 60;
  const dues = d.q.filter(q => !q.d && due(stateOf(s, q))).sort((a, b) => { const x = stateOf(s, a)!, y = stateOf(s, b)!; return x.box - y.box || x.due - y.due; });
  const out = fill(dues, sec * .7), rows = d.chapters.map((c, i) => c.exam ? [] : d.q.filter(q => q.c === i && !q.d && !stateOf(s, q))), fresh: Q[] = [];
  for (let i = 0; rows.some(r => i < r.length); i++) for (const r of shuffle(rows)) if (r[i]) fresh.push(r[i]);
  fill(fresh, sec, out); fill(dues, sec, out); if (!out.length) fill(shuffle(d.q.filter(q => !d.chapters[q.c].exam)), sec, out);
  return shuffle(out);
}
/** One chapter: due and new questions in the deck's order; everything again once it is all done. */
export function chapter(d: Deck, c: number): Q[] { const s = getState(), all = d.q.filter(q => q.c === c); const open = all.filter(q => { const x = stateOf(s, q); return !x || due(x); }); return open.length ? open : all; }
