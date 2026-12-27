// Hand corrections. null = self-graded (many valid answers, or the answer is an explanation).
const x = (v, o = {}) => ({ t: 'x', v, ...o }), set = v => ({ t: 'set', v }), tup = v => ({ t: 'tup', v }), ivl = v => ({ t: 'ivl', v }), mat = v => ({ t: 'mat', v }), txt = v => ({ t: 'txt', v }), cyc = v => ({ t: 'cyc', v }), span = (...v) => ({ t: 'span', v }), lin = (a, b) => ({ t: 'lin', a, b }), none = { t: 'none' };
const pick = (o, v) => ({ t: 'pick', o, v }), CD = ['Converges', 'Diverges'], DNE = 'Does not exist';
const one = (l, s, o = {}) => ({ p: [{ ...(l ? { l } : {}), s, ...o }] }), many = (...p) => ({ p: p.map(([l, s, o]) => ({ ...(l ? { l } : {}), s, ...o })) });
const xs = (...a) => many(...a.map(([l, v]) => [l, x(v)])), more = r => ({ ...r, more: 1 });
const SELF = 'nt-05b nt-13 ex22-09d ex20-02d ex20-08d2 ex22-08b pt20-03a la-72 la-21b la-47 la-48b la-56b lm-05c vs-12c la-49d grp-15a grp-15b grp-10a c2b-h1.1-05 c2b-h1.1-20a c3-h2.5-68a c3-h2.5-68b c3-h2.6-47 rel-20d rel-20e la-64b lm-06b';
export const FIX = Object.fromEntries(SELF.split(' ').map(k => [k, null]));
const nc = v => one('', x(v, { nc: 1 })), f = v => one('y =', x(v, { fn: 'f' }));
Object.assign(FIX, {
  // number theory
  'nt-11a': one('(s, t)\\text{ with }5s+11t=', lin([5, 11], 1)), 'nt-11b': one('(s, t)\\text{ with }21s+44t=\\gcd(21,44):', lin([21, 44], 1)), 'nt-11c': one('(s, t)\\text{ with }36s+48t=\\gcd(36,48):', lin([36, 48], 12)), 'nt-11d': one('(s, t)\\text{ with }34s+55t=\\gcd(34,55):', lin([34, 55], 1)), 'nt-11e': one('(s, t)\\text{ with }117s+213t=\\gcd(117,213):', lin([117, 213], 3)),
  'nt-12': one('', txt('KHUH LV D PHVVDJH')), 'nt-26': one('', txt('IZCZR BELAY XXRXS')), 'nt-27': one('', txt('BEWARE OF MARTIANS')), 'ex20-02e': one('', txt('MES ZUFF')), 'ex22-02b': one('', txt('CODE MONKEY')),
  'nt-28a': one('\\{p, q\\} =', set('\\{3, 11\\}')),
  'ex20-09a': one('\\sum i\\,x_i \\bmod 11 =', x('4')), 'ex20-09b': one('x_6 =', x('3')), 'ex22-04b': one('D_n =', x('n+1')),
  // relations and groups
  'ex20-08b': one('M_{R_2} =', mat([['1', '0', '0', '0'], ['0', '1', '1', '0'], ['0', '1', '1', '0'], ['0', '0', '0', '1']]), { x: 'Order 00, 01, 10, 11:' }),
  'pt20-07a': one('M_R =', mat([['0', '0', '1', '0'], ['0', '0', '0', '1'], ['1', '0', '0', '0'], ['0', '1', '0', '0']]), { x: 'Order A, B, C, D:' }),
  'rel-09b3': one('', txt('001001001001001')), 'rel-09b4': one('', txt('000100010001000')), 'rel-09b5': one('', txt('001101011001001')), 'rel-09b6': one('', txt('000000000001000')), 'rel-09b7': one('', txt('110110110110110')),
  'rel-21c': more(one('', set('\\{(1, 1), (1, 2), (1, 4), (2, 1), (2, 2), (2, 4), (3, 3), (4, 1), (4, 2), (4, 4)\\}'))),
  'grp-06c': more(one('|\\mathbb{Z} : H| =', x('3'))), 'grp-13a': one('\\sigma =', cyc('(12)(45)')), 'grp-13b1': one('\\sigma^{-1} =', cyc('(12)(45)')), 'grp-13b2': one('\\sigma^2 =', txt('123456'), { x: 'One-line notation:' }), 'grp-13b3': one('\\sigma^3 =', txt('213546'), { x: 'One-line notation:' }),
  // systems and matrices
  'la-16a': more(xs(['x_1 =', '-\\frac{50}{163}'], ['x_2 =', '-\\frac{122}{163}'], ['x_3 =', '\\frac{165}{163}'])), 'la-17b': one('B^k =', mat([['1', '0'], ['0', '(-1)^k']])),
  'la-07b': one('', { ...tup('(4, 2)'), by: 1 }, { u: 'Undefined', x: 'Size:' }), 'la-07c': one('', { ...tup('(4, 5)'), by: 1 }, { u: 'Undefined', x: 'Size:' }),
  ...Object.fromEntries('adefgh'.split('').map(k => ['la-07' + k, one('', none, { u: 'Undefined', x: 'Size:' })])),
  'mt23-13b': one('', span(['1', '-2', '-4']), { x: 'Basis of the kernel:' }),
  'la-74': many(['A^{-1} =', mat([['\\frac34', '\\frac12', '\\frac14'], ['\\frac12', '1', '\\frac12'], ['\\frac14', '\\frac12', '\\frac34']])], ['x =', tup('(1, 2, 2)')]),
  'vs-11b': many(['', span(['-1', '3', '5']), { x: 'Basis:' }], ['\\dim =', x('1')]),
  'mat-08a': nc('A^2 + AB + BA + B^2'), 'mat-08b': nc('A^2 - AB - BA + B^2'), 'mat-08c': nc('A^2 - AB + BA - B^2'), 'mat-08d': nc('A^2 + AB - BA - B^2'),
  // sequences and series
  'c1-s05': more(one('a_n =', x('\\frac12\\left(-\\frac43\\right)^{n-1}'))), 'c1-s06': more(one('a_n =', x('3-5(n-1)'))), 'c1-s49': one('D =', x('\\frac{H\\cdot(1+r)}{1-r}')),
  'c1-s60': many(['L =', x('\\infty')], ['', pick(CD, 1)]), 'c1-s61': many(['L =', x('\\frac34')], ['', pick(CD, 0)]),
  'c1-s69': many(['a =', x('0'), { x: 'Center' }], ['R =', x('1')], ['I =', ivl('(-1,1)')]), 'c1-s70': many(['a =', x('2'), { x: 'Center' }], ['R =', x('1')], ['I =', ivl('(1,3)')]),
  'c1-h11.1-75': one('r \\in', ivl('(-1,1)')), 'c1-h11.4-46': one('p \\in', ivl('(1,\\infty)')),
  'c1-h11.2-61': many(['x \\in', ivl('(-1,5)'), { x: 'Converges for' }], ['', x('\\frac{3}{5-x}'), { x: 'Sum:' }]), 'c1-h11.2-63': many(['x \\in', ivl('(-\\infty,-2)\\cup(2,\\infty)'), { x: 'Converges for' }], ['', x('\\frac{x}{x-2}'), { x: 'Sum:' }]), 'c1-h11.2-66': many(['x \\in', ivl('\\mathbb{R}'), { x: 'Converges for' }], ['', x('\\frac{3}{3-\\sin x}'), { x: 'Sum:' }]),
  'c1-h11.2-69': more(many(['a_n =', x('\\frac{2}{n(n+1)}'), { x: 'For n ≥ 2:' }], ['\\sum a_n =', x('1')])),
  // functions and limits
  'c2a-s02': many(['y =', x('0.06x')], ['', x('1.8'), { x: 'For 30 km:', r: 'liters' }]), 'c2a-s03': many(['y =', x('10x+20')], ['', x('70'), { x: 'For 5 hours:', r: 'marks' }]),
  'c2b-s01': many(['\\lim_{x\\to0^+}f(x) =', x('\\infty')], ['\\lim_{x\\to0^-}f(x) =', x('\\infty')]),
  'c2b-h1.1-19b': one('', x('1993', { tol: 5 }), { x: 'About' }), 'c2b-h1.1-19c': many(['', x('1910', { tol: 6 }), { x: 'Smallest around' }], ['', x('2000', { tol: 6 }), { x: 'Largest around' }]), 'c2b-h1.1-23a': many(['', x('500', { tol: 25 }), { x: '6 AM:', r: 'MW' }], ['', x('730', { tol: 25 }), { x: '6 PM:', r: 'MW' }]), 'c2b-h1.1-31b': one('', x('74', { tol: 2 }), { x: 'About', r: '°F' }),
  'c2b-h1.1-75b': many(['', x('400'), { x: 'On $14,000:', r: 'dollars' }], ['', x('1900'), { x: 'On $26,000:', r: 'dollars' }]),
  'c2b-h1.3-01a': f('f(x)+3'), 'c2b-h1.3-01b': f('f(x)-3'), 'c2b-h1.3-01c': f('f(x-3)'), 'c2b-h1.3-01d': f('f(x+3)'), 'c2b-h1.3-01e': f('-f(x)'), 'c2b-h1.3-01f': f('f(-x)'), 'c2b-h1.3-01g': f('3f(x)'), 'c2b-h1.3-01h': f('\\frac13f(x)'),
  'c2b-h1.3-39a': more(one('(f\\circ g)(x) =', x('\\frac{2}{\\sin x}'))),
  'c2b-h1.7-11b': one('', x('0.0445', { tol: .00006 }), { x: 'Within', r: 'cm' }), 'c2b-h1.7-13a': one('\\delta =', x('0.025', { le: 1 })), 'c2b-h1.7-13b': one('\\delta =', x('0.0025', { le: 1 })), 'c2b-h1.7-41': one('', x('0.1', { le: 1 }), { x: 'Within a distance of' }),
  'c2b-h1.7-14': many(['\\delta =', x('0.02', { le: 1 }), { x: 'For ε = 0.1:' }], ['\\delta =', x('0.01', { le: 1 }), { x: 'For ε = 0.05:' }], ['\\delta =', x('0.002', { le: 1 }), { x: 'For ε = 0.01:' }]),
  // derivatives
  'c3-s05': many(["f'(0) =", x('0')], ["f'(a) =", x('0')]), 'c3-s06': many(["f'(1) =", x('2')], ["f'(x) =", x('2')]),
  'c3-s13': many(["f'(-2) =", x('-2'), { u: DNE }], ["f'(1) =", x('2'), { u: DNE }], ["f'(0) =", none, { u: DNE }]), 'c3-s22': many(["u'(1) =", x('\\frac34'), { u: DNE }], ["v'(1) =", none, { u: DNE }], ["w'(1) =", x('-2'), { u: DNE }]),
  'c3-s28': one("(\\arcsin x)' =", x('\\frac{1}{\\sqrt{1-x^2}}')), 'c3-s29': one("(\\arccos x)' =", x('-\\frac{1}{\\sqrt{1-x^2}}')), 'c3-s30': one("(\\arctan x)' =", x('\\frac{1}{1+x^2}')), 'c3-s31': one("(\\operatorname{arccot} x)' =", x('-\\frac{1}{1+x^2}')),
  'c3-s34': one('\\sqrt{4.05}\\approx', x('2.0125', { dec: 1 })), 'c4-s20': one('\\sqrt5\\approx', x('2.236068', { dec: 1 })), 'c4-h3.8-11': one('\\sqrt[4]{75}\\approx', x('2.94283096', { dec: 1 })),
  ...Object.fromEntries([['01', '-12x^3(5-x^4)^2'], ['02', '\\frac{3x^2}{2\\sqrt{x^3+2}}'], ['03', '-\\sin x\\cos(\\cos x)'], ['04', '2x\\sec^2(x^2)'], ['05', '\\frac{\\cos x}{2\\sqrt{\\sin x}}'], ['06', '\\frac{\\cos\\sqrt{x}}{2\\sqrt{x}}']].map(([k, v]) => ['c3-h2.5-' + k, more(one('\\frac{dy}{dx} =', x(v)))])),
  'c3-h2.5-70a': one("F'(x) =", x("\\alpha x^{\\alpha-1}f'(x^\\alpha)", { fn: 'f' })), 'c3-h2.5-70b': one("G'(x) =", x("\\alpha (f(x))^{\\alpha-1}f'(x)", { fn: 'f' })), 'c3-h2.5-72': one("f''(x) =", x("6xg'(x^2)+4x^3g''(x^2)", { fn: 'g' })),
  'c3-h2.5-80': many(['', x('0.0482'), { x: 'March 21:', r: 'h/day' }], ['', x('0.0240'), { x: 'May 21:', r: 'h/day' }]),
  'c3-h2.6-03b': many(['y =', x('(1-\\sqrt x)^2')], ["y' =", x('1-\\frac{1}{\\sqrt x}')]), 'c3-h2.6-36a': one('y =', x('-\\frac94x+\\frac14')),
  'c3-h2.6-43b': many(['y =', x('-x+1'), { x: 'At (0, 1):' }], ['y =', x('\\frac13x+2'), { x: 'At (0, 2):' }]),
  'c3-h2.6-45': one('', set('\\{(\\frac{5\\sqrt3}{4},\\frac54),(-\\frac{5\\sqrt3}{4},\\frac54),(\\frac{5\\sqrt3}{4},-\\frac54),(-\\frac{5\\sqrt3}{4},-\\frac54)\\}'), { x: 'All points:' }), 'c3-h2.6-65': one('', x('2'), { r: 'units' }),
  // applications and integrals
  'c4-s11': one('', set('\\{600, 1200\\}'), { x: 'Both side lengths in ft:' }), 'c4-h3.7-13': one('', set('\\{1000, 1500\\}'), { x: 'Both side lengths in ft:' }), 'c4-s15': many(['', x('\\frac{1}{\\sqrt{2e}}'), { x: 'Maximum' }], ['x =', x('\\frac{1}{\\sqrt2}'), { x: 'at' }]),
  'c4-h3.3-09': many(['', ivl('(-\\infty,1)\\cup(4,\\infty)'), { x: 'Increasing on' }], ['', ivl('(1,4)'), { x: 'Decreasing on' }], ['', x('6'), { x: 'Local max value' }], ['', x('-21'), { x: 'Local min value' }]),
  'c4-h3.3-13': many(['', ivl('(-\\infty,4)\\cup(6,\\infty)'), { x: 'Increasing on' }], ['', ivl('(4,5)\\cup(5,6)'), { x: 'Decreasing on' }], ['', x('8'), { x: 'Local max value' }], ['', x('12'), { x: 'Local min value' }]),
  'c5-s01': one('F(x) =', x('\\frac{x^2}{2}', { anti: 2 })), 'c5-s15': many(['I(x) =', x('\\frac{x^3}{3}')], ['I(1) =', x('\\frac13')]), 'c6-h5.1-13': more(one('', x('\\frac92'), { x: 'Area:' })), 'c6-h5.1-17': more(one('', x('\\frac83'), { x: 'Area:' })), 'c6-h5.5-17': one('', x('50+\\frac{28}{\\pi}'), { r: '°F' }),
});
// general solutions, written with the free variables
const gen = { b: [['x_1 =', '-1-4x_4'], ['x_2 =', '6-2x_4'], ['x_3 =', '2-3x_4']], c: [['x_1 =', '-2-6x_2-4x_5'], ['x_3 =', '1-3x_5'], ['x_4 =', '2-5x_5']], d: [['x_1 =', '7-2x_2-3x_4'], ['x_3 =', '1'], ['x_5 =', '2']] };
for (const p of ['la', 'ls']) { for (const k in gen) FIX[`${p}-04${k}`] = more(xs(...gen[k])); FIX[p + '-05b'] = xs(['x =', '-\\frac17-\\frac37z'], ['y =', '\\frac17-\\frac47z']); FIX[p + '-05c'] = xs(['x =', '\\frac13-\\frac{11}{3}t-\\frac53w'], ['y =', '\\frac13+\\frac73t+\\frac13w'], ['z =', '1-7t']); }
FIX['nt-11a'].p[0].l = '(s, t)\\text{ with }5s+11t=\\gcd(5,11):';
// T(T(v)): the vector letter or the pair of coordinates
for (const p of ['la-64', 'lm-06']) { FIX[p + 'a'] = one('T(T(v)) =', x('v', { or: '(v_1, v_2)' })); FIX[p + 'c'] = one('T(T(v)) =', x('-v', { or: '(-v_1, -v_2)' })); }
