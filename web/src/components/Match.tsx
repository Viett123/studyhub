import { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react';
import { motion } from 'motion/react';
import { shuffle } from '../lib/learn';
import { F } from './ui';

type P = [string, string];
const ROUND = 6;

/** "Nối từ": connect each term on the left with its meaning on the right. */
export function Match({ pairs, onFinish, title }: { pairs: P[]; onFinish?: (r: { mistakes: number; ms: number; n: number }) => void; title?: string }) {
  const [seed, setSeed] = useState(0);
  const rounds = useMemo(() => { const p = shuffle(pairs); const out: P[][] = []; for (let i = 0; i < p.length; i += ROUND) out.push(p.slice(i, i + ROUND)); if (out.length > 1 && out[out.length - 1].length < 3) { const last = out.pop()!; out[out.length - 1].push(...last); } return out; }, [pairs, seed]);
  const [ri, setRi] = useState(0);
  const [mist, setMist] = useState(0);
  const [t0, setT0] = useState(Date.now());
  const [finished, setFinished] = useState<null | { ms: number }>(null);
  useEffect(() => { setRi(0); setMist(0); setT0(Date.now()); setFinished(null); }, [rounds]);
  if (pairs.length < 3) return <div className="deck-empty">This lesson has too few term–meaning pairs for a matching round. Try the course-wide game in the Practice tab.</div>;
  if (finished) return (
    <motion.div className="deck-done" initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}>
      <div className="burst" aria-hidden>{Array.from({ length: 14 }).map((_, i) => <i key={i} style={{ ['--a' as any]: `${i * 360 / 14}deg` }} />)}</div>
      <h3>All {pairs.length} pairs connected</h3>
      <p>{mist === 0 ? 'No mistakes.' : `${mist} wrong connection${mist > 1 ? 's' : ''}.`} Time {Math.round(finished.ms / 1000)} s.</p>
      <button className="btn" onClick={() => setSeed(x => x + 1)}>Play again, new order</button>
      <details className="match-key" open={mist > 0}><summary>Answer key ({pairs.length} pairs)</summary>
        <table><tbody>{pairs.map(([a, b], i) => <tr key={i}><th><F s={a} /></th><td><F s={b} /></td></tr>)}</tbody></table></details>
    </motion.div>
  );
  return <Round key={seed + ':' + ri} pairs={rounds[ri]} title={title} label={`Round ${ri + 1} of ${rounds.length}`}
    onMistake={() => setMist(m => m + 1)}
    onDone={() => { if (ri + 1 < rounds.length) setRi(ri + 1); else { const ms = Date.now() - t0; setFinished({ ms }); onFinish?.({ mistakes: mist, ms, n: pairs.length }); } }} />;
}

function Round({ pairs, onDone, onMistake, label, title }: { pairs: P[]; onDone: () => void; onMistake: () => void; label: string; title?: string }) {
  const left = useMemo(() => shuffle(pairs.map((p, i) => ({ i, s: p[0] }))), [pairs]);
  const right = useMemo(() => shuffle(pairs.map((p, i) => ({ i, s: p[1] }))), [pairs]);
  const [sel, setSel] = useState<{ side: 'l' | 'r'; i: number } | null>(null);
  const [done, setDone] = useState<number[]>([]);
  const [bad, setBad] = useState<{ l: number; r: number } | null>(null);
  const box = useRef<HTMLDivElement>(null);
  const [lines, setLines] = useState<{ i: number; x1: number; y1: number; x2: number; y2: number }[]>([]);

  function pick(side: 'l' | 'r', i: number) {
    if (done.includes(i)) return;
    if (!sel || sel.side === side) { setSel({ side, i }); return; }
    const l = side === 'l' ? i : sel.i, r = side === 'r' ? i : sel.i;
    if (l === r) { const nd = [...done, l]; setDone(nd); setSel(null); if (nd.length === pairs.length) setTimeout(onDone, 650); }
    else { setBad({ l, r }); onMistake(); setSel(null); setTimeout(() => setBad(null), 520); }
  }
  useLayoutEffect(() => {
    const el = box.current; if (!el) return;
    const draw = () => {
      const b = el.getBoundingClientRect();
      setLines(done.map(i => {
        const a = el.querySelector(`[data-l="${i}"]`)?.getBoundingClientRect(), c = el.querySelector(`[data-r="${i}"]`)?.getBoundingClientRect();
        if (!a || !c) return null as any;
        return { i, x1: a.right - b.left, y1: a.top + a.height / 2 - b.top, x2: c.left - b.left, y2: c.top + c.height / 2 - b.top };
      }).filter(Boolean));
    };
    draw(); const ro = new ResizeObserver(draw); ro.observe(el); return () => ro.disconnect();
  }, [done]);
  useEffect(() => {
    const k = (e: KeyboardEvent) => { if (e.key === 'Escape') setSel(null); };
    addEventListener('keydown', k); return () => removeEventListener('keydown', k);
  }, []);
  const cls = (side: 'l' | 'r', i: number) => 'mt-item' + (done.includes(i) ? ' ok' : '') + (sel?.side === side && sel.i === i ? ' sel' : '') + (bad && (side === 'l' ? bad.l : bad.r) === i ? ' bad' : '');
  return (
    <div className="match">
      <div className="deck-head">{title && <span className="deck-title">{title}</span>}<span className="deck-count">{label} · {done.length}/{pairs.length}</span>
        <span className="bar"><span style={{ width: (100 * done.length / pairs.length) + '%' }} /></span></div>
      <p className="match-help">Pick a term on the left, then its meaning on the right. Keyboard: Tab to move, Enter to pick, Esc to clear.</p>
      <div className="match-grid" ref={box}>
        <svg className="match-lines" aria-hidden>
          {lines.map(l => <motion.path key={l.i} d={`M${l.x1},${l.y1} C${(l.x1 + l.x2) / 2},${l.y1} ${(l.x1 + l.x2) / 2},${l.y2} ${l.x2},${l.y2}`}
            initial={{ pathLength: 0, opacity: 0 } as any} animate={{ pathLength: 1, opacity: 1 } as any} transition={{ duration: .45, ease: 'easeOut' }} />)}
        </svg>
        <div className="mcol">{left.map(x => <motion.button layout key={x.i} data-l={x.i} className={cls('l', x.i)} onClick={() => pick('l', x.i)} aria-pressed={sel?.side === 'l' && sel.i === x.i} disabled={done.includes(x.i)}><F s={x.s} /></motion.button>)}</div>
        <div className="mgap" />
        <div className="mcol">{right.map(x => <motion.button layout key={x.i} data-r={x.i} className={cls('r', x.i)} onClick={() => pick('r', x.i)} aria-pressed={sel?.side === 'r' && sel.i === x.i} disabled={done.includes(x.i)}><F s={x.s} /></motion.button>)}</div>
      </div>
    </div>
  );
}
