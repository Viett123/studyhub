import { useEffect, useMemo, useRef, useState, type CSSProperties, type PointerEvent, type ReactNode } from 'react';
import { Board } from './PlayBlank';
import { CIRC, run } from './circuit.ts';
import { href } from '../lib/router';
import { M } from './Answer';
import { COURSES, type CourseId } from './data.ts';
import { MOVES, type MoveId } from './links.ts';

// ---------- shared ----------
const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const ease = (x: number) => x < .5 ? 2 * x * x : 1 - (2 - 2 * x) ** 2 / 2;
/** Moves the numbers smoothly to `to`; jumps when `ms` is 0 or the system asks for less motion. */
function useTween(to: number[], ms: number): number[] {
  const [v, set] = useState(to), now = useRef(to), k = to.join();
  useEffect(() => {
    if (!ms || calm() || now.current.length !== to.length) { now.current = to; set(to); return; }
    const from = now.current, t0 = performance.now(); let id = 0;
    const f = (t: number) => { const p = Math.min(1, Math.max(0, (t - t0) / ms)), e = ease(p); now.current = p === 1 ? to : from.map((a, i) => a + (to[i] - a) * e); set(now.current); if (p < 1) id = requestAnimationFrame(f); };
    id = requestAnimationFrame(f); return () => cancelAnimationFrame(id);
  }, [k, ms]);
  return v.length === to.length ? v : to;
}
function useSteps(n: number, ms: number, key: string) {
  const [i, set] = useState(0), [play, setPlay] = useState(false);
  useEffect(() => { set(0); setPlay(false); }, [key]);
  useEffect(() => { if (!play) return; if (i >= n) { setPlay(false); return; } const t = setTimeout(() => set(x => Math.min(n, x + 1)), i ? ms : 150); return () => clearTimeout(t); }, [play, i, n, ms]);
  const at = Math.min(i, n);
  const bar = <div className="mo-do"><button type="button" className="btn primary" onClick={() => { if (at >= n) set(0); setPlay(!play); }}>{play ? 'Pause' : at >= n ? 'Play again' : 'Play'}</button><button type="button" className="btn" disabled={at >= n} onClick={() => { setPlay(false); set(at + 1); }}>Next step</button><button type="button" className="btn ghost" disabled={!at} onClick={() => { setPlay(false); set(at - 1); }}>Back</button><span className="mo-n">{at} of {n}</span></div>;
  return { i: at, bar };
}
function Num({ l, v, set, min, max, step = 1 }: { l: string; v: number; set: (n: number) => void; min: number; max: number; step?: number }) {
  const [t, setT] = useState(String(v)); useEffect(() => { if (+t !== v) setT(String(v)); }, [v]);
  return <label className="mo-num"><M s={l} /><input type="number" value={t} min={min} max={max} step={step} onChange={e => { setT(e.target.value); const n = +e.target.value; if (e.target.value !== '' && Number.isFinite(n) && n >= min && n <= max && (step < 1 || Number.isInteger(n))) set(n); }} onBlur={() => setT(String(v))} /></label>;
}
const Range = ({ l, v, set, min, max, step, show }: { l: string; v: number; set: (n: number) => void; min: number; max: number; step: number; show?: string }) => <label className="mo-range"><M s={l} /><input type="range" min={min} max={max} step={step} value={v} onChange={e => set(+e.target.value)} /><b>{show ?? v}</b></label>;
const Pick = ({ o, v, set, label }: { o: string[]; v: number; set: (i: number) => void; label: string }) => <div className="mo-pick" role="radiogroup" aria-label={label}>{o.map((x, i) => <button type="button" key={x} role="radio" aria-checked={i === v} className={i === v ? 'on' : ''} onClick={() => set(i)}><M s={x} /></button>)}</div>;
const Say = ({ children }: { children: ReactNode }) => <div className="mo-say" aria-live="polite">{children}</div>;
const gcd = (a: number, b: number): number => b ? gcd(b, a % b) : Math.abs(a);
const mod = (a: number, n: number) => ((a % n) + n) % n;
const r3 = (x: number) => { const y = Math.round(x * 1000) / 1000; return String(y === 0 ? 0 : y); };
const at = (cx: number, cy: number, r: number, turn: number) => [cx + r * Math.sin(turn * 2 * Math.PI), cy - r * Math.cos(turn * 2 * Math.PI)] as const;

// ---------- algebra ----------
function Clock() {
  const [a, setA] = useState(-17), [n, setN] = useState(5), [go, setGo] = useState(1); const total = go ? Math.abs(a) : 0, laps = Math.abs(a) / n;
  const [t] = useTween([total], go ? Math.min(4200, 700 + Math.abs(a) * 110) : 0), s = Math.sign(a) || 1, r = mod(a, n), q = (a - r) / n, end = t === Math.abs(a) && !!go;
  const rad = (x: number) => 112 - 52 * (laps > 1 ? x / n / laps : 0), pts = Array.from({ length: Math.ceil(t * 60 / n) + 1 }, (_, i) => { const x = Math.min(t, i * n / 60); return at(180, 170, rad(x), s * x / n).map(z => z.toFixed(1)).join(); });
  const [px, py] = at(180, 170, rad(t), s * t / n);
  const again = () => { setGo(0); requestAnimationFrame(() => requestAnimationFrame(() => setGo(1))); };
  return <><div className="mo-ctl"><Num l="a" v={a} set={setA} min={-200} max={200} /><Num l="n" v={n} set={setN} min={2} max={24} /><button type="button" className="btn primary" onClick={again}>Walk</button></div>
    <svg viewBox="0 0 360 340" className="mo-svg" role="img" aria-label={`${a} mod ${n} is ${r}`}>
      <circle cx="180" cy="170" r="140" className="mo-ring" />
      {Array.from({ length: n }, (_, i) => { const [x, y] = at(180, 170, 140, i / n); return <g key={i} className={'mo-hour' + (end && i === r ? ' hit' : '')}><circle cx={x} cy={y} r={n > 16 ? 11 : 15} /><text x={x} y={y}>{i}</text></g>; })}
      <polyline points={pts.join(' ')} className="mo-trail" /><circle cx={px} cy={py} r="8" className="mo-tok" /><text x="180" y="170" className="mo-big">{Math.round(s * t)}</text></svg>
    <Say><M s={`${a} = ${q < 0 ? `(${q})` : q}\\cdot ${n} + ${r}`} /><span>so <M s={`${a} \\bmod ${n} = ${r}`} />.</span>{a < 0 && r > 0 && <span>Walking backwards still ends on a number from 0 to {n - 1}: a remainder is never negative.</span>}</Say></>;
}

function Star() {
  const [k, setK] = useState(7), [n, setN] = useState(10); const g = gcd(k, n), hops = n / g, st = useSteps(hops, 520, k + ',' + n);
  const inv = g === 1 ? Array.from({ length: n }, (_, i) => i + 1).find(i => mod(i * k, n) === 1 % n) : undefined, P = (i: number) => at(180, 170, 122, mod(i * k, n) / n), seen = new Set(Array.from({ length: st.i + 1 }, (_, i) => mod(i * k, n)));
  return <><div className="mo-ctl"><Num l="k" v={k} set={setK} min={1} max={60} /><Num l="n" v={n} set={setN} min={2} max={30} /></div>
    <svg viewBox="0 0 360 340" className="mo-svg" role="img" aria-label={`Multiples of ${k} modulo ${n}`}><circle cx="180" cy="170" r="122" className="mo-ring" />
      {Array.from({ length: st.i }, (_, i) => { const [x1, y1] = P(i), [x2, y2] = P(i + 1); return <line key={i} x1={x1} y1={y1} x2={x2} y2={y2} pathLength={1} className={'mo-hop' + (i === st.i - 1 ? ' new' : '')} />; })}
      {Array.from({ length: n }, (_, i) => { const [x, y] = at(180, 170, 122, i / n), [tx, ty] = at(180, 170, 146, i / n); return <g key={i} className={'mo-hour dot' + (seen.has(i) ? ' seen' : '') + (i === 1 && inv && st.i >= inv ? ' hit' : '')}><circle cx={x} cy={y} r="6" /><text x={tx} y={ty}>{i}</text></g>; })}</svg>
    {st.bar}
    <Say>{st.i > 0 && <M s={`${st.i}\\cdot ${k} = ${st.i * k} \\equiv ${mod(st.i * k, n)} \\pmod{${n}}`} />}
      {inv && st.i >= inv ? <span>After {inv} jump{inv === 1 ? '' : 's'} you stand on 1, so <M s={`${k}^{-1} = ${inv}`} /> in <M s={`\\mathbb{Z}_{${n}}`} />.</span> : st.i === hops && g > 1 ? <span>Back at 0 without touching 1. <M s={`\\gcd(${k}, ${n}) = ${g}`} />, so you only reach multiples of {g}, and {k} has no inverse.</span> : <span>Start at 0 and jump {k} at a time. Do you ever land on 1?</span>}</Say></>;
}

function Euclid() {
  const [a, setA] = useState(60), [b, setB] = useState(17), A = Math.max(a, b), B = Math.min(a, b);
  const lines = useMemo(() => { const o: { a: number; b: number; q: number; r: number; sq: [number, number, number][] }[] = []; let x = 0, y = 0, w = A, h = B; while (w && h) { const L = Math.max(w, h), S = Math.min(w, h), q = Math.floor(L / S), sq: [number, number, number][] = []; for (let i = 0; i < q; i++) { sq.push([x, y, S]); if (w >= h) { x += S; w -= S; } else { y += S; h -= S; } } o.push({ a: L, b: S, q, r: L % S, sq }); } return o; }, [A, B]);
  const st = useSteps(lines.length, 1300, A + ',' + B), k = Math.min(560 / A, 260 / B), g = gcd(A, B), done = st.i === lines.length;
  return <><div className="mo-ctl"><Num l="a" v={a} set={setA} min={1} max={400} /><Num l="b" v={b} set={setB} min={1} max={400} /></div>
    <svg viewBox={`0 0 ${A * k + 4} ${B * k + 4}`} style={{ maxWidth: A * k + 4 }} className="mo-svg" role="img" aria-label={`A ${A} by ${B} rectangle cut into squares`}><g transform="translate(2 2)"><rect width={A * k} height={B * k} className="mo-paper" />
      {lines.slice(0, st.i).map((l, i) => l.sq.map(([x, y, s], j) => <g key={i + ',' + j} className={'mo-sq' + (l.r === 0 ? ' last' : '')} style={{ '--d': Math.min(j * 90, 700) + 'ms', '--o': 1 - .6 * (i / lines.length) } as CSSProperties}><rect x={x * k} y={y * k} width={s * k} height={s * k} />{s * k > 26 && <text x={(x + s / 2) * k} y={(y + s / 2) * k}>{s}</text>}</g>))}</g></svg>
    {st.bar}
    <Say><div className="mo-lines">{lines.slice(0, st.i).map((l, i) => <M key={i} s={`${l.a} = ${l.q}\\cdot ${l.b} + ${l.r}`} />)}</div>{done ? <span>The smallest square measures {g} by {g}, and it tiles the whole rectangle: <M s={`\\gcd(${A}, ${B}) = ${g}`} />.</span> : <span>{st.i ? 'The strip that is left has the remainder as its short side. Cut squares from it again.' : `Cut the biggest squares you can from a ${A} by ${B} rectangle.`}</span>}</Say></>;
}

type Fr = [number, number];
const fr = (a: number, b = 1): Fr => { const g = gcd(a, b) || 1, s = b < 0 ? -1 : 1; return [s * a / g || 0, s * b / g]; };
const mul = (x: Fr, y: Fr) => fr(x[0] * y[0], x[1] * y[1]), sub = (x: Fr, y: Fr) => fr(x[0] * y[1] - y[0] * x[1], x[1] * y[1]), div = (x: Fr, y: Fr) => fr(x[0] * y[1], x[1] * y[0]);
const ft = (x: Fr) => x[1] === 1 ? String(x[0]) : `${x[0] < 0 ? '-' : ''}\\tfrac{${Math.abs(x[0])}}{${x[1]}}`;
interface RowStep { m: Fr[][]; ids: number[]; op: string; why: string; hit: number[]; src?: number; piv?: [number, number]; done: [number, number][] }
/** Every step of the elimination: zeros below each pivot, then pivots to 1 and zeros above. */
export function reduce(M0: Fr[][], aug: boolean): { steps: RowStep[]; piv: [number, number][]; none: boolean } {
  let m = M0.map(r => r.slice()), ids = m.map((_, i) => i); const R = m.length, C = m[0].length, steps: RowStep[] = [], piv: [number, number][] = [];
  const push = (op: string, why: string, hit: number[], src?: number, p?: [number, number]) => steps.push({ m: m.map(r => r.slice()), ids: ids.slice(), op, why, hit, src, piv: p, done: piv.slice() });
  const less = (i: number, f: Fr, j: number) => { m[i] = m[i].map((x, c) => sub(x, mul(f, m[j][c]))); return `R_${i + 1} ${f[0] < 0 ? '+' : '-'} ${Math.abs(f[0]) === f[1] ? '' : ft([Math.abs(f[0]), f[1]])}R_${j + 1}`; };
  for (let c = 0, r = 0; c < C && r < R; c++) {
    const can = m.map((_, i) => i).filter(i => i >= r && m[i][c][0]); if (!can.length) continue; const p = m[r][c][0] && Math.abs(m[r][c][0]) === m[r][c][1] ? r : can.find(i => Math.abs(m[i][c][0]) === m[i][c][1]) ?? can[0]; const last = aug && c === C - 1;
    if (p !== r) { [m[r], m[p]] = [m[p], m[r]]; [ids[r], ids[p]] = [ids[p], ids[r]]; push(`R_${r + 1} \\leftrightarrow R_${p + 1}`, `Swap, so that a ${Math.abs(m[r][c][0]) === m[r][c][1] ? '1 or −1' : 'number other than 0'} is the pivot.`, [r, p], undefined, [r, c]); }
    piv.push([r, c]); for (let i = r + 1; i < R; i++) if (m[i][c][0]) { const o = less(i, div(m[i][c], m[r][c]), r); push(o, `This makes a zero below the pivot in column ${c + 1}.`, [i], r, [r, c]); }
    r++; if (last) return { steps, piv, none: true };
  }
  for (const [r, c] of piv.slice().reverse()) {
    if (m[r][c][0] !== m[r][c][1]) { const f = div([1, 1], m[r][c]); m[r] = m[r].map(x => mul(x, f)); push(f[1] === 1 && f[0] === -1 ? `-R_${r + 1}` : `${ft(f)}\\,R_${r + 1}`, 'This turns the pivot into 1.', [r], undefined, [r, c]); }
    for (let i = r - 1; i >= 0; i--) if (m[i][c][0]) { const o = less(i, m[i][c], r); push(o, `This makes a zero above the pivot in column ${c + 1}.`, [i], r, [r, c]); }
  }
  return { steps, piv, none: false };
}
const parse = (t: string): Fr | null => { const x = t.trim().replace(/[−–]/g, '-').match(/^(-?\d{1,3})(?:\/([1-9]\d{0,2}))?$/); return x ? fr(+x[1], +(x[2] || 1)) : null; };
function Rows() {
  const [t, setT] = useState([['1', '2', '-1', '3'], ['2', '4', '1', '9'], ['-1', '1', '2', '1']]), [aug, setAug] = useState(true); const R = t.length, C = t[0].length, ok = t.every(r => r.every(parse));
  const m0 = useMemo(() => t.map(r => r.map(x => parse(x) || fr(0))), [t]), run = useMemo(() => reduce(m0, aug), [m0, aug]), st = useSteps(ok ? run.steps.length : 0, 1700, JSON.stringify([t, aug]));
  const cur = st.i ? run.steps[st.i - 1] : null, m = cur?.m || m0, ids = cur?.ids || m0.map((_, i) => i), end = ok && st.i === run.steps.length, unk = aug ? C - 1 : C, rank = run.piv.filter(p => p[1] < unk).length, free = Array.from({ length: unk }, (_, i) => i).filter(i => !run.piv.some(p => p[1] === i));
  const size = (r: number, c: number) => setT(x => Array.from({ length: r }, (_, i) => Array.from({ length: c }, (_, j) => x[i]?.[j] ?? '0'))), W = 62, H = 50;
  const Sz = ({ l, v, f, lo, hi }: { l: string; v: number; f: (n: number) => void; lo: number; hi: number }) => <span className="ov-size">{l}<button type="button" disabled={v <= lo} aria-label={'Fewer ' + l.toLowerCase()} onClick={() => f(v - 1)}>−</button><b>{v}</b><button type="button" disabled={v >= hi} aria-label={'More ' + l.toLowerCase()} onClick={() => f(v + 1)}>+</button></span>;
  const set = (i: number, j: number, v: string) => setT(x => x.map((r, a) => a === i ? r.map((y, b) => b === j ? v : y) : r));
  return <><div className="mo-ctl"><Sz l="Rows" v={R} lo={2} hi={4} f={n => size(n, C)} /><Sz l="Columns" v={C} lo={2} hi={5} f={n => size(R, n)} /><label className="mo-chk"><input type="checkbox" checked={aug} onChange={e => setAug(e.target.checked)} />Last column is the right-hand side</label></div>
    <div className="mo-rows" style={{ width: C * W + 28, height: R * H + 8 }}>
      {aug && <i className="mo-aug" style={{ left: (C - 1) * W + 14 }} />}
      {ids.map((id, i) => ({ id, i })).sort((a, b) => a.id - b.id).map(({ id, i }) => <div key={id} className={'mo-row' + (cur?.hit.includes(i) ? ' hit' : '') + (cur?.src === i ? ' src' : '')} style={{ transform: `translateY(${i * H}px)` }}>
        {m[i].map((x, j) => { const p = cur && (cur.piv?.[0] === i && cur.piv[1] === j || end && run.piv.some(q => q[0] === i && q[1] === j)); return <span key={j} style={{ width: W }} className={p ? 'piv' : ''}>{st.i ? <span key={ft(x)} className="mo-cell"><M s={ft(x)} /></span> : <input value={t[i][j]} aria-label={`Row ${i + 1}, column ${j + 1}`} aria-invalid={!parse(t[i][j])} onChange={e => set(i, j, e.target.value)} onFocus={e => e.target.select()} />}</span>; })}</div>)}
    </div>{st.bar}
    <Say>{!ok ? <span>Use whole numbers up to 999, or fractions like 1/2.</span> : cur ? <><M s={cur.op} className="mo-op" /><span>{cur.why}</span></> : <span>{run.steps.length ? 'Change any number, then press Play.' : 'Nothing to do: this matrix is already reduced.'}</span>}
      {end && <span className="mo-end">{aug ? run.none ? <>The last pivot is in the right-hand column. That row says 0 = something else, so there is <b>no solution</b>.</> : free.length ? <>Rank {rank} with {unk} unknowns: <b>infinitely many solutions</b>. Free: <M s={free.map(i => 'x_' + (i + 1)).join(',\\,')} />.</> : <>A pivot for every unknown: <b>exactly one solution</b>, <M s={`(${run.steps.length ? run.steps.at(-1)!.m.slice(0, unk).map(r => ft(r[C - 1])).join(',\\,') : m0.slice(0, unk).map(r => ft(r[C - 1])).join(',\\,')})`} />.</>
        : <>Rank {rank}, so the null space has dimension {C} − {rank} = {C - rank}. {free.length ? <>The columns are linearly dependent.</> : <>The columns are linearly independent.</>}</>}</span>}</Say></>;
}

function MapDemo() {
  const [m, setM] = useState([2, 0, 1, 1.5]), [on, setOn] = useState(true), [drag, setDrag] = useState<0 | 2 | null>(null), svg = useRef<SVGSVGElement>(null); // columns: (m0, m1) and (m2, m3)
  const v = useTween(on ? m : [1, 0, 0, 1], drag === null ? 900 : 0), U = 34, X = (x: number, y: number) => 180 + U * (v[0] * x + v[2] * y), Y = (x: number, y: number) => 180 - U * (v[1] * x + v[3] * y), det = m[0] * m[3] - m[2] * m[1], cls = det < 0 ? ' neg' : '';
  const move = (e: PointerEvent) => { if (drag === null) return; const b = svg.current!.getBoundingClientRect(), k = 360 / b.width, f = (z: number) => Math.max(-5, Math.min(5, Math.round(z * 2) / 2)) || 0, x = f(((e.clientX - b.left) * k - 180) / U), y = f((180 - (e.clientY - b.top) * k) / U); setM(a => drag === 0 ? [x, y, a[2], a[3]] : [a[0], a[1], x, y]); };
  const L = Array.from({ length: 13 }, (_, i) => i - 6), pre: [string, number[]][] = [['Rotate 90°', [0, 1, -1, 0]], ['Reflect in the x-axis', [1, 0, 0, -1]], ['Project onto the x-axis', [1, 0, 0, 0]], ['Shear', [1, 0, 1, 1]]];
  const tip = (i: 0 | 2) => <g className={'mo-vec' + (i ? ' b' : '')}><line x1="180" y1="180" x2={180 + U * v[i]} y2={180 - U * v[i + 1]} /><circle cx={180 + U * v[i]} cy={180 - U * v[i + 1]} r="9" onPointerDown={e => { if (!on) return; svg.current!.setPointerCapture(e.pointerId); setDrag(i); }} /></g>;
  return <><div className="mo-ctl"><span className="mo-mat">{[0, 2, 1, 3].map(i => <Num key={i} l={`${['a', 'c', 'b', 'd'][i]}`} v={m[i]} set={n => setM(a => a.map((x, j) => j === i ? n : x))} min={-5} max={5} step={.5} />)}</span>
      <button type="button" className="btn primary" onClick={() => setOn(!on)}>{on ? 'Undo the map' : 'Apply the matrix'}</button></div>
    <div className="mo-chips">{pre.map(([n, x]) => <button type="button" key={n} className="chip" onClick={() => { setM(x); setOn(true); }}>{n}</button>)}</div>
    <svg ref={svg} viewBox="0 0 360 360" className="mo-svg plane" role="img" aria-label={`Unit square after the map, area ${Math.abs(det)}`} onPointerMove={move} onPointerUp={() => setDrag(null)} onPointerCancel={() => setDrag(null)}>
      <g className="mo-back">{L.map(i => <path key={i} d={`M${180 + i * U} 0V360M0 ${180 + i * U}H360`} />)}</g><g className="mo-grid">{L.map(i => <path key={i} className={i ? '' : 'ax'} d={`M${X(i, -6)} ${Y(i, -6)}L${X(i, 6)} ${Y(i, 6)}M${X(-6, i)} ${Y(-6, i)}L${X(6, i)} ${Y(6, i)}`} />)}</g>
      <polygon className={'mo-unit' + cls} points={[[0, 0], [1, 0], [1, 1], [0, 1]].map(([x, y]) => X(x, y) + ',' + Y(x, y)).join(' ')} />{tip(0)}{tip(2)}</svg>
    <Say><M s={`\\det\\begin{pmatrix}${r3(m[0])} & ${r3(m[2])}\\\\ ${r3(m[1])} & ${r3(m[3])}\\end{pmatrix} = ${r3(det)}`} /><span>{det === 0 ? 'The square is squashed flat. Different points land on the same place, so there is no way back: no inverse.' : `The unit square now has area ${r3(Math.abs(det))}.${det < 0 ? ' The minus sign means the plane was flipped over.' : ''}`}</span><span>The columns are where the two unit arrows land. Drag their tips.</span></Say></>;
}

// ---------- calculus ----------
interface Fn { s: string; f: (x: number) => number; d: (x: number) => number; F: (x: number) => number; y: [number, number] }
const FN: Fn[] = [{ s: 'x^2', f: x => x * x, d: x => 2 * x, F: x => x ** 3 / 3, y: [-1.5, 6.5] }, { s: '\\sin x', f: Math.sin, d: Math.cos, F: x => -Math.cos(x), y: [-2, 2] }, { s: 'e^x', f: Math.exp, d: Math.exp, F: Math.exp, y: [-1.5, 8] }, { s: 'x^3-3x', f: x => x ** 3 - 3 * x, d: x => 3 * x * x - 3, F: x => x ** 4 / 4 - 1.5 * x * x, y: [-5, 5] }];
const W = 560, H = 300, sx = (x: number) => (x + 3.5) / 7 * W, sy = (f: Fn, y: number) => H - (y - f.y[0]) / (f.y[1] - f.y[0]) * H;
const Curve = ({ f }: { f: Fn }) => { const d = useMemo(() => { let s = ''; for (let i = 0; i <= 280; i++) { const x = -3.5 + i / 40, y = f.f(x); s += (i ? 'L' : 'M') + sx(x).toFixed(1) + ' ' + Math.max(-900, Math.min(1200, sy(f, y))).toFixed(1); } return s; }, [f]); return <><path className="mo-axis" d={`M0 ${sy(f, 0)}H${W}M${sx(0)} 0V${H}`} />{[-3, -2, -1, 1, 2, 3].map(x => <text key={x} className="mo-tick" x={sx(x)} y={sy(f, 0) + 15}>{x}</text>)}<path className="mo-curve" d={d} /></>; };
function Tangent() {
  const [i, setI] = useState(0), [x, setX] = useState(1), [h, setH] = useState(1.5), [ms, setMs] = useState(0), f = FN[i], [k] = useTween([h], ms), flat = Math.abs(k) < .002, slope = flat ? f.d(x) : (f.f(x + k) - f.f(x)) / k, y = f.f(x), line = (t: number) => y + slope * (t - x);
  return <><div className="mo-ctl"><Pick label="Function" o={FN.map(f => f.s)} v={i} set={setI} /></div><div className="mo-ctl"><Range l="x" v={x} set={v => setX(v)} min={-2} max={2} step={.1} /><Range l="h" v={h} set={v => { setMs(0); setH(v); }} min={-1.5} max={1.5} step={.05} show={r3(k)} /><button type="button" className="btn primary" onClick={() => { if (h) { setMs(2600); setH(0); } else { setMs(0); setH(1.5); } }}>{h ? 'Let h go to 0' : 'Start again'}</button></div>
    <svg viewBox={`0 0 ${W} ${H}`} className="mo-svg wide" role="img" aria-label={`Slope ${r3(slope)} at x = ${r3(x)}`}><Curve f={f} />
      {!flat && <path className="mo-tri" d={`M${sx(x)} ${sy(f, y)}H${sx(x + k)}V${sy(f, f.f(x + k))}`} />}<line className={'mo-sec' + (flat ? ' done' : '')} x1={sx(-3.5)} y1={sy(f, line(-3.5))} x2={sx(3.5)} y2={sy(f, line(3.5))} />
      <circle className="mo-tok" cx={sx(x)} cy={sy(f, y)} r="7" />{!flat && <circle className="mo-tok b" cx={sx(x + k)} cy={sy(f, f.f(x + k))} r="7" />}</svg>
    <Say><M s={flat ? `f'(${r3(x)}) = \\lim_{h\\to 0}\\frac{f(x+h)-f(x)}{h} ${r3(slope) === String(slope) ? '=' : '\\approx'} ${r3(slope)}` : `\\frac{f(${r3(x)}+h)-f(${r3(x)})}{h} \\approx ${r3(slope)}`} /><span>{flat ? 'At h = 0 the fraction itself is 0/0. The limit is what the slope was heading to: the slope of the tangent.' : 'This is the slope of the line through both points. The derivative is where it goes as the points meet.'}</span></Say></>;
}
function Area() {
  const [i, setI] = useState(0), [n, setN] = useState(4), [k, setK] = useState(0), [play, setPlay] = useState(false), f = FN[i], a = i === 1 ? 0 : -1, b = i === 1 ? 3 : 2, w = (b - a) / n, exact = f.F(b) - f.F(a);
  useEffect(() => { if (!play) return; if (n >= 128) { setPlay(false); return; } const t = setTimeout(() => setN(x => Math.min(128, x * 2)), n === 2 ? 500 : 1100); return () => clearTimeout(t); }, [play, n]);
  const y = Array.from({ length: n }, (_, j) => f.f(a + (j + [0, .5, 1][k]) * w)), sum = y.reduce((s, v) => s + v * w, 0), z = sy(f, 0);
  return <><div className="mo-ctl"><Pick label="Function" o={FN.map(f => f.s)} v={i} set={setI} /><Pick label="Height taken at" o={['\\text{left}', '\\text{middle}', '\\text{right}']} v={k} set={setK} /></div><div className="mo-ctl"><Range l="n" v={n} set={v => { setPlay(false); setN(v); }} min={1} max={128} step={1} /><button type="button" className="btn primary" onClick={() => { if (!play && n >= 128) setN(2); else if (!play) setN(2); setPlay(!play); }}>{play ? 'Pause' : 'Double them, again and again'}</button></div>
    <svg viewBox={`0 0 ${W} ${H}`} className="mo-svg wide" role="img" aria-label={`${n} rectangles, sum ${r3(sum)}`}><g key={n + ',' + i + ',' + k}>{y.map((v, j) => <rect key={j} className={'mo-bar' + (v < 0 ? ' neg' : '')} x={sx(a + j * w)} width={w / 7 * W} y={Math.min(z, sy(f, v))} height={Math.abs(z - sy(f, v))} style={{ transformOrigin: `0 ${z}px` }} />)}</g><Curve f={f} /></svg>
    <Say><M s={`\\text{sum} \\approx ${r3(sum)}, \\qquad \\int_{${a}}^{${b}} ${f.s}\\,dx \\approx ${r3(exact)}`} /><span>The sum is off by {r3(Math.abs(sum - exact)) === '0' ? 'less than 0.001' : r3(Math.abs(sum - exact))}.{y.some(v => v < 0) ? ' Rectangles below the axis count as negative.' : ''}</span></Say></>;
}
const part = (g: (n: number) => number) => { const c = [0]; return (n: number) => { for (let i = c.length; i <= n; i++) c[i] = c[i - 1] + g(i); return c[n]; }; };
const SEQ: { s: string; a: (n: number) => number; L?: number; l?: string; y: [number, number]; why: string }[] = [
  { s: '\\frac{n}{n+1}', a: n => n / (n + 1), L: 1, l: '1', y: [.2, 1.4], why: 'The terms climb towards 1 and never reach it.' }, { s: '\\frac{(-1)^n}{n}', a: n => (n % 2 ? -1 : 1) / n, L: 0, l: '0', y: [-1.2, .8], why: 'The sign keeps changing, but the terms still settle at 0.' }, { s: '\\left(1+\\frac1n\\right)^n', a: n => (1 + 1 / n) ** n, L: Math.E, l: 'e', y: [1.8, 3.2], why: 'The limit is e, about 2.718.' },
  { s: '(-1)^n', a: n => n % 2 ? -1 : 1, y: [-1.8, 1.8], why: 'Bounded, but it keeps jumping between −1 and 1. No limit, so it diverges.' }, { s: '\\sum_{k=1}^{n}\\frac{1}{2^k}', a: part(n => .5 ** n), L: 1, l: '1', y: [.2, 1.4], why: 'Partial sums of a geometric series: each step covers half of what is left.' }, { s: '\\sum_{k=1}^{n}\\frac1k', a: part(n => 1 / n), y: [0, 5], why: 'The added pieces 1/k go to 0, yet the sums grow without bound. The harmonic series diverges.' }];
function Seq() {
  const [i, setI] = useState(0), [e, setE] = useState(.2), q = SEQ[i], y = (v: number) => H - 24 - (v - q.y[0]) / (q.y[1] - q.y[0]) * (H - 24), out = (n: number) => q.L != null && Math.abs(q.a(n) - q.L) >= e;
  const N = useMemo(() => { if (q.L == null) return 0; for (let n = 2000; n; n--) if (Math.abs(q.a(n) - q.L) >= e - 1e-12) return n; return 0; }, [i, e]);
  return <><div className="mo-ctl"><Pick label="Sequence" o={SEQ.map(x => x.s)} v={i} set={setI} /></div>{q.L != null && <div className="mo-ctl"><Range l="\varepsilon" v={e} set={setE} min={.03} max={.5} step={.01} /></div>}
    <svg viewBox={`0 0 ${W} ${H}`} className="mo-svg wide" role="img" aria-label="Terms of the sequence">{q.L != null && <><rect className="mo-band" x="0" width={W} y={y(q.L + e)} height={y(q.L - e) - y(q.L + e)} /><line className="mo-lim" x1="0" x2={W} y1={y(q.L)} y2={y(q.L)} /></>}
      <g key={i}>{Array.from({ length: 40 }, (_, j) => <circle key={j} className={'mo-term' + (out(j + 1) ? ' out' : '')} cx={12 + j * 13.7} cy={y(q.a(j + 1))} r="4.5" style={{ animationDelay: j * 35 + 'ms' }} />)}</g>{[1, 10, 20, 30, 40].map(n => <text key={n} className="mo-tick" x={12 + (n - 1) * 13.7} y={H - 6}>{n}</text>)}</svg>
    <Say>{q.L != null ? <><M s={`|a_n - ${q.l}| < ${e} \\quad\\text{for every } n > ${N}`} /><span>{q.why} Make ε smaller: you need a bigger N, but there always is one.</span></> : <span>{q.why}</span>}</Say></>;
}

// ---------- Intro CS ----------
function BoardMove() {
  const keys = ['half', 'full', 'f1', 'dec', 'mux', 'mystery', 'par'], [k, setK] = useState(0), c = CIRC[keys[k]], [inp, setInp] = useState('000000'); const use = inp.slice(0, c.i.length), v = run(c, use);
  const say = keys[k] === 'half' ? `${use[0]} + ${use[1]} = ${v.c}${v.s} in binary: Carry ${v.c}, Sum ${v.s}.` : keys[k] === 'full' ? `${use[0]} + ${use[1]} + ${use[2]} = ${v.c}${v.s} in binary.` : keys[k] === 'dec' ? `The input is the number ${parseInt(use, 2)}, so exactly one line is on.` : keys[k] === 'mux' ? `S1 S0 = ${use.slice(0, 2)} chooses input I${parseInt(use.slice(0, 2), 2)}. The output copies it: ${v.f}.` : keys[k] === 'mystery' ? `Three NAND gates. F is ${v.f}: compare all four cases with OR.` : keys[k] === 'par' ? `F is 1 when the number of 1s is odd: here ${[...use].filter(x => x === '1').length}.` : `F = X + Y'Z = ${v.f}.`;
  return <><div className="mo-ctl pl-tabs">{keys.map((x, i) => <button type="button" key={x} className={'btn sm' + (i === k ? ' on' : '')} aria-pressed={i === k} onClick={() => setK(i)}>{x === 'mystery' ? 'Three NANDs' : CIRC[x].name}</button>)}</div>
    <Board c={c} v={v} inp={use} onIn={i => setInp(inp.slice(0, i) + (inp[i] === '1' ? '0' : '1') + inp.slice(i + 1))} /><Say><span>{say}</span></Say></>;
}
function BitsMove() {
  const [b, setB] = useState('10000011'), u = parseInt(b, 2), neg = b[0] === '1', mag = parseInt(b.slice(1), 2), one = neg ? u - 255 : u, two = neg ? u - 256 : u, z = (n: number) => neg && n === 0 ? '−0' : String(n).replace('-', '−');
  const W8 = [128, 64, 32, 16, 8, 4, 2, 1];
  return <><div className="pl-bits big">{[0, 4].map(o => <span className="pl-field" key={o}><span className="pl-row">{[0, 1, 2, 3].map(i => <span className="pl-bitc" key={i}><small>{W8[o + i]}</small><button type="button" className={'pl-bit' + (b[o + i] === '1' ? ' one' : '')} aria-label={`Bit worth ${W8[o + i]}: ${b[o + i]}`} onClick={() => setB(b.slice(0, o + i) + (b[o + i] === '1' ? '0' : '1') + b.slice(o + i + 1))}>{b[o + i]}</button></span>)}</span><em>hex {parseInt(b.slice(o, o + 4), 2).toString(16).toUpperCase()}</em></span>)}</div>
    <dl className="pl-read">{([['Unsigned', String(u)], ['Signed magnitude', z(neg ? -mag : mag)], ["One's complement", z(one)], ["Two's complement", z(two)]] as const).map(([l, x]) => <div key={l}><dt>{l}</dt><dd>{x}</dd></div>)}</dl>
    <div className="mo-ctl"><button type="button" className="btn sm" onClick={() => setB([...b].map(x => x === '1' ? '0' : '1').join(''))}>Flip all bits</button><button type="button" className="btn sm" onClick={() => setB(((u + 1) & 255).toString(2).padStart(8, '0'))}>Add 1</button></div>
    <Say><span>{neg ? 'The leftmost bit is 1, so the three signed readings are negative.' : 'The leftmost bit is 0, so all four readings are the same.'} Flip all bits, then add 1: the two's complement value changes its sign.</span></Say></>;
}
function ConvMove() {
  const [w, setW] = useState(7), [f, setF] = useState(3), [p, setP] = useState(0), [s, setS] = useState(1), [k, setK] = useState(0); const T = w + 2 * p, n = f > T ? 0 : Math.floor((T - f) / s) + 1, at = n ? k % (n * n) : 0, r = Math.floor(at / n) * s, c = at % n * s, over = n ? (T - f) % s : 0;
  const R = (l: string, v: number, set: (x: number) => void, a: number, b: number) => <label className="pl-range"><span>{l} <b>{v}</b></span><input type="range" min={a} max={b} value={v} onChange={e => { set(+e.target.value); setK(0); }} /></label>;
  return <><div className="mo-ctl">{R('Picture W', w, setW, 3, 9)}{R('Filter F', f, setF, 1, 5)}{R('Padding P', p, setP, 0, 2)}{R('Stride S', s, setS, 1, 3)}</div>
    <div className="pl-conv"><div className="pl-px" style={{ gridTemplateColumns: `repeat(${T},1fr)` }} aria-hidden>{Array.from({ length: T * T }, (_, i) => { const y = Math.floor(i / T), x = i % T; return <i key={i} className={(y < p || x < p || y >= T - p || x >= T - p ? 'pad' : '') + (n && y >= r && y < r + f && x >= c && x < c + f ? ' in' : '')} />; })}</div>
      <div className="pl-px out" style={{ gridTemplateColumns: `repeat(${Math.max(n, 1)},1fr)`, width: `min(45%, ${n * 26}px)` }}>{Array.from({ length: n * n }, (_, i) => <button type="button" key={i} aria-label={`Output ${Math.floor(i / n) + 1}, ${i % n + 1}`} className={i === at ? 'in' : ''} onClick={() => setK(i)} onMouseEnter={() => setK(i)} />)}</div></div>
    <div className="mo-ctl"><button type="button" className="btn sm" disabled={!n} onClick={() => setK(at + 1)}>Slide the filter</button></div>
    <Say>{n ? <><M s={`\\left\\lfloor\\frac{${w} - ${f} + 2\\cdot ${p}}{${s}}\\right\\rfloor + 1 = ${n}`} /><span>The output is {n} × {n}: one number for each position of the filter.{over ? ` The filter never reaches the last ${over} column${over > 1 ? 's' : ''} and row${over > 1 ? 's' : ''}.` : ''}</span></> : <span>The filter is bigger than the picture, so it fits nowhere.</span>}</Say></>;
}

const ALL: Record<MoveId, () => JSX.Element> = { board: BoardMove, bits: BitsMove, conv: ConvMove, clock: Clock, star: Star, euclid: Euclid, rows: Rows, map: MapDemo, tangent: Tangent, area: Area, seq: Seq };
export function Move({ id }: { id: MoveId }) { const C = ALL[id]; return <div className="mo">{<C />}</div>; }
export function MovePage({ c, id }: { c: CourseId; id?: string }) {
  const list = (Object.keys(MOVES) as MoveId[]).filter(k => MOVES[k].c === c), cur = list.find(k => k === id) || list[0];
  return <div className={'page ov hue-' + COURSES[c].hue}><a className="ov-back" href={href('/ovaltine/' + c)}>{COURSES[c].name}</a><h1 className="ov-h">See it move</h1>
    <nav className="mo-tabs" aria-label="Animations">{list.map(k => <a key={k} href={href(`/ovaltine/${c}/see/${k}`)} className={k === cur ? 'on' : ''} aria-current={k === cur ? 'page' : undefined}>{MOVES[k].tab}</a>)}</nav>
    <p className="ov-lead">{MOVES[cur].name}. {MOVES[cur].line}{/\?$/.test(MOVES[cur].line) ? '' : '.'}</p><Move key={cur} id={cur} /></div>;
}
