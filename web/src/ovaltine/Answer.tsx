import { useRef } from 'react';
import { MathBox, insert, keyboard } from './MathBox';
import { PlayBlank } from './PlayBlank';
import { isPlay, sayPlay } from './play.ts';
import { card, tex } from './tex.ts';
import { comma, type Given, type Part, type Result, type Spec } from './check.ts';

export const M = ({ s, className }: { s: string; className?: string }) => <span className={className} dangerouslySetInnerHTML={{ __html: tex(s) }} />;
const HOW: Partial<Record<Spec['t'], string>> = { tup: 'Use round brackets: (1, 2, 3).', set: 'List every value, like {2, 5}.', ivl: 'For example [0, 4) or (-∞, 2) ∪ (5, ∞). Type oo for ∞ and cup for ∪. Or write 0 <= x < 4.', span: 'One vector: (1, 0, 2). Several: (1, 0, 2), (0, 1, 1). Any correct basis counts.', lin: 'Two whole numbers: (2, -1). Any correct pair counts.', cyc: 'Write the cycles as (12)(45).' };

/** The answer area: one blank per part, each with the right kind of input. */
export function Answer({ parts, given, set, results, locked, onEnter: submit, auto = true }: { parts: Part[]; given: Given[]; set: (i: number, g: Given) => void; results?: (Result | null)[]; locked?: boolean; onEnter: () => void; auto?: boolean }) {
  const kinds = new Set(parts.map(p => p.s.t === 'pick' && p.s.ask ? 'x' : p.s.t === 'none' ? 'x' : p.s.t));
  const latest = useRef(submit); latest.current = submit; const onEnter = () => { setTimeout(() => latest.current()); }; // after the last keystroke has been stored
  const first = parts.findIndex(p => p.s.t !== 'pick');
  return <div className="ov-answer">
    {parts.map((p, i) => { const r = results?.[i], bad = r && !r.ok && !r.need; return <div key={i} className={'ov-part' + (p.s.t === 'pick' ? ' is-pick' : '') + (isPlay(p.s) ? ' is-play' : '')}>
      <div className="ov-line">
        {(p.x || p.l) && <span className="ov-lab">{p.x && <span>{p.x}</span>}{p.l && <M s={p.l} />}</span>}
        <Blank p={p} g={given[i]} set={g => set(i, g)} r={r} locked={locked || !!r?.ok} onEnter={onEnter} auto={auto && i === first} n={parts.length > 1 ? i + 1 : 0} />
        {p.r && <span className="ov-unit">{p.r}</span>}
        {parts.length > 1 && r && !r.need && <span className={'ov-tick ' + (r.ok ? 'ok' : 'no')} aria-label={r.ok ? 'Right' : 'Not right yet'}>{r.ok ? '✓' : '✗'}</span>}
      </div>
      {r && (r.need || (parts.length > 1 && bad && r.near) || (parts.length > 1 && r.ok && r.note)) && <p className={'ov-say ' + (r.need ? 'need' : r.ok ? '' : 'no')}>{r.need || r.near || r.note}</p>}
      {!locked && HOW[p.s.t] && !r?.ok && <p className="ov-how">{HOW[p.s.t]}</p>}
      {!locked && p.s.t === 'x' && typeof given[i] === 'string' && /\d\s*(\{,\}|,)\s*\d/.test(given[i] as string) && <p className="ov-how">Read as <M s={comma(given[i] as string)} /></p>}
    </div>; })}
    {!locked && <Symbols kinds={kinds} />}
  </div>;
}

function Blank({ p, g, set, r, locked, onEnter, auto, n }: { p: Part; g: Given; set: (g: Given) => void; r?: Result | null; locked?: boolean; onEnter: () => void; auto: boolean; n: number }) {
  const s = p.s, mark = r && !r.need ? (r.ok ? 'ok' : 'no') : '', name = `Answer${n ? ' ' + n : ''}${p.x ? ': ' + p.x : ''}`;
  const dne = p.u && <button type="button" className={'ov-opt' + (g === 'DNE' ? ' on ' + mark : '')} aria-pressed={g === 'DNE'} disabled={locked} onClick={() => set(g === 'DNE' ? '' : 'DNE')}>{p.u}</button>;
  if (isPlay(s)) return <PlayBlank s={s} g={g} set={set} r={r} locked={locked} name={name} onEnter={onEnter} auto={auto} />;
  if (s.t === 'pick') {
    const v = typeof g === 'object' && g && 'p' in g ? g.p : typeof g === 'number' ? g : -1, val = typeof g === 'object' && g && 'v' in g ? g.v : '';
    return <span className={'ov-pick' + (s.col ? ' col' : '')} role="radiogroup" aria-label={name}>{s.o.map((o, i) => <button type="button" key={o} role="radio" aria-checked={v === i} disabled={locked} className={'ov-opt' + (v === i ? ' on ' + mark : '')} onClick={() => set(s.ask ? { p: i, v: val } : i)}><kbd>{i + 1}</kbd>{o.includes('\\(') ? <span className="ov-om" dangerouslySetInnerHTML={{ __html: card(o) }} /> : o}</button>)}
      {s.ask && v === 0 && <span className="ov-ask"><span>{s.ask}</span><MathBox value={val} onChange={x => set({ p: 0, v: x })} onEnter={onEnter} label={s.ask} disabled={locked} mark={mark} auto /></span>}</span>;
  }
  if (s.t === 'mat' || (s.t === 'none' && p.free)) return <>{g !== 'DNE' && <Matrix spec={s} free={!!p.free} g={Array.isArray(g) ? g : null} set={set} r={r} locked={locked} onEnter={onEnter} auto={auto} name={name} />}{dne}</>;
  if (s.t === 'txt') return <input className={'ov-txt ' + mark} placeholder={/^[TF]{2,}$/.test(s.v) ? 'like ' + 'TFFTTFFT'.slice(0, s.v.length) : undefined} value={(g as string) || ''} onChange={e => set(e.target.value)} onKeyDown={e => { if (e.key === 'Enter') { e.preventDefault(); e.stopPropagation(); onEnter(); } }} readOnly={locked} aria-label={name} spellCheck={false} autoComplete="off" autoFocus={auto} />;
  return <>{g !== 'DNE' && <MathBox value={(g as string) || ''} onChange={set} onEnter={onEnter} label={name} disabled={locked} mark={mark} auto={auto} colon={s.t !== 'set'} />}{dne}</>;
}

function Matrix({ spec, free, g, set, r, locked, onEnter, auto, name }: { spec: Spec; free: boolean; g: string[][] | null; set: (g: Given) => void; r?: Result | null; locked?: boolean; onEnter: () => void; auto: boolean; name: string }) {
  const box = useRef<HTMLSpanElement>(null); const R = g?.length || (free || spec.t !== 'mat' ? 2 : spec.v.length), C = g?.[0]?.length || (free || spec.t !== 'mat' ? 2 : spec.v[0].length);
  const at = (i: number, j: number) => g?.[i]?.[j] ?? '', make = (a: number, b: number) => Array.from({ length: a }, (_, i) => Array.from({ length: b }, (_, j) => at(i, j)));
  const go = (i: number, j: number) => { if (i < 0 || j < 0 || i >= R || j >= C) return false; (box.current?.querySelectorAll('math-field')[i * C + j] as HTMLElement | undefined)?.focus(); return true; };
  const size = (l: string, v: number, f: (n: number) => void) => <span className="ov-size">{l}<button type="button" onClick={() => f(Math.max(1, v - 1))} aria-label={'Fewer ' + l.toLowerCase()}>−</button><b>{v}</b><button type="button" onClick={() => f(Math.min(6, v + 1))} aria-label={'More ' + l.toLowerCase()}>+</button></span>;
  return <span className="ov-matwrap"><span className="ov-mat" ref={box} style={{ gridTemplateColumns: `repeat(${C}, auto)` }} role="group" aria-label={name}>
    {make(R, C).flatMap((row, i) => row.map((v, j) => <MathBox key={`${R}x${C}:${i},${j}`} small value={v} label={`Row ${i + 1}, column ${j + 1}`} disabled={locked} auto={auto && !i && !j} mark={r && !r.need ? (r.ok || r.cells?.[i]?.[j] ? 'ok' : 'no') : ''}
      onChange={x => { const m = make(R, C); m[i][j] = x; set(m); }} onEnter={() => { if (!(go(i, j + 1) || go(i + 1, 0))) onEnter(); }}
      onMove={d => { d === 'forward' ? go(i, j + 1) || go(i + 1, 0) : d === 'backward' ? go(i, j - 1) || go(i - 1, C - 1) : d === 'upward' ? go(i - 1, j) : go(i + 1, j); }} />))}</span>
    {free && !locked && <span className="ov-sizes">{size('Rows', R, n => set(make(n, C)))}{size('Columns', C, n => set(make(R, n)))}</span>}</span>;
}

const BASE: [string, string, string][] = [['\\frac{a}{b}', '\\frac{#@}{#?}', 'Fraction, or type /'], ['x^{n}', '#@^{#?}', 'Power, or type ^'], ['\\sqrt{x}', '\\sqrt{#0}', 'Square root, or type sqrt'], ['\\pi', '\\pi', 'Pi, or type pi'], ['\\infty', '\\infty', 'Infinity, or type oo']];
const EXTRA: Partial<Record<string, [string, string, string][]>> = { x: [['|x|', '\\left|#0\\right|', 'Absolute value'], ['\\sqrt[n]{x}', '\\sqrt[#?]{#0}', 'n-th root']], ivl: [['\\cup', '\\cup', 'Union, or type cup'], ['\\mathbb{R}', '\\mathbb{R}', 'All real numbers'], ['\\setminus', '\\setminus', 'Without']], set: [['\\{\\,\\}', '\\left\\{#0\\right\\}', 'Curly brackets'], ['\\varnothing', '\\varnothing', 'Empty set']] };
function Symbols({ kinds }: { kinds: Set<string> }) {
  if (![...kinds].some(k => !['pick', 'txt', 'cyc', 'lin', 'many', 'word', 'match', 'ord', 'bits', 'tt', 'circ', 'wave'].includes(k))) return null;
  const list = [...BASE, ...['x', 'ivl', 'set'].flatMap(k => kinds.has(k) || (k === 'x' && kinds.has('mat')) ? EXTRA[k]! : [])];
  return <div className="ov-syms" role="toolbar" aria-label="Maths symbols">{list.map(([show, ins, t]) => <button type="button" key={t} title={t} aria-label={t} onMouseDown={e => e.preventDefault()} onClick={() => insert(ins)}><M s={show} /></button>)}<button type="button" title="On-screen maths keyboard" aria-label="On-screen maths keyboard" onMouseDown={e => e.preventDefault()} onClick={keyboard}><svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" aria-hidden="true" style={{ verticalAlign: 'middle' }}><rect x="2.5" y="6" width="19" height="12" rx="2" /><path d="M6 10h.01M9 10h.01M12 10h.01M15 10h.01M18 10h.01M8 14h8" /></svg></button><span className="ov-how">Type / or : for a fraction and ^ for a power. Use brackets to keep terms together, as on a calculator.</span></div>;
}
/** The learner's answer as text, for copying and for disputes. */
export function givenText(parts: Part[], given: Given[]): string {
  const one = (p: Part, g: Given): string => g == null || g === '' ? '' : isPlay(p.s) ? sayPlay(p.s, g) : p.s.t === 'pick' ? p.s.o[typeof g === 'object' && 'p' in g ? g.p : g as number] + (typeof g === 'object' && 'v' in g && g.v ? `, $${g.v}$` : '') : g === 'DNE' ? p.u || 'does not exist' : Array.isArray(g) ? `$\\begin{bmatrix}${g.map(r => r.join(' & ')).join(' \\\\ ')}\\end{bmatrix}$` : p.s.t === 'txt' ? String(g) : `$${g}$`;
  return parts.map((p, i) => { const v = one(p, given[i]); return v && (p.x ? p.x + ' ' : '') + (p.l ? `$${p.l}$ ` : '') + v; }).filter(Boolean).join('\n');
}
