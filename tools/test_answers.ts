// Guard for everything a learner answers in the hub. Run: sh tools/test_answers.sh (from the repo folder). Must end with "0 problems".
// 1. every "type the missing words" answer is accepted the way a normal keyboard writes it   2. every answer box accepts its own answer, also with extra spaces
import { readFileSync, existsSync } from 'node:fs';
const P = (s: any) => String(s ?? '').replace(/\\[()]/g, '').replace(/\{\{|\}\}|\*\*|`/g, '').replace(/_\{([^}]*)\}/g, '_$1').replace(/\^\{([^}]*)\}/g, '^$1'); // same as plain() in public/engine/legacy-render.js
(globalThis as any).window = globalThis; (globalThis as any).LR = { plain: P, fmt: P };
import { cardsFor, plain } from '../web/src/lib/learn';
import { typedOk } from '../web/src/lib/typed';
import { checkAny, solution } from '../web/src/answer/kinds';
const dir = process.argv[2] || 'content', KB: [RegExp, string][] = [[/⇒/g, '=>'], [/→/g, '->'], [/↔|⇔/g, '<->'], [/≤/g, '<='], [/≥/g, '>='], [/≠/g, '!='], [/·/g, '*'], [/×/g, 'x'], [/∞/g, 'inf'], [/∫/g, 'int '], [/Σ/g, 'sum '], [/Δ/g, 'delta '], [/φ/g, 'phi'], [/π/g, 'pi'], [/λ/g, 'lambda'], [/ε/g, 'epsilon'], [/θ/g, 'theta'], [/√/g, 'sqrt '], [/≈/g, '~'], [/∧/g, ' and '], [/∨/g, ' or '], [/∘/g, 'o'], [/⊆/g, 'subset of'], [/∈/g, ' in '], [/∀/g, 'for all '], [/∃/g, 'exists '], [/±/g, '+-'], [/…/g, '...'], [/[−–—]/g, '-'], [/[′’]/g, "'"], [/€/g, ''], [/[⌊⌋]/g, ''], [/≡/g, '=='], [/¬/g, 'not ']];
const kb = (s: string) => KB.reduce((x, [r, t]) => x.replace(r, t), s).normalize('NFKC').normalize('NFD').replace(/[\u0300-\u036f]/g, '');
let bad = 0, words = 0, boxes = 0; const no = (...a: any[]) => { bad++; console.log(...a); };
for (const { id } of JSON.parse(readFileSync(dir + '/index.json', 'utf8')) as { id: string }[]) {
  const C = JSON.parse(readFileSync(`${dir}/${id}.json`, 'utf8')), f = `${dir}/extra/${id}.json`, X = existsSync(f) ? JSON.parse(readFileSync(f, 'utf8')) : {};
  for (const t of [...C.topics, ...(X.newTopics || [])]) for (const k of cardsFor(id, { ...t, ...(X.topics?.[t.id] || {}) })) if (k.kind === 'cloze' && plain(k.back).length <= 40) {
    const a = plain(k.back); words++; for (const v of [a, kb(a), kb(a).toLowerCase().replace(/[.:]$/, '')]) if (v.trim() && !typedOk(v, a)) no(id, t.id, 'typed', JSON.stringify(v), 'is refused for', JSON.stringify(a));
    if (/[^\x20-\u024f\u0370-\u03ff\u2000-\u22ff\u2300-\u23ff\u1d00-\u1dbf\u27e8-\u27fa]/.test(kb(a))) no(id, t.id, 'has a sign nobody can type:', a);
  }
  const walk = (o: any, at: string) => { if (!o || typeof o !== 'object') return; if (o.s && typeof o.s === 'object' && typeof o.s.t === 'string') { boxes++; let s: any, r: any; try { s = solution(o); r = checkAny(o.s, s); } catch (e) { r = { ok: false, need: String(e) }; } if (!r.ok) no(id, at, 'box refuses its own answer', JSON.stringify(o.s).slice(0, 120), r.need || r.near || ''); else if (typeof s === 'string' && ['x', 'code', 'tup', 'set', 'ivl', 'bool'].includes(o.s.t) && !checkAny(o.s, ' ' + s + ' ').ok) no(id, at, 'box refuses its answer with spaces', s); } for (const k in o) walk(o[k], at + '/' + k); };
  walk(C.topics, id); walk(X, id + ' extra');
}
console.log(words, 'typed answers and', boxes, 'boxes:', bad, 'problems'); process.exit(bad ? 1 : 0);
