import { useLayoutEffect, useRef, useState, type ReactNode } from 'react';
import { MathBox, insert, keyboard } from './MathBox';
import { tex } from './tex.ts';
import { F } from '../components/ui';
import { comma } from './check.ts';
import { checkAny, type Given, type Part, type Result, type Spec } from './kinds.ts';
import { withUnit } from './unit.ts';
import { pretty, rows, type Lang } from './logic.ts';
import './answer.css';

const M = ({ s }: { s: string }) => <span dangerouslySetInnerHTML={{ __html: tex(s) }} />;
const HOW: Partial<Record<Spec['t'], string>> = { tup: 'Use round brackets: (1, 2, 3).', set: 'List every element, like {2, 5} or {(1, 2), (2, 3)}.', ivl: 'For example [0, 4) or (−∞, 2) ∪ (5, ∞). Type oo for ∞ and cup for ∪.', span: 'One vector: (1, 0, 2). Several: (1, 0, 2), (0, 1, 1). Any correct basis counts.', lin: 'Two whole numbers: (2, −1). Any correct pair counts.', ord: 'Tap the items in the right order. Tap one again to take it back.', many: 'Tick all that apply.', tt: 'Tap a cell to change it.' };

/** The answer area of an exercise: one box per part, a check button, and what to do next. */
export default function AnswerBox({ parts, note, given, onGiven, tries, solved, onTry, onSolved, onAgain, actions }: {
  parts: Part[]; note?: string; given: Given[] | null; onGiven: (g: Given[]) => void; tries: number; solved: boolean; onTry: () => void; onSolved: () => void; onAgain: () => void; actions?: ReactNode;
}) {
  const g = given && given.length === parts.length ? given : parts.map(() => null as Given);
  const [res, setRes] = useState<(Result | null)[]>(() => solved ? parts.map(() => ({ ok: true })) : parts.map(() => null)), [active, setActive] = useState(false);
  const live = useRef(g); live.current = g;
  const set = (i: number, v: Given) => { const n = live.current.map((x, j) => j === i ? v : x); live.current = n; onGiven(n); if (res[i]) setRes(r => r.map((x, j) => j === i ? null : x)); };
  const check = () => {
    const r = parts.map((p, i) => res[i]?.ok ? res[i]! : withUnit(p.r, p.s.t === 'x' ? p.s.v : '', live.current[i], g => checkAny(p.s, g))); setRes(r);
    if (r.every(x => x.ok)) onSolved(); else if (r.some(x => !x.ok && !x.need)) onTry();
  };
  const enter = () => { setTimeout(check); }; // after the last keystroke has been stored
  const kinds = new Set(parts.map(p => p.s.t)), done = solved || res.every(r => r?.ok), wrong = res.filter(r => r && !r.ok && !r.need).length, right = res.filter(r => r?.ok).length;
  return <div className="an-answer" onFocusCapture={() => setActive(true)}>
    {parts.map((p, i) => { const r = res[i]; return <div key={i} className="an-part">
      <div className={'an-line' + (p.s.t === 'tt' || p.s.t === 'out' ? ' wide' : '')}>
        {(p.x || p.l) && <span className="an-lab">{p.x && <F s={p.x} />}{p.l && <M s={p.l} />}</span>}
        <Blank p={p} g={g[i]} set={v => set(i, v)} r={r} locked={done || !!r?.ok} onEnter={enter} name={`Answer${parts.length > 1 ? ' ' + (i + 1) : ''}${p.x ? ': ' + p.x : ''}`} />
        {p.r && <span className="an-unit"><F s={p.r} /></span>}
        {parts.length > 1 && r && !r.need && <span className={'an-tick ' + (r.ok ? 'ok' : 'no')} aria-label={r.ok ? 'Right' : 'Not right yet'}>{r.ok ? '✓' : '✗'}</span>}
      </div>
      {r && !r.ok && (r.need || r.near) && <p className={'an-say ' + (r.need ? 'need' : 'no')} role="status">{r.need || r.near}</p>}
      {!done && !r?.ok && HOW[p.s.t] && <p className="an-how">{HOW[p.s.t]}</p>}
      {!done && p.s.t === 'x' && typeof g[i] === 'string' && /\d\s*(\{,\}|,)\s*\d/.test(g[i] as string) && <p className="an-how">Read as <M s={comma(g[i] as string)} /></p>}
    </div>; })}
    {active && !done && <Symbols kinds={kinds} />}
    <div className="an-do" aria-live="polite">
      {done ? <div className="an-verdict ok"><b>{tries ? 'Right now.' : 'Right.'}</b> <span>{note || (tries ? 'Marked as partly solved, so it comes back once more.' : 'Marked as solved.')}</span><button type="button" className="btn sm ghost" onClick={() => { setRes(parts.map(() => null)); live.current = parts.map(() => null); onAgain(); }}>Do it again</button></div>
        : <><button type="button" className="btn primary" onClick={check}>Check my answer</button>{wrong > 0 && <span className="an-verdict no">{parts.length > 1 ? `${right} of ${parts.length} right. Change the ones with ✗ and check again.` : 'Not right yet. Change it and check again.'}</span>}</>}
      {actions}
    </div>
  </div>;
}

function Blank({ p, g, set, r, locked, onEnter, name }: { p: Part; g: Given; set: (g: Given) => void; r: Result | null; locked: boolean; onEnter: () => void; name: string }) {
  const s = p.s, mark = r && !r.need ? (r.ok ? 'ok' : 'no') : '', str = typeof g === 'string' && g !== 'DNE' ? g : '';
  const dne = p.u && <button type="button" className={'an-opt' + (g === 'DNE' ? ' on ' + mark : '')} aria-pressed={g === 'DNE'} disabled={locked} onClick={() => set(g === 'DNE' ? '' : 'DNE')}>{p.u}</button>;
  const line = (e: React.KeyboardEvent) => { if (e.key === 'Enter') { e.preventDefault(); onEnter(); } };
  if (s.t === 'pick') {
    const v = g && typeof g === 'object' && 'p' in g ? g.p : typeof g === 'number' ? g : -1, vv = g && typeof g === 'object' && 'v' in g ? g.v : '';
    return <span className={'an-pick' + (s.o.some(o => o.length > 34) ? ' long' : '')} role="radiogroup" aria-label={name}>{s.o.map((o, i) => <button type="button" key={i} role="radio" aria-checked={v === i} disabled={locked} className={'an-opt' + (v === i ? ' on ' + mark : '')} onClick={() => set(s.ask ? { p: i, v: vv } : i)}><F s={o} /></button>)}
      {s.ask && v === 0 && <span className="an-ask"><F s={s.ask} /><MathBox value={vv} onChange={x => set({ p: 0, v: x })} onEnter={onEnter} label={s.ask} disabled={locked} mark={mark} /></span>}</span>;
  }
  if (s.t === 'many') { const on = Array.isArray(g) ? g as number[] : []; return <span className="an-pick" role="group" aria-label={name}>{s.o.map((o, i) => { const c = on.includes(i); return <button type="button" key={i} role="checkbox" aria-checked={c} disabled={locked} className={'an-opt box' + (c ? ' on ' + mark : '')} onClick={() => set(c ? on.filter(x => x !== i) : [...on, i])}><i aria-hidden="true">{c ? '✓' : ''}</i><F s={o} /></button>; })}</span>; }
  if (s.t === 'ord') { const on = Array.isArray(g) ? g as number[] : [], fst = r && !r.ok && !r.need ? on.findIndex((x, i) => x !== i) : -1; return <span className="an-pick ord" role="group" aria-label={name}>{s.show.map(i => { const k = on.indexOf(i); return <button type="button" key={i} aria-pressed={k >= 0} disabled={locked} className={'an-opt box' + (k >= 0 ? ' on ' + (r?.ok ? 'ok' : fst >= 0 ? k < fst ? 'ok' : k === fst ? 'no' : '' : '') : '')} onClick={() => set(k >= 0 ? on.filter(x => x !== i) : [...on, i])}><i aria-hidden="true">{k >= 0 ? k + 1 : ''}</i><F s={s.o[i]} /></button>; })}</span>; }
  if (s.t === 'tt') return <TruthTable s={s} g={Array.isArray(g) && Array.isArray(g[0]) ? g as string[][] : null} set={set} r={r} locked={locked} name={name} />;
  if (s.t === 'bool') return <LogicBox lang={s.lang} vars={s.v} value={str} set={set} mark={mark} locked={locked} line={line} name={name} />;
  if (s.t === 'out') return <textarea className={'an-out ' + mark} rows={Math.max(2, str.split('\n').length)} value={str} onChange={e => set(e.target.value)} readOnly={locked} spellCheck={false} aria-label="What the program prints" placeholder="Type exactly what it prints" />;
  if (s.t === 'txt' || s.t === 'code') return <input className={'an-txt ' + mark} value={str} onChange={e => set(e.target.value)} onKeyDown={line} readOnly={locked} aria-label={name} spellCheck={false} autoComplete="off" autoCapitalize="off" />;
  if (s.t === 'mat') return <Matrix R={s.v.length} C={s.v[0].length} g={Array.isArray(g) && Array.isArray(g[0]) ? g as string[][] : null} set={set} r={r} locked={locked} onEnter={onEnter} name={name} />;
  return <>{g !== 'DNE' && <MathBox value={str} onChange={set} onEnter={onEnter} label={name} disabled={locked} mark={mark} colon={s.t !== 'set'} list={s.t !== 'x' && s.t !== 'in'} small={s.t === 'in' || s.t === 'none' || (s.t === 'x' && !/(^|[^\\a-z])[a-df-hj-zA-Z]/.test(s.v.replace(/\\[a-zA-Z]+/g, ' ')))} />}{dne}</>;
}

function Matrix({ R, C, g, set, r, locked, onEnter, name }: { R: number; C: number; g: string[][] | null; set: (g: Given) => void; r: Result | null; locked: boolean; onEnter: () => void; name: string }) {
  const box = useRef<HTMLSpanElement>(null), make = () => Array.from({ length: R }, (_, i) => Array.from({ length: C }, (_, j) => g?.[i]?.[j] ?? '')), now = useRef(make()); now.current = make();
  const go = (i: number, j: number) => { if (i < 0 || j < 0 || i >= R || j >= C) return false; (box.current?.querySelectorAll('math-field')[i * C + j] as HTMLElement | undefined)?.focus(); return true; };
  return <span className="an-matwrap"><span className="an-mat" ref={box} style={{ gridTemplateColumns: `repeat(${C}, auto)` }} role="group" aria-label={name}>
    {now.current.flatMap((row, i) => row.map((v, j) => <MathBox key={`${i},${j}`} small value={v} label={`Row ${i + 1}, column ${j + 1}`} disabled={locked} mark={r && !r.need ? (r.ok || r.cells?.[i]?.[j] ? 'ok' : 'no') : ''}
      onChange={x => { const m = now.current.map(q => q.slice()); m[i][j] = x; now.current = m; set(m); }} onEnter={() => { if (!(go(i, j + 1) || go(i + 1, 0))) onEnter(); }}
      onMove={d => { d === 'forward' ? go(i, j + 1) || go(i + 1, 0) : d === 'backward' ? go(i, j - 1) || go(i - 1, C - 1) : d === 'upward' ? go(i - 1, j) : go(i + 1, j); }} />))}</span></span>;
}

function TruthTable({ s, g, set, r, locked, name }: { s: Extract<Spec, { t: 'tt' }>; g: string[][] | null; set: (g: Given) => void; r: Result | null; locked: boolean; name: string }) {
  const R = rows(s.vars, s.lang === 'alg'), say = (v: boolean) => s.lang === 'alg' ? (v ? '1' : '0') : s.lang === 'set' ? (v ? '∈' : '∉') : v ? 'T' : 'F';
  const tap = (i: number, j: number) => set(R.map((_, a) => s.cols.map((_, b) => { const c = g?.[a]?.[b] || ''; return a === i && b === j ? (c === 'T' ? 'F' : 'T') : c; })));
  return <div className="an-ttw"><table className="an-tt" aria-label={name}><thead><tr>{s.vars.map(v => <th key={v}><F s={v} /></th>)}{s.cols.map((c, j) => <th key={j} className="q"><F s={c} /></th>)}</tr></thead>
    <tbody>{R.map((m, i) => <tr key={i}>{s.vars.map(v => <td key={v}>{say(m[v])}</td>)}{s.cols.map((c, j) => { const x = g?.[i]?.[j] || ''; return <td key={j} className="q"><button type="button" disabled={locked} className={r && !r.need && x ? (r.ok || r.cells?.[i]?.[j] ? 'ok' : 'no') : ''} onClick={() => tap(i, j)} aria-label={`Row ${i + 1}, ${c}: ${x ? say(x === 'T') : 'empty'}`}>{x ? say(x === 'T') : '·'}</button></td>; })}</tr>)}</tbody></table></div>;
}

const KEYS: Record<Lang, string[]> = { logic: ['¬', '∧', '∨', '→', '↔', '⊕', '(', ')'], alg: ["'", '+', '⊕', '(', ')'], set: ['∪', '∩', "'", '\\', '⊕', '∅', '(', ')'] };
const TIP: Record<Lang, string> = { logic: 'Or type ~ for ¬, /\\ for ∧, \\/ for ∨ and -> for →.', alg: "x' means NOT x, xy means x AND y, + means OR.", set: "X' is the complement of X." };
/** A formula in letters and signs. Typing -> or /\ turns into the symbol. */
function LogicBox({ lang, vars, value, set, mark, locked, line, name }: { lang: Lang; vars: string; value: string; set: (g: Given) => void; mark: string; locked: boolean; line: (e: React.KeyboardEvent) => void; name: string }) {
  const el = useRef<HTMLInputElement>(null), at = useRef<number | null>(null), [on, setOn] = useState(false), ls = [...new Set(vars.match(/[A-Za-z]/g) || [])].filter(x => !(lang === 'logic' && 'TF'.includes(x))).sort();
  useLayoutEffect(() => { if (at.current != null) { el.current?.setSelectionRange(at.current, at.current); at.current = null; } });
  const put = (t: string) => { const e = el.current!, a = e.selectionStart ?? value.length, b = e.selectionEnd ?? a; e.focus(); at.current = a + t.length; set(value.slice(0, a) + t + value.slice(b)); };
  return <span className="an-logic"><input ref={el} className={'an-txt ' + mark} value={value} onFocus={() => setOn(true)} onKeyDown={line} readOnly={locked} aria-label={name} spellCheck={false} autoComplete="off" autoCapitalize="off"
    onChange={e => { const t = e.target, v = pretty(t.value, lang); if (v !== t.value) at.current = v.length - (t.value.length - (t.selectionStart ?? t.value.length)); set(v); }} />
    {on && !locked && <span className="an-keys">{[...ls, ...KEYS[lang]].map(k => <button type="button" key={k} onMouseDown={e => e.preventDefault()} onClick={() => put(k)}>{k}</button>)}<span className="an-how">{TIP[lang]}</span></span>}</span>;
}

const BASE: [string, string, string][] = [['\\frac{a}{b}', '\\frac{#@}{#?}', 'Fraction, or type /'], ['x^{n}', '#@^{#?}', 'Power, or type ^'], ['\\sqrt{x}', '\\sqrt{#0}', 'Square root, or type sqrt'], ['\\sqrt[n]{x}', '\\sqrt[#?]{#0}', 'n-th root'], ['\\pi', '\\pi', 'Pi, or type pi'], ['\\infty', '\\infty', 'Infinity, or type oo']];
const EXTRA: Partial<Record<Spec['t'], [string, string, string][]>> = { ivl: [['\\cup', '\\cup', 'Union, or type cup'], ['\\mathbb{R}', '\\mathbb{R}', 'All real numbers'], ['\\setminus', '\\setminus', 'Without']], set: [['\\{\\,\\}', '\\left\\{#0\\right\\}', 'Curly brackets'], ['\\varnothing', '\\varnothing', 'Empty set']] };
function Symbols({ kinds }: { kinds: Set<Spec['t']> }) {
  if (![...kinds].some(k => ['x', 'mat', 'tup', 'set', 'ivl', 'span', 'in'].includes(k))) return null;
  const list = [...BASE, ...(EXTRA.ivl && kinds.has('ivl') ? EXTRA.ivl : []), ...(kinds.has('set') ? EXTRA.set! : [])];
  return <div className="an-syms" role="toolbar" aria-label="Maths symbols">{list.map(([show, ins, t]) => <button type="button" key={t} title={t} aria-label={t} onMouseDown={e => e.preventDefault()} onClick={() => insert(ins)}><M s={show} /></button>)}<button type="button" title="On-screen maths keyboard" aria-label="On-screen maths keyboard" onMouseDown={e => e.preventDefault()} onClick={keyboard}><svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" aria-hidden="true" style={{ verticalAlign: 'middle' }}><rect x="2.5" y="6" width="19" height="12" rx="2" /><path d="M6 10h.01M9 10h.01M12 10h.01M15 10h.01M18 10h.01M8 14h8" /></svg></button><span className="an-how">Type / for a fraction, ^ for a power, sqrt for a root.</span></div>;
}
