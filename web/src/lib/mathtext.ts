/** Typed maths -> real formulas.
 *  Lesson text is written as "x₁ + √2·x₂ = 7^(1/3)" inside ordinary sentences. This finds the formulas in a sentence and
 *  turns each into LaTeX. It never guesses: what it can't read stays exactly as it was typed.
 *  You can also write LaTeX directly in any content: \( … \). */

import katex from 'katex';
const SUP: Record<string, string> = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁺': '+', '⁻': '-', '⁽': '(', '⁾': ')', 'ⁿ': 'n', 'ˣ': 'x', 'ᵏ': 'k', 'ᵐ': 'm', 'ʳ': 'r', 'ᵗ': 't', 'ᵃ': 'a', 'ᵇ': 'b', 'ᵈ': 'd', 'ᵉ': 'e', 'ⁱ': 'i', 'ʲ': 'j', 'ᵖ': 'p', 'ᵘ': 'u', 'ᵛ': 'v', 'ʸ': 'y', 'ᵀ': 'T', 'ᶜ': 'c', 'ˢ': 's', 'ʷ': 'w', 'ᶻ': 'z', 'ᴺ': 'N', 'ᴹ': 'M', '˙': '\\cdot ' };
const SUB: Record<string, string> = { '₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5', '₆': '6', '₇': '7', '₈': '8', '₉': '9', '₊': '+', '₋': '-', '₌': '=', 'ₙ': 'n', 'ₖ': 'k', 'ᵢ': 'i', 'ⱼ': 'j', 'ₘ': 'm', 'ₓ': 'x', 'ₐ': 'a', 'ₑ': 'e', 'ₕ': 'h', 'ₗ': 'l', 'ₚ': 'p', 'ₛ': 's', 'ₜ': 't', 'ᵣ': 'r', 'ᵤ': 'u', 'ᵥ': 'v', 'ₒ': 'o', '₍': '(', '₎': ')' };
const GREEK: Record<string, string> = { α: 'alpha', β: 'beta', γ: 'gamma', δ: 'delta', ε: 'varepsilon', ζ: 'zeta', η: 'eta', θ: 'theta', λ: 'lambda', μ: 'mu', ν: 'nu', ξ: 'xi', π: 'pi', ρ: 'rho', σ: 'sigma', τ: 'tau', φ: 'varphi', ϕ: 'phi', χ: 'chi', ψ: 'psi', ω: 'omega', Γ: 'Gamma', Δ: 'Delta', Θ: 'Theta', Λ: 'Lambda', Π: 'Pi', Φ: 'Phi', Ψ: 'Psi', Ω: 'Omega', 'ℓ': 'ell', '∂': 'partial', '∇': 'nabla' };
const BB: Record<string, string> = { 'ℝ': 'R', 'ℤ': 'Z', 'ℕ': 'N', 'ℚ': 'Q', 'ℂ': 'C', 'ℙ': 'P' };
const CONST: Record<string, string> = { '∞': '\\infty', '∅': '\\varnothing', '…': '\\dots', '⋯': '\\cdots', '⋮': '\\vdots', '⊥': '\\bot', '⊤': '\\top', '□': '\\square', '★': '\\star' };
const VULGAR: Record<string, string> = { '½': '12', '¼': '14', '¾': '34', '⅓': '13', '⅔': '23', '⅕': '15', '⅛': '18', '⅙': '16' };
const HAT: Record<string, string> = { 'ŷ': '\\hat{y}', 'ȳ': '\\bar{y}', 'â': '\\hat{a}', 'ô': '\\hat{o}' };
/** relations and arrows: enough on their own to call something a formula */
const REL: Record<string, string> = { '=': '=', '≠': '\\neq', '≤': '\\leq', '≥': '\\geq', '<': '<', '>': '>', '≡': '\\equiv', '≢': '\\not\\equiv', '≈': '\\approx', '≅': '\\cong', '~': '\\sim', '∼': '\\sim', '≁': '\\nsim', '→': '\\to', '⟶': '\\longrightarrow', '↦': '\\mapsto', '⇒': '\\Rightarrow', '⟹': '\\Rightarrow', '⇔': '\\Leftrightarrow', '⟺': '\\Leftrightarrow', '↔': '\\leftrightarrow', '∈': '\\in', '∉': '\\notin', '∋': '\\ni', '⊆': '\\subseteq', '⊂': '\\subset', '⊄': '\\not\\subset', '⊈': '\\nsubseteq', '⊇': '\\supseteq', '⊢': '\\vdash', '⊨': '\\models', '∤': '\\nmid', '∣': '\\mid', '≪': '\\ll', '≫': '\\gg', '≔': ':=', '⪯': '\\preceq', '≼': '\\preceq', '≺': '\\prec' };
const BIN: Record<string, string> = { '+': '+', '−': '-', '±': '\\pm', '∓': '\\mp', '·': '\\cdot', '⋅': '\\cdot', '×': '\\times', '÷': '\\div', '∗': '*', '∘': '\\circ', '⊙': '\\odot', '⊕': '\\oplus', '⊗': '\\otimes', '∧': '\\wedge', '∨': '\\vee', '∪': '\\cup', '∩': '\\cap', '∖': '\\setminus' };
const PRE: Record<string, string> = { '−': '-', '+': '+', '±': '\\pm ', '¬': '\\neg ', '∀': '\\forall ', '∃': '\\exists ', '∄': '\\nexists ', '-': '-' };
const FN = new Set('sin cos tan cot sec csc sinh cosh tanh arcsin arccos arctan ln log exp det dim ker gcd max min deg inf sup'.split(' '));
const NAMED = new Set('lcm rank Span span Nul Col Row Ker Im im adj tr sgn proj ord arccot arcsec arccsc ReLU sigmoid softmax argmax'.split(' '));
/** short words that are English, not a product of letters */
const WORDS = new Set('is in it at to of or an as so no if by be we he my me us do go up am on ok vs id st nd rd th he hi ha oh pt mm cm km kg ms ns ps hz mb kb gb if'.split(' '));

export interface Seg { t: string; tex?: string; }
class No extends Error { }

class R {
  s: string; i = 0; /** proof that this is maths and not a stray letter or number */ hard = 0; script = 0; depth = 0;
  constructor(s: string, i: number, public prime: boolean) { this.s = s; this.i = i; }
  get c(): string { return this.s[this.i] ?? ''; }
  at(k: number) { return this.s[this.i + k] ?? ''; }
  sp() { const a = this.i; while (this.c === ' ' || this.c === '\u00a0' || this.c === '\u2009' || this.c === '\u202f') this.i++; return this.i > a; }
  tryp<T>(f: () => T): T | null { const i = this.i, h = this.hard, sc = this.script, d = this.depth; try { return f(); } catch (e) { if (!(e instanceof No)) throw e; this.i = i; this.hard = h; this.script = sc; this.depth = d; return null; } }

  /** a whole formula, as long as it can be */
  run(): string {
    let out = this.side();
    for (; ;) {
      const r = this.tryp(() => {
        const sp = this.sp(); let op = '';
        if (this.s.startsWith('...', this.i)) throw new No();
        if (this.s.startsWith('<=', this.i) || this.s.startsWith('>=', this.i) || this.s.startsWith('==', this.i) || this.s.startsWith('!=', this.i)) throw new No();
        if (/^(<<|>>|<-|->)/.test(this.s.slice(this.i))) throw new No();
        if (REL[this.c]) { op = REL[this.c]; if (!this.depth && !sp && /[~]/.test(this.c)) throw new No(); this.i++; this.hard++; }
        else if (this.c === '|' && sp && this.at(1) === ' ') { op = '\\mid'; this.i++; }
        else if (this.c === ':' && this.depth && sp) { op = ':'; this.i++; }
        else if (this.c === ',' && this.depth) { op = ',\\,'; this.i++; }
        else if (this.c === ';' && this.depth) { op = ';\\;'; this.i++; }
        else if (this.s.startsWith('mod ', this.i) && sp) { op = '\\bmod'; this.i += 3; this.hard++; }
        else if (this.c === '(' && sp && /^\(mod \w+\)/.test(this.s.slice(this.i))) { const m = /^\(mod (\w+)\)/.exec(this.s.slice(this.i))!; this.i += m[0].length; this.hard++; return `\\pmod{${m[1]}}`; }
        else throw new No();
        this.sp(); return ` ${op} ` + this.side();
      });
      if (r == null) return out; out += r;
    }
  }
  /** terms joined by + − · ∧ ∪ … */
  side(): string {
    let out = this.term();
    for (; ;) {
      const r = this.tryp(() => {
        const sp = this.sp(); let op = BIN[this.c];
        if (!op && this.c === '-' && sp && this.at(1) === ' ') op = '-';
        if (!op && this.c === '-' && !sp && /[0-9a-zA-Z)\]]/.test(this.s[this.i - 1] || '') && this.depth && /[0-9a-z(√]/.test(this.at(1)) && !/^-[a-zA-Z]{2}/.test(this.s.slice(this.i))) op = '-';
        if (!op && this.c === '\\' && sp) op = '\\setminus';
        if (!op || (sp && /[−+±]/.test(this.c) && /\S/.test(this.at(1)) && !/[a-zA-Z(√]/.test(this.at(1)))) throw new No();
        this.i++; this.hard++; this.sp(); return ` ${op} ` + this.term();
      });
      if (r == null) return out; out += r;
    }
  }
  term(): string {
    let pre = '';
    while (PRE[this.c] && !(this.c === '-' && !/[0-9a-zA-Z(√∞π]/.test(this.at(1)))) {
      const q = this.c; pre += PRE[q]; this.i++; if ('¬∀∃∄'.includes(q)) { this.hard++; }
      this.sp();
      if ('∀∃∄'.includes(q)) { pre += this.item(); while (this.c === ',' && /^, ?[a-z][₀-₉]?(?=[ ,∈])/.test(this.s.slice(this.i))) { this.i++; this.sp(); pre += ', ' + this.item(); }
        this.sp(); if ('∈≥>≠≤<'.includes(this.c) && this.c) { pre += ' ' + REL[this.c] + ' '; this.i++; this.sp(); pre += this.side(); }
        const save = this.i; if (this.c === ',' || this.c === ':') { const cc = this.c; this.i++; this.sp(); const r = this.tryp(() => this.term()); if (r == null) { this.i = save; return pre; } return pre + cc + '\\ ' + r; }
        this.sp(); const r = this.tryp(() => this.term()); return r == null ? pre : pre + '\\ ' + r; }
    }
    return pre + this.prod();
  }
  /** things written next to each other, then maybe a fraction */
  prod(): string {
    const a0 = this.i; let n = this.chain(); const numSrc = this.s.slice(a0, this.i);
    if (this.c === '/' || (/^ \/ (?=[^ ])/.test(this.s.slice(this.i)))) {
      const r = this.tryp(() => {
        this.sp(); this.i++; this.sp(); const b0 = this.i; let neg = ''; if (this.c === '−') { neg = '-'; this.i++; }
        let d = this.item(); let k = this.i;
        if (/^\d+$/.test(this.s.slice(b0, this.i)) && /[a-zA-Zπ√(]/.test(this.c)) { // 1/2x: two readings, keep the slash
          d += this.chain(); if (/\d$/.test(numSrc) || true) { this.hard++; return ` / ${neg}${d}`; }
        }
        while (!'([{ '.includes(this.c) && this.c && k !== this.s.length) { const q = this.tryp(() => this.item()); if (q == null) break; d += q; k = this.i; }
        if (this.c === '(' && /(^|[^A-Za-z])[fghFG]?[′″']*$/.test(this.s.slice(b0, this.i)) && /[fghFG′″']$/.test(this.s.slice(b0, this.i))) { const q = this.tryp(() => this.item()); if (q != null) d += q; } // f(x)/f′(x): the (x) belongs to the function below
        if (this.c === '/') throw new No();
        const num = /^\d+$/.test(numSrc), den = /^\d+$/.test(this.s.slice(b0, this.i));
        if (num && den) this.hard += .6; else this.hard++;
        if (/^[a-z]$/.test(numSrc) && this.s.slice(b0, this.i) === 's' ) throw new No();
        const pn = strip(n), pd = neg + strip(d);
        if (this.script) return `\u0000${n} / ${neg}${d}`;
        return `\u0000${num && den ? '\\tfrac' : '\\dfrac'}{${pn}}{${pd}}`;
      });
      if (r != null) { n = r[0] === '\u0000' ? r.slice(1) : n + r;
        // f(x)/g(x) dx, (1/2)x …
        for (; ;) { const q = this.tryp(() => this.next(true)); if (q == null) break; n += q; } }
    }
    return n;
  }
  chain(): string { let out = this.item(); for (; ;) { const q = this.tryp(() => this.next(false)); if (q == null) return out; out += q; } }
  /** may another factor follow directly? After a space only a few things may, so that prose is not swallowed. */
  next(tight: boolean): string {
    const a = this.i, sp = this.sp(), rest = this.s.slice(this.i);
    if (!sp) { if (/[0-9]/.test(this.c) && /[A-Za-z]/.test(this.s[a - 1] || '')) throw new No(); if (this.c === '(' && /[a-zA-Z′'₀-₉ᵢₙ]/.test(this.s[a - 1] || '')) this.hard++; if (tight && /[0-9]/.test(this.c)) throw new No(); return this.item(); }
    if (/^d[xtyuvwrsθ](?![a-zA-Z])/.test(rest)) { this.i += 2; this.hard++; const v = rest[1]; return `\\,d${GREEK[v] ? '\\' + GREEK[v] : v}`; }
    if (tight) throw new No();
    const w = /^[a-zA-Z]+/.exec(rest)?.[0] || '';
    if (FN.has(w) && /[0-9)\]}⁰-ⁿ₀-₉a-zA-Zˣ²³√′]/.test(this.s[a - 1] || '') && !/[a-zA-Z]{3}$/.test(this.s.slice(0, a)) && /^[a-z]+[⁻⁰-⁹²³]*[ (|√]/.test(rest)) return '\\,' + this.item();
    if (/^[√∫]/.test(rest)) return '\\,' + this.item();
    if (/^[a-z][₀-₉ₙₖᵢ] ?[+−=]/.test(rest) && /(^|[^A-Za-z])[a-z]$/.test(this.s.slice(0, a))) return '\\,' + this.item();
    if (/^[∀∃]/.test(rest)) return '\\ ' + this.term();
    if (/^e[ˣ⁻^ⁿ⁰-⁹²³ᵗ]/.test(rest) || /^[a-ln-z][²³⁴ⁿ]/.test(rest) && /\d$/.test(this.s.slice(0, a))) return '\\,' + this.item();
    throw new No();
  }
  item(): string { return this.post(this.atom()); }
  group(open: string): { t: string; close: string } {
    this.i++; this.depth++; this.sp();
    if (open === '(' && this.c === ')') throw new No();
    let t: string;
    if (this.c === '·' && /^·[),]/.test(this.s.slice(this.i))) throw new No();
    const lead = REL[this.c] && open !== '[' ? (() => { const r = REL[this.c]; this.i++; this.sp(); return r + ' '; })() : '';
    t = lead + this.run(); this.sp(); this.depth--;
    const want = open === '(' ? ')' : open === '[' ? ']' : '}'; const c = this.c;
    if (c !== want && !(open !== '{' && (c === ')' || c === ']') && t.includes(',\\,'))) throw new No();
    this.i++; if (t.includes(',\\,') && !/\d{3}/.test(t)) this.hard++; return { t, close: c };
  }
  atom(): string {
    const c = this.c, rest = this.s.slice(this.i);
    if (!c) throw new No();
    const grp = /^\d{1,8}(?: \d{3,})+(?![\d.,/])/.exec(rest); if (grp) { this.i += grp[0].length; return grp[0].replace(/ /g, '\\;'); }
    if (VULGAR[c]) { this.i++; this.hard++; return `\\tfrac{${VULGAR[c][0]}}{${VULGAR[c][1]}}`; }
    if (HAT[c] && c === 'ŷ') { this.i++; this.hard++; return HAT[c]; }
    const num = /^\d+(?:[.,]\d{3}(?=[.,]\d{3}|(?!\d))(?<=,\d{3}))*(?:\.\d+)?/.exec(rest) || /^\d+(?:\.\d+)?/.exec(rest);
    if (num) { this.i += num[0].length; return num[0].replace(/,/g, '{,}'); }
    if (rest.startsWith('[[')) { const m = /^\[(\[[^\[\]]+\](?:, ?)?)+\]/.exec(rest); if (!m) throw new No();
      const rows = [...m[0].slice(1, -1).matchAll(/\[([^\[\]]+)\]/g)].map(r => r[1]); const cut = (r: string) => r.includes(',') ? splitTop(r) : r.trim().split(/ +/);
      const cells = rows.map(r => { let bar = -1; const x: string[] = []; r.split('|').forEach((p, k) => { if (k) bar = x.length; x.push(...cut(p.replace(/^ *,|, *$/g, ''))); }); return { x, bar }; });
      const n = cells[0].x.length; if (cells.some(r => r.x.length !== n)) throw new No();
      const body = cells.map(r => r.x.map(v => { const t = whole(v.trim(), this.prime); if (t == null) throw new No(); return t; }).join(' & ')).join(' \\\\ ');
      this.i += m[0].length; this.hard += 2; const b = cells[0].bar; return b > 0 ? `\\left(\\begin{array}{${'c'.repeat(b)}|${'c'.repeat(n - b)}}${body}\\end{array}\\right)` : `\\begin{pmatrix}${body}\\end{pmatrix}`; }
    if ((c === '(' || c === '[' || c === '|')) { const m = /^[(\[|]([^()\[\]|;]+(?:;[^()\[\]|;]+)+)[)\]|]/.exec(rest); if (m && !m[1].includes(',')) {
      const rows = m[1].split(';').map(x => x.trim().split(/\s+/)), n = rows[0].length;
      if (n > 1 && rows.every(x => x.length === n)) { const cells = rows.map(x => x.map(v => whole(v, this.prime))); if (cells.every(x => x.every(v => v != null))) { this.i += m[0].length; this.hard += 2; const k = c === '|' ? 'vmatrix' : 'pmatrix'; return `\\begin{${k}}${cells.map(x => x.join(' & ')).join(' \\\\ ')}\\end{${k}}`; } } } }
    if (c === '{' && rest[1] === '{' && markup(rest)) throw new No();
    if (c === '(' || c === '[' || c === '{') { const g = this.group(c); const tall = /\\[dt]frac|pmatrix|\\sum|\\int|\\sqrt\[/.test(g.t); if (c === '{') this.hard++; const o = c === '{' ? '\\{' : c, z = g.close === '}' ? '\\}' : g.close; return tall ? `\\left${o}${g.t}\\right${z}` : `${o}${g.t}${z}`; }
    if (c === '|' || c === '‖') {
      if (c === '|' && rest[1] === '|') throw new No();
      this.i++; const d = this.depth; this.depth = 0; const t = this.side(); this.depth = d; if (this.c !== c) throw new No(); this.i++; this.hard++; const b = c === '|' ? ['\\lvert ', '\\rvert '] : ['\\lVert ', '\\rVert ']; return /frac|sum|int/.test(t) ? `\\left|${t}\\right|` : b[0] + t + b[1]; }
    if (c === '⌊' || c === '⌈') { this.i++; const t = this.side(); if (this.c !== (c === '⌊' ? '⌋' : '⌉')) throw new No(); this.i++; this.hard++; return c === '⌊' ? `\\lfloor ${t} \\rfloor` : `\\lceil ${t} \\rceil`; }
    if (c === '⟨') { this.i++; const d = this.depth; this.depth = 1; const t = this.run(); this.depth = d; if (this.c !== '⟩') throw new No(); this.i++; this.hard++; return `\\langle ${t} \\rangle`; }
    if (c === '√' || c === '∛' || c === '∜') {
      this.i++; this.hard++; const ix = c === '∛' ? '[3]' : c === '∜' ? '[4]' : '';
      let a = this.atom(); if (!/^[([]/.test(a) && !/^\\left/.test(a)) a = this.post(a, true); return `\\sqrt${ix}{${strip(a)}}`;
    }
    if (c === '∫' || c === '∬' || c === '∮') {
      this.i++; this.hard++; const o = c === '∮' ? '\\oint' : c === '∬' ? '\\iint' : '\\int'; const lim = this.limits(); this.sp();
      const b = this.tryp(() => this.side()); return (this.script ? '' : '\\displaystyle') + o + lim + (b == null ? '' : ' ' + b);
    }
    if (c === '∑' || c === 'Σ' || c === '∏') {
      const isSum = c !== 'Σ' || /^Σ ?[_ₙₖᵢⱼ^(\d|a-zπ√]/.test(rest); if (!isSum) { this.i++; this.hard += .5; return '\\Sigma '; }
      this.i++; this.hard++; const lim = this.limits(); this.sp(); const b = this.tryp(() => this.term()); return (lim && !this.script ? '\\displaystyle' : '') + (c === '∏' ? '\\prod' : '\\sum') + lim + (b == null ? '' : ' ' + b);
    }
    if (GREEK[c]) { this.i++; this.hard += .7; return `\\${GREEK[c]} `; }
    if (BB[c]) { this.i++; this.hard++; return `\\mathbb{${BB[c]}}`; }
    if (rest.startsWith('...')) { this.i += 3; return '\\dots '; }
    if (CONST[c]) { this.i++; if (c !== '…' && c !== '★') this.hard++; return CONST[c] + ' '; }
    if (c === '⌀') { this.i++; return '\\varnothing '; }
    const w = /^[A-Za-z]+/.exec(rest)?.[0];
    if (!w) throw new No();
    if (w === 'lim') { this.i += 3; this.hard++; const l = this.limits(); this.sp(); const b = this.tryp(() => this.term()); return (l && !this.script ? '\\displaystyle' : '') + '\\lim' + l + (b == null ? '' : '\\,' + b); }
    if (FN.has(w) || NAMED.has(w)) {
      const nx = rest.slice(w.length); if (!/^[ ]?[(|√πθ⁻⁰-⁹²³₀-₉ₐ-ₜ_^{]|^ [0-9a-zA-Z][a-z²³₀-₉]?(?![a-zA-Z])|^ (sin|cos|tan|ln)/.test(nx)) throw new No();
      if (/^(max|min|im|Im|span|tr|exp|inf|sup|ord|deg|Row|Col|dim|rank)$/.test(w) && !/^ ?[({|]|^[₀-₉_]|^ [A-Z](?![a-z])/.test(nx)) throw new No();
      this.i += w.length; let o = FN.has(w) ? `\\${w}` : `\\operatorname{${w}}`; o = this.post(o, true); const sp = this.sp();
      if ('([{|'.includes(this.c)) { this.hard++; const g = this.atom(); return o + (g[0] === '|' ? '' : '') + g; }
      const x = this.tryp(() => { let q = ''; if (this.c === '−') { q = '-'; this.i++; } q += this.item(); for (; ;) { if ('/ '.includes(this.c) || !this.c) break; const y = this.tryp(() => this.item()); if (y == null) break; q += y; } return q; });
      if (x == null) throw new No(); this.hard++; return o + (sp || true ? ' ' : '') + x;
    }
    if (w.length === 1) { this.i++; if (/[A-Za-z]/.test(this.s[this.i - 2] || '')) { } return w; }
    // xy, dx, AB: a product of letters
    if (w.length === 2 && w[0] === 'd' && /[xytuvwr]/.test(w[1])) { this.i += 2; return `d${w[1]}`; }
    const opBefore = /[+−·×=(,/∪∩∧∨] ?$/.test(this.s.slice(0, this.i));
    if (w.length <= 2 && (!WORDS.has(w.toLowerCase()) || (w === 'by' && opBefore && / ?[+−=)]/.test(rest.slice(2, 4)))) && (w === w.toLowerCase() || w === w.toUpperCase())) { this.i += 2; return w; }
    if (/^[A-Za-z]{2}$|^[A-Z]{3}$/.test(w) && !WORDS.has(w.toLowerCase()) && !/^(ft|Hz|Mb|Gb|MB|GB|KB|kB)$/.test(w)) { const nx = rest.slice(w.length); if (/^[₀-₉ₙₖᵢⱼ⁰¹²³⁻ᵀⁿᵏ]/.test(nx) || opBefore && w.length === 2 && /^(?:[).,;]| ?[+−=)·]|$)/.test(nx) || w.length === 2 && /^[A-Z][a-z]$/.test(w) && /^ (=|≡|∈) /.test(nx)) { this.i += w.length; return w; } }
    if (w.length <= 4 && (/^[xyzwuv]+$/.test(w) || /^[abc]{3}$/.test(w) && opBefore)) { this.i += w.length; return w; }
    if (w.length === 3 && /^[A-Z]+$/.test(w) && /^(ABC|PQR|ABA|BAB|CBA|XYZ)$/.test(w)) { this.i += 3; return w; }
    if (/^\d*[a-z]?$/.test(w)) throw new No();
    if (/^[a-z]{2}$/.test(w.slice(0, 2)) && /^(sin|cos|tan|ln)$/.test(w.slice(1))) { this.i++; return w[0]; }
    throw new No();
  }
  limits(): string {
    let o = ''; for (let k = 0; k < 2; k++) {
      if (SUB[this.c] || (this.c === '_' && this.at(1) === '{')) o += this.scr('_'); else if (SUP[this.c] || this.c === '^') o += this.scr('^');
    }
    if (o) this.hard++; return o;
  }
  scr(k: string): string {
    const M = k === '_' ? SUB : SUP;
    if (M[this.c]) { let t = ''; while (M[this.c]) { t += this.c === 'ₓ' && this.s[this.i - 1] === 'ₘ' ? '\\times ' : M[this.c]; this.i++; } this.hard++; return `${k}{${t}}`; }
    if (this.c !== k) return '';
    this.i++; this.script++;
    const save = this.depth;
    try {
      if (this.c === '{') {
        let d = 0, j = this.i; do { if (this.s[j] === '{') d++; else if (this.s[j] === '}') d--; j++; } while (d && j < this.s.length); if (d) throw new No();
        const inner = this.s.slice(this.i + 1, j - 1); const t = whole(inner, this.prime, 1) ?? (/^[\w .,−+→]+$/.test(inner) ? `\\text{${inner}}` : null); if (t == null) throw new No(); this.i = j; this.hard++; return `${k}{${t}}`;
      }
      if (this.c === '(') { const g = this.group('('); this.hard++; return `${k}{${g.t}}`; }
      let t = ''; if (this.c === '−' || this.c === '-') { t = '-'; this.i++; }
      const m = /^(\d+|[a-zA-Z](?![a-z])|∞|[A-Za-z0-9]{1,4}(?![A-Za-z0-9_]))/.exec(this.s.slice(this.i)) || (GREEK[this.c] ? [this.c] : null); if (!m) throw new No();
      this.i += m[0].length; this.hard++; const x = m[0]; t += x === '∞' ? '\\infty' : GREEK[x] ? '\\' + GREEK[x] : x.length > 1 && /[a-zA-Z]/.test(x) ? `\\text{${x}}` : x; if (this.c === '(' && /^[a-zA-Zφπ]$/.test(x)) { const g = this.group('('); t += `(${g.t})`; } return `${k}{${t}}`;
    } finally { this.script--; this.depth = save; }
  }
  post(x: string, noPrime = false): string {
    let sup = '', sub = '', pr = '';
    for (; ;) {
      const c = this.c;
      if (c === '\u0304' || c === '\u0305') { this.i++; x = `\\bar{${x}}`; this.hard++; continue; }
      if (c === '\u20d7') { this.i++; x = `\\vec{${x}}`; this.hard++; continue; }
      if (c === '\u0302') { this.i++; x = `\\hat{${x}}`; this.hard++; continue; }
      if (c === '′' || c === '″' || c === '‴' || (!noPrime && this.prime && c === "'" && !/^'[a-rt-z]{2}|^'s\b/.test(this.s.slice(this.i)))) { pr += c === '″' ? "''" : c === '‴' ? "'''" : "'"; this.i++; this.hard++; continue; }
      if (c === '!' && this.at(1) !== '=' && /[\dnk)]/.test(this.s[this.i - 1] || '') && (this.hard || /[ ·/)=,;]/.test(this.at(1)) && this.at(1))) { this.i++; x += '!'; this.hard++; continue; }
      if (c === '°') { this.i++; sup += '\\circ'; this.hard++; continue; }
      if (c === '*' && /^[A-Za-zₙ₀-₉ᵢ]$/.test(this.s[this.i - 1] || '') && /^\*(?=[ ,.;:)=\]}]|$|\*\*(?!\*))/.test(this.s.slice(this.i)) && /[RZSTGz₀-₉ₙ]/.test(this.s[this.i - 1])) { this.i++; sup += '*'; this.hard++; continue; }
      if (c === '×' && /[₀-₉ₙₚₘₖ]/.test(this.s[this.i - 1] || '') && !/^×[ \d]*[A-Za-z0-9ℤ(]/.test(this.s.slice(this.i))) { this.i++; sup += '\\times'; this.hard++; continue; }
      if (c === 'ᵀ' || SUP[c]) { sup += this.scr('^').slice(2, -1); continue; }
      if (c === '^') { const r = this.tryp(() => this.scr('^')); if (r == null) break; const b = r.slice(2, -1); const m = /^1 \/ (\d+)$/.exec(b); if (m && !sup) { x = m[1] === '2' ? `\\sqrt{${strip(x)}}` : `\\sqrt[${m[1]}]{${strip(x)}}`; continue; } sup += b; continue; }
      if (SUB[c]) { sub += this.scr('_').slice(2, -1); continue; }
      if (c === '_') { const r = this.tryp(() => this.scr('_')); if (r == null) break; sub += r.slice(2, -1); continue; }
      break;
    }
    if (/^\\left|\\right/.test(x) && (sup || sub || pr)) x = `{${x}}`;
    return x + (sub ? `_{${sub}}` : '') + pr.replace(/^'+$/, m => (sup ? `^{${'\\prime'.repeat(m.length)}${sup}}` : m)) + (sup && !pr ? `^{${sup}}` : '');
  }
}
/** {{ … }} is markup for a formula box in older texts, but {{1}, {2}} is a set of sets */
const markup = (t: string) => { const e = t.indexOf('}}'); if (e < 0) return false; let d = 0; for (const c of t.slice(2, e)) { if (c === '{') d++; else if (c === '}' && --d < 0) return false; } return !d; };
function splitTop(r: string) { const out: string[] = []; let d = 0, s = ''; for (const c of r) { if ('([{'.includes(c)) d++; if (')]}'.includes(c)) d--; if (c === ',' && !d) { out.push(s); s = ''; } else s += c; } out.push(s); return out; }
/** (x + 1) as a whole numerator or root needs no brackets */
function strip(t: string): string {
  const m = /^\\left\(([\s\S]*)\\right\)$/.exec(t) || /^\(([\s\S]*)\)$/.exec(t); if (!m || m[1].includes(',\\,')) return t; let d = 0; const x = m[1].replace(/\\left|\\right/g, '');
  for (const c of x) { if (c === '(') d++; else if (c === ')' && --d < 0) return t; } return d ? t : m[1];
}
/** the whole string is one formula, or null */
export function whole(s: string, prime = false, script = 0): string | null {
  const r = new R(s, 0, prime); r.script = script; if (script) r.depth = 1; const t = r.tryp(() => { r.sp(); const x = r.run(); r.sp(); if (r.i < s.length) throw new No(); return x; }); return t;
}

const LONE = /^[b-zB-HJ-SU-Z]$/;
const AFTER_A = /^ (is|are|has|have|be|and|or|in|on|with|by|times|must|can|exists|does|itself|into|to|from|as|so|gives|means|sends|=|∈)\b/;
/** Split a plain sentence into words and formulas. */
export function segments(s: string, o: { prime?: boolean; lone?: boolean } = {}): Seg[] {
  const out: Seg[] = []; let last = 0, i = 0; const push = (a: number, b: number, tex: string) => { if (a > last) out.push({ t: s.slice(last, a) }); out.push({ t: s.slice(a, b), tex }); last = b; };
  const hasT = /\bT\(/.test(s);
  while (i < s.length) {
    const c = s[i], p = s[i - 1] || '';
    if (c === '\\' && s[i + 1] === '(') { const e = s.indexOf('\\)', i); if (e > 0) { push(i, e + 2, s.slice(i + 2, e)); i = e + 2; continue; } }
    if (/https?:|www\./.test(s.slice(i, i + 6))) { while (i < s.length && s[i] !== ' ') i++; continue; }
    if (/[\s,.;:!?"“”)\]}*]/.test(c) && c !== '…') { i++; continue; }
    const startOk = !/[A-Za-z0-9_$@#&%]/.test(p) || /[^\w]/.test(c) && !(c === '-' ) && !/[(\[{']/.test(c);
    if (/^\([tT]\/[fF]\)/.test(s.slice(i))) { i += 5; continue; }
    if (!startOk || (c === '(' && /[A-Za-z0-9]/.test(p))) { i++; while (i < s.length && /[A-Za-z0-9_]/.test(c) && /[A-Za-z0-9_]/.test(s[i])) i++; continue; }
    if (c === '{' && s[i + 1] === '{' && markup(s.slice(i))) { i += 2; continue; }
    const r = new R(s, i, !!o.prime); const t = r.tryp(() => r.run());
    if (t != null && r.i > i) {
      let e = r.i; while (s[e - 1] === ' ') e--; const src = s.slice(i, e), nx = s[e] || '';
      let ok = r.hard >= 1 || (r.hard > .5 && /[πθλμσεδαβφω∞]/.test(src)) || (r.hard > .5 && /^−?\d+\/\d+$/.test(src) && !/\d{3}/.test(src));
      if (/[A-Za-z0-9_$%]/.test(nx) && /[A-Za-z0-9]$/.test(src)) ok = false;                      // stopped in the middle of a word
      if (/^[A-Z]?\d*[−-]?\d+$/.test(src) && !/[−]/.test(src)) ok = false;
      if (/^(m|s|cm|km|mm|ft)[²³]$/.test(src) || /^\+\+/.test(s.slice(e)) || LONE.test(src) && /\d/.test(nx)) { i = e; continue; }
      if (/^[a-zA-Z]\/[a-zA-Z]$/.test(src) && /^(t\/f|T\/F|I\/O|A\/B|y\/n|Y\/N)$/.test(src)) { i = e; continue; }
      if (/^\([a-z]\)$|^\([ivx]+\)$|^\(\d+\)$/.test(src)) ok = false;                              // (a), (ii), (3): labels
      if (/^[A-Za-z]'$/.test(src) && (nx && /[a-z]/.test(nx) || p === "'")) ok = false;
      if (/^['"]/.test(nx) && p === "'") ok = false;
      if (!ok && LONE.test(src) && o.lone && !/[-'’/]/.test(nx) && !/['’/-]/.test(p) && !/^\.\d/.test(s.slice(e)) && !/^\)/.test(s.slice(e)) ) {
        if (src === 'T') ok = hasT; else if (/[A-Z]/.test(src)) ok = !/\b(Topic|Part|Section|Mock|Plan|Dr|Lay|Exam|Question|Appendix|Group|Class) $/.test(s.slice(0, i)) && !(/[.:]/.test(nx) && (!i || /[(\n]/.test(p))); else ok = true;
      }
      if (!ok && src === 'A' && o.lone && (/(of|matrix|for|det|that|let|by|and|the|if|when|with|from|on|in|to|then|Let|If|For|sets?|square|\() ?$/.test(s.slice(0, i)) || AFTER_A.test(s.slice(e)) && !/^ (is|has|and|or) (a|an|the|no) [a-z]+ (of|is|are)/.test(s.slice(e)))) ok = true;
      if (!ok && src === 'a' && o.lone && (/^( and| or|,| to) [b-z](?![a-zA-Z])/.test(s.slice(e)) || /\b(where|that|number|integer|integers|value|which|every|all|by|of|for|with|and) $/.test(s.slice(0, i)) && /^( is| divides| has|[,.;]|$)/.test(s.slice(e)))) ok = true;
      if (ok) { push(i, e, t); i = e; continue; }
    }
    // "= **52**": the sign and the result continue the formula before the bold
    if (REL[c] && !/^(<<|>>)/.test(s.slice(i)) && /^. ?(\*\*)?[^ ]/.test(s.slice(i)) && p === ' ' && out.length && out[out.length - 1].tex != null && last === i - 1) {
      push(i, i + 1, REL[c]); i++; const m = /^( ?(?:\*\*)?)([−-]?\d+(?:\.\d+)?)(?![\w/%²³¹⁰-ⁿ₀-ₜ]|\.\d| \d{3})/.exec(s.slice(i)); if (m) { i += m[1].length; push(i, i + m[2].length, m[2].replace('−', '-')); i += m[2].length; } continue;
    }
    // not a formula from here: step over this word
    if (/[A-Za-z0-9À-ỹ]/.test(c)) { while (i < s.length && /[A-Za-z0-9À-ỹ_'’]/.test(s[i])) i++; } else i++;
  }
  if (last < s.length) out.push({ t: s.slice(last) });
  return out;
}

// ---------- drawing ----------
const cache = new Map<string, string>(); let mode = { prime: false, lone: false, on: true };
/** Which course is on screen: Boolean algebra writes NOT as x', and only maths courses use single letters as variables. */
export function setMathCourse(id?: string) { const m = { prime: id === 'ca' || id === 'ics', lone: id === 'algebra' || id === 'calc', on: id !== 'law' && id !== 'prog' }; if (m.prime !== mode.prime || m.lone !== mode.lone || m.on !== mode.on) { mode = m; cache.clear(); } }
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
export function draw(tex: string, src: string): string | null {
  try { return `<span class="fx${/matrix|array/.test(tex) ? ' fx-m' : src.length > 30 ? ' fx-l' : ''}" role="math" aria-label="${esc(src)}">${katex.renderToString(tex, { strict: false, throwOnError: true, output: 'html' })}</span>`; } catch { return null; }
}
/** Called by the text formatter (public/engine/legacy-render.js, fmt): formulas are taken out, the rest is formatted as before, then they go back in. */
export function withMath(s: string, rest: (s: string) => string): string {
  if (!mode.on && !s.includes('\\(')) return rest(s);
  if (s === 'T' || s === 'F') return rest(s); // a cell of a truth table
  const hit = cache.get(s); if (hit != null) return hit;
  const html: string[] = []; const sg = segments(s, mode);
  // a full stop or comma right after a formula is drawn with it, so it never starts a line on its own
  for (let i = 0; i + 1 < sg.length; i++) { const p = sg[i].tex != null && sg[i + 1].tex == null ? /^[.,;:!?)]+(?=\s|$)/.exec(sg[i + 1].t) : null; if (p) { sg[i] = { t: sg[i].t + p[0], tex: `${sg[i].tex}\\text{${p[0]}}` }; sg[i + 1] = { t: sg[i + 1].t.slice(p[0].length) }; } }
  const t = sg.map(x => { if (x.tex == null) return x.t; const h = draw(x.tex, x.t); if (h == null) return x.t; html.push(h); return `\uE000${html.length - 1}\uE001`; }).join('');
  const out = rest(t).replace(/\uE000(\d+)\uE001/g, (_, n) => html[+n]);
  if (cache.size > 6000) cache.clear(); cache.set(s, out); return out;
}
if (typeof window !== 'undefined') (window as any).__mathText = withMath;
