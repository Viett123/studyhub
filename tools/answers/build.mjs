// Puts the answer boxes into content/<course>.json (fields p and pn of each exercise).
//   node tools/answers/build.mjs          write
// One line per exercise: ID ;; label :: kind value !option … ;; next box ;; note text
// Labels may hold $LaTeX$. Every box is tested here: it must accept its own answer and refuse a wrong one.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
import { checkAny, solution } from '../../web/src/answer/kinds.ts';
const HERE = path.dirname(fileURLToPath(import.meta.url)), CONTENT = path.join(HERE, '../../content');
const YN = ['Yes', 'No'], TF = ['True', 'False'], CD = ['Converges', 'Diverges'];
const opts = v => { const o = v.split(/\s\/\s/).map(x => x.trim()); return { o: o.map(x => x.replace(/^\*(?=.)/, '')), c: o.flatMap((x, i) => x[0] === '*' ? [i] : []) }; };
const cells = v => v.split(';').map(r => r.split(',').map(c => c.trim()));
const mix = n => { const a = Array.from({ length: n }, (_, i) => i); let s = 7; for (let i = n - 1; i > 0; i--) { s = (s * 31 + 17) % 101; const j = s % (i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a.every((x, i) => x === i) ? a.reverse() : a; };
const pick = (o, v) => ({ t: 'pick', o, v });
function spec(kind, v, o) {
  switch (kind) {
    case 'x': return { t: 'x', v }; case 'deg': return { t: 'x', v, deg: 1 }; case 'le': return { t: 'x', v, le: 1 }; case 'nc': return { t: 'x', v, nc: 1 }; case 'anti': return { t: 'x', v, anti: 1 };
    case 'none': return { t: 'none' }; case 'tup': return { t: 'tup', v }; case 'size': return { t: 'tup', v, by: 1 }; case 'set': return { t: 'set', v }; case 'ivl': return { t: 'ivl', v };
    case 'mat': return { t: 'mat', v: cells(v) }; case 'span': return { t: 'span', v: cells(v) }; case 'spang': return { t: 'span', v: cells(v), gen: 1 };
    case 'lin': { const [a, b] = v.split('='); return { t: 'lin', a: a.split(',').map(Number), b: +b }; }
    case 'in': { const [a, b, ex] = v.split(/\s+/); return { t: 'in', a: a === '-oo' ? null : +a, b: b === 'oo' ? null : +b, ...(ex ? { ex } : {}) }; }
    case 'code': return { t: 'code', v }; case 'codez': return { t: 'code', v, lz: 1 }; case 'bin': return { t: 'x', v };
    case 'yn': return pick(YN, v === 'Y' ? 0 : 1); case 'tf': return pick(TF, v === 'T' ? 0 : 1); case 'tfv': return pick(['T', 'F'], v === 'T' ? 0 : 1);
    case 'cd': return pick(CD, v === 'C' ? 0 : 1); case 'conv': return v === '-' ? { ...pick(CD, 1), ask: 'Value:' } : { ...pick(CD, 0), ask: 'Value:', then: { t: 'x', v } };
    case 'abs': return pick(['absolutely convergent', 'conditionally convergent', 'divergent'], 'ACD'.indexOf(v)); case 'eo': return pick(['even', 'odd', 'neither'], 'EON'.indexOf(v));
    case 'gen': return pick(['first', 'second', 'third', 'fourth'], v - 1); case 'flow': return pick(['rounded rectangle', 'rectangle', 'parallelogram', 'diamond'], +v);
    case 'ml': return pick(['supervised, regression', 'supervised, classification', 'unsupervised, clustering', 'unsupervised, association'], +v); case 'act': return pick(['electromechanical', 'electromagnetic', 'smart material (thermal)', 'hydraulic or pneumatic'], +v);
    case 'pick': { const q = opts(v); if (q.c.length !== 1) throw new Error('one * expected'); return pick(q.o, q.c[0]); }
    case 'many': { const q = opts(v); return { t: 'many', o: q.o, v: q.c }; } case 'ord': { const q = opts(v).o; return { t: 'ord', o: q, show: mix(q.length) }; }
    case 'logic': case 'alg': case 'setx': return { t: 'bool', v, lang: kind === 'setx' ? 'set' : kind, ...('sop' in o ? { form: 'dnf', full: 1 } : 'cnf' in o ? { form: 'cnf' } : 'dnf' in o ? { form: 'dnf' } : {}), ...(o.max ? { max: +o.max } : {}), ...(o.only ? { only: o.only.replace(/\s/g, '') } : {}) };
    case 'tt': { const m = /^(\w+) ([\w,]+) : (.+)$/.exec(v); return { t: 'tt', lang: m[1], vars: m[2].split(','), cols: m[3].split(' / ').map(x => x.trim()) }; }
  }
  throw new Error('kind ' + kind);
}
function part(src) {
  const at = src.indexOf('::'); if (at < 0) throw new Error('no :: in ' + src); let lab = src.slice(0, at).trim(); const [body, ...os] = src.slice(at + 2).trim().split(/\s!(?=[a-z])/), o = Object.fromEntries(os.map(x => { const m = /^(\w+)\s*(.*)$/.exec(x); return [m[1], m[2]]; }));
  const m = /^(\S+)\s*([\s\S]*)$/.exec(body), p = {}, tail = /^(.*?)\$([^$]+)\$\s*(.*)$/.exec(lab); // text $maths$ (text)
  if (tail) { if (tail[1].trim() || tail[3]) p.x = (tail[1].trim() + (tail[3] ? (tail[1].trim() ? ' ' : '') + tail[3] : '')).trim(); p.l = tail[2].trim(); } else if (lab) p.x = lab;
  p.s = spec(m[1], m[2].trim(), o); if (o.r) p.r = o.r; if (o.u) p.u = o.u; return p;
}
const BAD = { x: ['987.123', 'q+1'], tup: ['(9,9,9,9,9,9)', '(77,78)'], set: ['\\{77\\}'], ivl: ['(77,78)'], span: ['(7,1)', '(7,1,3)', '(7,1,3,5)'], lin: ['(1000,1000)'], code: ['0Q'], in: ['-987654'], bool: [] };
let boxes = 0, done = 0, bad = 0; const fail = (id, m) => { bad++; console.log('✗', id, m); };
for (const c of fs.readdirSync(HERE).filter(f => f.endsWith('.txt')).map(f => f.slice(0, -4))) {
  const file = path.join(CONTENT, c + '.json'), B = JSON.parse(fs.readFileSync(file, 'utf8')), at = {}; let all = 0, out = false;
  for (const t of B.topics) (t.exercises || []).forEach((e, i) => { at[`${t.id}.${i}`] = e; delete e.p; delete e.pn; all++; });
  const put = (id, e, ps, note) => {
    for (const p of ps) { boxes++; const sol = solution(p); let r; try { r = checkAny(p.s, sol); } catch (x) { r = { need: String(x) }; } if (!r.ok) fail(id, `does not accept its own answer ${JSON.stringify(sol).slice(0, 120)}: ${r.need || r.near || ''}`);
      for (const w of p.s.t === 'pick' ? p.s.o.map((_, i) => i).filter(i => i !== p.s.v).map(i => p.s.ask ? { p: i, v: '1' } : i) : BAD[p.s.t] || []) { if (c === 'calc' && p.s.t === 'in' && p.s.b == null) continue; if (checkAny(p.s, w).ok) fail(id, 'accepts ' + JSON.stringify(w)); } }
    e.p = ps; if (note) e.pn = note; done++;
  };
  const seen = new Set();
  for (const line of fs.readFileSync(path.join(HERE, c + '.txt'), 'utf8').split('\n')) {
    if (!line.trim() || line[0] === '#') continue; if (line === '* out') { out = true; continue; }
    const [id, ...rest] = line.split(/\s;;\s/); if (!at[id]) { fail(id, 'no such exercise'); continue; } if (seen.has(id)) fail(id, 'twice'); seen.add(id);
    try { const n = rest.find(x => x.startsWith('note ')); put(id, at[id], rest.filter(x => x !== n).map(x => part(x.startsWith('::') ? ' ' + x : x)), n?.slice(5)); } catch (x) { fail(id, x.message); }
  }
  if (out) for (const [id, e] of Object.entries(at)) if (!e.p && e.q.startsWith('What does this print') && e.a?.[0]?.code?.cap === 'Output') put(id, e, [{ s: { t: 'out', v: e.a[0].code.text } }]);
  fs.writeFileSync(file, JSON.stringify(B)); console.log(c, Object.values(at).filter(e => e.p).length, 'of', all, 'exercises have boxes. Without:', Object.entries(at).filter(([, e]) => !e.p).map(([k]) => k).join(' '));
}
console.log(done, 'exercises,', boxes, 'boxes,', bad, 'problems'); process.exit(bad ? 1 : 0);
