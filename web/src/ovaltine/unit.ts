/** Boxes with a unit beside them: 0.39 and 39 both mean 39%, and a typed unit or a wrong prefix gets a hint instead of a miss. */
import type { Given, Result } from './check.ts';
export function withUnit(unit: string | undefined, v: string | undefined, g: Given, run: (g: Given) => Result): Result {
  if (!unit || typeof g !== 'string' || !g || g === 'DNE') return run(g);
  if (unit === '%') {
    const n = g.replace(/\\?%/g, ''), a = run(n); if (a.ok || n !== g || !n.trim()) return a;
    const b = run(`100\\left(${n}\\right)`); return b.ok ? { ...b, note: 'As a decimal that is the same percentage.' } : b.need && !a.need ? b : a;
  }
  const r = run(g); if (r.ok || unit === '°') return r;
  const known = (v || '').replace(/\\[a-zA-Z]+/g, ' '), odd = g.replace(/\\(?!min|sec|circ|text|mathrm|operatorname)[a-zA-Z]+/g, ' ').match(/[a-zA-Z°]+/g)?.join('').split('').some(c => c !== 'e' && !known.includes(c));
  if (odd && !/[a-zA-Z]/.test(known)) return { ok: false, need: `Type only the number. The unit (${unit}) is already beside the box.` };
  if (/^(n|µ|m|k|G|M|c)?(s|g|m|W|L|Hz|bps)\b|^billion/.test(unit)) for (const k of ['1000', '1000000', '1000000000', '0.001', '0.000001', '0.000000001', ...(/^c?m\b/.test(unit) ? ['100', '0.01'] : [])]) { const x = run(`${k}\\left(${g}\\right)`); if (x.ok) return { ok: false, need: `Right digits, but check the unit: this box is in ${unit}.` }; }
  return r;
}
