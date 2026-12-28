// Gives every Ovaltine question its topics for Arena and the topic map: node tools/ovaltine/topics.mjs [--list]
// Writes `tp` (the topics: name n, chapter c) into content/ovaltine/<course>.json and `g` (its topics, the main one first) into each question.
// Run it again after build.mjs, and then more.mjs (the complete answer boxes) and basics.mjs (which questions are the basics). Algebra keeps the deck's own skills; questions without one, and Relations and Groups, are sorted by number.
import { readFileSync, writeFileSync } from 'node:fs';
const DIR = new URL('../../content/ovaltine/', import.meta.url);
const text = h => h.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');

const ALG = [ // by question number
  [/^nt-05/, 'Prime or composite'], [/^nt-08/, "Euler's totient function"], [/^nt-2[67]$/, 'Transposition ciphers'], [/^nt-28/, 'RSA'],
  [/^grp-(01|04)/, 'Proofs from the group axioms'], [/^grp-(02|03|08a)/, 'Order of a group and of an element'], [/^grp-(05|14|16|18)/, 'Isomorphic groups'],
  [/^grp-06a/, 'Subgroups'], [/^grp-(06|07|10|11|15)/, 'Cosets and index'], [/^grp-(08b|12|17)/, 'Cyclic groups'], [/^grp-(08c|09)/, "Fermat's and Euler's theorems"], [/^grp-13/, 'Permutations'], [/^grp-19/, 'Homomorphisms, kernel and image'], [/^grp-2[0-2]/, 'Normal and quotient groups'],
  [/^rel-0[12]$/, 'Relations as sets of pairs'], [/^rel-0[34]/, 'Invertible functions'], [/^rel-(05|06|07|08|10|14|22|23|24)/, 'Equivalence relations'], [/^rel-(11|12b)/, 'Properties of relations'], [/^rel-(12a|13)/, 'Relations as matrices'],
  [/^rel-(15|16|17|18|19|20|21)/, 'Powers and closures of a relation'], [/^rel-2[5678]/, 'Partial orders and Hasse diagrams'], [/^vec-07/, 'Forces as vectors'],
];
const CALC = [ // chapter, what the source or the text says, topic; the first match counts
  [0, /11\.8|power series|[Rr]adius (and|of)/, 'Power series: radius and interval'], [0, /Ratio Test|Root Test/, 'Ratio and root tests'], [0, /Leibniz|absolutely|conditional|\\sum[^.]*\(-1\)\^\{?n-1/, 'Alternating series'], [0, /11\.4|Comparison/, 'Comparison tests'],
  [0, /11\.2.*(ratio of integers|geometric|values of x|value of c|Express the number)|repeating decimal|geometric (series|sequence)|twice the previous|rebound|ball is dropped|\\sum_\{n=0\}/, 'Geometric series'], [0, /partial sum|telescoping|n\(n\+1\)/, 'Sums from partial sums'], [0, /\\sum|11\.2|[Ss]eries|\\cdots/, 'Does the series converge?'],
  [0, /Squeeze|subsequence|\|a_n\|/, 'Squeeze theorem for sequences'], [0, /a_\{n\+1\}=.*(limit|converge|Assume)|monoton|increasing|decreasing|bounded|fish farmer|Fibonacci|invested|interest/i, 'Recursive and monotonic sequences'], [0, /List|formula|pattern|Write out|terms/, 'Terms and formulas of a sequence'], [0, /./, 'Limits of sequences'],
  [1, /inverse/i, 'Inverse functions'], [1, /f\+g|times g|f\/g|circ|f\(g\(x\)\)/, 'Combining and composing functions'], [1, /./, 'Functions as models'],
  [2, /Stewart 1\.1.*domain/i, 'Domain of a function'], [2, /even, odd/, 'Even and odd functions'], [2, /Stewart 1\.1/, 'Function values and formulas'], [2, /Stewart 1\.3.*(circ|[Cc]omposi|f\+g|f-g|fg|f\/g|given graphs|table|f\(g|ship|balloon|stone|plane|Heaviside|voltage|linear functions|h=|odd|even)/, 'Combining and composing functions'], [2, /Stewart 1\.3/, 'Shifting and stretching graphs'],
  [2, /Stewart 1\.7|\\delta/, 'The precise definition of a limit'], [2, /continu|Stewart 1\.8/, 'Continuity'], [2, /Squeeze|Zero Limit|\\cos\(1\/x\)|[^a-z]bounded/, 'The Squeeze Theorem'], [2, /cases|telephone|x\\to ?-?\w+\^[+-]|\|/, 'One-sided and piecewise limits'], [2, /./, 'Computing limits'],
  [3, /by definition|definition of/, 'Derivative from the definition'], [3, /linearization|linear approx/i, 'Linear approximation'], [3, /f\^\{-1\}/, 'Derivative of an inverse function'], [3, /logarithmic differentiation/i, 'Logarithmic differentiation'], [3, /2\.6.*(y''|second)/, 'Second derivative of an implicit curve'], [3, /2\.6.*(tangent|slope|orthogonal|lemniscate|ellipse|points)/, 'Tangents to implicit curves'], [3, /Stewart 2\.6|dy\}\{dx\}.{0,4} at the point/, 'Implicit differentiation'],
  [3, /2\.5.*(table of values|graphs|If F|If g|If r|Suppose f|Let f|f\(3f|f and g)/, 'Chain rule with tables and graphs'], [3, /2\.5.*tangent/, 'Tangent lines'], [3, /2\.5.*(y''|displacement|velocity|motion|derivative, |th derivative|D\^)/, 'Higher derivatives and motion'], [3, /Stewart 2\.5|chain rule|f\(g\(x\)\)/, 'The chain rule'], [3, /f\^\{\(n\)\}|f''/, 'Higher derivatives and motion'], [3, /slope|tangent|displacement/, 'Tangent lines'], [3, /./, 'Basic, product and quotient rules'],
  [4, /2\.8|[Ll]adder|balloon|satellite/, 'Related rates'], [4, /3\.7|farmer/, 'Optimisation problems'], [4, /3\.2/, "Rolle's and Mean Value Theorems"], [4, /6\.8|\\lim/, "L'Hôpital's rule"], [4, /3\.8|Newton|x_1=2/, "Newton's method"], [4, /3\.3|increasing|extrema of/, 'Increasing, decreasing, concavity'], [4, /./, 'Absolute maximum and minimum'],
  [5, /Midpoint|Trapezoid|Simpson/, 'Numerical integration'], [5, /[Cc]omparison|[Uu]se substitution to determine|Determine whether/, 'Do improper integrals converge?'], [5, /Riemann|Stewart 4\.2|enclosed by the curve/, 'Integrals as limits of sums'], [5, /7\.8|improper|\\infty/, 'Improper integrals'], [5, /7\.1|by parts/, 'Integration by parts'], [5, /4\.5|substitution/, 'Substitution'], [5, /3\.9|antiderivative|\\int ?x\^2\\,dx/, 'Antiderivatives'], [5, /derivative of|Part 1|as a function of/, 'Derivative of an integral'], [5, /./, 'Definite integrals'],
  [6, /average value|temperature|5\.5/, 'Average value'], [6, /cycloid|parametric|10\.2/, 'Parametric curves'], [6, /8\.1|length/, 'Arc length'], [6, /5\.3|shell/, 'Volumes with shells'], [6, /5\.2|[Vv]olume/, 'Volumes with discs and washers'], [6, /./, 'Area between curves'],
];

const PLACE = [ // where a linear algebra topic belongs, whatever chapter its questions are printed in
  ['Linear Systems', /Systems? of Equations|Echelon|Elementary Row|Pivot|Gaussian/], ['Vector Spaces', /Abstract Vector|Rank-Nullity Theorem$|Fundamental Subspaces|Null Space|Span$|Subspaces|Column Space|Rank of a Matrix/], ['Linear Maps', /Linear Transformation|Linear Maps/], ['Vectors', /Cross Product/], ['Matrices', /Determinant|Cramer|Matri(x|ces)$|Inverse of|Inverses of/],
];
const show = process.argv.includes('--list');
for (const course of ['algebra', 'calc']) {
  const file = new URL(course + '.json', DIR), d = JSON.parse(readFileSync(file, 'utf8')), names = [], put = n => { let i = names.indexOf(n); if (i < 0) i = names.push(n) - 1; return i; };
  const exam = q => d.chapters[q.c].exam;
  for (const q of d.q) {
    let own = []; const t = (q.s || '') + ' ' + text(q.q);
    if (course === 'calc') own = [CALC.find(([c, r]) => c === q.c && r.test(t))[2]];
    else { const a = exam(q) ? undefined : ALG.find(([r]) => r.test(q.id)); own = [...(a ? [a[1]] : []), ...(q.k || []).map(k => d.skills[k]).reverse()]; } // the deck lists skills from basic to advanced: the last one is the main one
    if (own.length) q.g = [...new Set(own.map(put))]; else { delete q.g; if (!exam(q)) console.log('no topic', q.id); }
  }
  // a topic belongs to the chapter where it is the main topic most often; to "Mixed" only if it appears nowhere else
  const home = names.map((name, i) => {
    const p = course === 'algebra' && PLACE.find(([, r]) => r.test(name)); if (p && d.q.some(q => !q.d && !exam(q) && q.g?.includes(i))) return d.chapters.findIndex(c => c.name === p[0]);
    const n = {}; for (const q of d.q) { if (q.d || exam(q) || !q.g?.includes(i)) continue; n[q.c] = (n[q.c] || 0) + (/^Mixed/.test(d.chapters[q.c].name) ? .001 : q.g[0] === i ? 3 : 1); }
    const e = Object.entries(n).sort((a, b) => b[1] - a[1])[0]; return e ? +e[0] : -1;
  });
  const keep = names.map((_, i) => i).filter(i => home[i] >= 0).sort((a, b) => home[a] - home[b] || a - b), at = new Map(keep.map((i, j) => [i, j]));
  d.tp = keep.map(i => ({ n: names[i], c: home[i] }));
  for (const q of d.q) if (q.g) { q.g = q.g.filter(i => at.has(i)).map(i => at.get(i)); if (!q.g.length) delete q.g; }
  writeFileSync(file, JSON.stringify(d));
  const uniq = d.q.filter(q => !q.d && !exam(q)); console.log(course, d.tp.length, 'topics,', uniq.length, 'questions');
  if (show) d.tp.forEach((t, i) => { const m = uniq.filter(q => q.g[0] === i), a = uniq.filter(q => q.g.includes(i)); console.log(`${d.chapters[t.c].name} | ${t.n} | ${m.length} main, ${a.length} all | ` + m.map(q => q.id.replace(/^c\w+-/, '')).join(' ').slice(0, 110)); });
}
