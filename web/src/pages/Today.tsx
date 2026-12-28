import { Backup } from '../components/Backup';
import { useMemo } from 'react';
import { motion } from 'motion/react';
import type { Course } from '../lib/types';
import { cardsFor, courseStats, daysUntil, dueCards, isPast, mastery, plain, today, DAY, MASTERY_NAMES } from '../lib/learn';
import { useAppState } from '../lib/store';
import { ROADMAP, isoToday, todayPlan } from '../lib/roadmap';
import { allExercises, nextLesson } from '../lib/coach';
import { href } from '../lib/router';
import { F, MasteryDots, Ring } from '../components/ui';
import { PathToOvaltine } from '../ovaltine/PathToOvaltine';

export function Today({ courses }: { courses: Course[] }) {
  const s = useAppState();
  const plan = todayPlan(); const iso = isoToday();
  const byId = Object.fromEntries(courses.map(c => [c.id, c]));
  const upcoming = courses.filter(c => !isPast(s, c)).sort((a, b) => a.exam.localeCompare(b.exam));
  const nPast = courses.length - upcoming.length;
  const nextExam = upcoming[0];
  const start = upcoming.find(c => c.id === plan?.course) || nextExam, cls = start && nextLesson(s, start), xs = start ? allExercises(s, start) : [];
  const due = useMemo(() => courses.filter(c => !isPast(s, c)).map(c => ({ c, n: dueCards(s, c).length })), [s, courses]);
  const weak = useMemo(() => {
    const c = plan ? byId[plan.course] : nextExam; if (!c) return [];
    return c.topics.map(t => ({ t, m: mastery(s, c.id, t, cardsFor(c.id, t)) })).filter(x => x.m > 0 && x.m < 3).slice(0, 5).map(x => ({ ...x, c }));
  }, [s, courses, plan]);
  const lastC = s.last ? byId[s.last.course] : undefined;
  const last = lastC && !isPast(s, lastC) ? lastC.topics.find(t => t.id === s.last!.topic) : undefined;
  const week = useMemo(() => { const out: number[] = []; for (let i = 6; i >= 0; i--) { const d0 = today() - i * DAY; out.push(s.log.filter(x => x.at >= d0 && x.at < d0 + DAY).length); } return out; }, [s.log]);
  const maxW = Math.max(10, ...week);
  const hour = new Date().getHours();
  const hello = hour < 11 ? 'Good morning' : hour < 18 ? 'Good afternoon' : 'Good evening';
  const recent = s.mistakes.filter(m => byId[m.course] && !isPast(s, byId[m.course])).slice(-5).reverse();

  return (
    <div className="page today">
      <motion.header className="hero" initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: .4 }}>
        <p className="date">{new Date().toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' })}</p>
        <h1>{hello}.</h1>
        {plan ? <p className="lead">{plan.exam && <><b className="examtag">{byId[plan.exam]?.name} exam {byId[plan.exam] && isPast(s, byId[plan.exam]) ? 'done' : 'today'}</b> </>}Today's main block is <a href={href('/c/' + plan.course)}><b>{byId[plan.course]?.name}</b></a>: {plan.main}.</p>
          : nextExam ? <p className="lead">Next exam: <a href={href('/c/' + nextExam.id)}><b>{nextExam.name}</b></a>, {daysUntil(nextExam.exam) > 1 ? `in ${daysUntil(nextExam.exam)} days` : daysUntil(nextExam.exam) === 1 ? 'tomorrow' : 'today'}. Repeat something old, then take the next class.</p>
          : <p className="lead">All exams are behind you.</p>}
      </motion.header>

      <section className="exams" aria-label="Exam countdown">
        {upcoming.map((c, i) => { const d = daysUntil(c.exam); const st = courseStats(s, c); return (
          <motion.a key={c.id} href={href('/c/' + c.id)} className={'exam hue-' + c.hue + (c === nextExam ? ' next' : '') + (d < 0 ? ' past' : '')}
            initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: .05 * i }}>
            <span className="mono">{c.mono}</span><span className="en">{c.short}</span>
            <span className="ed">{d > 1 ? <><b>{d}</b> days</> : d === 1 ? <><b>1</b> day</> : d === 0 ? <b>Today</b> : 'Done'}</span>
            <Ring value={st.pct} size={22} stroke={3} />
          </motion.a>); })}
      </section>
      {nPast > 0 && <p className="past-link"><a href="#/past">Past subjects ({nPast})</a></p>}

      {start && <section className="startrow" aria-label="Start studying">
        <a className="cta main" href={href('/session/' + start.id)}><small>Study session · about 15 min</small><b>Repeat old {start.short}, mixed</b></a>
        {cls && <a className="cta" href={href(`/c/${start.id}/learn/${cls.id}`)}><small>Next class</small><b>{cls.id} · {plain(cls.title)}</b></a>}
        <a className="cta" href={href(`/c/${start.id}/check`)}><small>Exam check</small><b>{xs.filter(r => r.st === 'alone').length} of {xs.length} exercises solved alone</b></a>
      </section>}

      <PathToOvaltine />

      <div className="today-grid">
        <section className="panel plan">
          <h2>Today's plan</h2>
          {plan ? <ol className="todo">
            {last && <li><a href={href(`/c/${s.last!.course}/t/${last.id}`)}><b>Continue</b> {last.id} · {plain(last.title)}</a></li>}
            <li><a href={href('/c/' + plan.course)}><b>Main block</b> {plan.main}</a></li>
            {plan.side && <li><span><b>Then</b> {plan.side}</span></li>}
            {plan.check && <li><span><b>Check before bed</b> {plan.check}</span></li>}
            {due.filter(x => x.n).map(x => <li key={x.c.id}><a href={href(`/c/${x.c.id}/cards`)}><b>Flashcards</b> {x.n} due in {x.c.short}</a></li>)}
          </ol> : upcoming.length ? <ol className="todo">{upcoming.slice(0, 4).map(c => { const t = nextLesson(s, c); return t && <li key={c.id}><a href={href(`/c/${c.id}/learn/${t.id}`)}><b>{c.short}</b> {t.id} · {plain(t.title)}</a></li>; })}
            {due.filter(x => x.n).map(x => <li key={x.c.id}><a href={href(`/c/${x.c.id}/cards`)}><b>Flashcards</b> {x.n} due in {x.c.short}</a></li>)}</ol> : <p>No plan left.</p>}
          {plan && <details className="road"><summary>Full roadmap to 7 Jan</summary>
            <table><tbody>{ROADMAP.map(d => <tr key={d.date} className={d.date === iso ? 'now' : d.date < iso ? 'past' : ''}>
              <td>{new Date(d.date).toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' })}</td>
              <td>{d.exam && <b className="examtag">{byId[d.exam]?.short} exam</b>} <span className={'dot hue-' + byId[d.course]?.hue} /> {d.main}{d.side && <><br /><small className="muted">Then {d.side}</small></>}</td></tr>)}</tbody></table>
          </details>}
        </section>

        <section className="panel">
          <h2>This week <a className="h-link" href="#/calendar">Open calendar →</a></h2>
          <p className="muted small">Focused today: <b>{(s.focus || []).filter(f => f.at >= today()).reduce((a, f) => a + f.min, 0)} min</b> · this week {(s.focus || []).filter(f => f.at >= today() - 6 * DAY).reduce((a, f) => a + f.min, 0)} min (start the timer from the clock at the top)</p>
          <div className="spark" aria-label="Study actions per day, last 7 days">{week.map((n, i) => <span key={i} title={`${n} actions`}><i style={{ height: `${Math.max(4, 100 * n / maxW)}%` }} /><small>{new Date(today() - (6 - i) * DAY).toLocaleDateString('en-GB', { weekday: 'narrow' })}</small></span>)}</div>
          {weak.length > 0 && <><h3>Lessons to strengthen</h3><ul className="weak">{weak.map(x => <li key={x.t.id}><a href={href(`/c/${x.c.id}/t/${x.t.id}`)}><span>{x.t.id} · {plain(x.t.title)}</span><MasteryDots m={x.m} /></a></li>)}</ul></>}
          {recent.length > 0 && <><h3>Recent mistakes</h3><ul className="mlog">{recent.map((m, i) => <li key={i}><a href={href(`/c/${m.course}/t/${m.topic}`)}>{byId[m.course]?.short} {m.topic}</a> <F s={m.text} /></li>)}</ul></>}
          {!weak.length && !recent.length && <p className="muted">Open a lesson and try its knowledge check; weak spots and mistakes will show up here.</p>}
        </section>
      </div>
    </div>
  );
}

export function ProgressPage({ courses }: { courses: Course[] }) {
  const s = useAppState();
  return (
    <div className="page">
      <header className="hero small"><h1>Progress report</h1><p className="lead">Mastery per lesson, 0 to 5. Exam target: 4 everywhere, 5 on high-weight lessons.</p></header>
      <Backup />
      {courses.slice().sort((a, b) => Number(isPast(s, a)) - Number(isPast(s, b)) || a.exam.localeCompare(b.exam)).map(c => { const st = courseStats(s, c); const counts = [0, 0, 0, 0, 0, 0]; c.topics.forEach(t => counts[mastery(s, c.id, t, cardsFor(c.id, t))]++);
        const mk = s.mocks.filter(x => x.course === c.id); return (
        <section key={c.id} className="panel prog">
          <h2><a href={href('/c/' + c.id)}>{c.name}</a><small>{Math.round(st.pct * 100)}% · {isPast(s, c) ? 'past subject' : 'exam ' + c.exam}</small></h2>
          <div className="stack">{counts.map((n, i) => n ? <span key={i} className={'seg m' + i} style={{ flex: n }} title={`${n} lessons at ${i} (${MASTERY_NAMES[i]})`}>{n}</span> : null)}</div>
          <div className="heat">{c.topics.map(t => { const m = mastery(s, c.id, t, cardsFor(c.id, t)); return <a key={t.id} href={href(`/c/${c.id}/t/${t.id}`)} className={'hc m' + m} title={`${t.id} ${plain(t.title)}: ${m}/5`}>{t.id}</a>; })}</div>
          {mk.length > 0 && <p className="muted small">Mocks: {mk.map(x => `${x.score}/${x.max}`).join(', ')}</p>}
        </section>); })}
    </div>
  );
}
