import { useSyncExternalStore } from 'react';
import type { AppState, Course, CourseMeta } from './types';

const EMPTY: AppState = { v: 1, topics: {}, cards: {}, mcq: {}, mocks: [], log: [], mistakes: [], focus: [], notes: {} };
let state: AppState = EMPTY;
let loaded = false;
const subs = new Set<() => void>();
let saveTimer: any = null;
let hasServer = true; // false on the static (online) build: progress stays in this browser

export async function loadState() {
  try {
    const r = await fetch('api/state'); if (!r.ok) throw new Error('static'); const j = await r.json();
    state = { ...EMPTY, ...j };
  } catch {
    hasServer = false; (window as any).__hubStatic = true;
    try { state = { ...EMPTY, ...JSON.parse(localStorage.getItem('hub2-state') || '{}') }; } catch { }
  }
  loaded = true; emit();
}
function emit() { subs.forEach(f => f()); }
function save() {
  clearTimeout(saveTimer);
  saveTimer = setTimeout(() => {
    const body = JSON.stringify(state);
    try { localStorage.setItem('hub2-state', body); } catch { }
    if (hasServer) fetch('api/state', { method: 'PUT', headers: { 'content-type': 'application/json' }, body }).catch(() => { });
  }, 400);
}
export function update(fn: (s: AppState) => void) {
  const next: AppState = structuredClone(state); fn(next);
  if (next.log.length > 4000) next.log = next.log.slice(-3000);
  if (next.mistakes.length > 500) next.mistakes = next.mistakes.slice(-400);
  if (next.conf && next.conf.length > 1200) next.conf = next.conf.slice(-1000);
  state = next; emit(); save();
}
/** Swaps in a whole progress file and waits until it is stored. */
export async function replaceState(next: AppState) {
  clearTimeout(saveTimer); state = { ...EMPTY, ...next }; emit(); const body = JSON.stringify(state);
  try { localStorage.setItem('hub2-state', body); } catch { }
  if (hasServer) await fetch('api/state', { method: 'PUT', headers: { 'content-type': 'application/json' }, body }).catch(() => { });
}
export function getState() { return state; }
export function useAppState() { return useSyncExternalStore(cb => { subs.add(cb); return () => subs.delete(cb); }, () => state); }
export function isLoaded() { return loaded; }

// ---------- content ----------
const cache: Record<string, Promise<Course>> = {};
let idx: Promise<CourseMeta[]> | null = null;
export function courseIndex() { return idx ||= fetch('content/index.json').then(r => r.json()); }
export function loadCourse(id: string): Promise<Course> {
  return cache[id] ||= Promise.all([
    fetch(`content/${id}.json`).then(r => r.json()),
    fetch(`content/extra/${id}.json`).then(r => r.ok ? r.json() : {}).catch(() => ({}))
  ]).then(([c, extra]: [Course, any]) => {
    for (const t of c.topics) { const x = extra.topics?.[t.id]; if (x) Object.assign(t, x); }
    if (extra.newTopics) for (const t of extra.newTopics) { const ai = t.after ? c.topics.findIndex(x => x.id === t.after) : -1; if (ai >= 0) { c.topics.splice(ai + 1, 0, t); continue; } const i = c.topics.map(x => x.part).lastIndexOf(t.part); const bi = t.beforePart ? c.topics.findIndex(x => x.part === t.beforePart) : -1; c.topics.splice(i >= 0 ? i + 1 : bi >= 0 ? bi : c.topics.length, 0, t); if (!c.parts.includes(t.part)) { const pi = t.beforePart ? c.parts.indexOf(t.beforePart) : -1; c.parts.splice(pi >= 0 ? pi : c.parts.length - 1, 0, t.part); } }
    // overrides also reach lessons that were added above (newTopics)
    for (const t of extra.newTopics || []) { const x = extra.topics?.[t.id]; if (x) Object.assign(t, x); }
    if (extra.course) Object.assign(c, extra.course);
    if (extra.formats) c.formats = extra.formats;
    if (extra.mcq) c.mcq = c.mcq.concat(extra.mcq);
    if (extra.mcqKeys) for (const q of c.mcq) { const k = extra.mcqKeys[q.id]; if (k) { if (k.key) q.key = k.key; if (k.whyNot) q.whyNot = k.whyNot; if (k.hint) q.hint = k.hint; if (k.walk) q.walk = k.walk; } }
    if (extra.mocks) c.mocks = c.mocks.concat(extra.mocks);
    if (extra.dropMocks) c.mocks = c.mocks.filter((m: any) => !extra.dropMocks.includes(m.id));
    if (extra.prereq) Object.assign(c.prereq, extra.prereq);
    // detailed answer keys: { topics: { T: { keys: { "0": [...] } } }, mockKeys: { mockId: { "0": [...] } } }
    for (const t of c.topics) { const ks = (t as any).keys; if (ks && t.exercises) for (const i in ks) if (t.exercises[+i]) t.exercises[+i].key = ks[i]; }
    // tutor-style hints and walkthroughs: { topics: { T: { hints: { "0": [...] }, walks: { "0": {...} } } } }
    for (const t of c.topics) { const h = (t as any).hints, w = (t as any).walks; if (t.exercises) { if (h) for (const i in h) if (t.exercises[+i]) t.exercises[+i].hint = h[i]; if (w) for (const i in w) if (t.exercises[+i]) t.exercises[+i].walk = w[i]; } }
    if (extra.mockKeys) for (const m of c.mocks) { const ks = extra.mockKeys[m.id]; if (ks) m.questions.forEach((q, i) => { if (ks[i]) q.key = ks[i]; }); }
    return c;
  });
}

// ---------- health ----------
export interface Health { ok: boolean; hasKey: boolean; model: string; gcc: boolean }
let health: Promise<Health> | null = null;
export function getHealth(force = false) { if (force || !health) health = fetch('api/health').then(r => { if (!r.ok) throw 0; return r.json(); }).catch(() => ({ ok: false, hasKey: false, model: '', gcc: false })); return health; }
export const isStatic = () => !hasServer;
