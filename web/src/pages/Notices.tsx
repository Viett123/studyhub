import { useEffect, useState } from 'react';
import type { Course } from '../lib/types';
import { href } from '../lib/router';
import { daysUntil } from '../lib/learn';

export interface Notice { id: string; course: string; date: string; from: string; title: string; facts: string[]; advice?: string }

const SEEN_KEY = 'hub2-notices-seen';
let cache: Promise<Notice[]> | null = null;
export const loadNotices = (): Promise<Notice[]> => (cache ||= fetch('content/notices.json').then(r => (r.ok ? r.json() : [])).catch(() => [] as Notice[]));
const readSeen = (): string[] => { try { return JSON.parse(localStorage.getItem(SEEN_KEY) || '[]'); } catch { return []; } };

/** Number of notices you haven't opened the Notices page since. */
export function useUnreadNotices(route: string) {
  const [n, setN] = useState(0);
  useEffect(() => { loadNotices().then(list => { const seen = readSeen(); setN(list.filter(x => !seen.includes(x.id)).length); }); }, [route]);
  return n;
}

export function NoticesPage({ courses }: { courses: Course[] }) {
  const [list, setList] = useState<Notice[] | null>(null);
  const [fresh, setFresh] = useState<string[]>([]);
  useEffect(() => {
    loadNotices().then(l => {
      const seen = readSeen(); setFresh(l.filter(x => !seen.includes(x.id)).map(x => x.id));
      try { localStorage.setItem(SEEN_KEY, JSON.stringify(l.map(x => x.id))); } catch { /* private mode */ }
      setList([...l].sort((a, b) => b.date.localeCompare(a.date)));
    });
  }, []);
  const byId = Object.fromEntries(courses.map(c => [c.id, c]));
  return (
    <div className="page notices">
      <header className="page-h"><h1>Notices</h1>
        <p className="lead">What the lecturers have announced about the exams, and what it means for your revision.</p></header>
      {!list ? <div className="loading"><span /><span /><span /></div> : !list.length ? <p>No notices yet.</p> :
        <div className="nt-list">{list.map(n => {
          const c = byId[n.course]; const d = c ? daysUntil(c.exam) : null;
          return (
            <article key={n.id} className={'nt' + (c ? ' hue-' + c.hue : '') + (fresh.includes(n.id) ? ' new' : '')}>
              <div className="nt-top">
                {c && <a className="nt-course" href={href('/c/' + c.id)}><span className="mono">{c.mono}</span>{c.name}</a>}
                {fresh.includes(n.id) && <span className="nt-new">New</span>}
                <span className="nt-meta">{n.from} · {new Date(n.date + 'T00:00').toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' })}</span>
              </div>
              <h2>{n.title}</h2>
              {c && <p className="nt-when">Exam {new Date(c.exam + 'T00:00').toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' })} at {c.time}{d !== null && d >= 0 ? ` · in ${d} day${d === 1 ? '' : 's'}` : ''}</p>}
              <ul>{n.facts.map((f, i) => <li key={i}>{f}</li>)}</ul>
              {n.advice && <p className="nt-advice"><b>What this means for you:</b> {n.advice}</p>}
            </article>);
        })}</div>}
    </div>
  );
}
