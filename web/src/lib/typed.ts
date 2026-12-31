/** Checks a typed answer against the lesson's wording. Most keyboards have no → ≤ ² ∞, so every usual way to type them counts.
 *  Pure text in, true/false out. Tests: tools/test_typed.ts */

// one symbol, several spellings: applied to both sides
const SAME: [RegExp, string][] = [
  [/<\s*=\s*=?\s*>|<\s*-+\s*>|⇔|⟺|⟷|\biff\b|\bif and only if\b/g, '↔'],
  [/[=-]+>|⇒|⟹|⟶|\bimplies\b/g, '→'],
  [/<=|=<|≦|⩽/g, '≤'], [/>=|≧|⩾/g, '≥'], [/!=|=\/=|<>|≠/g, '≠'], [/~=|=~|≃|≅/g, '≈'], [/\+\s*\/?\s*[-−–]/g, '±'],
  [/[−–—‐‑]/g, '-'], [/[·⋅∙•]/g, '·'], [/[′’‘`´]/g, "'"], [/⁄|÷/g, '/'], [/\s*\.\.\.+\s*|…/g, '…'],
];
// what people type for a symbol that the answer contains; the first one is the symbol itself
const ALSO: Record<string, string[]> = {
  '→': ['to', 'then'], '×': ['', 'x', '*', 'times'], '·': ['', '*', 'times'], '∞': ['infinity', 'inf', 'oo', 'infty'], '∫': ['int', 'integral', 'integral of'], 'σ': ['sum', 'sigma', 'sum of'], 'δ': ['delta', 'd'],
  'φ': ['phi'], 'π': ['pi'], 'λ': ['lambda'], 'θ': ['theta'], 'ε': ['epsilon', 'eps'], '√': ['sqrt', 'root'], '∧': ['and', '&', '&&', '/\\'], '∨': ['or', 'v', '|', '||', '\\/'], '∘': ['o', 'circle', 'after'],
  '∀': ['for all', 'forall', 'for every'], '∃': ['there exists', 'exists', 'there is'], '⊆': ['subset', 'subset of', 'is a subset of', 'c'], '∈': ['in'], '≡': ['equiv', '==', '===', 'is congruent to'], '≈': ['approx', '~', 'about'],
  '…': ['', 'to', '-', '..'], '⌊': ['', 'floor'], '⌋': [''], '±': ['plus minus', '+-'], '€': ['', 'euro', 'eur'], '¬': ['not', '!', '~'], '&&': ['and'], '=': ['is', 'equals'], '|': ['divides'],
};
const clean = (s: string) => {
  s = s.replace(/≠/g, '!=').normalize('NFKC').normalize('NFD').replace(/[\u0300-\u0337\u0339-\u036f]/g, '').normalize('NFC').toLowerCase();
  for (const [r, to] of SAME) s = s.replace(r, to);
  return s.replace(/(\d),(?=\d)/g, '$1.');
};
/** What is left when spaces, brackets, ^ and _ are gone: (AB)^T = B^T A^T and (AB)ᵀ = BᵀAᵀ become the same. */
const key = (s: string, prime: boolean) => { let t = clean(s).replace(/([a-z]{2})-(?=[a-z]{2})/g, '$1').replace(/(\d)\.(?=\d)/g, '$1§').replace(/[\s.,;:"()\[\]{}^_]/g, '').replace(/§/g, '.'); if (!prime) t = t.replace(/'/g, ''); return t; };

const REL = /[=→↔≤≥<>≈≡≠]/, NEG = /^(not|no|non|never|without|isn'?t|doesn'?t|in|un|dis)$/;
const words = (s: string) => clean(s).replace(/['"]/g, '').split(/[^\p{L}\p{N}\p{S}*/%&|!]+/u).filter(Boolean);
const stem = (w: string) => w.length > 3 ? w.replace(/s$/, '') : w;
/** Is `small` a run of words inside `big`, with nothing negative in the rest? */
function inside(small: string[], big: string[]) {
  for (let i = 0; small.length && i + small.length <= big.length; i++) if (small.every((w, k) => stem(w) === stem(big[i + k]))) { const rest = [...big.slice(0, i), ...big.slice(i + small.length)]; if (!rest.some(w => NEG.test(w))) return true; }
  return false;
}
const len = (w: string[]) => w.join(' ').length;

function forms(ans: string): string[] {
  const out = [ans], end = ans.trim().match(/^(.{3,}?)\s+\(([^()]+(?:\([^()]*\)[^()]*)*)\)[:.]?$/);   // "FTC part 2 (Newton–Leibniz)": the name without the brackets, or the other name
  if (end && !REL.test(clean(end[1])) && !/^if\b/i.test(end[1])) { out.push(end[1]); if (/^[\p{L}\s–-]{4,}$/u.test(end[2])) out.push(end[2]); }
  return out;
}

/** `ans` is plain text (no ** or \( \)). */
export function typedOk(given: string, ans: string): boolean {
  const g = given.trim(); if (!g) return false; if (g === ans.trim()) return true;
  for (const a of forms(ans)) {
    const prime = /[′']\s*[(\w]|[a-z]′/i.test(a) && /′/.test(a), A = clean(a), k = key(A.includes('∧') ? g.replace(/\^/g, '∧') : g, prime);
    if (!key(a, prime)) { if (clean(g).replace(/\s/g, '') === A.replace(/\s/g, '')) return true; continue; }   // the answer is only punctuation, like ;
    if (!k) continue;
    let alt = [A]; for (const [sym, l] of Object.entries(ALSO)) if (A.includes(sym) && alt.length < 400) alt = alt.flatMap(x => [x, ...l.map(w => x.split(sym).join(/^[a-z]/.test(w) ? ` ${w} ` : w))]);
    if (alt.some(x => key(x, prime) === k)) return true;
    const w = words(g), v = words(a), formula = REL.test(A);
    if (formula ? false : inside(v, w) && len(v) > 3) return true;                       // the answer with more words around it
    if (!formula && len(v) > 3 && len(w) >= len(v) * .7 && inside(w, v)) return true;    // most of it
  }
  return false;
}
