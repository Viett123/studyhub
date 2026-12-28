import { useMemo, useState } from 'react';
import type { Course } from '../lib/types';
import { allExercises, drillQueue, mcqStatus, sureButWrong, type Ref, type Status } from '../lib/coach';
import { plain } from '../lib/learn';
import { getState, useAppState } from '../lib/store';
import { clearSaved } from '../lib/saved';
import { href } from '../lib/router';
import { Exercise, levelOf } from '../components/Exercise';
import { AskRun } from '../components/Ask';
import { F } from '../components/ui';
import { CourseHeader, CourseTabs } from './CourseHome';

const NAME: Record<Status, string> = { alone: 'Solved alone', help: 'With help', miss: 'Missed', none: 'Never tried' };
const KS: Status[] = ['alone', 'help', 'miss', 'none'];

/** Drill: one exercise at a time from a queue, on a clean sheet. */
export function Drill({ course, refs, onExit, onEnd }: { course: Course; refs: Ref[]; onExit?: () => void; onEnd?: () => void }) {
  const [k, setK] = useState(0), [res, setRes] = useState<Record<number, boolean>>({}); const r = refs[k]; if (!r) return null; const last = k + 1 >= refs.length;
  return <div className="drill"><div className="deck-head"><span className="deck-count">Exercise {k + 1} of {refs.length} · {Object.values(res).filter(Boolean).length} solved alone</span>{onExit && <button className="btn ghost sm" onClick={onExit}>Stop</button>}</div>
    <a className="ex-from" href={href(`/c/${course.id}/t/${r.t.id}`)}>{r.t.id} · {plain(r.t.title)}</a>
    <Exercise key={r.t.id + r.i} slot="drl" ex={r.t.exercises![r.i]} i={r.i} course={course.id} topic={r.t.id} level={levelOf(r.t.exercises![r.i])} onGrade={(_, a) => { setRes(x => ({ ...x, [k]: a })); if (last) onEnd?.(); }} />
    <div className="row">{!last ? <button className={'btn' + (k in res ? ' primary' : ' ghost')} onClick={() => setK(k + 1)}>{k in res ? 'Next exercise' : 'Skip'}</button> : onExit && k in res && <button className="btn primary" onClick={onExit}>Done</button>}</div></div>;
}

/** Is everything covered? Every exercise the course has, and whether you have solved it without help. */
export function ExamCheckPage({ course }: { course: Course }) {
  const s = useAppState(); const [run, setRun] = useState<Ref[] | null>(null), [ask, setAsk] = useState(false), [asked, setAsked] = useState(false);
  const all = useMemo(() => allExercises(s, course), [s, course]); const n = (k: Status) => all.filter(r => r.st === k).length;
  const sure = sureButWrong(s, course.id), mq = useMemo(() => { const c = { none: 0, shaky: 0, right: 0 }; course.mcq.forEach(q => c[mcqStatus(s, course.id, q)]++); return c; }, [s, course]);
  const redo = useMemo(() => ask ? course.mcq.filter(q => sureButWrong(getState(), course.id).some(x => x.id === 'm:' + q.id)).slice(0, 10) : [], [ask, course]);
  const start = (refs: Ref[]) => { clearSaved(`drl:${course.id}:`); setRun(refs.slice(0, 10)); window.scrollTo({ top: 0 }); };
  const star = all.filter(r => r.star), gap = star.filter(r => r.st === 'none').length;
  if (run) return <div className="page"><CourseHeader course={course} /><CourseTabs course={course} on="check" /><Drill course={course} refs={run} onExit={() => setRun(null)} /></div>;
  if (ask && redo.length) return <div className="page"><CourseHeader course={course} /><CourseTabs course={course} on="check" /><AskRun mcqs={redo} course={course.id} topic="" onEnd={() => setAsked(true)} />{asked && <button className="btn primary" onClick={() => { setAsk(false); setAsked(false); }}>Back</button>}</div>;
  return <div className="page"><CourseHeader course={course} /><CourseTabs course={course} on="check" />
    <section className="panel xc">
      <h2>{n('alone')} of {all.length} exercises solved alone</h2>
      <div className="xc-bar" role="img" aria-label={KS.map(k => `${NAME[k]}: ${n(k)}`).join(', ')}>{KS.map(k => n(k) > 0 && <span key={k} className={'x-' + k} style={{ flex: n(k) }} />)}</div>
      <ul className="xc-key">{KS.map(k => <li key={k}><i className={'x-' + k} /><b>{n(k)}</b> {NAME[k]}</li>)}</ul>
      {gap > 0 && <p className="xc-warn"><b>{gap} exercise{gap > 1 ? 's' : ''} in must-study lessons {gap > 1 ? 'have' : 'has'} never been tried.</b> An exam question you have never practised is the most expensive kind.</p>}
      <div className="row wrap"><button className="btn primary" disabled={n('alone') === all.length} onClick={() => start(drillQueue(getState(), course))}>Practise the next 10</button>
        {n('miss') + n('help') > 0 && <button className="btn" onClick={() => start(drillQueue(getState(), course).filter(r => r.st !== 'none'))}>Only missed or helped</button>}</div>
    </section>
    {course.mcq.length > 0 && <section className="panel"><h2>Multiple choice <small>{course.mcq.length} questions</small></h2><p>{mq.right} solid, {mq.shaky} shaky, {mq.none} never tried.</p><a className="btn" href={href(`/c/${course.id}/practice`)}>Open the question bank</a></section>}
    {sure.length > 0 && <section className="panel"><h2>You were sure, but wrong <small>fix these first</small></h2><ul className="surel">{sure.slice(0, 12).map(x => <li key={x.id}><a href={href(`/c/${course.id}/t/${x.topic}`)}>{x.topic}</a><div><p>{x.q}</p><p className="muted">{x.a}</p></div></li>)}</ul>{sure.some(x => x.id.startsWith('m:')) && <button className="btn" onClick={() => setAsk(true)}>Ask me the multiple-choice ones again</button>}</section>}
    <section className="panel"><h2>Every exercise</h2><p className="muted small">One square per exercise. Click one to do it now.</p>
      <div className="xc-list">{course.topics.filter(t => t.exercises?.length).map(t => <div key={t.id} className="xc-row"><a href={href(`/c/${course.id}/t/${t.id}`)}><span className="tid">{course.mustStudy?.includes(t.id) && <span className="star">★</span>}{t.id}</span><F s={t.title} /></a>
        <span className="xc-sq">{all.filter(r => r.t === t).map(r => <button key={r.i} className={'x-' + r.st} title={`Exercise ${r.i + 1}: ${NAME[r.st]}`} aria-label={`${t.id} exercise ${r.i + 1}, ${NAME[r.st]}`} onClick={() => start([r])}>{r.i + 1}</button>)}</span></div>)}</div></section>
  </div>;
}
