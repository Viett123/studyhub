/** Ovaltine maths core: LaTeX -> tree -> numbers.
 *  Small on purpose. It only has to answer one question well: do two answers mean the same thing?
 *  Used twice: in the browser (to check what you typed) and in tools/ovaltine/build.mjs (to read the deck answers). */

export type N =
  | { k: 'n'; v: number; d?: number }            // number; d = decimals as written
  | { k: 's'; n: string }                        // letter
  | { k: '+' | '*'; a: N[] }
  | { k: '-'; a: N }
  | { k: '/' | '^'; a: N; b: N }
  | { k: 'f'; f: string; a: N[] };               // named function

/** Raised when something can't be read; the message is shown to the learner. */
export class MathError extends Error { }

const FN = new Set(['sin', 'cos', 'tan', 'cot', 'sec', 'csc', 'arcsin', 'arccos', 'arctan', 'sinh', 'cosh', 'tanh', 'ln', 'log', 'exp', 'gcd', 'max', 'min', 'arcsec', 'arccot', 'arccsc', 'lg', 'sgn', 'det']);
const GREEK = new Set('alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi rho sigma tau phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma Phi Psi Omega ell'.split(' '));
const DROP = new Set(['left', 'right', 'mleft', 'mright', 'big', 'Big', 'bigl', 'bigr', 'Bigl', 'Bigr', 'bigg', 'Bigg', 'biggl', 'biggr', 'Biggl', 'Biggr', 'displaystyle', 'textstyle', 'limits', ',', ';', '!', ':', '>', 'quad', 'qquad', ' ', 'middle', 'thinspace', 'nobreak', '%']);
const ALIAS: Record<string, string> = { dfrac: 'frac', tfrac: 'frac', cfrac: 'frac', lbrack: '[', rbrack: ']', lbrace: '\\{', rbrace: '\\}', '{': '\\{', '}': '\\}', lvert: '|', rvert: '|', vert: '|', mid: '|', times: '*', cdot: '*', ast: '*', div: '/', exponentialE: 'e', operatornamewithlimits: 'operatorname', emptyset: 'varnothing', le: 'leq', ge: 'geq', lt: '<', gt: '>', ne: 'neq', R: 'reals', colon: ':', dbinom: 'binom', tbinom: 'binom', placeholder: 'placeholder', arsinh: 'arcsinh' };

export type Tok = { t: string; v?: string };

/** Removes styling that never changes the meaning. */
export function clean(tex: string): string {
  let s = tex.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/&nbsp;/g, ' ');
  s = s.replace(/\\bbox\[[^\]]*\]/g, '').replace(/\\color\{[^}]*\}/g, '').replace(/\\(?:textcolor)\{[^}]*\}/g, '');
  s = s.replace(/\\(?:mathbf|boldsymbol|mathrm|mathit|mathcal|bm)\s*\{([a-zA-Z0-9])\}/g, '$1').replace(/\\(?:mathrm|textrm|text|operatorname)\s*\{\s*(sin|cos|tan|cot|sec|csc|ln|log|exp|gcd|arcsin|arccos|arctan|sinh|cosh|tanh)\s*\}/g, '\\$1 ');
  s = s.replace(/(\d)\\[,;! ](?=\d{3}(?!\d))/g, '$1').replace(/(\d)\{,\}(?=\d{3})/g, '$1');
  return s;
}

export function tokens(tex: string): Tok[] {
  const s = clean(tex), out: Tok[] = []; let i = 0;
  while (i < s.length) {
    const c = s[i];
    if (/\s/.test(c) || c === '~' || c === '&' || c === '%') { i++; continue; }
    if (c === '\\') {
      const m = /^\\([a-zA-Z]+)\*?|^\\(.)/.exec(s.slice(i)); if (!m) { i++; continue; }
      i += m[0].length; let w = m[1] ?? m[2];
      if (DROP.has(w)) continue;
      if (w === 'mathbb') { const g = /^\s*\{?([A-Z])\}?/.exec(s.slice(i)); if (g) { i += g[0].length; out.push(g[1] === 'R' ? { t: 'reals' } : { t: 's', v: 'bb' + g[1] }); continue; } }
      if (w === 'text' || w === 'textrm' || w === 'textbf' || w === 'mathrm' || w === 'operatorname' || w === 'mathsf' || w === 'mathtt') {
        const g = /^\s*\{([^{}]*)\}/.exec(s.slice(i)); if (g) { i += g[0].length; const x = g[1].trim(); if (x) out.push({ t: 'text', v: x }); continue; }
      }
      w = ALIAS[w] ?? w;
      if (w.length === 1 && !/[a-zA-Z]/.test(w)) out.push({ t: w });
      else if (w === 'e') out.push({ t: 's', v: 'e' });
      else if (w === 'pi') out.push({ t: 's', v: 'pi' });
      else if (GREEK.has(w)) out.push({ t: 's', v: w });
      else out.push({ t: w });
      continue;
    }
    const num = /^(\d+(?:\.\d+)?|\.\d+)/.exec(s.slice(i));
    if (num) { out.push({ t: 'n', v: num[1] }); i += num[1].length; continue; }
    if (/[a-zA-Z]/.test(c)) { out.push({ t: 's', v: c }); i++; continue; }
    if (c === '−' || c === '–') out.push({ t: '-' });
    else if (c === '×' || c === '·') out.push({ t: '*' });
    else if (c === '÷') out.push({ t: '/' });
    else if (c === '∞') out.push({ t: 'infty' });
    else if (c === '∪') out.push({ t: 'cup' });
    else if (c === '∅') out.push({ t: 'varnothing' });
    else if (c === 'π') out.push({ t: 's', v: 'pi' });
    else if (c === '√') out.push({ t: 'sqrt' });
    else out.push({ t: c });
    i++;
  }
  return out;
}

class P {
  t: Tok[]; i = 0; abs = 0; fns: Set<string>;
  constructor(t: Tok[], fns = '') { this.t = t; this.fns = new Set(fns); }
  get c() { return this.t[this.i]; }
  is(...x: string[]) { return !!this.c && x.includes(this.c.t); }
  eat(x: string) { if (this.is(x)) { this.i++; return true; } return false; }
  need(x: string) { if (!this.eat(x)) throw new MathError(x === ')' ? 'A bracket is not closed.' : x === '|' ? 'An absolute value bar is not closed.' : 'Something is missing here.'); }
  expr(): N {
    const a: N[] = []; let neg = false;
    while (this.is('+', '-')) { if (this.c.t === '-') neg = !neg; this.i++; }
    let x = this.term(); a.push(neg ? { k: '-', a: x } : x);
    while (this.is('+', '-')) { neg = false; while (this.is('+', '-')) { if (this.c.t === '-') neg = !neg; this.i++; } x = this.term(); a.push(neg ? { k: '-', a: x } : x); }
    return a.length === 1 ? a[0] : { k: '+', a };
  }
  starts() {
    const c = this.c; if (!c) return false;
    if (c.t === '|') return this.abs === 0;
    return ['n', 's', '(', '[', '{', 'frac', 'sqrt', 'binom', 'infty', 'lfloor', 'lceil'].includes(c.t) || FN.has(c.t);
  }
  term(): N {
    let x = this.factor();
    for (; ;) {
      if (this.eat('*')) { let neg = false; while (this.is('+', '-')) { if (this.c.t === '-') neg = !neg; this.i++; } const y = this.factor(); x = mul(x, neg ? { k: '-', a: y } : y); }
      else if (this.is('/', ':')) { this.i++; let neg = false; while (this.is('+', '-')) { if (this.c.t === '-') neg = !neg; this.i++; } const y = this.factor(); x = { k: '/', a: x, b: neg ? { k: '-', a: y } : y }; }
      else if (this.starts()) x = mul(x, this.factor());
      else return x;
    }
  }
  factor(): N { return this.post(this.base()); }
  post(x: N): N {
    for (; ;) {
      if (this.eat('^')) {
        if (this.is('circ')) { this.i++; x = { k: '/', a: mul(x, { k: 's', n: 'pi' }), b: { k: 'n', v: 180 } }; continue; }
        if (this.is('{') && this.t[this.i + 1]?.t === 'circ' && this.t[this.i + 2]?.t === '}') { this.i += 3; x = { k: '/', a: mul(x, { k: 's', n: 'pi' }), b: { k: 'n', v: 180 } }; continue; }
        x = { k: '^', a: x, b: this.arg() };
      } else if (this.is('!')) { this.i++; x = { k: 'f', f: 'fact', a: [x] }; }
      else if (this.is("'", 'prime')) throw new MathError('Write the derivative itself, without the prime sign.');
      else return x;
    }
  }
  /** one LaTeX argument: {…} or a single token */
  arg(): N {
    if (this.eat('{')) { if (this.is('}')) throw new MathError('An empty box is left in your answer.'); const s = this.abs; this.abs = 0; const x = this.expr(); this.abs = s; this.need('}'); return x; }
    if (this.is('-')) { this.i++; return { k: '-', a: this.arg() }; }
    const c = this.c; if (!c) throw new MathError('Something is missing at the end.');
    if (c.t === 'n' && c.v!.length > 1) { const d = c.v![0]; this.t[this.i] = { t: 'n', v: c.v!.slice(1) }; return { k: 'n', v: +d }; }
    return this.base();
  }
  sub(): string {
    if (!this.eat('_')) return '';
    if (this.eat('{')) { let s = ''; while (this.c && !this.is('}')) { s += this.c.v ?? this.c.t; this.i++; } this.need('}'); return '_' + s; }
    const c = this.c; if (!c) return ''; this.i++; return '_' + (c.v ?? c.t);
  }
  base(): N {
    const c = this.c; if (!c) throw new MathError('Something is missing at the end.');
    if (c.t === 'n') { this.i++; const p = c.v!.indexOf('.'); return p >= 0 ? { k: 'n', v: +c.v!, d: c.v!.length - p - 1 } : { k: 'n', v: +c.v! }; }
    if (c.t === 's') {
      this.i++; const s = this.sub();
      if (this.fns.has(c.v! + s)) {
        const at = this.i; let d = 0; while (this.is("'", 'prime')) { d++; this.i++; }
        if (this.eat('^')) { const g = this.i; let q = 0; const br = this.eat('{'); while (this.is("'", 'prime')) { q++; this.i++; } if (br) this.eat('}'); if (q) d += q; else this.i = g - 1; }
        if (this.eat('(')) { const x = this.expr(); this.need(')'); return { k: 'f', f: 'any:' + c.v + s + d, a: [x] }; }
        this.i = at;
      }
      return { k: 's', n: c.v! + s };
    }
    if (c.t === 'infty') { this.i++; return { k: 'n', v: Infinity }; }
    if (c.t === '(' || c.t === '[') { this.i++; const s = this.abs; this.abs = 0; const x = this.expr(); this.abs = s; this.need(c.t === '(' ? ')' : ']'); return x; }
    if (c.t === '{') return this.arg();
    if (c.t === '|') { this.i++; this.abs++; const x = this.expr(); this.need('|'); this.abs--; return { k: 'f', f: 'abs', a: [x] }; }
    if (c.t === 'lfloor') { this.i++; const x = this.expr(); this.need('rfloor'); return { k: 'f', f: 'floor', a: [x] }; }
    if (c.t === 'lceil') { this.i++; const x = this.expr(); this.need('rceil'); return { k: 'f', f: 'ceil', a: [x] }; }
    if (c.t === 'frac') { this.i++; const a = this.arg(), b = this.arg(); return { k: '/', a, b }; }
    if (c.t === 'binom') { this.i++; const a = this.arg(), b = this.arg(); return { k: 'f', f: 'binom', a: [a, b] }; }
    if (c.t === 'sqrt') {
      this.i++; if (this.eat('[')) { const n = this.expr(); this.need(']'); return { k: 'f', f: 'root', a: [this.arg(), n] }; }
      return { k: 'f', f: 'root', a: [this.arg(), { k: 'n', v: 2 }] };
    }
    if (FN.has(c.t)) return this.fn(c.t);
    if (c.t === 'placeholder') throw new MathError('An empty box is left in your answer.');
    if (['lim', 'int', 'sum', 'prod', 'iint', 'oint'].includes(c.t)) throw new MathError('Type the result, not the ' + ({ lim: 'limit', int: 'integral', iint: 'integral', oint: 'integral', sum: 'sum', prod: 'product' } as any)[c.t] + ' itself.');
    if (c.t === 'pm' || c.t === 'mp') throw new MathError('Write both values separately, with a comma between them.');
    if ([')', ']', '}', '\\}'].includes(c.t)) throw new MathError('There is a closing bracket too many, or something is missing before it.');
    if (['*', '/', '^', '+', '-', ':'].includes(c.t)) throw new MathError('Something is missing next to a sign.');
    if (c.t === 'text') throw new MathError(`"${c.v}" is not maths I can read.`);
    throw new MathError(`I can't read "${c.t.replace(/^\\/, '')}" here.`);
  }
  fn(f: string): N {
    this.i++; let pow: N | null = null, base: N | null = null;
    for (let k = 0; k < 2; k++) { if (this.eat('^')) pow = this.arg(); else if (this.eat('_')) base = this.arg(); }
    let a: N[];
    if (this.is('(')) { this.i++; const s = this.abs; this.abs = 0; a = [this.expr()]; while (this.eat(',')) a.push(this.expr()); this.abs = s; this.need(')'); }
    else if (this.is('{', '[')) a = [this.base()];
    else {
      let x: N | null = null; let neg = false;
      while (this.is('-', '+') && !x) { if (this.c.t === '-') neg = !neg; this.i++; }
      // without brackets: sin 2x is sin(2x), but cos x·√(…) and ln x·½ are products, so a root or a fraction after a letter ends the argument
      while (this.c && this.starts() && !(x && (FN.has(this.c.t) || this.is('(', '[') || (this.is('sqrt', 'frac') && [...vars(x)].some(v => v !== 'pi' && v !== 'e'))))) { const y = this.factor(); x = x ? mul(x, y) : y; }
      if (!x) throw new MathError(`What is inside ${f}?`);
      a = [neg ? { k: '-', a: x } : x];
    }
    if (pow && isMinusOne(pow) && /^(sin|cos|tan|cot|sec|csc)$/.test(f)) { f = 'arc' + f; pow = null; }
    if (f === 'lg') { f = 'log'; }
    let r: N = f === 'exp' ? { k: '^', a: { k: 's', n: 'e' }, b: a[0] } : f === 'log' && base ? { k: '/', a: { k: 'f', f: 'ln', a }, b: { k: 'f', f: 'ln', a: [base] } } : { k: 'f', f, a };
    if (pow) r = { k: '^', a: r, b: pow };
    return r;
  }
}
const mul = (a: N, b: N): N => a.k === '*' ? { k: '*', a: [...a.a, b] } : { k: '*', a: [a, b] };
const isMinusOne = (n: N) => n.k === '-' && n.a.k === 'n' && n.a.v === 1;

/** fns: letters that stand for an unknown function in this question, as in y = f(x - 3). */
export function parseTokens(t: Tok[], fns = ''): N {
  if (!t.length) throw new MathError('Type an answer first.');
  const p = new P(t.map(x => ({ ...x })), fns); const x = p.expr();
  if (p.c) { if (p.is(')', ']', '}')) throw new MathError('There is a closing bracket too many.'); if (p.is('=')) throw new MathError('Type only the value, without "=".'); if (p.is(',')) throw new MathError('One value is expected here. For a decimal, use a point: 0.5'); throw new MathError(`I can't read "${p.c.v ?? p.c.t}" here.`); }
  return x;
}
export const parse = (tex: string) => parseTokens(tokens(tex));

// ---------- numbers ----------
const fact = (n: number) => { if (n < 0 || Math.abs(n - Math.round(n)) > 1e-9 || n > 170) return NaN; let r = 1; for (let i = 2; i <= Math.round(n); i++) r *= i; return r; };
const gcd2 = (a: number, b: number): number => { a = Math.abs(Math.round(a)); b = Math.abs(Math.round(b)); while (b) [a, b] = [b, a % b]; return a; };
/** p/q when the exponent is written as a fraction of whole numbers */
function ratio(n: N): [number, number] | null {
  if (n.k === 'n' && Number.isInteger(n.v)) return [n.v, 1];
  if (n.k === '-') { const r = ratio(n.a); return r ? [-r[0], r[1]] : null; }
  if (n.k === '/') { const a = ratio(n.a), b = ratio(n.b); if (!a || !b || !b[0]) return null; let p = a[0] * b[1], q = a[1] * b[0]; if (q < 0) { p = -p; q = -q; } const g = gcd2(p, q) || 1; return [p / g, q / g]; }
  return null;
}
export type Env = Record<string, number>;
export function ev(n: N, e: Env = {}): number {
  switch (n.k) {
    case 'n': return n.v;
    case 's': return n.n === 'pi' ? Math.PI : n.n === 'e' && !('e' in e) ? Math.E : n.n in e ? e[n.n] : NaN;
    case '+': { let s = 0; for (const x of n.a) s += ev(x, e); return s; }
    case '*': { let s = 1; for (const x of n.a) s *= ev(x, e); return s; }
    case '-': return -ev(n.a, e);
    case '/': return ev(n.a, e) / ev(n.b, e);
    case '^': {
      const a = ev(n.a, e), b = ev(n.b, e);
      if (a < 0 && !Number.isInteger(b)) { const r = ratio(n.b); if (r && r[1] % 2) return (r[0] % 2 ? -1 : 1) * Math.pow(-a, b); if (Math.abs(b - Math.round(b)) < 1e-9) return Math.pow(a, Math.round(b)); return NaN; }
      return Math.pow(a, b);
    }
    case 'f': {
      if (n.f.startsWith('any:')) { let h = 7; for (const c of n.f) h = (h * 31 + c.charCodeAt(0)) % 9973; const x = ev(n.a[0], e); return Math.sin(x * (1 + h % 7 / 10) + h % 5) + x * x * (1 + h % 11) / 9 + x * (h % 13) / 17 + 20; }
      const v = n.a.map(x => ev(x, e)), x = v[0];
      switch (n.f) {
        case 'sin': return Math.sin(x); case 'cos': return Math.cos(x); case 'tan': return Math.tan(x);
        case 'cot': return 1 / Math.tan(x); case 'sec': return 1 / Math.cos(x); case 'csc': return 1 / Math.sin(x);
        case 'arcsin': return Math.asin(x); case 'arccos': return Math.acos(x); case 'arctan': return Math.atan(x);
        case 'arccot': return Math.PI / 2 - Math.atan(x); case 'arcsec': return Math.acos(1 / x); case 'arccsc': return Math.asin(1 / x);
        case 'sinh': return Math.sinh(x); case 'cosh': return Math.cosh(x); case 'tanh': return Math.tanh(x);
        case 'ln': return x > 0 ? Math.log(x) : x === 0 ? -Infinity : NaN; case 'log': return x > 0 ? Math.log10(x) : NaN;
        case 'abs': return Math.abs(x); case 'floor': return Math.floor(x + 1e-12); case 'ceil': return Math.ceil(x - 1e-12); case 'sgn': return Math.sign(x);
        case 'root': { const r = v[1]; if (x < 0) return Math.round(r) === r && r % 2 ? -Math.pow(-x, 1 / r) : NaN; return Math.pow(x, 1 / r); }
        case 'fact': return fact(x); case 'gcd': return v.reduce(gcd2); case 'max': return Math.max(...v); case 'min': return Math.min(...v);
        case 'binom': return fact(x) / fact(v[1]) / fact(x - v[1]);
      }
    }
  }
  return NaN;
}

export function vars(n: N, out = new Set<string>()): Set<string> {
  if (n.k === 's') { if (n.n !== 'pi' && n.n !== 'e') out.add(n.n); }
  else if (n.k === '+' || n.k === '*' || n.k === 'f') n.a.forEach(x => vars(x, out));
  else if (n.k === '-') vars(n.a, out);
  else if (n.k === '/' || n.k === '^') { vars(n.a, out); vars(n.b, out); }
  return out;
}
export function size(n: N): number {
  if (n.k === 'n' || n.k === 's') return 1;
  if (n.k === '-') return size(n.a);
  if (n.k === '+' || n.k === '*' || n.k === 'f') return 1 + n.a.reduce((a, x) => a + size(x), 0);
  return n.k === '/' || n.k === '^' ? 1 + size(n.a) + size(n.b) : 1;
}
/** Decimals written anywhere in the tree (undefined = all exact). */
export function decimals(n: N): number | undefined {
  let m: number | undefined; const go = (x: N) => { if (x.k === 'n') { if (x.d != null) m = Math.max(m ?? 0, x.d); } else if (x.k === '-') go(x.a); else if (x.k === '+' || x.k === '*' || x.k === 'f') x.a.forEach(go); else if (x.k === '/' || x.k === '^') { go(x.a); go(x.b); } };
  go(n); return m;
}

const INTS = new Set(['n', 'k', 'm', 'N', 'j']);
/** Fixed sample points, so the same answer always gets the same verdict. */
export function samples(names: string[]): Env[] {
  const out: Env[] = []; let s = 987654321; const rnd = () => { s = (s * 1103515245 + 12345) & 0x7fffffff; return s / 0x7fffffff; };
  for (let i = 0; i < 36; i++) {
    const e: Env = {}; names.forEach((v, j) => {
      const b = v.split('_')[0]; if (INTS.has(b)) { e[v] = 1 + (i * (j + 1) + j) % 9; return; }
      const z = rnd(); const mode = (i + (j ? Math.floor(rnd() * 5) : 0)) % 6;
      e[v] = mode === 0 ? .05 + .9 * z : mode === 1 ? 1.05 + 1.9 * z : mode === 2 ? -(.05 + .9 * z) : mode === 3 ? 3 + 5 * z : mode === 4 ? -(1.05 + 3 * z) : .3 + .4 * z;
    }); out.push(e);
  }
  return out;
}
const near = (a: number, b: number, rel = 1e-8) => a === b || (Number.isFinite(a) && Number.isFinite(b)) && Math.abs(a - b) <= rel * Math.max(1e-3, Math.abs(a), Math.abs(b));

export type Verdict = { ok: boolean; note?: string; near?: string; round?: boolean; need?: string };

/** Compare a typed expression u with the right one c. */
export function same(u: N, c: N, o: { mod?: number; anti?: boolean } = {}): Verdict {
  const vu = vars(u), vc = vars(c);
  const extra = [...vu].filter(x => !vc.has(x));
  if (!vc.size) {
    if (extra.length) return { ok: false, near: `The answer is a number, but yours still contains ${extra[0]}.` };
    const a = ev(u), b = ev(c);
    if (Number.isNaN(a)) return { ok: false, near: 'This has no real value. Check for a division by zero or a root of a negative number.' };
    if (o.mod) { if (Number.isInteger(+a.toFixed(9)) && ((Math.round(a) - Math.round(b)) % o.mod) === 0) return { ok: true, note: Math.round(a) !== Math.round(b) ? `Same residue as ${Math.round(b)} modulo ${o.mod}.` : undefined }; return { ok: false }; }
    if (Number.isInteger(b) && Math.abs(b) < 1e15 && Math.abs(b) > 1e6 ? Math.abs(a - b) < 1e-3 : near(a, b)) return { ok: true };
    if (!Number.isFinite(a) || !Number.isFinite(b)) return { ok: false, near: a === -b ? 'Right idea, wrong sign.' : undefined };
    const du = decimals(u), dc = decimals(c);
    const sig = (d: number, x: number) => d + Math.floor(Math.log10(Math.abs(x) || 1)) + 1;
    if (du != null || dc != null) {
      const d = Math.min(du ?? 99, dc ?? 99);
      if (Math.abs(a - b) <= .5000001 * Math.pow(10, -d) + (dc != null && (du == null || du >= dc) ? .6 * Math.pow(10, -dc) : 0)) {
        if (sig(d, b) >= 3 || d >= 2) return { ok: true, round: true };
        return { ok: false, near: 'Right so far, but rounded too much. Give at least two decimals, or the exact value.' };
      }
    }
    if (near(a, -b)) return { ok: false, near: 'The size is right. Check the sign.' };
    if (b && near(a, 1 / b)) return { ok: false, near: 'Your fraction is upside down.' };
    if (near(a, b * 180 / Math.PI)) return { ok: false, near: 'That looks like degrees. Use radians.' };
    if (Math.abs(a - b) <= .02 * Math.abs(b)) return { ok: false, near: 'Very close. Check your rounding or a small arithmetic slip.' };
    return { ok: false };
  }
  // with letters: compare at sample points
  const names = [...new Set([...vu, ...vc])].sort();
  const C = o.anti ? 'C' : ''; const pts = samples(names); let ok = 0, bad = 0, lost = 0; const r: number[] = [], diff: number[] = [];
  for (const e of pts) {
    if (C) e[C] = 0; const a = ev(u, e), b = ev(c, e);
    if (!Number.isFinite(b)) continue; if (!Number.isFinite(a)) { lost++; continue; }
    if (near(a, b, 1e-7)) ok++; else bad++;
    r.push(b ? a / b : NaN); diff.push(a - b);
  }
  if (o.anti && diff.length >= 4) {
    const flat = diff.every(x => near(x, diff[0], 1e-6) || Math.abs(x - diff[0]) < 1e-7);
    if (flat) return vu.has('C') || vu.has('c') || vu.has('K') ? { ok: true } : { ok: false, need: 'Right function. An indefinite integral also needs + C.' };
  }
  if (!bad && ok >= 4) return { ok: true, note: lost > 2 ? 'Same formula, but yours is defined for fewer values. Watch the domain (for example ln|x| instead of ln x).' : undefined };
  if (!ok && !bad) return { ok: false, near: 'I could not compare this. Check for a division by zero.' };
  if (extra.length) return { ok: false, near: `Your answer contains ${extra[0]}, which is not in the expected one.` };
  const missing = [...vc].filter(x => !vu.has(x)); if (missing.length) return { ok: false, near: `The answer depends on ${missing.join(' and ')}.` };
  const rr = r.filter(Number.isFinite);
  if (rr.length >= 5) {
    if (rr.every(x => near(x, -1, 1e-6))) return { ok: false, near: 'Everything is right except the sign.' };
    if (rr.every(x => near(x, rr[0], 1e-6))) return { ok: false, near: 'You are only off by a constant factor. Look for a number you dropped or added.' };
    if (rr.every(x => near(Math.abs(x), 1, 1e-6))) return { ok: false, near: 'Very close. A sign is wrong for some values.' };
  }
  if (diff.length >= 5 && diff.every(x => near(x, diff[0], 1e-6))) return { ok: false, near: 'You are only off by a constant that was added or left out.' };
  return { ok: false };
}
