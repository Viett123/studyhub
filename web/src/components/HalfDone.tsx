import { useState } from 'react';
import { motion } from 'motion/react';
import type { Exercise, Topic } from '../lib/types';
import { bodyHTML, plain, tkey } from '../lib/learn';
import { solvable } from '../lib/coach';
import { update } from '../lib/store';
import { F, Html } from './ui';

const Body = ({ b }: { b: any }) => <>{(Array.isArray(b) ? b : [b]).map((x, j) => typeof x === 'string' ? <F key={j} s={x} as="p" /> : <Html key={j} html={bodyHTML([x])} />)}</>;
/** The first half is worked for you; you write the rest, one step at a time. */
export function HalfDone({ course, topic, i, onEnd }: { course: string; topic: Topic; i: number; onEnd: (same: number, of: number) => void }) {
  const ex: Exercise = topic.exercises![i], steps = solvable(topic, i), given = Math.max(1, Math.floor(steps.length / 2)), mine = steps.length - given;
  const [k, setK] = useState(given), [mineTxt, setTxt] = useState<Record<number, string>>({}), [open, setOpen] = useState(false), [res, setRes] = useState<Record<number, boolean>>({});
  function mark(ok: boolean) {
    const r = { ...res, [k]: ok }; setRes(r); setOpen(false); setK(k + 1);
    if (k + 1 < steps.length) return;
    const same = Object.values(r).filter(Boolean).length, bad = steps.findIndex((_, j) => r[j] === false);
    update(st => {
      const t = (st.topics[tkey(course, topic.id)] ||= { opened: Date.now() }); if ((t.ex ||= {})[String(i)] == null) t.ex[String(i)] = .5; t.exAt = Date.now();
      st.log.push({ at: Date.now(), course, kind: 'ex', topic: topic.id, ok: .5 });
      if (bad >= 0) st.mistakes.push({ at: Date.now(), course, topic: topic.id, text: plain(ex.q).slice(0, 200) + ` — went wrong at step ${bad + 1}: ${plain(steps[bad].t).slice(0, 100)}` });
    });
    onEnd(same, mine);
  }
  return <div className="half">
    <F s={ex.q} as="div" className="ex-q" />{ex.pre && <Html html={bodyHTML([ex.pre])} className="ex-pre body" />}
    {ex.walk?.terms?.length ? <dl className="walk-terms"><div className="walk-sub">Words you need</div>{ex.walk.terms.map(([t, d], j) => <div key={j}><dt><F s={t} /></dt><dd><F s={d} /></dd></div>)}</dl> : null}
    <ol>{steps.slice(0, Math.min(k + 1, steps.length)).map((st, j) => { const yours = j >= given, shown = j < k || open; return (
      <motion.li key={j} initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }} className={yours ? (res[j] === false ? 'no' : res[j] ? 'ok' : 'cur') : 'done'}>
        <div className="half-t"><b><F s={st.t} /></b><small>{yours ? 'You' : 'Done for you'}</small></div>
        {yours && <textarea rows={2} value={mineTxt[j] || ''} disabled={shown} onChange={e => setTxt({ ...mineTxt, [j]: e.target.value })} placeholder="Write this step here or on paper" aria-label={`Your step ${j + 1}`} />}
        {shown && <div className="half-b"><Body b={st.b} /></div>}
        {j === k && !open && <button className="btn primary sm" onClick={() => setOpen(true)}>Check this step</button>}
        {j === k && open && <div className="half-m"><span>Compare with yours:</span><button className="btn s-good" onClick={() => mark(true)}>Same</button><button className="btn s-miss" onClick={() => mark(false)}>Mine was different</button></div>}
      </motion.li>); })}</ol>
    {k >= steps.length && <div className="walk">{ex.walk?.check && <div className="walk-check"><b>Check your answer.</b> <F s={ex.walk.check} /></div>}{ex.walk?.trap && <div className="walk-trap"><b>Common trap.</b> <F s={ex.walk.trap} /></div>}
      <p style={{ margin: 0 }}>{Object.values(res).every(Boolean) ? 'All your steps matched. Now without help.' : 'Look at the red step once more before you go on.'}</p></div>}
  </div>;
}
