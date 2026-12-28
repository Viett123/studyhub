import { FormatsPage } from './components/Formats';
import { lazy, Suspense, useEffect, useMemo, useRef, useState, type MouseEvent as Click } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import type { Course } from './lib/types';
import { courseIndex, loadCourse, loadState, useAppState, isLoaded } from './lib/store';
import { useRoute, href, go } from './lib/router';
import { PastPage } from './pages/Past';
import { cardsFor, daysUntil, mastery, plain, courseStats, dueCards, isPast } from './lib/learn';
import { Today, ProgressPage } from './pages/Today';
import { CourseHome } from './pages/CourseHome';
import { Lesson } from './pages/Lesson';
import { CardsPage, MatchPage, PracticePage, MocksPage, LabPage, RunPage } from './pages/Study';
import { ClassPage } from './pages/Class';
import { ExamCheckPage } from './pages/ExamCheck';
import { SessionPage } from './pages/Session';
import { VideosPage } from './components/MicroVideos';
import { setMathCourse } from './lib/mathtext';
import { TimerClock } from './components/Timer';
import { CalendarPage } from './pages/Calendar';
import { NoticesPage, useUnreadNotices } from './pages/Notices';
import { PALETTES, DARK } from './lib/palettes';
import { MasteryDots, Ring, Kbd } from './components/ui';
import { UpdateToast, WhatsNew } from './components/UpdateToast';

const Ovaltine = lazy(() => import('./ovaltine/Ovaltine')); // loaded only when opened: it brings its own maths input

function setTheme(k: string) {
  const D = document.documentElement; if (k === 'auto') D.removeAttribute('data-reading'); else D.setAttribute('data-reading', k);
  D.setAttribute('data-mode', (k === 'auto' ? matchMedia('(prefers-color-scheme: dark)').matches : DARK.has(k)) ? 'dark' : 'light');
  try { localStorage.setItem('guide-theme', JSON.stringify(k)); } catch { }
}

/** A click anywhere in the sidebar brings out the cat (mouse or pen only, and not if the system asks for less motion). */
const callCat = (e: Click<HTMLElement>) => {
  if (!e.detail || !matchMedia('(hover: hover) and (pointer: fine)').matches || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const side = e.currentTarget, x = e.clientX, y = e.clientY; import('./lib/sidecat').then(m => m.call(side, x, y)).catch(() => { });
};

export default function App() {
  const route = useRoute();
  const s = useAppState();
  const [courses, setCourses] = useState<Course[] | null>(null);
  const [search, setSearch] = useState(false);
  const [side, setSide] = useState(false);
  const [collapsed, setCollapsed] = useState(() => { try { return localStorage.getItem('hub2-side') === 'closed'; } catch { return false; } });
  const toggleSide = () => { if (matchMedia('(max-width: 820px)').matches) setSide(x => !x); else setCollapsed(c => { try { localStorage.setItem('hub2-side', c ? 'open' : 'closed'); } catch { } return !c; }); };
  useEffect(() => { loadState(); courseIndex().then((ix: { id: string }[]) => Promise.all(ix.map(c => loadCourse(c.id)))).then(setCourses); }, []);
  useEffect(() => {
    const k = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); setSearch(x => !x); }
      else if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'b') { e.preventDefault(); toggleSide(); }
      else if (e.key === 'Escape') { setSearch(false); }
    };
    addEventListener('keydown', k); return () => removeEventListener('keydown', k);
  }, []);
  useEffect(() => { setSide(false); }, [route.join('/')]);

  const [r0, cid, r2, tid] = route;
  const unread = useUnreadNotices(route.join('/'));
  const course = r0 === 'c' ? courses?.find(c => c.id === cid) : undefined;
  const byExam = (courses || []).slice().sort((a, b) => a.exam.localeCompare(b.exam));
  const current = byExam.filter(c => !isPast(s, c)), past = byExam.filter(c => isPast(s, c));
  const topic = course && (r2 === 't' || r2 === 'learn') ? course.topics.find(t => t.id === tid) : undefined;

  setMathCourse(r0 === 'c' ? cid : undefined);
  let page: React.ReactNode = <div className="loading"><span /><span /><span /></div>;
  if (courses && isLoaded()) {
    if (!r0) page = <Today courses={courses} />;
    else if (r0 === 'progress') page = <ProgressPage courses={courses} />;
    else if (r0 === 'calendar') page = <CalendarPage courses={courses} />;
    else if (r0 === 'past') page = <PastPage courses={courses} />;
    else if (r0 === 'session') page = <SessionPage courses={courses} id={cid} />;
    else if (r0 === 'notices') page = <NoticesPage courses={courses} />;
    else if (r0 === 'ovaltine') page = <Suspense fallback={page}><Ovaltine route={route} courses={courses} /></Suspense>;
    else if (r0 === 'c' && course) {
      if (!r2) page = <CourseHome course={course} />;
      else if (r2 === 't' && topic) page = <Lesson course={course} topic={topic} />;
      else if (r2 === 'learn' && course.topics.some(t => t.id === tid && !t.tutorial)) page = <ClassPage key={cid + tid!} course={course} topic={course.topics.find(t => t.id === tid)!} />;
      else if (r2 === 'check') page = <ExamCheckPage course={course} />;
      else if (r2 === 'videos') page = <VideosPage course={course} vid={tid} />;
      else if (r2 === 'cards') page = <CardsPage course={course} />;
      else if (r2 === 'match') page = <MatchPage course={course} />;
      else if (r2 === 'practice') page = <PracticePage course={course} />;
      else if (r2 === 'formats' && course.formats) page = <FormatsPage course={course} id={tid} />;
      else if (r2 === 'mocks') page = <MocksPage course={course} />;
      else if (r2 === 'lab') page = <LabPage course={course} />;
      else if (r2 === 'run') page = <RunPage course={course} />;
      else page = <div className="page"><h1>Not found</h1></div>;
    } else page = <div className="page"><h1>Not found</h1><a href="#/">Back to today</a></div>;
  }

  return (
    <div className={'app' + (side ? ' side-open' : '') + (collapsed ? ' side-collapsed' : '')}>
      <aside className="side" aria-label="Courses" onClick={callCat}>
        {side && <button className="side-close" onClick={() => setSide(false)} aria-label="Close sidebar">✕</button>}
        <a className="brand" href="#/"><svg viewBox="0 0 32 32" width="26" height="26" aria-hidden><rect width="32" height="32" rx="8" className="b-bg" /><path d="M9 11h14M9 16h10M9 21h12" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" className="b-ln" /></svg><span>Study Hub</span></a>
        <nav className="snav">
          <a href="#/" className={!r0 ? 'on' : ''}><span className="ic">◎</span>Today</a>
          <a href="#/session" className={r0 === 'session' ? 'on' : ''}><span className="ic">▷</span>Study session</a>
          <a href="#/calendar" className={r0 === 'calendar' ? 'on' : ''}><span className="ic">▤</span>Calendar</a>
          <a href="#/progress" className={r0 === 'progress' ? 'on' : ''}><span className="ic">▦</span>Progress</a>
          <a href="#/notices" className={r0 === 'notices' ? 'on' : ''}><span className="ic">!</span>Notices{unread > 0 && <span className="nt-badge" aria-label={unread + ' new'}>{unread}</span>}</a>
        </nav>
        <div className="side-h">Courses</div>
        <ul className="clist">
          {current.map(c => {
            const on = c.id === course?.id; const d = daysUntil(c.exam); const st = courseStats(s, c); const due = dueCards(s, c).length;
            return <li key={c.id} className={on ? 'on' : ''}>
              <a href={href('/c/' + c.id)} className={'cl hue-' + c.hue}><span className="mono">{c.mono}</span><span className="cn">{c.short}</span>
                {due > 0 && <span className="due" title={`${due} flashcards due`}>{due}</span>}
                <span className={'cd' + (d >= 0 && d <= 3 ? ' soon' : '')}>{d > 0 ? d + 'd' : d === 0 ? 'today' : '✓'}</span></a>
              {on && <ModuleTree course={c} tid={topic?.id} />}
              {!on && <span className="cbar"><i style={{ width: st.pct * 100 + '%' }} /></span>}
            </li>;
          })}
          {courses && !current.length && <li className="none-left">No exams left.</li>}
        </ul>
        <div className="side-h"><a href="#/ovaltine" className={r0 === 'ovaltine' && !cid ? 'on' : ''}>Ovaltine</a></div>
        <ul className="clist">{([['algebra', 'Σ', 'Algebra', 'violet'], ['calc', '∫', 'Calculus', 'teal']] as const).map(([id, mono, n, hue]) => <li key={id} className={r0 === 'ovaltine' && cid === id ? 'on' : ''}>
          <a href={href('/ovaltine/' + id)} className={'cl hue-' + hue}><span className="mono">{mono}</span><span className="cn">{n} practice</span></a></li>)}</ul>
        {past.length > 0 && <>
          <div className="side-h"><a href="#/past" className={r0 === 'past' ? 'on' : ''}>Past subjects</a></div>
          <ul className="clist past">{past.map(c => <li key={c.id} className={c.id === course?.id ? 'on' : ''}>
            <a href={href('/c/' + c.id)} className={'cl hue-' + c.hue}><span className="mono">{c.mono}</span><span className="cn">{c.short}</span></a>
            {c.id === course?.id && <ModuleTree course={c} tid={topic?.id} />}
          </li>)}</ul>
        </>}
        <ThemePicker />
        <Version />
      </aside>
      {side && <div className="side-scrim" onClick={() => setSide(false)} />}
      <div className="main">
        <header className="topbar">
          <button className="icon menu" onClick={toggleSide} aria-label={collapsed ? 'Open sidebar' : 'Close sidebar'} aria-expanded={!collapsed} title="Show or hide the sidebar (Ctrl+B)"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden><rect x="2.5" y="3.5" width="15" height="13" rx="2.5" fill="none" stroke="currentColor" strokeWidth="1.5" /><path d="M7.5 3.5v13" stroke="currentColor" strokeWidth="1.5" />{!collapsed && <path d="M4.5 7h1.5M4.5 10h1.5M4.5 13h1.5" stroke="currentColor" strokeWidth="1.3" strokeLinecap="round" />}</svg></button>
          <button className="searchbtn" onClick={() => setSearch(true)}><span>Search lessons</span><Kbd>Ctrl K</Kbd></button>
          <TimerClock course={course?.id ?? (r0 === 'ovaltine' ? cid : undefined)} />
        </header>
        <motion.main key={route.slice(0, r2 === 'videos' || r2 === 'formats' ? 3 : 4).join('/')} initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: .2 }}>{page}</motion.main>
      </div>
      {search && courses && <Search courses={[...current, ...past]} onClose={() => setSearch(false)} />}
      <UpdateToast />
      <WhatsNew />
    </div>
  );
}

function ModuleTree({ course, tid }: { course: Course; tid?: string }) {
  const s = useAppState();
  const cur = course.topics.find(t => t.id === tid)?.part;
  const [open, setOpen] = useState<string | undefined>(cur);
  useEffect(() => { if (cur) setOpen(cur); }, [cur]);
  const ref = useRef<HTMLUListElement>(null);
  useEffect(() => { ref.current?.querySelector('.on')?.scrollIntoView({ block: 'nearest' }); }, [tid]);
  return <ul className="mtree" ref={ref}>{course.parts.filter(p => course.topics.some(t => t.part === p)).map((p, i) => (
    <li key={p} className={open === p ? 'open' : ''}>
      <button className="mt-h" onClick={() => setOpen(open === p ? undefined : p)} aria-expanded={open === p}><span className="mod-n">{String.fromCharCode(65 + i)}</span>{p}</button>
      {open === p && <ul>{course.topics.filter(t => t.part === p).map(t => <li key={t.id}><a href={href(`/c/${course.id}/t/${t.id}`)} className={t.id === tid ? 'on' : ''}>
        <span className="tid">{t.id}</span><span className="tt">{plain(t.title)}</span>{t.tutorial ? <span /> : <MasteryDots m={mastery(s, course.id, t, cardsFor(course.id, t))} />}</a></li>)}</ul>}
    </li>))}</ul>;
}

function ThemePicker() {
  const [cur, setCur] = useState(() => { try { return JSON.parse(localStorage.getItem('guide-theme') || '"auto"') || 'auto'; } catch { return 'auto'; } });
  const [open, setOpen] = useState(false); const ref = useRef<HTMLDivElement>(null);
  useEffect(() => { const f = (e: MouseEvent) => { if (open && ref.current && !ref.current.contains(e.target as Node)) setOpen(false); }; addEventListener('mousedown', f); return () => removeEventListener('mousedown', f); }, [open]);
  const p = PALETTES.find(x => x.k === cur);
  const pick = (k: string) => { setTheme(k); setCur(k); };
  const Sw = ({ sw }: { sw: string[] }) => <span className="pal-sw" aria-hidden><i style={{ background: sw[0] }} /><i style={{ background: sw[1] }} /><i style={{ background: sw[2] }} /></span>;
  return <div className="palbox" ref={ref}>
    <button className="pal-btn" onClick={() => setOpen(o => !o)} aria-expanded={open}>{p ? <Sw sw={p.sw} /> : <span className="pal-auto" />}<span>{p ? p.n : 'Auto (system)'}</span><span className="muted">▴</span></button>
    <AnimatePresence>{open && <motion.div className="pal-pop" role="radiogroup" aria-label="Colour palette" initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: 6 }} transition={{ duration: .15 }}>
      <button role="radio" aria-checked={cur === 'auto'} className={'pal-opt' + (cur === 'auto' ? ' on' : '')} onClick={() => pick('auto')}><span className="pal-auto" />Auto (follows system)</button>
      {(['light', 'dark'] as const).map(m => <div key={m}><div className="pal-h">{m === 'light' ? 'Light' : 'Dark'}</div>
        {PALETTES.filter(x => x.mode === m).map(x => <button key={x.k} role="radio" aria-checked={cur === x.k} className={'pal-opt' + (cur === x.k ? ' on' : '')} onClick={() => pick(x.k)}><Sw sw={x.sw} />{x.n}</button>)}</div>)}
      <p className="pal-note">Every palette: neutral canvas, one-step surfaces, a single accent; text contrast ≥ 4.5:1.</p>
    </motion.div>}</AnimatePresence>
  </div>;
}

function Search({ courses, onClose }: { courses: Course[]; onClose: () => void }) {
  const [q, setQ] = useState(''); const [i, setI] = useState(0);
  const all = useMemo(() => courses.flatMap(c => c.topics.map(t => ({ c, hay: (t.id + ' ' + plain(t.title) + ' ' + plain(t.nutshell || '') + ' ' + t.part).toLowerCase(), to: `/c/${c.id}/t/${t.id}`, name: plain(t.title), id: t.id, part: t.part })).concat((c.formats || []).map(f => ({ c, hay: ('format ' + plain(f.n) + ' ' + plain(f.see) + ' ' + f.p).toLowerCase(), to: `/c/${c.id}/formats/${f.id}`, name: plain(f.n), id: 'Format', part: f.p })))), [courses]);
  const res = useMemo(() => { const w = q.toLowerCase().split(/\s+/).filter(Boolean); if (!w.length) return []; return all.filter(x => w.every(k => x.hay.includes(k))).slice(0, 12); }, [q, all]);
  useEffect(() => setI(0), [q]);
  const open = (x: typeof all[0]) => { go(x.to); onClose(); };
  return <div className="search-wrap" onClick={onClose}>
    <motion.div className="search" onClick={e => e.stopPropagation()} initial={{ opacity: 0, y: -10, scale: .98 }} animate={{ opacity: 1, y: 0, scale: 1 }}>
      <input autoFocus value={q} onChange={e => setQ(e.target.value)} placeholder="Search every lesson: pipelining, Cramer, GDPR Art. 9, malloc…"
        onKeyDown={e => { if (e.key === 'ArrowDown') { e.preventDefault(); setI(x => Math.min(res.length - 1, x + 1)); } if (e.key === 'ArrowUp') { e.preventDefault(); setI(x => Math.max(0, x - 1)); } if (e.key === 'Enter' && res[i]) open(res[i]); }} />
      <ul>{res.map((x, j) => <li key={x.to}><button className={j === i ? 'on' : ''} onMouseEnter={() => setI(j)} onClick={() => open(x)}><span className={'mono hue-' + x.c.hue}>{x.c.mono}</span><b>{x.id}</b><span>{x.name}</span><small>{x.part}</small></button></li>)}
        {q && !res.length && <li className="none">No lesson matches “{q}”.</li>}</ul>
    </motion.div>
  </div>;
}

/** Version number at the bottom of the sidebar; click it to see what changed. */
function Version() {
  const [open, setOpen] = useState(false);
  const log = [...__CHANGELOG__].sort((a, b) => b.n - a.n);
  return <div className="ver">
    <button type="button" onClick={() => setOpen(o => !o)} aria-expanded={open} title={'Build ' + __BUILD__}>Study Hub v{__VERSION__}</button>
    {open && <div className="ver-pop">{log.map(e => <div key={e.n}><h4>v{e.v || '1.' + e.n + '.0'} · {e.date}</h4><ul><li><b>{e.title}</b></li>{(e.items || []).map((x, i) => <li key={i}>{x}</li>)}</ul></div>)}</div>}
  </div>;
}
