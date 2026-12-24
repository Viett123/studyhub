/** Formulas made of true/false letters: logic (¬ ∧ ∨ → ↔), Boolean algebra (x'y + z) and sets (X ∪ Y ∩ Ȳ). */
import { MathError } from './maths.ts';
export type Lang = 'logic' | 'alg' | 'set';
export type E = { o: 'v'; n: string } | { o: 'c'; v: boolean } | { o: '!'; a: E } | { o: '&' | '|' | '>' | '=' | '^' | '-'; a: E; b: E };
const BIN: Record<Lang, [string, E['o']][][]> = {
  logic: [[['↔', '=']], [['→', '>']], [['∨', '|'], ['⊕', '^']], [['∧', '&']]],
  alg: [[['+', '|'], ['⊕', '^']], [['·', '&']]],
  set: [[['∪', '|'], ['⊕', '^'], ['\\', '-']], [['∩', '&']]],
};
/** What you type turns into the symbol: -> is →, ~ is ¬, /\ is ∧. */
export function pretty(s: string, L: Lang): string {
  if (L === 'logic') return s.replace(/<->|<=>|⇔/g, '↔').replace(/->|=>|⇒/g, '→').replace(/[~!]/g, '¬').replace(/\/\\|&&?|\band\b/g, '∧').replace(/\\\/|\|\|?|\bor\b/g, '∨').replace(/\bnot\b\s*/g, '¬').replace(/\bxor\b/g, '⊕');
  if (L === 'set') return s.replace(/\bcup\b|\bunion\b/g, '∪').replace(/\bcap\b/g, '∩').replace(/[’`]/g, "'").replace(/\bxor\b/g, '⊕');
  return s.replace(/[’`′]/g, "'").replace(/\*/g, '·').replace(/\bxor\b/g, '⊕');
}
export function parseLogic(src: string, L: Lang): E {
  let s = pretty(src.normalize('NFD').replace(/(\p{L})[\u0304\u0305]/gu, "$1'").normalize('NFC'), L).replace(/\s+/g, ''), i = 0;
  if (!s) throw new MathError('Type an answer first.');
  if (L === 'logic') s = s.replace(/\^/g, '∧'); s = s.replace(/^[A-Z]'?=/, '');
  const lv = BIN[L];
  const level = (k: number): E => {
    if (k === lv.length) return unary();
    let a = level(k + 1);
    for (;;) {
      const op = lv[k].find(x => s[i] === x[0]);
      if (op) { i++; if (op[1] === '>') { const b = level(k); return { o: '>', a, b }; } const b = level(k + 1); a = { o: op[1] as '&', a, b }; continue; }
      if (L === 'alg' && k === lv.length - 1 && i < s.length && /[A-Za-z01(]/.test(s[i])) { a = { o: '&', a, b: level(k + 1) }; continue; } // xy means x AND y
      return a;
    }
  };
  const unary = (): E => { if (s[i] === '¬') { i++; return { o: '!', a: unary() }; } let a = atom(); while (s[i] === "'" && L !== 'logic') { i++; a = { o: '!', a }; } return a; };
  const atom = (): E => {
    const c = s[i++]; if (c == null) throw new MathError('Something is missing at the end.');
    if (c === '(' || c === '[') { const e = level(0); if (s[i] !== ')' && s[i] !== ']') throw new MathError('A bracket is not closed.'); i++; return e; }
    if (L === 'logic' && (c === 'T' || c === 'F')) return { o: 'c', v: c === 'T' }; if (L === 'alg' && (c === '0' || c === '1')) return { o: 'c', v: c === '1' }; if (L === 'set' && (c === '∅' || c === 'U')) return { o: 'c', v: c === 'U' };
    if (/[A-Za-z]/.test(c)) return { o: 'v', n: c };
    throw new MathError(`I can't read "${c}" here.`);
  };
  const e = level(0); if (i < s.length) throw new MathError(s[i] === ')' ? 'There is one ")" too many.' : `I can't read "${s[i]}" here.`); return e;
}
export function val(e: E, m: Record<string, boolean>): boolean {
  switch (e.o) { case 'v': return m[e.n]; case 'c': return e.v; case '!': return !val(e.a, m); case '&': return val(e.a, m) && val(e.b, m); case '|': return val(e.a, m) || val(e.b, m); case '>': return !val(e.a, m) || val(e.b, m); case '=': return val(e.a, m) === val(e.b, m); case '^': return val(e.a, m) !== val(e.b, m); case '-': return val(e.a, m) && !val(e.b, m); }
}
export function letters(e: E, out = new Set<string>()): Set<string> { if (e.o === 'v') out.add(e.n); else if (e.o !== 'c') { letters(e.a, out); if ('b' in e) letters(e.b, out); } return out; }
export const leaves = (e: E): number => e.o === 'v' || e.o === 'c' ? 1 : leaves(e.a) + ('b' in e ? leaves(e.b) : 0);
export const ops = (e: E, out = new Set<string>()): Set<string> => { if (e.o !== 'v' && e.o !== 'c') { out.add(e.o); ops(e.a, out); if ('b' in e) ops(e.b, out); } return out; };
/** All rows of a truth table, T first for logic and 0 first for Boolean algebra (as in the lectures). */
export function rows(vs: string[], ones = false): Record<string, boolean>[] { const n = vs.length; return Array.from({ length: 1 << n }, (_, r) => Object.fromEntries(vs.map((v, j) => { const bit = (r >> (n - 1 - j)) & 1; return [v, ones ? !!bit : !bit]; }))); }
const lit = (e: E) => e.o === 'v' || (e.o === '!' && e.a.o === 'v');
const flat = (e: E, o: '&' | '|'): E[] => e.o === o ? [...flat(e.a, o), ...flat(e.b, o)] : [e];
/** and-of-ors (cnf) or or-of-ands (dnf); full: every term uses every letter */
export function hasForm(e: E, f: 'cnf' | 'dnf', full?: string[]): boolean {
  const [out, inn] = f === 'cnf' ? ['&', '|'] as const : ['|', '&'] as const;
  return flat(e, out).every(t => { const l = flat(t, inn); return l.every(lit) && (!full || full.every(v => l.filter(x => letters(x).has(v)).length === 1)); });
}
