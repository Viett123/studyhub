// Builds content/ovaltine/<course>.json from the decks.
//   python3 -I read_deck.py vgu-algebra.apkg /tmp/algebra   (same for calc)
//   node build.mjs algebra /tmp/algebra ; node build.mjs calc /tmp/calc
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
import { cardSpec, unhtml, qMath } from './spec.mjs'; import { FIX } from './fixes.mjs'; import { checkPart } from '../../web/src/ovaltine/check.ts'; import { parseTokens, tokens, vars } from '../../web/src/ovaltine/maths.ts';
const [, , course, src] = process.argv; const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..'); const OUT = path.join(ROOT, 'content/ovaltine');
const cards = JSON.parse(fs.readFileSync(path.join(src, 'cards.json'), 'utf8'));

const CH = {
  algebra: [['Logic'], ['Number Theory'], ['Relations'], ['Groups'], ['Vectors'], ['Matrices'], ['Linear Systems'], ['Vector Spaces'], ['Linear Maps'], ['Linear Algebra Problems', 'Mixed linear algebra'], ['Final 2022-12', 'Final, Dec 2022', 1], ['Midterm 2023-10', 'Midterm, Oct 2023', 1], ['Final 2020-12', 'Final, Dec 2020', 1], ['Practice Test 2020-01', 'Practice test, Jan 2020', 1]],
  calc: [['1 Sequences and Series', 'Sequences and series'], ['2a Functions', 'Functions'], ['2b Limits and Continuity', 'Limits and continuity'], ['3 Differentiation', 'Differentiation'], ['4 Applications of Differentiation', 'Using derivatives'], ['5 Integration', 'Integration'], ['6 Applications of Integration', 'Using integrals']]
}[course];
const chOf = d => CH.findIndex(c => d.split('::').includes(c[0]));

const OK = new Set(['p', 'b', 'em', 'td', 'li', 'ul', 'tr', 'table', 'img', 'strong', 'i', 'ol', 'br', 'th', 'pre', 'code', 'thead', 'tbody']);
const tidy = h => h.replace(/<(\/?)([a-zA-Z0-9]+)([^>]*)>/g, (m, c, t, a) => {
  t = t.toLowerCase(); if (!OK.has(t)) throw new Error('tag ' + t); if (c) return `</${t}>`;
  if (t === 'img') { const f = /src="([\w.-]+)"/.exec(a); return `<img src="content/ovaltine/img/${f[1]}" alt="Figure for this question" loading="lazy">`; }
  const al = /align="?(center|left|right)/.exec(a); return `<${t}${/bgcolor/.test(a) ? ' class="hl"' : ''}${al && t !== 'p' ? ` data-al="${al[1]}"` : ''}>`;
}).replace(/\s*\n\s*/g, '\n').trim();

/** top-level blocks: <p>…</p>, lists, tables, \[…\] */
function blocks(h) {
  const out = []; let i = 0;
  while (i < h.length) {
    const r = h.slice(i); let m;
    if ((m = /^\s+/.exec(r))) { i += m[0].length; continue; }
    if ((m = /^\\\[[\s\S]*?\\\]/.exec(r)) || (m = /^<(p|ul|ol|table|pre)\b[\s\S]*?<\/\1>/.exec(r)) || (m = /^<(img|br)[^>]*>/.exec(r))) { out.push(m[0]); i += m[0].length; continue; }
    m = /^[\s\S]+?(?=\\\[|<(?:p|ul|ol|table|pre|img)\b|$)/.exec(r); out.push(m[0]); i += m[0].length;
  }
  return out;
}
function split(back) {
  const B = blocks(back); if (!/<b>Answer:?<\/b>/.test(B[0])) throw new Error('no answer');
  const first = B[0].replace(/<b>Answer:?<\/b>:?\s*/, ''); const txt = first.replace(/<[^>]+>/g, '').trim(); let n = 1;
  if (!txt || /:\s*(\\\))?$/.test(txt)) while (n < B.length && n < 4 && !/^<p/.test(B[n])) n++;
  const a = [txt ? first : '', ...B.slice(1, n)].filter(Boolean).join('\n'), rest = B.slice(n), steps = [];
  const num = rest.some(b => /^<p>\s*<b>Step/.test(b));
  for (const b of rest) { const p = /^<p/.test(b), t = b.replace(/<[^>]+>/g, '').trim(); const head = num && steps.length && steps.some(s => /<b>Step/.test(s)) ? /^<p>\s*<b>/.test(b) : p && !/^(Therefore|Hence|So|Thus|and|which|where)\b/.test(t); if (!steps.length || head) steps.push(b); else steps[steps.length - 1] += '\n' + b; }
  let h = 0; while (h < steps.length - 1 && h < 3 && /^(We will|We'll|Recall|To |Remember|Use |Note that)/.test(steps[h].replace(/<[^>]+>/g, '').trim()) && !/bbox/.test(steps[h])) h++;
  return { a, steps, h, answer: first };
}
const TIME = { pick: 35, x: 80, tup: 70, set: 80, ivl: 80, mat: 140, span: 140, txt: 100, cyc: 60, lin: 110, none: 60 };
const skills = [], stat = {}; const skillOf = t => { const m = /::[\d.]+_(.+)$/.exec(t); if (!m || /^VGU_/.test(t)) return -1; const n = m[1].replace(/_/g, ' '); let i = skills.indexOf(n); if (i < 0) i = skills.push(n) - 1; return i; };
const bad = []; const given = s => s.t === 'none' ? 'DNE' : s.t === 'pick' ? (s.then ? { p: s.v, v: s.then.v } : s.v) : s.t === 'span' ? s.v.map(r => '(' + r.join(',') + ')').join(',') : s.t === 'lin' ? null : s.v;
const wrong = s => s.t === 'x' ? (s.fn || s.nc ? 'A' : /infty/.test(s.v) ? '0' : (() => { const v = [...vars(parseTokens(tokens(s.v)))].filter(x => x !== 'C')[0]; return `1.37\\cdot(${s.v})+1${v ? '+' + v.replace(/^([a-z]{2,})/, '\\$1') : ''}`; })()) : s.t === 'mat' ? s.v.map((r, i) => r.map((c, j) => i + j ? c : `(${c})+1`)) : s.t === 'pick' ? (s.v + 1) % s.o.length : null;
const q = cards.map(c => {
  const { a, steps, h, answer } = split(c.b); let r = c.id in FIX ? FIX[c.id] : cardSpec(answer, c.q); if (r && !r.p) r = null;
  if (r) for (const p of r.p) { // every blank must accept the deck's answer and refuse a wrong one
    const g = given(p.s); if (g !== null) { const v = checkPart(p.s, g, []); if (!v.ok && !(v.need && p.s.t === 'x')) { bad.push([c.id, 'refuses its own answer', JSON.stringify(p.s).slice(0, 120), JSON.stringify(v)]); r = null; break; } }
    const w = wrong(p.s); if (w !== null) { const v = checkPart(p.s, w, []); if (v.ok) { bad.push([c.id, 'accepts a wrong answer', JSON.stringify(p.s).slice(0, 120)]); r = null; break; } }
    if (p.u === '') delete p.u; if (p.x) p.x = p.x.replace(/^[:\s]+|\s+$/g, '');
  }
  const k = r ? (r.p.length > 1 ? 'several' : r.p[0].s.t) : 'self'; stat[k] = (stat[k] || 0) + 1;
  const sk = c.tags.map(skillOf).filter(i => i >= 0), sr = /Source::(.+)/.exec(c.tags.find(t => /Source::/.test(t)) || '')?.[1]?.replace(/_/g, ' ');
  const o = { id: c.id, c: chOf(c.deck), q: tidy(c.q), a: tidy(a), e: steps.map(tidy) }; if (h) o.h = h; if (r) { o.p = r.p; if (r.more) o.m = 1; } if (sk.length) o.k = sk; if (sr) o.s = sr;
  o.t = r ? Math.min(300, r.p.reduce((n, p) => n + (TIME[p.s.t] || 90), 0)) : 150; return o;
});
// the same question in two chapters shares one progress entry
const seen = new Map(); for (const x of q) { const k = x.q.replace(/<[^>]+>|\s|\\(operatorname|mathrm|text)/g, ''); if (seen.has(k)) x.d = seen.get(k); else seen.set(k, x.id); }
if (q.some(x => x.c < 0)) throw new Error('chapter');
fs.mkdirSync(path.join(OUT, 'img'), { recursive: true });
for (const f of fs.readdirSync(src)) if (/\.(png|jpe?g|gif|svg|webp)$/.test(f)) fs.copyFileSync(path.join(src, f), path.join(OUT, 'img', f));
fs.writeFileSync(path.join(OUT, course + '.json'), JSON.stringify({ course, chapters: CH.map((c, i) => ({ name: c[1] || c[0], ...(c[2] ? { exam: 1 } : {}), n: q.filter(x => x.c === i).length })), skills, q }));
console.log(course, q.length, JSON.stringify(stat), 'checked:', q.filter(x => x.p).length, 'hints:', q.filter(x => x.h).length, 'repeats:', q.filter(x => x.d).length); for (const b of bad) console.log('  !', ...b);
