import type { Given, Result, Spec } from './check.ts';
import { CIRC, outs } from './circuit.ts';

/** Checks the clickable answers: several options, words, matching, order, bits, truth tables, circuits, signals. The learner's answer is always one string. */
export const PLAY = ['many', 'word', 'match', 'ord', 'bits', 'tt', 'circ', 'wave'] as const;
export type Play = Extract<Spec, { t: typeof PLAY[number] }>;
export const isPlay = (s: Spec): s is Play => (PLAY as readonly string[]).includes(s.t);
export const nums = (g: Given) => (typeof g === 'string' && g ? g.split(',') : []).map(x => x === '' ? -1 : +x);

export const plain = (s: string) => { const t = s.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[’']/g, '').replace(/&/g, ' and ').replace(/[^a-z0-9.+%]+/g, ' ').trim(), out = (x: string) => x.replace(/\s+/g, ' ').replace(/^ | $|\.$/g, ''); return out(t.replace(/\b(the|an|a)\b/g, ' ')) || out(t); }; // "a" alone is an answer: letter (a)
/** One wrong, missing, extra or swapped letter. */
function slip(a: string, b: string) {
  if (Math.abs(a.length - b.length) > 1) return false; let i = 0; while (i < a.length && a[i] === b[i]) i++;
  const x = a.slice(i), y = b.slice(i); return x.slice(1) === y || x === y.slice(1) || x.slice(1) === y.slice(1) || (x[0] === y[1] && x[1] === y[0] && x.slice(2) === y.slice(2));
}
/** Upper or lower case, small words, hyphens and a plural s don't matter, and one typo in a long word is forgiven. */
export function word(g: string, ok: string[]): Result {
  const u = plain(g); if (!u) return { ok: false, need: 'Type an answer first.' }; const flat = (s: string) => plain(s).replace(/ /g, '').replace(/s$/, '');
  if (ok.some(v => flat(v) === flat(g))) return { ok: true };
  const t = ok.find(v => { const f = flat(v); return f.length >= 6 && !/\d/.test(f) && slip(flat(g), f); }); return t ? { ok: true, note: `Spelling: ${t}.` } : { ok: false };
}
const count = (n: number, all: number, what: string): Result => n === all ? { ok: true } : { ok: false, near: `${n} of ${all} ${what} right.` };
const same = (g: string, v: string) => [...v].filter((x, i) => g[i] === x).length;

export function checkPlay(s: Play, g: Given): Result {
  const str = typeof g === 'string' ? g : '';
  switch (s.t) {
    case 'many': { const a = nums(g); if (!a.length) return { ok: false, need: 'Choose at least one.' }; const bad = a.filter(x => !s.v.includes(x)).length, miss = s.v.filter(x => !a.includes(x)).length; return !bad && !miss ? { ok: true } : { ok: false, near: bad && miss ? 'At least one choice is wrong, and at least one is missing.' : bad ? 'At least one of your choices is wrong.' : 'What you chose is right, but something is missing.' }; }
    case 'word': return word(str, s.v);
    case 'match': { const a = nums(g); if (s.l.some((_, i) => (a[i] ?? -1) < 0)) return { ok: false, need: 'Connect every pair first.' }; return count(s.v.filter((x, i) => a[i] === x || s.r[a[i]] === s.r[x]).length, s.v.length, 'pairs are'); }
    case 'ord': { const a = nums(g); if (a.length < s.o.length) return { ok: false, need: 'Put every item in the list first.' }; return count(s.v.filter((x, i) => a[i] === x).length, s.v.length, 'places are'); }
    case 'bits': return str ? count(same(str, s.v), s.v.length, 'bits are') : { ok: false, need: 'Click the bits to set them.' };
    case 'wave': return str.length === s.v.length && !str.includes('_') ? count(same(str, s.v), s.v.length, 'sections are') : { ok: false, need: 'Set the line high or low in every section.' };
    case 'tt': { const v = s.v.join('|'); return str.length === v.length && !str.includes('_') ? count(same(str, v) - (s.v.length - 1), v.length - (s.v.length - 1), 'cells are') : { ok: false, need: 'Fill in every cell.' }; }
    case 'circ': {
      const c = CIRC[s.c]; if (s.set) { const v = outs(c, s.set); return str.length === v.length && !str.includes('_') ? count(same(str, v), v.length, v.length > 1 ? 'outputs are' : 'output is') : { ok: false, need: 'Click each output lamp: 0 or 1.' }; }
      if (!str) return { ok: false, need: 'Click the switches on the left.' }; const v = outs(c, str); return count([...s.want!].filter((x, i) => x === '-' || x === v[i]).length, s.want!.length, 'outputs are');
    }
  }
}
/** The learner's answer in words, for copying. */
export function sayPlay(s: Play, g: Given): string {
  const a = nums(g), str = typeof g === 'string' ? g : ''; if (!str) return '';
  switch (s.t) {
    case 'many': return a.map(i => s.o[i]).join('; '); case 'word': return str; case 'match': return s.l.map((l, i) => `${l} = ${s.r[a[i]] ?? '?'}`).join('; '); case 'ord': return a.map((i, n) => `${n + 1}. ${s.o[i]}`).join('  ');
    case 'tt': return str.split('|').map((v, j) => `${s.out[j]}: ${v}`).join('; '); case 'circ': return (s.set ? CIRC[s.c].o.map(o => o[0]) : CIRC[s.c].i.map(i => i[0])).map((n, i) => `${n} = ${str[i]}`).join(', '); default: return str;
  }
}
/** What can be chosen, so that an AI chat sees the whole question. */
export function sayOptions(s: Spec): string {
  if (s.t === 'pick') return s.o.map((o, i) => `${'ABCDEFGH'[i]}. ${o}`).join('\n');
  if (s.t === 'many') return s.o.map(o => '- ' + o).join('\n') + '\n(more than one can be right)'; if (s.t === 'match') return `Connect: ${s.l.join(' | ')}\nwith: ${s.r.join(' | ')}`; if (s.t === 'ord') return 'Put in order: ' + s.o.join(' | ');
  if (s.t === 'tt') return `Truth table with inputs ${s.in.join(', ')} (rows ${s.rows.join(', ')}); fill in ${s.out.join(', ')}`; if (s.t === 'wave') return s.rows.map(r => `${r[0]}: ${r[1]}`).join('\n') + `\nDraw: ${s.n}`;
  if (s.t === 'circ') return `Circuit: ${CIRC[s.c].name}` + (s.set ? `, inputs ${CIRC[s.c].i.map((i, k) => `${i[0]} = ${s.set![k]}`).join(', ')}` : `, wanted outputs ${CIRC[s.c].o.map((o, k) => `${o[0]} = ${s.want![k]}`).join(', ')}`);
  return '';
}
