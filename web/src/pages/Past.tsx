import type { Course } from '../lib/types';
import { courseStats, isPast } from '../lib/learn';
import { useAppState } from '../lib/store';
import { href } from '../lib/router';
import { Ring } from '../components/ui';
import { PastButton } from './CourseHome';

/** Courses whose exam is over. Nothing is locked or removed: each card opens the full course. */
export function PastPage({ courses }: { courses: Course[] }) {
  const s = useAppState();
  const past = courses.filter(c => isPast(s, c)).sort((a, b) => b.exam.localeCompare(a.exam));
  return (
    <div className="page">
      <header className="hero small"><h1>Past subjects</h1><p className="lead">A course moves here by itself once its exam is over. You can still open every lesson, video, flashcard and mock.</p></header>
      {!past.length && <p className="muted">No past subjects yet. To move one here early, use the button at the bottom of its course page.</p>}
      {past.map(c => { const st = courseStats(s, c); return (
        <section key={c.id} className={'panel hue-' + c.hue}>
          <h2><Ring value={st.pct} size={22} stroke={3} /><a href={href('/c/' + c.id)}>{c.name}</a>
            <small>Exam on {new Date(c.exam).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' })}, {st.started} of {st.total} lessons started</small></h2>
          <div className="past-links">
            <a className="btn sm" href={href('/c/' + c.id)}>{c.review ? 'Lessons and review video' : 'Lessons'}</a>
            <a className="btn sm" href={href(`/c/${c.id}/cards`)}>Flashcards</a>
            <a className="btn sm" href={href(`/c/${c.id}/practice`)}>Practice</a>
            <a className="btn sm" href={href(`/c/${c.id}/mocks`)}>Mock exams</a>
            <PastButton course={c} />
          </div>
        </section>); })}
    </div>
  );
}
