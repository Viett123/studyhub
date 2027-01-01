// Every answer box must accept its own answer and refuse wrong ones. Run check.sh from the repo folder.
import { readFileSync } from 'node:fs';
import katex from 'katex';
import { checkPart, type Spec } from '../../../web/src/ovaltine/check.ts';
import { CIRC, outs } from '../../../web/src/ovaltine/circuit.ts';
const D = JSON.parse(readFileSync(process.argv[2], 'utf8')); let bad = 0, n = 0, longest = 0, m = 0; const no = (q: any, w: string) => { bad++; console.log(q.id, w, '|', q.q.replace(/<[^>]+>/g, ' ').slice(0, 90)); };
const flip = (s: string, i: number) => s.slice(0, i) + (s[i] === '1' ? '0' : '1') + s.slice(i + 1), all = (k: number) => Array.from({ length: 2 ** k }, (_, i) => i.toString(2).padStart(k, '0'));
function cases(q: any, s: any): [any, any[]] {
  switch (s.t) {
    case 'pick': return [s.v, s.o.map((_: any, i: number) => i).filter((i: number) => i !== s.v)];
    case 'many': return [s.v.join(','), [s.v.slice(1).join(','), s.o.map((_: any, i: number) => i).join(',')].filter(x => x && x !== s.v.join(','))];
    case 'word': return [s.v[0], ['wrong', 'zzz', '7777']];
    case 'match': case 'ord': return [s.v.join(','), [[s.v[1], s.v[0], ...s.v.slice(2)].join(',')]];
    case 'bits': case 'wave': return [s.v, [...s.v].map((_: any, i: number) => flip(s.v, i))];
    case 'tt': { const v = s.v.join('|'); for (const c of s.v) if (c.length !== s.rows.length) no(q, 'tt length'); return [v, [...v].map((c, i) => c === '|' ? '' : flip(v, i)).filter(Boolean)]; }
    case 'circ': { const c = CIRC[s.c]; if (s.set) { if (s.set.length !== c.i.length) no(q, 'circ inputs'); const v = outs(c, s.set); return [v, [...v].map((_, i) => flip(v, i))]; } const ok = all(c.i.length).filter(i => [...s.want].every((w: string, k: number) => w === '-' || w === outs(c, i)[k])); if (!ok.length || ok.includes('0'.repeat(c.i.length))) no(q, 'circ: impossible, or solved from the start'); return [ok[0], all(c.i.length).filter(i => !ok.includes(i))]; }
    case 'x': return [s.v, [String(+s.v + 1), String(-s.v || 5)]];
    case 'mat': return [s.v, [s.v.map((r: string[], i: number) => r.map((x, j) => i + j ? x : String(+x + 1)))]];
  } throw Error(s.t);
}
for (const q of D.q) {
  for (const { s } of q.p || []) { n++; const [ok, wrong] = cases(q, s); if (!checkPart(s as Spec, ok).ok) no(q, 'refuses its own answer ' + JSON.stringify(ok)); for (const w of wrong) if (checkPart(s as Spec, w).ok) no(q, 'accepts a wrong answer ' + JSON.stringify(w)); if (s.t === 'pick' && s.o.length > 2) { m++; if (s.o.every((o: string, i: number) => i === s.v || o.length < s.o[s.v].length)) longest++; } }
  for (const h of [q.q, q.a, ...q.e, ...(q.w || []), ...(q.p || []).flatMap((p: any) => [p.x || '', ...(p.s.o || []), ...(p.s.l || []), ...(p.s.r || [])])]) { for (const x of h.matchAll(/\\\((.*?)\\\)/g)) try { katex.renderToString(x[1], { throwOnError: true }); } catch (e) { no(q, 'maths: ' + x[1]); } if (/\*\*|`|undefined/.test(h.replace(/\\\(.*?\\\)/g, ''))) no(q, 'formatting: ' + h.slice(0, 120)); }
  if (!q.p && !q.w) no(q, 'no answer box and no marks'); if (!q.s) no(q, 'no source'); if (q.k[0] >= D.tp.length) no(q, 'topic');
}
// Law: every question shows its article, mocks are 40 + 0 or 40 + 2, nothing is asked twice
const seen = new Map<string, string>(), flat = (h: string) => h.replace(/<[^>]+>/g, ' ').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
for (const q of D.q) {
  if (!q.law?.length) no(q, 'no article'); for (const k of q.law || []) if (!D.laws[k]) no(q, 'unknown article ' + k);
  const f = flat(q.q) + JSON.stringify(q.p?.[0].s.o?.slice().sort() || q.p?.[0].s.l || ''); if (seen.has(f)) no(q, 'asked twice, also ' + seen.get(f)); seen.set(f, q.id);
  for (const p of q.p || []) if (p.s.o && new Set(p.s.o).size !== p.s.o.length) no(q, 'same option twice');
  const gaps = Math.max(0, ...[...q.q.matchAll(/___[^(]{0,3}\(?(\d)?\)?/g)].map((m: any) => +(m[1] || 0))); if (gaps && q.p && q.p.length !== gaps) no(q, `${gaps} blanks in the text, ${q.p.length} boxes`);
  if (/\(\d+\)\s*$|\*|undefined/.test(q.a)) no(q, 'answer text: ' + q.a.slice(-60));
}
for (const [i, t] of D.tp.entries()) { const l = D.q.filter((q: any) => q.g[0] === i && !D.chapters[q.c].exam); if (l.filter((q: any) => q.b).length < 3) { bad++; console.log(t.n, 'has fewer than 3 basics'); } if (!t.h) { bad++; console.log(t.n, 'has no start hint'); } }
if (0) for (const [i, c] of D.chapters.entries()) if (c.exam) { const l = D.q.filter((q: any) => q.c === i), kind = l.map((q: any) => q.pt?.slice(5, 6) + (q.w ? 'W' : 'M')).join(' '); if (kind !== [1, 2, 3, 4, 5].map(n => `${n}M ${n}M ${n}W`).join(' ')) { bad++; console.log(c.name, 'does not have 5 parts of 2 + 1:', kind); } }
console.log(`${D.q.length} questions, ${n} answer boxes, ${bad} problems. Right option is the longest in ${longest} of ${m}.`); process.exit(bad ? 1 : 0);
