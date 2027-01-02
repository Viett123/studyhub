// Every box accepts its own answer and refuses a wrong one; every formula can be drawn. Run check.sh.
import { readFileSync } from 'node:fs'; import katex from 'katex'; import { checkPart } from '../../../web/src/ovaltine/check.ts'; import { checkPart as hub } from '../../../web/src/answer/check.ts';
let n = 0, bad = 0; const no = (i: string, w: string) => { bad++; console.log(i, w); };
const own = (s: any): any => s.t === 'none' ? 'DNE' : s.v, wrong = (s: any): any[] => s.t === 'pick' ? s.o.map((_: any, i: number) => i).filter((i: number) => i !== s.v) : s.t === 'none' ? ['1'] : s.t === 'set' ? ['\\{7,9\\}'] : [`(${s.v})+1`, `-(${s.v})-3`];
const test = (id: string, parts: any[], f: any) => { for (const p of parts || []) { n++; try { if (!f(p.s, own(p.s)).ok) no(id, 'refuses ' + JSON.stringify(p.s.v)); for (const w of wrong(p.s)) if (f(p.s, w).ok) no(id, 'accepts ' + w); } catch (e) { no(id, String(e) + JSON.stringify(p.s.v)); } } };
const tex = (id: string, h: string) => { for (const m of h.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').matchAll(/\\\((.*?)\\\)|\\\[(.*?)\\\]/gs)) try { katex.renderToString(m[1] ?? m[2], { throwOnError: true, strict: false }); } catch (e) { no(id, String(e).slice(0, 160)); } };
const d = JSON.parse(readFileSync('content/ovaltine/calc.json', 'utf8')), c = JSON.parse(readFileSync('content/calc.json', 'utf8'));
for (const q of d.q) if (q.id.startsWith('st-')) { test(q.id, q.p, checkPart); for (const h of [q.q, q.a, ...q.e, ...(q.p || []).map((p: any) => `\\(${p.l || ''}\\)`)]) tex(q.id, h); }
for (const t of c.topics) for (const [i, e] of t.exercises.entries()) if (e.src?.startsWith('Stewart')) { test(t.id + '#' + i, e.p, hub); tex(t.id + '#' + i, JSON.parse(JSON.stringify([e.q, ...e.a])).join(' ')); }
for (const q of d.q) if (q.id.startsWith('fp-')) { test(q.id, q.p, checkPart); for (const h of [q.q, q.a, ...q.e, ...q.p[0].s.o]) { tex(q.id, h); if (/<[^>]*$/.test(h) || (h.match(/<p>/g) || []).length !== (h.match(/<\/p>/g) || []).length) no(q.id, 'open tag ' + h.slice(0, 80)); } if (new Set(q.p[0].s.o).size !== 5) no(q.id, 'options'); }
for (const t of d.tp) tex(t.n, t.h);
console.log(n, 'boxes,', bad, 'problems'); process.exit(bad ? 1 : 0);
