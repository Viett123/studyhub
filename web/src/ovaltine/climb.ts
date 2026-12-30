/** Climb: one topic from a solved example to exam level. This file decides the levels and the next question; Climb.tsx draws it.
 *  1. Example: a solved question, step by step.  2. Easy: the basics of the topic.  3. Medium.  4. Exam level: the ones that take the most work.
 *  Two different questions right on your own take you up. Two misses on a level take you one down (from Easy: to another example). Mock test questions never come up. */
import type { AppState } from '../lib/types';
import { stateOf, type Deck, type Outcome, type Q } from './data.ts';

export interface ClimbSave { lv: number; ok: number; bad: number; used: string[]; at: number; ex?: string; done?: 1 }
export const LEVELS = ['Example', 'Easy', 'Medium', 'Exam level'] as const, NEED = 2, LEAST = 5;
export const freshClimb = (): ClimbSave => ({ lv: 0, ok: 0, bad: 0, used: [], at: Date.now() });

const mine = (d: Deck, t: number) => d.q.filter(q => !q.d && !d.chapters[q.c].exam && q.g?.[0] === t);
const told = (q: Q) => q.e.slice(q.h || 0).join('').replace(/<[^>]+>/g, '').length;
/** How much work a question is: time, number of steps and of answers, length of the solution, topics it mixes. */
const weight = (q: Q) => q.t + 20 * (q.e.length - 1) + 25 * Math.max(0, (q.p?.length || 1) - 1) + 25 * ((q.g?.length || 1) - 1) + told(q) / 12;
/** The questions of each level: [examples, easy, medium, exam level]. */
export function levels(d: Deck, t: number): Q[][] {
  const all = mine(d, t), checked = all.filter(q => q.p), l = checked.length >= 8 ? checked : all, easy = l.filter(q => q.b), rest = l.filter(q => !q.b).sort((x, y) => weight(x) - weight(y));
  if (easy.length < 3) easy.push(...rest.splice(0, Math.min(3 - easy.length, Math.max(0, rest.length - 2)))); // small topics: the shortest ones count as easy
  easy.sort((x, y) => weight(x) - weight(y));
  const top = rest.splice(Math.min(Math.ceil(rest.length * .6), Math.max(1, rest.length - 1)));
  const show = [...easy].sort((x, y) => told(y) - told(x)).concat(rest); // the best explained easy one is the example
  return [show, easy, rest, top];
}
export const canClimb = (d: Deck, t: number) => d.course !== 'ics' && mine(d, t).length >= LEAST;
export const need = (l: Q[][], c: ClimbSave) => Math.max(1, Math.min(NEED, l[c.lv].filter(q => q.id !== c.ex).length));

/** The example for the first level, and a second one after two misses on Easy. */
export const example = (l: Q[][], c: ClimbSave): Q | undefined => l[0].find(q => q.id === c.ex) || l[0].find(q => !c.used.includes(q.id)) || l[0][0];
/** The next question of this level: not used in this climb, new ones before old ones; when all are used, the one from longest ago. */
export function pick(l: Q[][], c: ClimbSave, s: AppState): Q | undefined {
  const at = (q: Q) => c.used.lastIndexOf(q.id), list = l[c.lv].filter(q => q.id !== c.ex), pool = list.length ? list : l[c.lv];
  return [...pool].sort((x, y) => (at(x) < 0 ? -1 : at(x)) - (at(y) < 0 ? -1 : at(y)) || +!!stateOf(s, x) - +!!stateOf(s, y) || pool.indexOf(x) - pool.indexOf(y))[0];
}
const up = (l: Q[][], c: ClimbSave) => { c.ok = c.bad = 0; do c.lv++; while (c.lv < 4 && !l[c.lv].length); if (c.lv > 3) { c.lv = 3; c.done = 1; } };
export function readExample(l: Q[][], c: ClimbSave, q?: Q) { if (q) { c.ex = q.id; if (!c.used.includes(q.id)) c.used.push(q.id); } c.at = Date.now(); up(l, c); }
/** After an answer. Says what happened, so the page can tell the learner. */
export function answered(l: Q[][], c: ClimbSave, q: Q, o: Outcome, slip: boolean): 'up' | 'down' | 'done' | '' {
  const n = need(l, c), was = c.lv; c.used = [...c.used.filter(x => x !== q.id), q.id].slice(-80); c.at = Date.now();
  if (o === 'clean') { c.ok++; if (c.ok >= n) { up(l, c); return c.done ? 'done' : 'up'; } return ''; }
  if (o === 'missed' || slip) { if (++c.bad >= 2) { c.ok = c.bad = 0; do c.lv--; while (c.lv > 0 && !l[c.lv].length); if (was === 1 || c.lv <= 0) { c.lv = 0; c.ex = undefined; } return 'down'; } }
  return '';
}
