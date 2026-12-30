/** Your progress as one file: download it, load it on another device, combine two of them. */
import type { AppState } from './types';
import { getState, isStatic, replaceState } from './store';
import { allSaved, replaceSaved, type Entry } from './saved';

export interface Backup { app: 'study-hub'; at: number; version: string; state: AppState; saved: Record<string, Entry> }
const LAST = 'hub2-downloaded', BEFORE = 'hub2-before';
type Rec<T> = Record<string, T>;
const obj = (x: unknown): x is Rec<any> => !!x && typeof x === 'object' && !Array.isArray(x);
const get = (k: string) => { try { return localStorage.getItem(k); } catch { return null; } }, put = (k: string, v: string) => { try { localStorage.setItem(k, v); return true; } catch { return false; } };

export const pack = (): Backup => ({ app: 'study-hub', at: Date.now(), version: __VERSION__, state: getState(), saved: allSaved() });
export const lastDownload = () => +(get(LAST) || 0);
export function download() {
  const d = new Date(), name = `study-hub-progress-${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}.json`;
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(pack())], { type: 'application/json' })); a.download = name; document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 10000); put(LAST, String(Date.now())); return name;
}
/** Reads a file and checks that it really is one of ours. Throws a sentence to show. */
export function read(text: string): Backup {
  let j: any; try { j = JSON.parse(text); } catch { throw new Error("This file can't be read. Pick the .json file you downloaded from the Study Hub."); }
  if (!obj(j) || j.app !== 'study-hub' || !obj(j.state)) throw new Error('This is not a Study Hub progress file. Its name starts with study-hub-progress.');
  const s = j.state; if (s.v !== 1 || !['topics', 'cards', 'mcq'].every(k => obj(s[k])) || !['log', 'mocks', 'mistakes'].every(k => Array.isArray(s[k]))) throw new Error('This progress file is damaged or from another version, so nothing was changed.');
  return { app: 'study-hub', at: +j.at || 0, version: String(j.version || ''), state: s as AppState, saved: obj(j.saved) ? j.saved : {} };
}
export const count = (s: AppState) => ({ lessons: Object.values(s.topics).filter(t => t.opened).length, ov: Object.keys(s.ov || {}).length, mcq: Object.keys(s.mcq).length, last: s.log.reduce((m, x) => Math.max(m, x.at), 0) });

// ---------- combining two states ----------
const both = <T,>(a: Rec<T> = {}, b: Rec<T> = {}, pick: (x: T, y: T) => T): Rec<T> => { const o: Rec<T> = { ...a }; for (const k of Object.keys(b)) { if (k === '__proto__') continue; o[k] = k in o ? pick(o[k], b[k]) : b[k]; } return o; };
const newest = <T extends { last: number }>(x: T, y: T) => y.last > x.last ? y : x;
const join = <T,>(a: T[] = [], b: T[] = [], id: (x: T) => string): T[] => { const seen = new Set(a.map(id)); return [...a, ...b.filter(x => !seen.has(id(x)) && seen.add(id(x)))]; };
const byTime = <T extends { at: number }>(l: T[]) => l.sort((x, y) => x.at - y.at);
/** Nothing is lost: for every question the later answer counts, lists are joined, best results stay. Combining the same file twice changes nothing. */
export function merge(a: AppState, b: AppState): AppState {
  return {
    ...b, ...a,
    topics: both(a.topics, b.topics, (x, y) => { const late = (y.exAt || 0) > (x.exAt || 0) ? y : x, early = late === x ? y : x, best = [x.matchBest, y.matchBest].filter((n): n is number => n !== undefined); return { ...early, ...late, opened: Math.max(x.opened || 0, y.opened || 0) || undefined, seen: { ...x.seen, ...y.seen }, ex: { ...early.ex, ...late.ex }, ...(x.helped || y.helped ? { helped: { ...early.helped, ...late.helped } } : {}), ...(best.length ? { matchBest: Math.max(...best) } : {}) }; }),
    cards: both(a.cards, b.cards, newest), mcq: both(a.mcq, b.mcq, newest), ov: both(a.ov, b.ov, newest),
    arena: both(a.arena, b.arena, (x, y) => y.n > x.n ? y : x), climb: both(a.climb, b.climb, (x, y) => both(x, y, (p, q) => q.at > p.at ? q : p)), ovBest: both(a.ovBest, b.ovBest, Math.max), watched: both(a.watched, b.watched, Math.max), past: both(a.past, b.past, x => x),
    mocks: byTime(join(a.mocks, b.mocks, x => x.at + x.course + x.id)), log: byTime(join(a.log, b.log, x => x.at + x.course + x.kind)), mistakes: byTime(join(a.mistakes, b.mistakes, x => x.at + x.text)), focus: byTime(join(a.focus, b.focus, x => String(x.at))),
    notes: both(a.notes, b.notes, (x, y) => join(x, y, n => n.text)), ovFlags: join(a.ovFlags, b.ovFlags, x => x.id), conf: byTime(join(a.conf, b.conf, x => x.at + x.id))
  };
}
/** Puts a file in place. What was here before is kept, so one click can undo it. */
export async function apply(b: Backup, how: 'merge' | 'replace') {
  const mine = pack(); put(BEFORE, JSON.stringify({ ...mine, how })) || localStorage.removeItem(BEFORE);
  await swap(how === 'merge' ? merge(mine.state, b.state) : b.state, how === 'merge' ? both(mine.saved, b.saved, (x, y) => (y[2] > x[2] ? y : x)) : b.saved);
}
export function before(): (Backup & { how: string }) | null { try { const j = JSON.parse(get(BEFORE) || 'null'); return j && Date.now() - j.at < 864e5 ? j : null; } catch { return null; } }
export async function undo() { const b = before(); if (!b) return; localStorage.removeItem(BEFORE); await swap(b.state, b.saved); }
async function swap(s: AppState, saved: Rec<Entry>) { replaceSaved(saved); await replaceState(s); location.reload(); }
export const onlyHere = isStatic;
