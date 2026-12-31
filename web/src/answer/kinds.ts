/** Every kind of answer box in the lessons, and how it is checked. The number, matrix, set and interval kinds come from Ovaltine (own copy in this folder). */
import { checkPart, type Given as G0, type Result as R0, type Spec as S0 } from './check.ts';
import { ev, MathError, parseTokens, tokens } from './maths.ts';
import { hasForm, leaves, letters, ops, parseLogic, rows, val, type Lang } from './logic.ts';

export type Spec = S0
  | { t: 'bool'; v: string; lang: Lang; form?: 'cnf' | 'dnf'; full?: 1; max?: number; only?: string } // a formula, any equivalent one counts
  | { t: 'tt'; vars: string[]; cols: string[]; lang: Lang }     // truth table to fill in
  | { t: 'many'; o: string[]; v: number[] }                     // tick all that apply
  | { t: 'ord'; o: string[]; show: number[] }                   // put in order; o is the right order, show the order on screen
  | { t: 'out'; v: string }                                     // what a program prints
  | { t: 'in'; a: number | null; b: number | null; ex?: string }      // any number in [a, b]
  | { t: 'code'; v: string; lz?: 1 };                           // bit strings, hex: spaces, 0x and (lz) leading zeros don't matter
export interface Part { x?: string; l?: string; s: Spec; r?: string; u?: string }
export type Given = G0 | number[] | { o: string };
export type Result = R0;
const code = (s: string, lz?: 1) => { let x = s.normalize('NFKD').replace(/₍.*$/, '').replace(/[\s_.,;|'-]/g, '').toUpperCase().replace(/^0X/, ''); if (lz) x = x.replace(/^0+(?=.)/, ''); return x; };
const names = (r: Record<string, boolean>, L: Lang) => Object.entries(r).map(([k, v]) => `${k} = ${L === 'alg' ? +v : L === 'set' ? v ? 'in' : 'out' : v ? 'T' : 'F'}`).join(', ');

export function checkAny(s: Spec, g: Given): Result {
  try {
    switch (s.t) {
      case 'many': {
        const u = Array.isArray(g) ? g as number[] : []; if (!u.length) return { ok: false, need: 'Tick at least one.' };
        const good = u.filter(x => s.v.includes(x)).length, bad = u.length - good; if (!bad && good === s.v.length) return { ok: true };
        return { ok: false, near: bad ? `${bad} of your ticks ${bad === 1 ? "doesn't" : "don't"} belong${good < s.v.length ? ', and something is missing' : ''}.` : 'What you ticked is right, but something is missing.' };
      }
      case 'ord': { const u = Array.isArray(g) ? g as number[] : []; if (u.length < s.o.length) return { ok: false, need: 'Tap every item, in order.' }; const k = u.findIndex((x, i) => x !== i); return k < 0 ? { ok: true } : { ok: false, near: k ? `The first ${k === 1 ? 'one is' : k + ' are'} right.` : 'The first one is not right yet.' }; }
      case 'out': {
        const t = typeof g === 'string' ? g : '', n = (x: string) => x.replace(/\r/g, '').split('\n').map(l => l.trimEnd()).join('\n').replace(/^\n+|\n+$/g, ''); if (!t.trim()) throw new MathError('Type the output first.');
        const u = n(t), c = n(s.v); if (u === c) return { ok: true }; const q = (x: string) => x.replace(/\s+/g, '');
        if (q(u) === q(c)) return { ok: false, near: u.split('\n').length !== c.split('\n').length ? 'Right characters. Check where the new lines are.' : 'Right characters. Check the spaces.' };
        const U = u.split('\n'), C = c.split('\n'), k = C.filter((l, i) => U[i] === l).length; return { ok: false, near: C.length > 1 && k ? `${k} of ${C.length} lines ${k === 1 ? 'is' : 'are'} right.` : undefined };
      }
      case 'code': { const u = code(typeof g === 'string' ? g : '', s.lz), c = code(s.v, s.lz); if (!u) throw new MathError('Type an answer first.'); if (u === c) return { ok: true }; let n = 0; for (let i = 0; i < c.length; i++) if (u[i] === c[i]) n++; return { ok: false, near: u.length !== c.length ? s.lz ? undefined : `${c.length} characters are expected, you gave ${u.length}.` : n ? `${n} of ${c.length} characters are right.` : undefined }; }
      case 'in': {
        if (g === 'DNE') return { ok: false }; if (typeof g !== 'string' || !g.trim()) throw new MathError('Type an answer first.');
        const t = tokens(g.replace(/(\d)\s*(?:\{,\}|,)\s*(\d)/g, '$1.$2')), q = t.findIndex(x => x.t === '=' || x.t === 'approx'), v = ev(parseTokens(q >= 0 ? t.slice(q + 1) : t)); if (Number.isNaN(v)) throw new MathError('A number is expected here.');
        const e = 1e-9 * Math.max(1, Math.abs(v)); return { ok: (s.a == null || v >= s.a - e) && (s.b == null || v <= s.b + e) };
      }
      case 'tt': {
        const G = Array.isArray(g) && Array.isArray(g[0]) ? g as string[][] : [], R = rows(s.vars, s.lang === 'alg'), f = s.cols.map(c => parseLogic(c, s.lang));
        if (G.length < R.length || G.some(r => r.length < f.length || r.some(c => !c))) return { ok: false, need: 'Fill in every cell. Tap a cell to change it.' };
        const cells = R.map((r, i) => f.map((e, j) => (G[i][j] === 'T') === val(e, r))), a = cells.flat(), n = a.filter(Boolean).length; return n === a.length ? { ok: true } : { ok: false, cells, near: `${n} of ${a.length} cells are right.` };
      }
      case 'bool': {
        const u = parseLogic(typeof g === 'string' ? g : '', s.lang), c = parseLogic(s.v, s.lang), vs = [...letters(c)], odd = [...letters(u)].find(x => !vs.includes(x) && !(s.only || '').includes(x));
        if (odd) return { ok: false, need: `"${odd}" is not one of the letters here.` }; const all = [...new Set([...vs, ...letters(u)])].sort();
        const miss = rows(all, s.lang === 'alg').find(r => val(u, r) !== val(c, r)); if (miss) return { ok: false, near: `Not the same yet. For example, look at ${names(miss, s.lang)}.` };
        if (s.form && !hasForm(u, s.form, s.full ? vs : undefined)) return { ok: false, need: s.full ? 'It has the same values, but every term needs every letter once.' : `It is equivalent, but not in ${s.form.toUpperCase()} yet: ${s.form === 'cnf' ? 'brackets with only ∨, joined by ∧' : 'brackets with only ∧, joined by ∨'}.` };
        if (s.only && [...ops(u)].some(o => !s.only!.includes(o))) return { ok: false, need: 'It is equivalent, but the question allows other symbols only.' };
        if (s.max && leaves(u) > s.max) return { ok: false, need: 'It is equivalent. Now simplify it.' };
        return { ok: true };
      }
    }
    if (s.t !== 'none' && (g == null || g === '')) throw new MathError(s.t === 'pick' ? 'Choose one.' : s.t === 'mat' ? 'Fill in every entry.' : 'Type an answer first.');
    return checkPart(s as S0, g as G0);
  } catch (e) { if (e instanceof MathError) return { ok: false, need: e.message }; throw e; }
}
/** An answer that must be accepted (used by the build to test every box). */
export function solution(p: Part): Given {
  const s = p.s;
  switch (s.t) {
    case 'many': return s.v; case 'ord': return s.o.map((_, i) => i); case 'out': case 'code': case 'bool': return s.v; case 'in': return s.ex ?? String(s.a ?? s.b);
    case 'tt': return rows(s.vars, s.lang === 'alg').map(r => s.cols.map(c => val(parseLogic(c, s.lang), r) ? 'T' : 'F'));
    case 'none': return 'DNE'; case 'lin': { const [a, b] = s.a; for (let i = 0; i < 1e5; i++) for (const x of [i, -i]) if (Number.isInteger((s.b - a * x) / b)) return `(${x}, ${(s.b - a * x) / b})`; return null; }
    case 'pick': return s.then || s.ask ? { p: s.v, v: s.then && 'v' in s.then ? String(s.then.v) : '' } : s.v; case 'mat': return s.v; case 'span': return s.v.map(r => `(${r.join(',')})`).join(','); default: return s.v;
  }
}
