import { useState } from 'react';
import type { Course } from '../lib/types';
import { nextLesson, planSession } from '../lib/coach';
import { daysUntil, isPast, plain } from '../lib/learn';
import { getState, useAppState } from '../lib/store';
import { todayPlan } from '../lib/roadmap';
import { clearSaved } from '../lib/saved';
import { href } from '../lib/router';
import { AskRun } from '../components/Ask';
import { Pip } from '../components/Pip';
import { Drill } from './ExamCheck';

export function sessionCourse(courses: Course[]) { const s = getState(), up = courses.filter(c => !isPast(s, c)).sort((a, b) => a.exam.localeCompare(b.exam)), p = todayPlan(); return up.find(c => c.id === p?.course) || up[0]; }
/** About 15 minutes of old material, mixed across lessons, then the next class. */
export function SessionPage({ courses, id }: { courses: Course[]; id?: string }) {
  const c = courses.find(x => x.id === id) || sessionCourse(courses);
  if (!c) return <div className="page"><h1>No exams left</h1><a href="#/past">Open a past subject</a></div>;
  return <SessionRun key={c.id} c={c} courses={courses} />;
}
function SessionRun({ c, courses }: { c: Course; courses: Course[] }) {
  const s = useAppState(); const [n, setN] = useState(0);
  const [p, setP] = useState(() => { clearSaved(`drl:${c.id}:`); return planSession(getState(), c); }); const [ok, setOk] = useState(false), [r, setR] = useState([0, 0]);
  const parts = ([['Remember', p.qs.length], ['Solve', p.ex.length], ['Exam style', p.mcq.length]] as [string, number][]).filter(x => x[1]).map(x => x[0]); const [k, setK] = useState(0); const at = parts[k];
  const each = (x: boolean) => setR(([a, b]) => [a + +x, b + 1]); const next = nextLesson(s, c), d = daysUntil(c.exam);
  const go = () => { setK(k + 1); setOk(false); window.scrollTo({ top: 0 }); };
  return <div className="class session">
    <header className="class-top"><a className="btn ghost sm" href="#/">Leave</a><ol className="phases">{[...parts, 'Next class'].map((x, j) => <li key={x} className={j === k ? 'on' : j < k ? 'past' : ''}><span>{x}</span><i><b style={{ width: j < k ? '100%' : j === k ? '50%' : 0 }} /></i></li>)}</ol></header>
    <p className="class-name">{c.name}{d >= 0 && <> · exam {d === 0 ? 'today' : d === 1 ? 'tomorrow' : `in ${d} days`}</>}</p>
    <section className="cstep" key={k + ':' + n}>
      {at === 'Remember' && <><h1>What do you still know?</h1><AskRun qs={p.qs} course={c.id} topic="" onEnd={() => setOk(true)} onEach={each} /></>}
      {at === 'Solve' && <><h1>Solve on paper</h1><Drill course={c} refs={p.ex} onEnd={() => setOk(true)} /></>}
      {at === 'Exam style' && <><h1>Exam-style questions</h1><AskRun mcqs={p.mcq} course={c.id} topic="" onEnd={() => setOk(true)} onEach={each} /></>}
      {!at && <div className="cdone"><Pip mood={parts.length ? 'cheer' : 'hi'} size={92} /><h1>{parts.length ? 'Old material done' : 'Start with a class'}</h1>
        <p>{parts.length ? (r[1] > 0 ? `${r[0]} of ${r[1]} questions right. ` : '') + 'Now something new while you are warm.' : 'You have not opened a lesson in this course yet, so there is nothing to repeat.'}</p>
        <div className="row wrap">{next && <a className="btn primary" href={href(`/c/${c.id}/learn/${next.id}`)}>Start class: {next.id} · {plain(next.title)}</a>}{parts.length > 0 && <button className="btn" onClick={() => { clearSaved(`drl:${c.id}:`); setP(planSession(getState(), c)); setK(0); setN(n + 1); setOk(false); setR([0, 0]); }}>Another session</button>}<a className="btn ghost" href={href(`/c/${c.id}/check`)}>Exam check</a></div></div>}
    </section>
    {at ? <footer className="class-bar"><Pip mood={ok ? 'happy' : 'think'} say={ok ? 'Good. Next part.' : at === 'Solve' ? 'No notes. Open the solution only when you have written something.' : 'Mixed on purpose: the exam mixes too.'} /><div className="class-go"><button className={'btn ' + (ok ? 'primary' : 'ghost')} onClick={go}>{ok ? 'Continue' : 'Skip this part'}</button></div></footer>
      : <p className="muted small">Other course: {courses.filter(x => x !== c && !isPast(s, x)).map((x, j) => <span key={x.id}>{j > 0 && ', '}<a href={href('/session/' + x.id)}>{x.short}</a></span>)}</p>}
  </div>;
}
