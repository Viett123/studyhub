// Answer boxes that cover everything the exercise sheets ask (checked against the course PDFs, 27 Dec 2026).
// Run after build.mjs:  node more.mjs      Writes p, m, t and r into content/ovaltine/algebra.json.
// r is the revision of a question. When it goes up, old progress on that question is dropped, because the question asks more now.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const x = (v, o = {}) => ({ t: 'x', v, ...o }), set = v => ({ t: 'set', v: `\\{${v}\\}` }), tup = v => ({ t: 'tup', v: `(${v})` }), txt = v => ({ t: 'txt', v }), none = { t: 'none' };
const span = (...v) => ({ t: 'span', v: v.map(r => r.split(' ')) }), mat = s => ({ t: 'mat', v: s.split(';').map(r => r.trim().split(/\s+/)) });
const pick = (o, v) => ({ t: 'pick', o, v }), yes = pick(['Yes', 'No'], 0), no = pick(['Yes', 'No'], 1), T = pick(['True', 'False'], 0), F = pick(['True', 'False'], 1);
const dep = pick(['Linearly independent', 'Linearly dependent'], 1), ind = pick(['Linearly independent', 'Linearly dependent'], 0), valid = i => pick(['Valid', 'Not valid'], i);
/** words before, maths before, spec, more */
const w = (t, s, o = {}) => ({ x: t, s, ...o }), l = (m, s, o = {}) => ({ l: m, s, ...o }), wl = (t, m, s, o = {}) => ({ x: t, l: m, s, ...o });
const eq = (...a) => a.map(([m, v]) => l(m + ' =', x(v)));
const R4 = 'Rows TT, TF, FT, FF:', R8 = 'Rows TTT, TTF, TFT, TFF, FTT, FTF, FFT, FFF:', NP = { u: 'Not possible' };
const Q = {}, add = (ids, p, m) => { for (const i of ids.split(' ')) Q[i] = { p, ...(m ? { m: 1 } : {}) }; };

// ---------- logic
add('lg-02', [w('Last column. ' + R4, txt('FFTT'))], 1); add('lg-03', [w('Last column. ' + R4, txt('TTTT')), w('So the formula is', pick(['a tautology', 'not a tautology'], 0))]);
add('lg-04', [w('Last column. ' + R8, txt('TFFFTFTT'))], 1); add('lg-06', [w('Last column for A = T (rows BCD = TTT, TTF, TFT, TFF, FTT, FTF, FFT, FFF):', txt('FFTFTTTT')), w('Last column for A = F (the same order):', txt('FFTFFFTF'))], 1);
add('lg-05a', [w('Truth values of your negation. ' + R4, txt('FFTF'))], 1); add('lg-05b', [w('Truth values of your negation. ' + R8, txt('FTFFFFFF'))], 1);
add('lg-07', [wl('b = bat, f = can fly. Last column of (premises) → (conclusion). ' + R4, '((b \\to f) \\wedge \\neg b) \\to \\neg f:', txt('TTFT')), w('The argument is', valid(1))]);
add('lg-08', [wl('s = studies hard, d = dean’s list. ' + R4, '((s \\to d) \\wedge d) \\to s:', txt('TTFT')), w('The argument is', valid(1))]);
add('lg-13', [wl(R4, 'p \\wedge \\neg q \\to p \\wedge q:', txt('TFTT')), w('Is it a logical consequence of ¬p?', yes)]);
add('lg-14b', [w('Satisfiable?', yes), w('Values of p, q, r that make it true (like TFT):', txt('FFT'))]);
// ---------- number theory
add('nt-04', [w('Sodas left over:', x('4'))]);
add('nt-05b', [w('', pick(['Always prime', 'Always composite', 'It depends on n'], 2))], 1);
add('nt-05d', [w('For almost every n it is', pick(['Prime', 'Composite'], 1)), wl('The only exception is', 'n =', x('1'))]);
add('nt-08c', [wl('If p ≠ q:', '\\phi(pq) =', x('(p-1)(q-1)')), wl('If p = q:', '\\phi(p^2) =', x('p^2-p'))]);
add('nt-14', [w('Does a have an inverse mod m?', yes), l('a^{-1} \\equiv', x('133'))]);
add('nt-15a', [w('Does every nonzero element have an inverse?', no), w('Elements without an inverse:', set('2, 4, 5, 6, 8'))]);
add('nt-15c', [w('Number of elements:', x('0'))]); add('nt-16c', [l('2^{-1} =', none, { u: 'Does not exist' })]); add('nt-19', [l('x =', x('2000'))]);
add('nt-24', [wl('', '\\textstyle\\sum i\\,x_i \\bmod 11 =', x('2')), w('Is it valid?', no)]);
add('nt-31a', [w('Is the scheme safe?', no)], 1); add('nt-31b', [w('Can she compute it efficiently?', pick(['Yes', 'No efficient way is known'], 1))], 1);
// ---------- sets and relations
add('rel-03', [w('Invertible?', yes), l('f^{-1}(y) =', x('\\frac{y}{1-y}'))]); add('rel-04a', [wl('Invertible for every a with', 'a \\neq', x('0'))]);
const ones = n => mat(Array(n).fill(Array(n).fill('1').join(' ')).join(';'));
add('rel-13c', [l('M_{R^2} =', ones(3)), wl('Number of pairs:', '|R^2| =', x('9'))]);
add('rel-20c', [l('M_{R^*} =', ones(4)), w('Number of pairs:', x('16'))]); add('rel-20d', [wl('Matrix of the closure:', '', ones(4))]); add('rel-20e', [wl('Matrix of the closure:', '', ones(4)), w('Number of equivalence classes:', x('1'))]);
add('rel-21b', [w('', set('(1,1),(1,2),(1,4),(2,1),(2,2),(2,4),(3,3),(4,1),(4,2),(4,4)'))]); add('rel-27', [w('In order, with commas:', txt('0 0001 001 01 010 0101 011 11'))]);
add('rel-28a', [w('Number of lines:', x('7')), w('Minimal elements:', set('2, 5')), w('Maximal elements:', set('12, 20, 25'))], 1);
add('rel-28b', [w('Number of lines:', x('12')), w('Number of levels:', x('4'))], 1); add('rel-28c', [w('From bottom to top, with commas:', txt('0 0001 001 01 010 0101 011 11')), w('Number of lines:', x('7'))], 1);
// ---------- vectors
add('vec-07c', [wl('Length of the arrow:', '|\\vec F| \\approx', x('5.38'), { r: 'N' }), wl('Its angle:', '\\varphi_F \\approx', x('55.34'), { r: '°' })], 1);
add('vec-07d', [l('\\vec F \\approx', { t: 'mat', v: [['3.060'], ['4.427']] }), l('|\\vec F| \\approx', x('5.38'), { r: 'N' }), l('\\varphi_F \\approx', x('55.34'), { r: '°' })]);
add('vec-09', [...eq(['\\vec a \\cdot \\vec b', '2'], ['\\vec a \\cdot \\vec c', '1'], ['\\vec b \\cdot \\vec c', '0']), w('Orthogonal:', pick(['a and b', 'a and c', 'b and c'], 2))]);
add('vec-11', [wl('For the midpoints M of AB and N of AC:', '\\overrightarrow{MN} = c \\cdot \\overrightarrow{BC}, \\; c =', x('\\frac12'))], 1);
// ---------- linear systems
const sol = '\\text{Does the system have a solution?}';
add('la-02a ls-02a', [wl('Coefficient matrix', 'A =', mat('1 -7 2 -5 8;0 1 -3 3 1;0 0 0 1 -1')), w('Augmented matrix', mat('1 -7 2 -5 8 10;0 1 -3 3 1 -5;0 0 0 1 -1 4')), w('Pivot columns:', set('1, 2, 4')), w('Free variables:', set('x_3, x_5')), ...eq(['x_1', '-89+19x_3-31x_5'], ['x_2', '-17+3x_3-4x_5'], ['x_4', '4+x_5'])]);
add('la-02b ls-02b', [wl('Coefficient matrix', 'A =', mat('1 -2 -1 3;0 0 1 1;0 0 0 1')), w('Augmented matrix', mat('1 -2 -1 3 0;0 0 1 1 3;0 0 0 1 5')), w('Pivot columns:', set('1, 3, 4')), w('Free variable:', set('x_2')), ...eq(['x_1', '-17+2x_2'], ['x_3', '-2'], ['x_4', '5'])]);
const ref = 'In row echelon form?';
add('la-03a', [w(ref, yes), ...eq(['x_1', '1-x_3'], ['x_2', '2-x_3'], ['x_4', '3'])]); add('la-03b', [w(ref, yes), ...eq(['x_1', '\\frac{67}{15}+2x_2-\\frac{10}{3}x_4'], ['x_3', '\\frac{7}{15}-\\frac13x_4'], ['x_5', '\\frac65'])]);
add('la-03c', [w(ref, no), wl('Row echelon form of the whole matrix, by moving rows only:', '', mat('1 2 0 0 8;0 0 1 0 9;0 0 0 1 10;0 0 0 0 7')), w('Does the system have a solution?', no)]);
add('la-03d', [w(ref, yes), ...eq(['x_1', '5'], ['x_2', '\\frac53'], ['x_4', '\\frac56'], ['x_5', '\\frac72']), w('Free variable:', set('x_3'))]);
add('ls-03a', [w(ref, yes), w('Does the system have a solution?', no)]); add('ls-03b', [w(ref, yes), wl('Variables x, y, z, t with y and t free:', 'x =', x('1+2y-\\frac{10}{3}t')), l('z =', x('1-\\frac13t'))]);
add('ls-03c', [w(ref, no), wl('Row echelon form of the whole matrix, by moving rows only:', '', mat('1 2 0 0;0 0 1 0;0 0 0 1;0 0 0 0')), w('Does the system have a solution?', no)]); add('ls-03d', [w(ref, yes), w('Does the system have a solution?', no)]);
add('la-06 ls-06', [wl('No solution for', 'a =', x('-4')), wl('Infinitely many solutions for', 'a =', x('4')), w('Exactly one solution for every a except', set('4, -4'))]);
add('la-16a', [l('A =', mat('1 -3 5;9 -1 1;1 5 4')), l('B =', mat('7;-1;0')), ...eq(['x_1', '-\\frac{50}{163}'], ['x_2', '-\\frac{122}{163}'], ['x_3', '\\frac{165}{163}'])]);
add('la-16b', [l('A =', mat('1 0 -3 1;5 1 0 -8;2 -5 9 -1;0 3 -1 7')), l('B =', mat('7;3;0;2')), ...eq(['x_1', '\\frac{562}{253}'], ['x_2', '-\\frac{419}{253}'], ['x_3', '-\\frac{335}{253}'], ['x_4', '\\frac{204}{253}'])]);
add('la-13', [wl('Columns = from A, B, C. Rows = to A, B, C:', 'P =', mat('0.85 0.15 0.05;0.05 0.75 0.05;0.10 0.10 0.90')), w('After one year: A', x('39'), { r: '%' }), w('B', x('19'), { r: '%' }), w('C', x('42'), { r: '%' })]);
add('mat-09a', [wl('Columns = from A, B, C. Rows = to A, B, C:', 'X =', mat('0.85 0.15 0.05;0.05 0.75 0.05;0.10 0.10 0.90'))]);
add('mat-22', [wl('With x₃ and x₄ free:', 'x_1 =', x('-2x_3+3x_4')), l('x_2 =', x('1-\\frac12x_3+\\frac12x_4'))]);
add('mat-23', [wl('Solvable only for', 'a =', x('2')), wl('Then, with x₃ free:', 'x_1 =', x('2-2x_3')), l('x_2 =', x('-\\frac12x_3'))]);
add('mat-24', [wl('The special value is', 'a =', x('1')), wl('For every other a:', 'x =', x('a+3')), ...eq(['y', '2'], ['z', '-1']), wl('For the special value, with z free:', 'x =', x('2-2z')), l('y =', x('1-z'))]);
// ---------- matrices
add('mat-02 mat-03 mat-07d', [w('', { ...none }, { ...NP, free: 1 })]); add('mat-12', [l('(AB)^T =', mat('-9 0 -3;-2 4 17;5 13 47')), l('B^TA^T =', mat('-9 0 -3;-2 4 17;5 13 47'))]);
const half = '\\frac12 \\frac12;\\frac12 \\frac12'; add('la-17a', ['A^2 =', 'A^3 =', 'A^k ='].map(m => l(m, mat(half)))); add('la-17b', [l('B^2 =', mat('1 0;0 1')), l('B^3 =', mat('1 0;0 -1')), l('B^k =', mat('1 0;0 (-1)^k'))]);
add('la-17c', [l('C^2 =', mat('0 0;0 0')), l('C^3 =', mat('0 0;0 0')), wl('For k ≥ 2:', 'C^k =', mat('0 0;0 0'))]);
add('la-09', [l('A =', mat('2 3;3 4')), l('B =', mat('1 -1;-1 1')), l('AB =', mat('-1 1;-1 1')), l('BA =', mat('-1 -1;1 1')), w('Commutative?', no)]);
add('la-21b', [l('b_3 =', x('b_1+b_2'))]); add('la-22b', [wl('If ad − bc ≠ 0:', '(ad-bc)\\cdot A_2^{-1} =', mat('d -b 0 0;-c a 0 0;0 0 d -b;0 0 -c a'))]);
add('la-22c', [wl('If k ≠ 0:', 'A_3^{-1} =', mat('\\frac{1}{k} 0 0 0;-\\frac{1}{k^2} \\frac{1}{k} 0 0;\\frac{1}{k^3} -\\frac{1}{k^2} \\frac{1}{k} 0;-\\frac{1}{k^4} \\frac{1}{k^3} -\\frac{1}{k^2} \\frac{1}{k}'))]);
add('la-34b la-34c', [w('Area:', x('5'))], 1);
const reg = 'Regular?'; add('mat-27a', [w(reg, yes), l('A^{-1} =', mat('1 -2 1 0;0 1 -2 1;0 0 1 -2;0 0 0 1'))]);
add('mat-27b', [w(reg, yes), l('A^{-1} =', mat('\\frac12 0 0 0 0;0 \\frac14 0 0 0;0 0 \\frac18 0 0;0 0 0 \\frac{1}{16} 0;0 0 0 0 \\frac{1}{32}'))]); add('mat-27c', [w(reg, yes), l('A^{-1} =', mat('\\frac12 \\frac12 0;\\frac12 \\frac12 1;0 1 1'))]);
add('mat-27d', [l('\\det A =', x('0')), w(reg, no)]); add('mat-27e', [w(reg, yes), l('A^{-1} =', mat('1 -2 0 0;0 1 -2 0;0 0 1 -2;0 0 0 1'))]);
add('mat-27f', [w(reg, yes), wl('Entry in row 1, column 1 of the inverse:', '', x('2-n')), w('Every other entry of row 1:', x('1')), w('Every other entry on the diagonal:', x('-1'))]);
add('mat-18f', [...eq(['D_3', '3'], ['D_4', '5'], ['D_5', '8']), wl('In general:', 'D_n = D_{n-1} +', pick(['Dₙ₋₂', 'n', '2'], 0))], 1); add('mat-18g', [wl('For n = 3:', 'V_3 =', x('(x_2-x_1)(x_3-x_1)(x_3-x_2)'))], 1);
add('mat-19', [wl('The determinant is 0 exactly when', 'x =', x('1')), wl('or', 'y =', x('1')), wl('or', 'z =', x('1'))]);
// ---------- vector spaces
add('vs-03', [w('Correct letters:', set('b, d, e'))]);
add('la-42a', [wl('For a matrix with rows (a, b) and (c, d) in the subspace:', 'c =', x('0')), l('d =', x('0')), w('Dimension:', x('2'))]); add('la-42b', [wl('For a matrix with rows (a, b) and (c, d) in the subspace:', 'c =', x('-b')), l('d =', x('0')), w('Dimension:', x('2'))]);
add('la-42c', [wl('For a matrix with rows (a, b) and (c, d) in the subspace:', 'b =', x('-a')), l('c =', x('a')), l('d =', x('0')), w('Dimension:', x('1'))]); add('la-42d', [wl('For a matrix with rows (a, b) and (c, d) in the subspace:', 'c =', x('0')), w('Dimension:', x('3'))]);
const nul = (d, ...v) => [w('Dimension of the null space:', x(String(d))), ...(v.length ? [w('A basis:', span(...v))] : [])];
add('la-43a', nul(1, '1 1')); add('la-43b', nul(1, '-2 1 0')); add('la-43c', nul(3, '1 0 0', '0 1 0', '0 0 1')); add('la-43d', nul(2, '-1 1 0', '2 0 1')); add('la-43e', nul(0));
add('la-44a vs-04a', [wl('Consistent exactly when', 'b_3 =', x('0'))]); add('la-44b vs-04b', [wl('Consistent exactly when', 'b_2 =', x('2b_1')), wl('and', 'b_3 =', x('-b_1'))]); add('la-44c vs-04c', [wl('Consistent exactly when', 'b_3 =', x('-b_1'))]);
const r45 = (r, n, p) => [l('\\mathrm{rank}(A) =', x(String(r))), w('Free variable:', set('x_3')), w('Basis of the null space:', span(n)), ...(p ? [wl('Solution with x₃ = 0:', 'x =', tup(p))] : [w('Does Ax = (1, 0, 3) have a solution?', no)])];
add('la-45a', r45(3, '2 -1 1 0', '3, 0, 0, -2')); add('la-45b', r45(2, '1 -2 1')); add('la-45c', r45(3, '-7 3 1 0', '4, -5, 0, 6')); add('la-45d', r45(3, '-7 3 1 0', '5, -5, 0, 3'));
add('la-46a', [wl('Solvable exactly when', 'b_2 =', x('2b_1')), wl('and', 'b_4 =', x('3b_3-3b_1')), wl('With b₁ and b₃:', 'x_1 =', x('5b_1-2b_3')), l('x_2 =', x('b_3-2b_1'))]);
add('la-46b', [wl('Solvable exactly when', 'b_2 =', x('2b_1')), wl('and', 'b_4 =', x('3b_3-3b_1')), wl('With b₁, b₃ and x₃ free:', 'x_1 =', x('5b_1-2b_3-x_3')), l('x_2 =', x('b_3-2b_1-x_3'))]);
const rel4 = ['r < m', 'r = m < n', 'r = n < m', 'r = m = n']; 'abcd'.split('').forEach((k, i) => add('la-49' + k, [w('', pick(rel4, i))]));
add('la-50', [l('\\det[v_1\\ v_2\\ v_3] =', x('1')), l('v_4 = c_1v_1 + c_2v_2 + c_3v_3 \\text{ with } (c_1, c_2, c_3) =', tup('-1, -1, 4'))], 1);
add('la-52c', [w('They span ℝ³:', F), w('Basis of the subspace they span:', span('1 1 -1')), w('Its dimension:', x('1'))]);
add('la-56a', [l('2 = c_1(1+t) + c_2(1-t) \\text{ with } (c_1, c_2) =', tup('1, 1'))], 1); add('la-56b', [w('A basis, written as (constant, number in front of t):', span('1 1', '1 -1')), wl('Dimension:', '', x('2'))]);
const still = 'Does this still hold if the w’s are dependent?';
add('la-57a vs-12a', [w('The v’s are', dep), l('c_1v_1 + c_2v_2 + c_3v_3 = 0 \\text{ with } (c_1, c_2, c_3) =', span('1 1 1')), w(still, yes)]); add('la-57b vs-12b', [w('The v’s are', ind), w(still, no)]);
add('vs-12c', [w('Claim (a) still holds:', yes), w('Claim (b) still holds:', no)], 1);
add('la-58 vs-05', [w('The vectors are', dep), w('They span ℝ⁴:', no), w('Largest number of independent vectors:', x('3')), w('Dimension of their span:', x('3'))]);
add('la-59a', [w('Is b in the subspace?', no)], 1); add('la-59b', [w('Is every b in the subspace?', yes), wl('With x₄ free:', 'x_1 =', x('5b_1-2b_2')), l('x_2 =', x('-2b_1+b_2')), l('x_3 =', x('\\frac12b_3'))]);
add('la-60b', [w('Rank 2 for every c except', set('d, -d'))]);
const col = [w('Basis of the column space:', span('1 0', '0 1')), w('Its dimension:', x('2'))], nl = [w('Basis of the null space:', span('-1 0 1 0 0', '0 -1 0 1 0', '-1 0 0 0 1')), w('Its dimension:', x('3'))]; add('la-61d', [...col, ...nl]); add('vs-13d1', col); add('vs-13d2', nl);
add('la-68', [l('\\dim(\\mathrm{null}(A)) =', x('7-r')), l('\\dim(\\mathrm{row}(A)) =', x('r')), l('r(A^T) =', x('r')), l('\\dim(\\mathrm{null}(A^T)) =', x('4-r'))]);
add('la-70a', [l('Au =', tup('0, -3, 3')), w('Is u in null(A)?', no), w('Could u be in col(A)?', no)]); add('la-70b', [w('Is v in col(A)?', yes), w('Could v be in null(A)?', no)]);
add('la-72', [wl('Echelon form with pivots 1 and zeros above them:', 'U =', mat('1 2 0 2 1;0 0 1 3 1;0 0 0 0 0')), l('\\dim(\\mathrm{col}(A)) =', x('2')), l('\\dim(\\mathrm{row}(A)) =', x('2')), l('\\dim(\\mathrm{null}(A)) =', x('3')), l('\\dim(\\mathrm{null}(A^T)) =', x('1'))]);
add('la-73a', [wl('Solvable exactly when', 'b_2 =', x('0'))]); add('la-73e', [wl('With x₂ and x₃ free:', 'x_1 =', x('\\frac{-b_1+3b_3}{5}-2x_2')), l('x_4 =', x('\\frac{2b_1-b_3}{5}'))]);
// ---------- linear maps
const lin = 'Is T linear?'; add('la-62a', [w(lin, yes), l('A =', mat('0 1;1 0'))]); add('la-62b', [w(lin, yes), l('A =', mat('1 0;1 0'))]); add('la-62c', [w(lin, yes), l('A =', mat('0 0;1 0'))]); add('la-62d la-62e', [w(lin, no)]);
add('la-64b lm-06b', [wl('For v = (v₁, v₂):', 'T(T(v)) =', tup('v_1+2, v_2+2'))]);
const rk = (r, rb, k, kb) => [w('Dimension of the range:', x(String(r))), ...(rb.length ? [w('Basis of the range:', span(...rb))] : []), w('Dimension of the kernel:', x(String(k))), ...(kb.length ? [w('Basis of the kernel:', span(...kb))] : [])], e2 = ['1 0', '0 1'];
add('la-65a lm-04a', rk(2, e2, 0, [])); add('la-65b lm-04b', rk(2, e2, 1, ['0 0 1'])); add('la-65c lm-04c', rk(0, [], 2, e2)); add('la-65d lm-04d', rk(1, ['1 1'], 1, ['0 1'])); add('lm-04e', rk(2, ['2 3 1', '-1 4 -5'], 0, []));
add('la-75c', [wl('A is a number times the identity matrix:', 'A = c \\cdot I_n, \\; c =', x('3'))]); add('lm-03a', [wl('As a map ℝ³ → ℝ²:', 'A =', mat('1 0 0;0 1 0'))]);
add('lm-03d', [l('A =', { t: 'mat', v: [['\\cos\\phi', '-\\sin\\phi'], ['\\sin\\phi', '\\cos\\phi']] })]);
const kinds = ['all symmetric matrices', 'all skew-symmetric matrices', 'only the zero matrix', 'all matrices']; add('lm-05b', [w('The kernel is the set of', pick(kinds, 0)), l('\\dim\\ker(L) =', x('\\frac{n(n+1)}{2}'))]); add('lm-05c', [w('The image is the set of', pick(kinds, 1)), l('\\dim\\mathrm{im}(L) =', x('\\frac{n(n-1)}{2}'))]);
// ---------- groups
add('grp-03a', [l('\\mathbb{Z}_{12}^* =', set('1, 5, 7, 11')), w('Its order:', x('4'))]); add('grp-03b', [w('Table with rows and columns 1, 5, 7, 11:', mat('1 5 7 11;5 1 11 7;7 11 1 5;11 7 5 1'))]);
add('grp-05a', [w('Number of groups:', x('1')), w('Table with rows and columns e, a:', mat('e a;a e'))]); add('grp-05b', [w('Number of groups:', x('1')), w('Table with rows and columns e, a, b:', mat('e a b;a b e;b e a'))]); add('grp-05c', [w('Number of groups:', x('2'))], 1);
const sd = i => pick(['The same', 'Disjoint'], i); add('grp-06b1', [w('', sd(1))]); add('grp-06b2', [w('', sd(0))]); add('grp-08a', [w('Number of elements:', x('p-1'))], 1); add('grp-14', [w('The statement is', F)], 1);
add('grp-15a grp-15b', [w('Number of cosets:', x('3')), w('Elements in each coset:', x('2'))], 1); add('grp-10a', [w('Number of cosets:', x('5')), w('Elements in each coset:', x('3'))], 1);
add('grp-19b1', [wl('', '\\ker(\\phi) = c\\,\\mathbb{Z} \\text{ with } c =', x('12'))]); add('grp-19b2', [l('|\\phi(\\mathbb{Z})| =', x('12')), w('Is φ onto?', yes)]);
add('grp-19d', [w('Is φ a homomorphism?', yes), l('\\ker(\\phi) = c\\,\\mathbb{Z} \\text{ with } c =', x('12')), l('|\\phi(\\mathbb{Z})| =', x('12')), l('\\mathbb{Z}_{24} \\cong \\mathbb{Z}_6 \\times \\mathbb{Z}_4?', no)]);
add('grp-20a', [w('Number of cosets:', x('8')), l('14 + H =', set('6, 14, 22'))], 1);
// ---------- final, Dec 2020
add('ex20-02d', [wl('Write m, c for mouse, case and b, w, o for the colours:', 'R =', set('(m,b),(m,o),(c,w),(c,o)'))]); add('ex20-04a', [l('\\det A =', x('-20')), w('So A is', pick(['invertible', 'not invertible'], 0))]);
add('ex20-06a', [wl(R4, 'p \\to q:', txt('TFTT')), wl('The same rows,', '\\neg p \\vee q:', txt('TFTT'))]); add('ex20-06b2', [w('Truth values of your negation. ' + R8, txt('FTFTFTFF'))], 1);
add('ex20-06c', [wl('e = easy, p = pass. ' + R4, '((e \\to p) \\wedge p) \\to e:', txt('TTFT')), w('The argument is', valid(1))]); add('ex20-07a', [wl(R4, '\\neg(p \\vee q):', txt('FFFT')), wl('The same rows,', '\\neg p \\wedge \\neg q:', txt('FFFT'))]);
add('ex20-07c', [w('It is true whenever p is', pick(['T', 'F'], 1))], 1); add('ex20-08d1', [w('Is there a Hasse diagram for R₃?', no)]);
add('ex20-08d2', [w('The partition, as a set of sets:', set('\\{000\\}, \\{001, 010, 100\\}, \\{011, 101, 110\\}, \\{111\\}'))]); add('ex20-08d3', [w('Number of lines:', x('6')), w('Minimal elements:', set('3, 5')), w('Maximal elements:', set('24, 45'))], 1);
// ---------- final, Dec 2022
add('ex22-03a', [wl('With x₃ and x₅ free:', 'x_1 =', x('-2x_3+x_5')), ...eq(['x_2', '-3x_3-2x_5'], ['x_4', '-3x_5'])]); add('ex22-06a', [w('Tautology?', no), w('A row p, q, r where it is F (like TFT):', txt('TTF'))]);
add('ex22-06b', [w('With s = study, g = good grades, j = good job. The argument is', valid(1)), w('Row s, g, j that shows it (like TFT):', txt('TTF'))], 1); const tr = i => pick(['Transitive', 'Not transitive'], i); add('ex22-07a', [w('', tr(0))], 1); add('ex22-07b', [w('', tr(1))], 1);
add('ex22-08b', [w('The partition, as a set of sets of subsets:', set('\\{\\varnothing\\}, \\{\\{a\\},\\{b\\},\\{c\\}\\}, \\{\\{a,b\\},\\{a,c\\},\\{b,c\\}\\}, \\{\\{a,b,c\\}\\}'))]);
// ---------- practice test and midterm
add('pt20-01c', [w('The vectors are', dep), l('w = c_1u + c_2v \\text{ with } (c_1, c_2) =', tup('1, 1'))]);
add('pt20-02a', [wl('Coefficient matrix', 'A =', mat('1 2 \\lambda;-2 1 -2\\lambda;2 5 -1')), w('Augmented matrix', mat('1 2 \\lambda -3;-2 1 -2\\lambda 6;2 5 -1 3'))]); add('pt20-02b', [l('\\det A =', x('-10\\lambda-5')), wl('Unique solution for every', '\\lambda \\neq', x('-\\frac12'))]);
add('pt20-03a', [w('Go on until the pivots are 1 with zeros above them, so it can be checked:', mat('1 \\frac12 0 0 \\frac12;0 0 1 0 \\frac12;0 0 0 1 \\frac13;0 0 0 0 0'))]); add('pt20-03b', [w('Pivot columns:', set('1, 3, 4')), l('\\dim \\mathrm{Null}(A) =', x('2'))]);
add('pt20-06a', [wl(R4, 'A \\Rightarrow B:', txt('TFTT')), wl('The same rows,', '\\neg B \\Rightarrow \\neg A:', txt('TFTT'))]); add('pt20-06b1', [w('Truth values of your negation. ' + R4, txt('TFTT'))], 1); add('pt20-06b2', [w('Truth values of your negation. ' + R8, txt('FTFFFFFF'))], 1);
add('pt20-07d', [w('The partition, as a set of sets:', set('\\{A, C\\}, \\{B, D\\}'))], 1);
add('mt23-01a', [w('The vectors are', dep), l('t = c \\cdot v \\text{ with } c =', x('2'))]); add('mt23-06a', [l('\\det(A) =', x('8')), w('Invertible?', yes)]); add('mt23-07a', [w('Area:', x('20'), { r: 'cm²' })]);
add('mt23-07b mt23-09a', [l('\\det A =', x('12\\lambda-26')), wl('Invertible for every', '\\lambda \\neq', x('\\frac{13}{6}'))]); add('mt23-12c', [w('Is T² a rotation?', yes), w('Its angle:', x('\\frac{\\pi}{3}'))]);

for (const k in Q) for (const p of Q[k].p) { if (!p.x) delete p.x; if (!p.l) delete p.l; }
export const MORE = Q;
const TIME = { pick: 35, x: 60, tup: 60, set: 60, mat: 110, span: 110, txt: 80, none: 40 };
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const f = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../content/ovaltine/algebra.json'), raw = fs.readFileSync(f, 'utf8'), d = JSON.parse(raw), have = new Map(d.q.map(q => [q.id, q])); let n = 0;
  for (const id in Q) { const q = have.get(id); if (!q) throw new Error('no question ' + id); q.p = Q[id].p; if (Q[id].m) q.m = 1; else delete q.m; q.t = Math.min(420, q.p.reduce((a, p) => a + TIME[p.s.t], 0)); q.r = 1; n++; }
  const NOTE = '<p><b>Note:</b> The lecturer\u2019s answer key says \u201cYes\u201d here, probably because it reads the number in front of \\(x_3\\) as a constant. But \\(\\sqrt{32} \\approx 5.66\\) is more than \\(4,\\) so \\(4 - \\sqrt{32}\\) is negative and its square root is not a real number. In the exam, write this reason next to your answer.</p>';
  for (const id of ['la-01d', 'ls-01d']) { const q = have.get(id); if (!q.e.includes(NOTE)) q.e.push(NOTE); }
  // a repeat of a changed question shares its progress, so it must be the same question
  for (const q of d.q) if (q.d) { const o = have.get(q.d); if (!!o.r !== !!q.r) { if (o.r && JSON.stringify(q.p) !== JSON.stringify(o.p)) { q.p = o.p; if (o.m) q.m = 1; else delete q.m; q.t = o.t; } q.r = o.r; if (!q.r) throw new Error('repeat ' + q.id); } }
  fs.writeFileSync(f, JSON.stringify(d) + (raw.endsWith('\n') ? '\n' : '')); console.log('questions updated:', n);
}
