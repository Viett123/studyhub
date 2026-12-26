/** Saved answers: what you typed, revealed or marked, kept across refreshes.
 *
 *  Kept apart from the progress state so it never slows progress saving down.
 *  - Read once into memory; every later read is a plain object lookup.
 *  - Writes are batched: one localStorage write, 600 ms after the last change, in idle time
 *    (and immediately when the tab is closed or hidden).
 *  - Every entry stores a fingerprint of its question. When a question is updated the
 *    fingerprint no longer matches, so that one saved answer is dropped and the question starts fresh.
 *  - At most MAX entries; the oldest are dropped first.
 */
const KEY = 'hub2-saved';
const MAX = 3000;
export type Entry = [sig: string, value: unknown, at: number];

let mem: Record<string, Entry> | null = null;
let timer: ReturnType<typeof setTimeout> | null = null;

function load(): Record<string, Entry> {
  if (mem) return mem;
  try { mem = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch { mem = {}; }
  return mem!;
}

function flush() {
  timer = null;
  const m = load();
  const ks = Object.keys(m);
  if (ks.length > MAX) ks.sort((a, b) => m[a][2] - m[b][2]).slice(0, ks.length - MAX).forEach(k => delete m[k]);
  try { localStorage.setItem(KEY, JSON.stringify(m)); }
  catch {
    // storage full: drop the older half and try once more
    Object.keys(m).sort((a, b) => m[a][2] - m[b][2]).slice(0, Math.ceil(ks.length / 2)).forEach(k => delete m[k]);
    try { localStorage.setItem(KEY, JSON.stringify(m)); } catch { /* give up quietly */ }
  }
}

function later() {
  if (timer) return;
  timer = setTimeout(() => {
    const ric = (window as any).requestIdleCallback as undefined | ((f: () => void, o?: object) => void);
    if (ric) ric(flush, { timeout: 1500 }); else flush();
  }, 600);
}

if (typeof window !== 'undefined') {
  const now = () => { if (timer) { clearTimeout(timer); flush(); } };
  window.addEventListener('pagehide', now);
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') now(); });
}

/** Short fingerprint of a question (FNV-1a). */
export function sigOf(x: unknown): string {
  const s = typeof x === 'string' ? x : JSON.stringify(x);
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); }
  return (h >>> 0).toString(36);
}

export function readSaved<T>(id: string, sig: string): T | undefined {
  const m = load(); const e = m[id];
  if (!e) return undefined;
  if (e[0] !== sig) { delete m[id]; later(); return undefined; }   // the question changed
  return e[1] as T;
}

/** Save a value; null/undefined removes it. Unchanged values cost nothing. */
export function writeSaved(id: string, sig: string, value: unknown) {
  const m = load(); const e = m[id];
  if (value == null) { if (e) { delete m[id]; later(); } return; }
  if (e && e[0] === sig && JSON.stringify(e[1]) === JSON.stringify(value)) return;
  m[id] = [sig, value, Date.now()];
  later();
}

/** For the progress file. */
export const allSaved = (): Record<string, Entry> => load();
export function replaceSaved(m: Record<string, Entry>) { if (timer) clearTimeout(timer); mem = { ...m }; flush(); }

export function clearSaved(prefix: string) {
  const m = load(); let n = 0;
  for (const k of Object.keys(m)) if (k.startsWith(prefix)) { delete m[k]; n++; }
  if (n) later();
}
