import { checkPlay, isPlay } from './play.ts';
import { clean, ev, MathError, parseTokens, same, size, tokens, vars, type N, type Tok, type Verdict } from './maths.ts';

/** How one blank is checked. Built once per card by tools/ovaltine/build.mjs. */
export type Spec =
  | { t: 'x'; v: string; mod?: number; anti?: 1 | 2; deg?: 1; tol?: number; le?: 1; nc?: 1; dec?: 1; fn?: string; or?: string }   // number or formula; or = the same answer written as a pair, like (-v_1, -v_2) for -v
  | { t: 'none' }                                                    // does not exist / undefined
  | { t: 'txt'; v: string }                                          // letters or digits, compared as text
  | { t: 'cyc'; v: string }                                          // permutation in cycle notation
  | { t: 'lin'; a: number[]; b: number }                             // any whole numbers s, t with a·(s, t) = b
  | { t: 'pick'; o: string[]; v: number; ask?: string; then?: Spec; col?: 1 } // buttons; ask = label of a follow-up value
  | { t: 'mat'; v: string[][] }                                     // matrix or column vector, one box per entry
  | { t: 'tup'; v: string; by?: 1 }                                    // ordered: points, vectors, sequences
  | { t: 'set'; v: string }                                         // order and repeats don't matter
  | { t: 'ivl'; v: string }                                         // intervals and unions
  | { t: 'many'; o: string[]; v: number[] }                         // several options, all the right ones and no others
  | { t: 'word'; v: string[] }                                      // a word or short phrase; v = everything that counts
  | { t: 'match'; l: string[]; r: string[]; v: number[] }           // l[i] belongs to r[v[i]]
  | { t: 'ord'; o: string[]; v: number[]; lab?: string[] }                          // v = the right order, as places in o
  | { t: 'bits'; v: string; lab?: string[]; cut?: number[]; names?: string[] } // click bits; cut = sizes of the groups, names = one per group
  | { t: 'tt'; in: string[]; rows: string[]; out: string[]; v: string[] } // truth table; v[j] = column j from top to bottom
  | { t: 'circ'; c: string; set?: string; want?: string }           // circuit.ts: set = given inputs, work out the lamps; want = lamps to reach (- = any), find the switches
  | { t: 'wave'; rows: [string, string][]; n: string; v: string; lab?: string[] } // draw the signal n
  | { t: 'span'; v: string[][]; gen?: 1 };                          // any basis (gen: any spanning set) of the same space
/** x: words before, l: maths before, r: unit after, u: label of the "does not exist" button, free: learner picks the matrix size */
export interface Part { x?: string; l?: string; s: Spec; r?: string; u?: string; free?: 1 }

export type V = { t: 'x'; n: N } | { t: 'raw'; s: string } | { t: 'tup' | 'set' | 'list'; v: V[]; o?: string; c?: string } | { t: 'ivl'; v: Iv[] } | { t: 'mat'; r: V[][] };
export interface Iv { a: number; b: number; lc: boolean; rc: boolean }

const OPEN: Record<string, string> = { '(': ')', '[': ']', '{': '}', '\\{': '\\}', langle: 'rangle' };
const CLOSE = new Set([')', ']', '}', '\\}', 'rangle']);
export function splitTop(t: Tok[], sep: string): Tok[][] {
  const out: Tok[][] = [[]]; let d = 0;
  for (const x of t) { if (OPEN[x.t]) d++; else if (CLOSE.has(x.t)) d--; if (x.t === sep && d === 0) out.push([]); else out[out.length - 1].push(x); }
  return out;
}
/** Is the whole list one bracketed group? (Brackets may differ, as in [0, 2).) */
function wrapped(t: Tok[]): boolean {
  if (t.length < 2 || !OPEN[t[0].t] || !CLOSE.has(t[t.length - 1].t)) return false;
  let d = 0; for (let i = 0; i < t.length; i++) { if (OPEN[t[i].t]) d++; else if (CLOSE.has(t[i].t)) { d--; if (d === 0) return i === t.length - 1; } }
  return false;
}
const isRaw = (t: Tok[]) => (t.length === 1 && t[0].t === 'text') || (t.length >= 1 && t.every(x => x.t === 'n' && !x.v!.includes('.')) && /^0\d+$/.test(t.map(x => x.v).join('')));

export function readValue(t: Tok[]): V {
  while (t.length && [',', '.', ';'].includes(t[t.length - 1].t)) t = t.slice(0, -1);
  if (!t.length) throw new MathError('Type an answer first.');
  if (t[0].t === '{' && wrapped(t)) return readValue(t.slice(1, -1));
  const b = t.findIndex(x => x.t === 'begin'); if (b === 0) return readMatrix(t);
  const iq = ineq(t); if (iq) return iq;
  const cup = splitTop(t, 'cup');
  if (cup.length > 1) {
    const vs = cup.map(readValue);
    if (vs.every(v => v.t === 'set')) return { t: 'set', v: vs.flatMap(v => (v as any).v) };
    return { t: 'ivl', v: vs.flatMap(toIvl) };
  }
  const sm = splitTop(t, 'setminus');
  if (sm.length === 2) {
    const A = toIvl(readValue(sm[0])), B = readValue(sm[1]); if (B.t !== 'set') throw new MathError('After \\ a set like {0} is expected.');
    return { t: 'ivl', v: B.v.map(num).sort((x, y) => x - y).reduce((iv, p) => iv.flatMap(i => p > i.a && p < i.b ? [{ ...i, b: p, rc: false }, { ...i, a: p, lc: false }] : p === i.a ? [{ ...i, lc: false }] : p === i.b ? [{ ...i, rc: false }] : [i]), A) };
  }
  if (t.length === 1 && t[0].t === 'reals') return { t: 'ivl', v: [{ a: -Infinity, b: Infinity, lc: false, rc: false }] };
  if (t.length === 1 && t[0].t === 'varnothing') return { t: 'set', v: [] };
  if (isRaw(t)) return { t: 'raw', s: t.map(x => x.v).join('') };
  if (wrapped(t)) {
    const o = t[0].t, c = t[t.length - 1].t, inner = t.slice(1, -1), items = splitTop(inner, ',');
    if (o === '\\{') { if (splitTop(inner, '|').length > 1 || splitTop(inner, ':').length > 1) throw new MathError('List the elements of the set, separated by commas.'); return { t: 'set', v: inner.length ? items.map(readValue) : [] }; }
    if (o === 'langle' || items.length > 1) { if (o !== 'langle' && (o === '[' || c === ']') && items.length === 2) return { t: 'ivl', v: [iv(items, o, c)] }; return { t: 'tup', v: items.map(readValue), o, c }; }
  }
  if (t[0].t === 'pm') { const n = parseTokens(t.slice(1)); return { t: 'list', v: [{ t: 'x', n }, { t: 'x', n: { k: '-', a: n } }] }; }
  const ls = splitTop(t, ','); if (ls.length > 1) return { t: 'list', v: ls.flatMap(x => { const v = readValue(x); return v.t === 'list' ? v.v : [v]; }) };
  return { t: 'x', n: parseTokens(t) };
}
function iv(items: Tok[][], o: string, c: string): Iv { const a = ev(parseTokens(items[0])), b = ev(parseTokens(items[1])); if (Number.isNaN(a) || Number.isNaN(b)) throw new MathError('The ends of an interval must be numbers.'); return { a, b, lc: o === '[', rc: c === ']' }; }
function num(v: V): number { if (v.t !== 'x') throw new MathError('A number is expected here.'); return ev(v.n); }
/** -2 ≤ x < 3, x > 1, x ≠ 0 as intervals */
const REL = new Set(['<', '>', 'leq', 'geq', 'neq']);
function ineq(t: Tok[]): V | null {
  if (!t.some(x => REL.has(x.t))) return null;
  const one = (p: Tok[]): Iv[] => {
    const ops = p.filter(x => REL.has(x.t)).map(x => x.t), parts: Tok[][] = [[]]; for (const x of p) REL.has(x.t) ? parts.push([]) : parts[parts.length - 1].push(x);
    const sym = parts.findIndex(q => q.length === 1 && q[0].t === 's'); if (sym < 0 || ops.length > 2) throw new MathError('Write an interval like (0, 2], or something like 0 < x ≤ 2.');
    let a = -Infinity, b = Infinity, lc = false, rc = false;
    for (let i = 0; i < ops.length; i++) { const left = i + 1 === sym, v = ev(parseTokens(parts[left ? i : i + 1])); if (i !== sym && !left) throw new MathError('Write an interval like (0, 2].'); let o = ops[i]; if (o === 'neq') return [{ a, b: v, lc, rc: false }, { a: v, b, lc: false, rc }]; const up = (o === '<' || o === 'leq') !== left, inc = o === 'leq' || o === 'geq'; if (up) { b = v; rc = inc; } else { a = v; lc = inc; } }
    return [{ a, b, lc, rc }];
  };
  const parts = splitTop(t, ','); if (parts.every(p => p.some(x => x.t === 'neq'))) { const pts = parts.map(p => one(p)[0].b).sort((x, y) => x - y); return { t: 'ivl', v: [-Infinity, ...pts].map((a, i) => ({ a, b: pts[i] ?? Infinity, lc: false, rc: false })) }; }
  return { t: 'ivl', v: parts.flatMap(one) };
}
function toIvl(v: V): Iv[] {
  if (v.t === 'ivl') return v.v;
  if (v.t === 'tup' && v.v.length === 2 && v.o === '(' && v.c === ')') return [{ a: num(v.v[0]), b: num(v.v[1]), lc: false, rc: false }];
  if (v.t === 'set') return v.v.map(x => ({ a: num(x), b: num(x), lc: true, rc: true }));
  if (v.t === 'list') return v.v.flatMap(toIvl);
  throw new MathError('An interval like (0, 2] is expected.');
}
function readMatrix(t: Tok[]): V { void t; throw new MathError('matrix'); }

/** Reads \begin{bmatrix}…\end{bmatrix} into LaTeX cells (deck answers only). */
export function matrixCells(tex: string): string[][] | null {
  const m = /^\s*(?:\\left)?[([]?\s*\\begin\{([bpv]?matrix|array)\}(?:\{[^}]*\})?([\s\S]*?)\\end\{\1\}\s*(?:\\right)?[)\]]?\s*$/.exec(tex); if (!m || /\\begin/.test(m[2])) return null;
  const rows = m[2].replace(/&amp;/g, '&').split(/\\\\(?:\[[^\]]*\])?/).map(r => r.trim()).filter(Boolean).map(r => r.split('&').map(c => c.trim()));
  return rows.every(r => r.length === rows[0].length && r.every(Boolean)) ? rows : null;
}

export function sameValue(u: V, c: V): Verdict {
  if (c.t === 'raw' || u.t === 'raw') return { ok: c.t === 'raw' && u.t === 'raw' ? c.s.toLowerCase() === u.s.toLowerCase() : false };
  if (c.t === 'x') return u.t === 'x' ? same(u.n, c.n) : { ok: false };
  if (c.t === 'tup') {
    if (u.t === 'set') return { ok: false, near: 'Use round brackets here: the order matters.' };
    if (u.t === 'ivl') u = { t: 'tup', v: u.v.flatMap(i => [i.a, i.b].map(v => ({ t: 'x', n: { k: 'n', v } } as V))) };
    if (u.t !== 'tup' && u.t !== 'list') return { ok: false, near: `${c.v.length} values are expected, separated by commas.` };
    const uv = u.v; if (uv.length !== c.v.length) return { ok: false, near: `${c.v.length} values are expected, you gave ${uv.length}.` };
    const r = c.v.map((x, i) => sameValue(uv[i], x)); const n = r.filter(x => x.ok).length;
    if (n === c.v.length) return { ok: true, round: r.some(x => x.round) };
    if (match(uv, c.v).length === c.v.length) return { ok: false, near: 'These are the right values in the wrong order.' };
    if (r.every(x => x.ok || /sign/.test(x.near || ''))) return { ok: false, near: 'The numbers are right. Check the signs.' };
    return { ok: false, near: n ? `${n} of ${c.v.length} values are right.` : undefined };
  }
  if (c.t === 'set' || c.t === 'list') {
    if (u.t === 'x' && c.v.length === 1) u = { t: 'set', v: [u] };
    if (u.t === 'ivl') return { ok: false, near: 'List the elements in curly brackets: {1, 2}.' };
    if (u.t === 'x') u = { t: 'set', v: [u] };
    if (u.t === 'mat') return { ok: false };
    const uv = uniq(u.v), cv = uniq(c.v), hit = match(uv, cv).length;
    if (hit === cv.length && uv.length === cv.length) return { ok: true };
    if (hit === uv.length) return { ok: false, near: `What you listed is right, but ${cv.length - hit === 1 ? 'one element is' : 'some elements are'} missing.` };
    if (hit === cv.length) return { ok: false, near: `You have every element, plus ${uv.length - hit} that ${uv.length - hit === 1 ? "doesn't" : "don't"} belong.` };
    return { ok: false, near: hit ? `${hit} of yours ${hit === 1 ? 'is' : 'are'} right.` : undefined };
  }
  if (c.t === 'ivl') {
    const a = norm(toIvl(u)), b = norm(c.v); const eq = (x: number, y: number) => x === y || Math.abs(x - y) < 1e-8 * Math.max(1, Math.abs(y));
    if (a.length === b.length && a.every((x, i) => eq(x.a, b[i].a) && eq(x.b, b[i].b))) return a.every((x, i) => x.lc === b[i].lc && x.rc === b[i].rc) ? { ok: true } : { ok: false, near: 'The end points are right. Check which ones are included: [ ] or ( ).' };
    return { ok: false, near: a.length !== b.length ? `${b.length === 1 ? 'One interval is' : b.length + ' intervals are'} expected.` : undefined };
  }
  return { ok: false };
}
const uniq = (v: V[]) => v.filter((x, i) => !v.slice(0, i).some(y => { try { return sameValue(y, x).ok; } catch { return false; } }));
function match(u: V[], c: V[]): [number, number][] { const used = new Set<number>(), out: [number, number][] = []; u.forEach((x, i) => { const j = c.findIndex((y, k) => !used.has(k) && sameValue(x, y).ok); if (j >= 0) { used.add(j); out.push([i, j]); } }); return out; }
function norm(v: Iv[]): Iv[] {
  const s = v.filter(i => i.a < i.b || (i.a === i.b && i.lc && i.rc)).sort((x, y) => x.a - y.a || Number(y.lc) - Number(x.lc)).map(i => ({ ...i, lc: i.lc && Number.isFinite(i.a), rc: i.rc && Number.isFinite(i.b) })), o: Iv[] = [];
  for (const i of s) { const l = o[o.length - 1]; if (l && (i.a < l.b || (i.a === l.b && (i.lc || l.rc)))) { if (i.b > l.b || (i.b === l.b && i.rc)) { l.b = i.b; l.rc = i.rc; } } else o.push(i); }
  return o;
}

// ---------- bases: same span ----------
function rank(M: number[][]): number {
  const A = M.map(r => r.slice()); let r = 0; const n = A[0]?.length || 0;
  for (let c = 0; c < n && r < A.length; c++) { let p = r; for (let i = r; i < A.length; i++) if (Math.abs(A[i][c]) > Math.abs(A[p][c])) p = i; if (Math.abs(A[p][c]) < 1e-9) continue; [A[r], A[p]] = [A[p], A[r]]; for (let i = r + 1; i < A.length; i++) { const f = A[i][c] / A[r][c]; for (let j = c; j < n; j++) A[i][j] -= f * A[r][j]; } r++; }
  return r;
}
function sameSpan(u: number[][], c: number[][], gen = false): Verdict {
  if (u.some(r => r.some(x => !Number.isFinite(x)))) return { ok: false };
  if (u[0].length !== c[0].length) return { ok: false, near: `Each vector needs ${c[0].length} entries.` };
  const ru = rank(u), rc = rank(c), all = rank([...u, ...c]);
  if (!gen && ru < u.length) return { ok: false, near: 'Your vectors are linearly dependent, so they are not a basis.' };
  if (all > rc) return { ok: false, near: u.length === c.length ? 'At least one of your vectors is not in the space.' : undefined };
  if (ru < rc) return { ok: false, near: 'All your vectors are in the space, but you need more of them.' };
  return { ok: true };
}

// ---------- letters that are matrices: AB and BA differ ----------
type M2 = [number, number, number, number];
function evM(n: N, e: Record<string, M2>): M2 {
  const id = (k: number): M2 => [k, 0, 0, k], mm = (a: M2, b: M2): M2 => [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3]];
  if (n.k === 'n') return id(n.v); if (n.k === 's') { if (n.n === 'I') return id(1); if (!e[n.n]) throw new MathError(`"${n.n}" is not one of the matrices here.`); return e[n.n]; }
  if (n.k === '+') return n.a.map(x => evM(x, e)).reduce((a, b) => a.map((v, i) => v + b[i]) as M2); if (n.k === '*') return n.a.map(x => evM(x, e)).reduce(mm);
  if (n.k === '-') return evM(n.a, e).map(v => -v) as M2; if (n.k === '^' && n.b.k === 'n') { let r = id(1); const a = evM(n.a, e); for (let i = 0; i < n.b.v; i++) r = mm(r, a); return r; }
  if (n.k === '^' && n.b.k === 's' && n.b.n === 'T') { const a = evM(n.a, e); return [a[0], a[2], a[1], a[3]]; }
  throw new MathError('Use only sums and products of the matrices.');
}
const MATS: Record<string, M2> = { A: [1.3, -2, .7, 3], B: [2, 1.1, -1, .4], C: [-.6, 2.5, 1.9, 1] };

const cyc = (t: Tok[]) => { const m: Record<string, string> = {}; let c: string[] | null = null; for (const x of t) { if (x.t === '(') c = []; else if (x.t === ')') { c?.forEach((v, i) => { if (c!.length > 1) m[v] = c![(i + 1) % c!.length]; }); c = null; } else if (x.t === 'n' && c) c.push(...x.v!); else if (x.t !== ',') throw new MathError('Write cycles as (12)(45).'); } if (c) throw new MathError('A bracket is not closed.'); return JSON.stringify(Object.keys(m).sort().map(k => k + m[k])); };
const plainTxt = (s: string) => s.replace(/[^A-Za-z0-9]/g, '').toUpperCase();

// ---------- one blank ----------
export type Given = string | number | string[][] | { p: number; v: string } | null | undefined;
export interface Result extends Verdict { cells?: boolean[][] }
const squash = (t: Tok[]) => t.map(x => x.v ?? x.t).join(' ');

/** Decimal comma: "0,5" in a one-number blank is 0.5. */
export const comma = (tex: string) => tex.replace(/(\d)\s*(?:\{,\}|,)\s*(\d)/g, '$1.$2');

export function checkPart(s: Spec, g: Given, qMath: string[] = []): Result {
  if (isPlay(s)) return checkPlay(s, g);
  if (s.t === 'x' && s.or) { const a = one(s, g, qMath); if (a.ok || !pair(g)) return a; return one({ t: 'tup', v: s.or }, g, qMath); }
  return one(s, g, qMath);
}
/** Something like (1, 2), typed as one group? */
const pair = (g: Given) => { if (typeof g !== 'string') return false; const t = stripEq(tokens(comma(g))); return splitTop(t, ',').length > 1 || (wrapped(t) && splitTop(t.slice(1, -1), ',').length > 1); };
function one(s: Spec, g: Given, qMath: string[]): Result {
  if (isPlay(s)) return checkPlay(s, g);
  try {
    if (s.t === 'none') return { ok: g === 'DNE' }; if (g === 'DNE') return { ok: false };
    if (s.t === 'txt') { const u = plainTxt(g as string || ''); if (!u) throw new MathError('Type an answer first.'); const c = plainTxt(s.v); if (u === c) return { ok: true }; let n = 0; for (let i = 0; i < c.length; i++) if (u[i] === c[i]) n++; return { ok: false, near: u.length !== c.length ? `${c.length} characters are expected (without spaces), you gave ${u.length}.` : n ? `${n} of ${c.length} characters are right.` : undefined }; }
    if (s.t === 'cyc') return { ok: cyc(tokens(g as string || '')) === cyc(tokens(s.v)) };
    if (s.t === 'lin') {
      const v = readValue(tokens(g as string)); if (v.t !== 'tup' && v.t !== 'list') throw new MathError(`Type ${s.a.length} whole numbers, like (2, -1).`);
      const n = v.v.map(num); if (n.length !== s.a.length || n.some(x => !Number.isInteger(x))) return { ok: false, near: `${s.a.length} whole numbers are expected.` };
      const r = n.reduce((a, x, i) => a + x * s.a[i], 0); return r === s.b ? { ok: true } : { ok: false, near: `Yours gives ${r}, but it should be ${s.b}.` };
    }
    if (s.t === 'pick') {
      const p = typeof g === 'object' && g && 'p' in g ? g.p : (g as number); if (p !== s.v) return { ok: false };
      if (s.then) return checkPart(s.then, (g as any)?.v ?? '', qMath); return { ok: true };
    }
    if (s.t === 'mat') {
      const G = (g as string[][]) || []; let round = false;
      if (!G.length || G.some(r => r.some(c => !c.trim()))) return { ok: false, need: 'Fill in every entry.' };
      if (G.length !== s.v.length || G[0].length !== s.v[0].length) return { ok: false, near: 'The matrix has a different size.' };
      const cells = s.v.map((r, i) => r.map((c, j) => { const v = same(parseTokens(tokens(comma(G?.[i]?.[j] || ''))), parseTokens(tokens(c))); if (v.round) round = true; return v.ok; }));
      if (cells.every(r => r.every(Boolean))) return { ok: true, round };
      const n = cells.flat().filter(Boolean).length, tot = cells.flat().length;
      if (s.v.length === s.v[0].length && s.v.length > 1 && s.v.every((r, i) => r.every((_, j) => same(parseTokens(tokens(comma(G[j][i]))), parseTokens(tokens(s.v[i][j]))).ok))) return { ok: false, cells, near: 'That is the transpose. Swap rows and columns.' };
      return { ok: false, cells, near: `${n} of ${tot} entries are right.` };
    }
    if (s.t === 'x') {
      const raw = (g as string) || ''; if (!s.fn && wrapped(stripEq(tokens(raw))) && pair(g)) throw new MathError('One value is expected here, not several in brackets.');
      const ut = subs(tokens(comma(raw)), s.v + (s.or || '')), u = parseTokens(stripEq(ut), s.fn), c = parseTokens(tokens(s.v), s.fn);
      if (s.nc) { const a = evM(u, MATS), b = evM(c, MATS); if (a.every((x, i) => Math.abs(x - b[i]) < 1e-9)) return size(u) < size(c) - 2 && size(u) < 8 ? { ok: false, need: 'That is right, but it is not expanded yet.' } : { ok: true }; const w = same(u, c); return { ok: false, near: w.ok ? 'For matrices AB and BA are different, so you cannot combine them.' : w.near }; }
      if (s.deg) { const a = ev(u), b = ev(c); const inDeg = ut.some(x => x.t === 'circ') ? a * 180 / Math.PI : a; if (Math.abs(inDeg - b) < .06 || Math.abs(a - b * Math.PI / 180) < 1e-3) return { ok: true }; return { ok: false, near: Math.abs(((inDeg - b) % 360 + 360) % 360) < .06 ? 'Right direction, but give the angle between 0 and 360 degrees.' : undefined }; }
      if (s.dec && ut.some(x => x.t === 'sqrt' || x.t === '^')) return { ok: false, need: 'Give the decimal number here.' };
      if (s.tol) { const a = ev(u), b = ev(c); return Math.abs(a - b) <= s.tol ? { ok: true, note: s.dec ? 'Rounded values count.' : 'Values close to this one count too.' } : { ok: false }; }
      if (s.le) { const a = ev(u), b = ev(c); if (a > 0 && a < b * (1 - 1e-9)) return { ok: true, note: `This works. The largest possible value is ${b}.` }; }
      if (s.anti === 2) { const w = same(u, c, { anti: true }); if (w.need) return { ok: true }; return w; }
      const r: Result = same(u, c, { mod: s.mod, anti: !!s.anti });
      if (r.ok) {
        const su = squash(ut); const copied = size(u) >= 4 && squash(tokens(s.v)) !== su && qMath.some(q => squash(tokens(q)) === su || (su.length > 8 && squash(tokens(q)).includes(su)));
        if (copied && size(u) > size(c)) return { ok: false, need: 'That has the right value, but it is still the question. Work it out.' };
        if (size(u) > 2.5 * size(c) + (vars(c).size ? 10 : 5)) return { ok: false, need: 'Right value. Now simplify it.' };
      }
      return r;
    }
    if (s.t === 'span') {
      const v = readValue(tokens(g as string)); const vs = v.t === 'set' || v.t === 'list' ? v.v : [v];
      const M = vs.map(x => { if (x.t !== 'tup') throw new MathError('Write each vector as (1, 0, 2), separated by commas.'); return x.v.map(num); });
      return sameSpan(M, s.v.map(r => r.map(c => ev(parseTokens(tokens(c))))), !!s.gen);
    }
    let ut = subs(stripEq(tokens(g as string)), s.v); if (s.t === 'tup' && s.by) ut = ut.map(x => x.t === '*' ? { t: ',' } : x); let u = readValue(ut), c = readValue(tokens(s.v));
    if (s.t === 'ivl' && c.t !== 'ivl') c = { t: 'ivl', v: toIvl(c) };
    return sameValue(u, c);
  } catch (e) { if (e instanceof MathError) return { ok: false, need: e.message }; throw e; }
}
/** Typing x4 means x_4 when the answer uses numbered letters. */
function subs(t: Tok[], right: string): Tok[] {
  const names = new Set([...right.matchAll(/([a-zA-Z])_\{?(\d)\}?/g)].map(m => m[1] + m[2])); if (!names.size) return t;
  const out: Tok[] = []; for (let i = 0; i < t.length; i++) { const a = t[i], b = t[i + 1]; if (a.t === 's' && b?.t === 'n' && b.v!.length === 1 && names.has(a.v! + b.v)) { out.push(a, { t: '_' }, b); i++; } else out.push(a); } return out;
}
/** "x = 3" is read as "3". */
function stripEq(t: Tok[]): Tok[] { const p = splitTop(t, '='); return p.length === 2 && p[0].length <= 6 ? p[1] : t; }

/** Can this input be read at all? Drives the "Read as" line under a blank. */
export function readable(s: Spec, g: string): { ok: boolean; msg?: string; tex?: string } {
  if (!g.trim()) return { ok: false };
  try {
    if (s.t === 'x') { const c = comma(g); parseTokens(stripEq(tokens(c)), s.fn); return { ok: true, tex: c }; }
    if (s.t === 'cyc') { cyc(tokens(g)); return { ok: true, tex: g }; }
    const v = readValue(stripEq(tokens(g)).map(x => s.t === 'tup' && s.by && x.t === '*' ? { t: ',' } : x)); if (s.t === 'ivl') toIvl(v); return { ok: true, tex: g };
  } catch (e) { return { ok: false, msg: e instanceof MathError ? e.message : undefined }; }
}
export { clean };
