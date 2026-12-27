import { ReviewVideo } from '../components/ReviewVideo';
import { useMemo } from 'react';
import { motion } from 'motion/react';
import type { Course } from '../lib/types';
import { cardsFor, courseStats, daysUntil, dueCards, isPast, mastery, plain, tkey, MASTERY_NAMES } from '../lib/learn';
import { useAppState, isStatic, update } from '../lib/store';
import { href } from '../lib/router';
import { F, MasteryDots, Ring } from '../components/ui';

export function CourseTabs({ course, on }: { course: Course; on: string }) {
  const tabs: [string, string][] = [['', 'Lessons'], ['cards', 'Flashcards'], ['match', 'Nối từ'], ['practice', 'Practice'], ['mocks', 'Mock exams'], ['lab', 'Workbench']];
  if (course.topics.some(t => t.videos?.length || t.reel)) tabs.splice(1, 0, ['videos', 'Videos']);
  if (course.formats?.length) tabs.splice(1, 0, ['formats', 'Formats']);
  if (course.id === 'prog' && !isStatic()) tabs.splice(tabs.length - 1, 0, ['run', 'C runner']);
  return <nav className="ctabs" aria-label="Course sections">{tabs.map(([k, n]) => <a key={k} href={href(`/c/${course.id}${k ? '/' + k : ''}`)} className={on === k ? 'on' : ''} aria-current={on === k ? 'page' : undefined}>{n}{on === k && <motion.span layoutId="ctab-u" className="u" />}</a>)}</nav>;
}

export function CourseHeader({ course }: { course: Course }) {
  const s = useAppState(); const st = courseStats(s, course); const d = daysUntil(course.exam);
  return (
    <header className={'course-head hue-' + course.hue}>
      <div className="ch-l">
        <span className="mono">{course.mono}</span>
        <div><h1>{course.name}</h1>
          <p>{isPast(s, course) ? 'Exam done' : d > 0 ? `Exam in ${d} day${d > 1 ? 's' : ''}` : d === 0 ? 'Exam today' : 'Exam done'} · {new Date(course.exam).toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' })}, {course.time} · {course.len} min</p></div>
      </div>
      <div className="ch-r"><Ring value={st.pct} size={56} stroke={5} label={<b>{Math.round(st.pct * 100)}%</b>} /><small>{st.started}/{st.total} lessons started</small></div>
    </header>
  );
}

/** Move a course to Past subjects or bring it back. Nothing is deleted: lessons, cards and progress stay. */
export function PastButton({ course }: { course: Course }) {
  const s = useAppState(); const past = isPast(s, course);
  return <button className="btn sm ghost" onClick={() => update(x => { x.past = { ...x.past, [course.id]: !past }; })}>{past ? 'Bring back to current courses' : 'Move to past subjects'}</button>;
}

export function CourseHome({ course }: { course: Course }) {
  const s = useAppState();
  const due = useMemo(() => dueCards(s, course).length, [s, course]);
  const ms = useMemo(() => Object.fromEntries(course.topics.map(t => [t.id, mastery(s, course.id, t, cardsFor(course.id, t))])), [s, course]);
  const nextT = course.topics.find(t => !t.tutorial && ms[t.id] < 3 && (course.prereq[t.id] || []).every(p => (ms[p] ?? 3) >= 2)) || course.topics.find(t => ms[t.id] < 4);
  const last = s.last?.course === course.id ? course.topics.find(t => t.id === s.last!.topic) : undefined;
  const past = isPast(s, course);
  return (
    <div className="page">
      <CourseHeader course={course} />
      {past && <div className="past-bar"><p><b>Past subject.</b> Everything still works, and your progress is kept.</p><PastButton course={course} /></div>}
      <CourseTabs course={course} on="" />
      <div className="cta-row">
        {last && <a className="cta" href={href(`/c/${course.id}/t/${last.id}`)}><small>Continue</small><b>{last.id} · {plain(last.title)}</b></a>}
        {!past && nextT && nextT !== last && <a className="cta" href={href(`/c/${course.id}/t/${nextT.id}`)}><small>Next by the roadmap</small><b>{nextT.id} · {plain(nextT.title)}</b></a>}
        <a className={'cta' + (due ? ' due' : '')} href={href(`/c/${course.id}/cards`)}><small>Flashcards due</small><b>{due} card{due === 1 ? '' : 's'}</b></a>
      </div>
      {course.examNote && <F s={course.examNote} as="p" className="exam-note" />}
      {course.review && <ReviewVideo id={course.id} review={course.review} />}
      {course.intro && <F s={course.intro} as="p" className="intro" />}
      {course.parts.map((p, pi) => {
        const ts = course.topics.filter(t => t.part === p); if (!ts.length) return null;
        const avg = ts.reduce((a, t) => a + ms[t.id], 0) / ts.length;
        return (
          <motion.section key={p} className="module" initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: Math.min(pi * .04, .3) }}>
            <h2><span className="mod-n">{String.fromCharCode(65 + pi)}</span>{p}<span className="mod-m"><Ring value={avg / 5} size={22} stroke={3} /></span></h2>
            <ol className="tlist">{ts.map(t => {
              const st = s.topics[tkey(course.id, t.id)]; const n = t.exercises?.length || 0; const ex = st?.ex ? Object.keys(st.ex).length : 0;
              return <li key={t.id}><a href={href(`/c/${course.id}/t/${t.id}`)} className={'trow m' + ms[t.id]}>
                <span className="tid">{course.mustStudy?.includes(t.id) && <span className="star" title="Must study to pass" aria-label="Must study to pass">★</span>}{t.id}</span><F s={t.title} className="tt" />
                <span className="tmeta">{course.examTopics?.[t.id] && <span className="xt" title="On the lecturer's exam topic list">Exam topic {course.examTopics[t.id]}</span>}{t.tutorial ? <span className="exc">Read first</span> : <>{n > 0 && <span className="exc">{ex}/{n} ex</span>}<MasteryDots m={ms[t.id]} /></>}</span>
              </a></li>;
            })}</ol>
          </motion.section>);
      })}
      {course.mustStudy?.length ? <p className="legend"><span className="star">★</span> Must study to pass{course.mustWhy ? ': ' + course.mustWhy : ''}</p> : null}<p className="legend">Mastery: {MASTERY_NAMES.map((n, i) => <span key={i}><MasteryDots m={i} /> {i} {n}</span>)}</p>
      {!past && <p><PastButton course={course} /></p>}
    </div>
  );
}
