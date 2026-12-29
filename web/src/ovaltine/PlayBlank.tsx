import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import type { Given, Result } from './check.ts';
import { CIRC, run, type Circ, type Kind } from './circuit.ts';
import { nums, type Play } from './play.ts';

interface P<T extends Play = Play> { s: T; g: Given; set: (g: Given) => void; r?: Result | null; locked?: boolean; name: string; onEnter: () => void; auto?: boolean }
const of = <K extends Play['t']>(t: K, s: Play): s is Extract<Play, { t: K }> => s.t === t;
/** Every clickable answer. Once it is locked, each item shows whether it was right. */
export function PlayBlank(p: P) {
  const { s } = p;
  if (of('many', s)) return <Many {...p} s={s} />; if (of('word', s)) return <Word {...p} s={s} />; if (of('match', s)) return <Match {...p} s={s} />; if (of('ord', s)) return <Order {...p} s={s} />;
  if (of('bits', s)) return <Bits {...p} s={s} />; if (of('tt', s)) return <Truth {...p} s={s} />; if (of('wave', s)) return <Wave {...p} s={s} />; return <Circuit {...p} s={s as Extract<Play, { t: 'circ' }>} />;
}
const flag = (locked: boolean | undefined, ok: boolean) => locked ? ok ? ' ok' : ' no' : '';

function Many({ s, g, set, locked, name }: P<Extract<Play, { t: 'many' }>>) {
  const a = nums(g); const flip = (i: number) => set((a.includes(i) ? a.filter(x => x !== i) : [...a, i]).sort((x, y) => x - y).join(','));
  return <span className="ov-pick col" role="group" aria-label={name}>{s.o.map((o, i) => { const on = a.includes(i); return <button type="button" key={o} role="checkbox" aria-checked={on} disabled={locked} className={'ov-opt' + (on ? ' on' : '') + (locked && (on || s.v.includes(i)) ? (s.v.includes(i) ? ' ok' : ' no') + (on ? '' : ' missed') : '')} onClick={() => flip(i)}><i className="pl-box" aria-hidden />{o}</button>; })}</span>;
}
function Word({ s, g, set, r, locked, name, onEnter, auto }: P<Extract<Play, { t: 'word' }>>) {
  const long = Math.max(...s.v.map(x => x.length));
  return <input className={'ov-txt pl-word ' + (r && !r.need ? r.ok ? 'ok' : 'no' : '')} style={{ width: `min(100%, ${Math.max(long > 14 ? 18 : 12, 10)}em)` }} value={(g as string) || ''} onChange={e => set(e.target.value)} onKeyDown={e => { if (e.key === 'Enter') { e.preventDefault(); e.stopPropagation(); onEnter(); } }} readOnly={locked} aria-label={name} placeholder="Type here" spellCheck={false} autoComplete="off" autoFocus={auto} />;
}

/** Nối từ: tap one on the left, then its partner on the right. */
function Match({ s, g, set, locked, name }: P<Extract<Play, { t: 'match' }>>) {
  const a = s.l.map((_, i) => nums(g)[i] ?? -1), [sel, setSel] = useState<[0 | 1, number] | null>(null), box = useRef<HTMLDivElement>(null), [ln, setLn] = useState<string[]>([]);
  const join = (l: number, r: number) => { set(a.map((x, i) => i === l ? r : x === r ? -1 : x).map(x => x < 0 ? '' : x).join(',')); setSel(null); };
  const tap = (side: 0 | 1, i: number) => { if (sel && sel[0] !== side) return side ? join(sel[1], i) : join(i, sel[1]); setSel(sel && sel[1] === i ? null : [side, i]); };
  const draw = () => { const b = box.current; if (!b) return; const o = b.getBoundingClientRect(), pos = (k: string) => (b.querySelector(`[data-k="${k}"]`) as HTMLElement).getBoundingClientRect(); setLn(a.map((r, i) => { if (r < 0) return ''; const x = pos('l' + i), y = pos('r' + r), x1 = x.right - o.left, y1 = x.top + x.height / 2 - o.top, x2 = y.left - o.left, y2 = y.top + y.height / 2 - o.top, m = (x1 + x2) / 2; return `M${x1} ${y1}C${m} ${y1} ${m} ${y2} ${x2} ${y2}`; })); };
  useLayoutEffect(draw, [g, locked]); useEffect(() => { const o = new ResizeObserver(draw); o.observe(box.current!); return () => o.disconnect(); });
  const right = (i: number) => a[i] === s.v[i] || s.r[a[i]] === s.r[s.v[i]];
  const cell = (side: 0 | 1, i: number, t: string) => { const mate = side ? a.indexOf(i) : i, on = side ? mate >= 0 : a[i] >= 0; return <button type="button" key={side + '' + i} data-k={(side ? 'r' : 'l') + i} disabled={locked} aria-pressed={sel?.[0] === side && sel[1] === i} className={'pl-m' + (sel?.[0] === side && sel[1] === i ? ' sel' : '') + (on ? ' on c' + mate % 6 + flag(locked, right(mate)) : '')} onClick={() => tap(side, i)}>{t}</button>; };
  return <div className="pl-match" ref={box} role="group" aria-label={name}><div>{s.l.map((t, i) => cell(0, i, t))}</div><svg aria-hidden>{ln.map((d, i) => d && <path key={i} d={d} className={'c' + i % 6 + flag(locked, right(i))} />)}</svg><div>{s.r.map((t, i) => cell(1, i, t))}</div></div>;
}

/** Tap the items in the right order. Tap a placed item to take it out again. */
function Order({ s, g, set, locked, name }: P<Extract<Play, { t: 'ord' }>>) {
  const a = nums(g), rest = s.o.map((_, i) => i).filter(i => !a.includes(i));
  return <div className={'pl-ord' + (s.lab ? ' lab' : '')} role="group" aria-label={name}><ol>{s.o.map((_, n) => { const i = a[n]; return <li key={n} className={i == null ? 'blank' : flag(locked, s.v[n] === i)}><b>{s.lab?.[n] ?? n + 1}</b>{i == null ? <span>{n === a.length ? 'Tap the next one below' : ''}</span> : <button type="button" disabled={locked} onClick={() => set(a.filter(x => x !== i).join(','))}>{s.o[i]}</button>}</li>; })}</ol>
    {rest.length > 0 && !locked && <div className="pl-chips">{rest.map(i => <button type="button" className="ov-opt" key={i} onClick={() => set([...a, i].join(','))}>{s.o[i]}</button>)}</div>}</div>;
}

/** A row of bits. Click one to flip it. */
function Bits({ s, g, set, locked, name }: P<Extract<Play, { t: 'bits' }>>) {
  const v = typeof g === 'string' && g ? g : '0'.repeat(s.v.length), cut = s.cut || Array.from({ length: Math.ceil(s.v.length / 4) }, () => 4); let k = 0;
  return <div className="pl-bits" role="group" aria-label={name}>{cut.map((n, j) => { const from = k; k += n; return <span key={j} className="pl-field"><span className="pl-row">{[...v.slice(from, from + n)].map((b, i) => { const at = from + i; return <span key={at} className="pl-bitc">{s.lab?.[at] && <small>{s.lab[at]}</small>}<button type="button" disabled={locked} aria-label={`Bit ${at + 1} of ${v.length}: ${b}`} className={'pl-bit' + (b === '1' ? ' one' : '') + flag(locked, s.v[at] === b)} onClick={() => set(v.slice(0, at) + (b === '1' ? '0' : '1') + v.slice(at + 1))}>{b}</button></span>; })}</span>{s.names?.[j] && <em>{s.names[j]}</em>}</span>; })}</div>;
}
/** Click a cell: 0, then 1, then 0 again. */
function Truth({ s, g, set, locked, name }: P<Extract<Play, { t: 'tt' }>>) {
  const cols = typeof g === 'string' && g ? g.split('|') : s.v.map(c => '_'.repeat(c.length));
  const flip = (j: number, i: number) => set(cols.map((c, q) => q === j ? c.slice(0, i) + (c[i] === '0' ? '1' : '0') + c.slice(i + 1) : c).join('|'));
  return <table className="pl-tt" aria-label={name}><thead><tr>{s.in.map(x => <th key={x}>{x}</th>)}{s.out.map(x => <th key={x} className="o">{x}</th>)}</tr></thead>
    <tbody>{s.rows.map((r, i) => <tr key={i}>{(r.includes(' ') ? r.split(' ') : [...r]).map((x, k) => <td key={k}>{x}</td>)}{cols.map((c, j) => <td key={'o' + j} className="o"><button type="button" disabled={locked} aria-label={`${s.out[j]}, row ${i + 1}: ${c[i] === '_' ? 'empty' : c[i]}`} className={'pl-bit' + (c[i] === '1' ? ' one' : c[i] === '_' ? ' none' : '') + flag(locked, s.v[j][i] === c[i])} onClick={() => flip(j, i)}>{c[i] === '_' ? '' : c[i]}</button></td>)}</tr>)}</tbody></table>;
}
/** A signal over time. Click a section to make the line high or low. */
function Wave({ s, g, set, locked, name }: P<Extract<Play, { t: 'wave' }>>) {
  const n = s.v.length, v = typeof g === 'string' && g ? g : '_'.repeat(n), W = 54;
  const path = (b: string) => { let d = ''; [...b].forEach((x, i) => { const y = x === '1' ? 8 : 36; if (x === '_') return; d += (i && b[i - 1] !== '_' ? 'L' : 'M') + `${i * W} ${y}L${(i + 1) * W} ${y}`; }); return d; };
  const Line = ({ b }: { b: string }) => <svg viewBox={`0 0 ${n * W} 44`} preserveAspectRatio="none" aria-hidden><path d={path(b)} /></svg>;
  return <div className="pl-wave" role="group" aria-label={name}><div className="pl-wrow head"><b /><span style={{ gridTemplateColumns: `repeat(${n},1fr)` }}>{(s.lab || [...s.v].map((_, i) => String(i + 1))).map((x, i) => <i key={i}>{x}</i>)}</span></div>
    {s.rows.map(([l, b]) => <div className="pl-wrow" key={l}><b>{l}</b><span style={{ gridTemplateColumns: `repeat(${n},1fr)` }}><Line b={b} />{[...b].map((_, i) => <i key={i} />)}</span></div>)}
    <div className="pl-wrow mine"><b>{s.n}</b><span style={{ gridTemplateColumns: `repeat(${n},1fr)` }}><Line b={v} />{[...v].map((b, i) => <button type="button" key={i} disabled={locked} className={(b === '_' ? 'none' : '') + flag(locked, s.v[i] === b)} aria-label={`Section ${i + 1}: ${b === '1' ? 'high' : b === '0' ? 'low' : 'not set'}`} onClick={() => set(v.slice(0, i) + (b === '1' ? '0' : '1') + v.slice(i + 1))}>{b === '_' ? '?' : ''}</button>)}</span></div></div>;
}

// ---------- circuits ----------
const GATE: Record<Kind, string> = { and: 'M0-17H14A17 17 0 0 1 14 17H0Z', nand: 'M0-17H12A17 17 0 0 1 12 17H0Z', or: 'M-3-17C14-17 26-10 33 0C26 10 14 17-3 17C4 6 4-6-3-17Z', nor: 'M-3-17C12-17 23-10 29 0C23 10 12 17-3 17C4 6 4-6-3-17Z', xor: 'M-3-17C14-17 26-10 33 0C26 10 14 17-3 17C4 6 4-6-3-17Z', not: 'M0-12L22 0L0 12Z' };
const END: Record<Kind, number> = { and: 31, nand: 36, or: 33, nor: 36, xor: 33, not: 29 }, BUB: Partial<Record<Kind, number>> = { nand: 32.5, nor: 32.5, not: 25.5 };
const pinY = (k: Kind, n: number, i: number) => k === 'not' ? 0 : n === 2 ? (i ? 9 : -9) : n === 3 ? (i - 1) * 11 : (i - 1.5) * 8.5;
/** Draws a circuit. `v` = value of each wire; wires in `hide` stay grey (the learner has to work them out). */
export function Board({ c, v, inp, onIn, out, onOut, hide, mark }: { c: Circ; v: Record<string, 0 | 1>; inp: string; onIn?: (i: number) => void; out?: string; onOut?: (i: number) => void; hide?: boolean; mark?: string }) {
  const at: Record<string, [number, number]> = {}; c.i.forEach(([n, y]) => { at[n] = [46, y]; }); for (const [id, k, x, y] of c.g) at[id] = [x + END[k], y];
  const lanes = new Map<number, string[]>(); for (const [, , x, y, ...from] of c.g) from.forEach((f, i) => { if (Math.abs(at[f][1] - (y + pinY(c.g.find(z => z[2] === x && z[3] === y)![1], from.length, i))) < .6) return; const l = lanes.get(x) || []; if (!l.includes(f)) lanes.set(x, [...l, f]); });
  const isIn = (n: string) => c.i.some(z => z[0] === n), cls = (n: string) => 'w' + (hide && !isIn(n) ? ' dim' : v[n] ? ' one' : ''), wires: JSX.Element[] = [], dots: Record<string, Set<string>> = {};
  for (const [id, k, x, y, ...from] of c.g) from.forEach((f, i) => { const [sx, sy] = at[f], ty = y + pinY(k, from.length, i), l = lanes.get(x)?.indexOf(f) ?? -1, mx = x - 16 - 13 * l, straight = Math.abs(sy - ty) < .6; const uses = c.g.reduce((n, z) => n + z.slice(4).filter(q => q === f).length, 0);
    if (!straight && uses > 1) (dots[f] ||= new Set()).add(`${mx},${sy}`); wires.push(<path key={id + i} className={cls(f)} d={straight ? `M${sx} ${sy}H${x + (k === 'or' || k === 'xor' || k === 'nor' ? 3 : 0)}` : `M${sx} ${sy}H${mx}V${ty}H${x + (k === 'or' || k === 'xor' || k === 'nor' ? 3 : 0)}`} />); });
  const ox = c.w - 84;
  return <div className="pl-circ"><svg viewBox={`-12 0 ${c.w + 12} ${c.h}`} style={{ maxWidth: (c.w + 12) * 1.25 }} role="group" aria-label={c.name}>
    {wires}{c.o.map(([n, s, y]) => <path key={n} className={cls(s)} d={`M${at[s][0]} ${at[s][1]}H${ox}V${y}`} />)}{Object.entries(dots).flatMap(([f, l]) => [...l].map(p => { const [x, y] = p.split(','); return <circle key={f + p} cx={x} cy={y} r="2.8" className={'dot ' + cls(f)} />; }))}
    {c.g.map(([id, k, x, y]) => <g key={id} transform={`translate(${x} ${y})`} className={'gate' + (!hide && v[id] ? ' one' : '')}><path d={GATE[k]} />{k === 'xor' && <path className="arc" d="M-8-17C-1-6-1 6-8 17" />}{BUB[k] && <circle cx={BUB[k]} cy="0" r="3.5" />}</g>)}
    {c.i.map(([n, y], i) => <g key={n} transform={`translate(0 ${y})`} className={'pl-sw' + (inp[i] === '1' ? ' one' : '') + (onIn ? ' can' : '')} {...(onIn ? { role: 'button', tabIndex: 0, 'aria-label': `Input ${n}: ${inp[i]}`, onClick: () => onIn(i), onKeyDown: (e: React.KeyboardEvent) => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); e.stopPropagation(); onIn(i); } } } : {})}><rect className="hit" x="-10" y="-15" width="58" height="30" /><rect x="22" y="-10" width="24" height="20" rx="5" /><text x="34" y="4.5">{inp[i]}</text><text className="n" x="18" y="4.5">{n}</text></g>)}
    {c.o.map(([n, s, y], i) => { const b = out ? out[i] : String(v[s]); return <g key={n} transform={`translate(${ox} ${y})`} className={'pl-lamp' + (b === '1' ? ' one' : b === '_' ? ' none' : '') + (onOut ? ' can' : '') + (mark ? mark[i] === b ? ' ok' : ' no' : '')} {...(onOut ? { role: 'button', tabIndex: 0, 'aria-label': `Output ${n}: ${b === '_' ? 'not set' : b}`, onClick: () => onOut(i), onKeyDown: (e: React.KeyboardEvent) => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); e.stopPropagation(); onOut(i); } } } : {})}><rect className="hit" x="-8" y="-20" width={40 + n.length * 9} height="40" /><circle cx="13" r="13" /><text x="13" y="5">{b === '_' ? '?' : b}</text><text className="n o" x="31" y="4.5">{n}</text></g>; })}
  </svg></div>;
}
function Circuit({ s, g, set, locked }: P<Extract<Play, { t: 'circ' }>>) {
  const c = CIRC[s.c], str = typeof g === 'string' ? g : '';
  if (s.set) { const v = run(c, s.set), out = str || '_'.repeat(c.o.length); return <Board c={c} v={v} inp={s.set} out={out} hide={!locked} mark={locked ? c.o.map(o => v[o[1]]).join('') : undefined} onOut={locked ? undefined : i => set(out.slice(0, i) + (out[i] === '1' ? '0' : '1') + out.slice(i + 1))} />; }
  const inp = str || '0'.repeat(c.i.length); return <Board c={c} v={run(c, inp)} inp={inp} onIn={locked ? undefined : i => set(inp.slice(0, i) + (inp[i] === '1' ? '0' : '1') + inp.slice(i + 1))} />;
}
