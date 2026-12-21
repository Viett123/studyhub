import { useEffect, useMemo, useState } from 'react';
import { F, Rich } from './ui';
import { readSaved, sigOf, writeSaved } from '../lib/saved';

export interface WrittenQ { q: any; points: number; model: any[]; marks: string[] }

/** Written-answer practice: write your answer, then compare with the model answer and tick the mark-scheme points you hit. */
export function WrittenPractice({ course, topic, items }: { course: string; topic: string; items: WrittenQ[] }) {
  const sid = `written:${course}:${topic}`; const sig = useMemo(() => sigOf(items.map(x => [x.q, x.marks])), [items]);
  const saved = useMemo(() => readSaved<any>(sid, sig) || {}, [sid, sig]);
  const [ans, setAns] = useState<Record<number, string>>(saved.ans || {});
  const [open, setOpen] = useState<Record<number, boolean>>(saved.open || {});
  const [tick, setTick] = useState<Record<string, boolean>>(saved.tick || {});
  useEffect(() => { writeSaved(sid, sig, { ans, open, tick }); }, [sid, sig, ans, open, tick]);
  return <ol className="wq-list">{items.map((x, i) => {
    const got = x.marks.reduce((a, _m, j) => a + (tick[i + ':' + j] ? 1 : 0), 0);
    return <li key={i} className="wq">
      <div className="mq-h"><span>{x.points} pt</span></div>
      <Rich s={x.q} className="ex-q" />
      <textarea rows={4} placeholder="Write your answer in full sentences, as on the exam paper…" value={ans[i] || ''} onChange={e => setAns({ ...ans, [i]: e.target.value })} />
      {!open[i] ? <button className="btn" onClick={() => setOpen({ ...open, [i]: true })}>Show model answer and mark scheme</button> :
        <div className="sol">
          <b>Model answer</b><ol>{x.model.map((m, j) => <li key={j}><Rich s={m} /></li>)}</ol>
          <b>Mark scheme: tick what your answer has</b>
          <ul className="wq-marks">{x.marks.map((m, j) => <li key={j}><label><input type="checkbox" checked={!!tick[i + ':' + j]} onChange={e => setTick({ ...tick, [i + ':' + j]: e.target.checked })} /> <F s={m} /></label></li>)}</ul>
          <p className="muted small">{got} of {x.marks.length} mark points.</p>
        </div>}
    </li>;
  })}</ol>;
}
