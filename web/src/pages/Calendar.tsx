import { useEffect, useMemo, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import type { Course } from '../lib/types';
import { ROADMAP, isoToday } from '../lib/roadmap';
import { daysUntil, DAY } from '../lib/learn';
import { update, useAppState } from '../lib/store';
import { href } from '../lib/router';

const iso = (d: Date) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const parse = (s: string) => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
const WD = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];

function ics(courses: Course[]) {
  const pad = (n: number) => String(n).padStart(2, '0');
  const stamp = (d: Date) => `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}T${pad(d.getHours())}${pad(d.getMinutes())}00`;
  const ev = courses.map(c => { const [h, m] = c.time.split(':').map(Number); const st = parse(c.exam); st.setHours(h, m); const en = new Date(st.getTime() + c.len * 60000);
    return ['BEGIN:VEVENT', `UID:studyhub-${c.id}-${c.exam}`, `DTSTAMP:${stamp(new Date())}`, `DTSTART;TZID=Asia/Ho_Chi_Minh:${stamp(st)}`, `DTEND;TZID=Asia/Ho_Chi_Minh:${stamp(en)}`, `SUMMARY:Exam: ${c.name}`, `LOCATION:VGU (onsite)`, `DESCRIPTION:${(c.examInfo || c.len + ' min').replace(/[,;]/g, m => '\\' + m)}`,
      'BEGIN:VALARM', 'TRIGGER:-P1D', 'ACTION:DISPLAY', `DESCRIPTION:Tomorrow: ${c.name} exam`, 'END:VALARM', 'END:VEVENT'].join('\r\n'); });
  const body = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Study Hub//EN', 'CALSCALE:GREGORIAN', ...ev, 'END:VCALENDAR'].join('\r\n');
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([body], { type: 'text/calendar' })); a.download = 'exams.ics'; a.click();
}

export function CalendarPage({ courses }: { courses: Course[] }) {
  const s = useAppState();
  const t = isoToday();
  const [sel, setSel] = useState(t);
  const [month, setMonth] = useState(() => { const d = parse(t); return new Date(d.getFullYear(), d.getMonth(), 1); });
  const [note, setNote] = useState('');
  const byId = Object.fromEntries(courses.map(c => [c.id, c]));
  const examsOn = (d: string) => courses.filter(c => c.exam === d);
  const plan = (d: string) => ROADMAP.find(r => r.date === d);
  const focusOn = useMemo(() => { const m: Record<string, number> = {}; (s.focus || []).forEach(f => { const k = iso(new Date(f.at)); m[k] = (m[k] || 0) + f.min; }); return m; }, [s.focus]);
  const actsOn = useMemo(() => { const m: Record<string, number> = {}; s.log.forEach(x => { const k = iso(new Date(x.at)); m[k] = (m[k] || 0) + 1; }); return m; }, [s.log]);

  const cells = useMemo(() => {
    const first = new Date(month); const off = (first.getDay() + 6) % 7; const start = new Date(first.getTime() - off * DAY);
    return Array.from({ length: 42 }, (_, i) => { const d = new Date(start); d.setDate(start.getDate() + i); return d; });
  }, [month]);
  useEffect(() => {
    const k = (e: KeyboardEvent) => {
      if ((e.target as HTMLElement).closest('input,textarea')) return;
      const step = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 }[e.key]; if (!step) return;
      e.preventDefault(); const d = parse(sel); d.setDate(d.getDate() + step); const n = iso(d); setSel(n);
      if (d.getMonth() !== month.getMonth()) setMonth(new Date(d.getFullYear(), d.getMonth(), 1));
    };
    addEventListener('keydown', k); return () => removeEventListener('keydown', k);
  }, [sel, month]);

  const sd = parse(sel); const ex = examsOn(sel); const pl = plan(sel); const notes = s.notes?.[sel] || [];
  const dn = Math.round((sd.getTime() - parse(t).getTime()) / DAY);
  const shift = (n: number) => setMonth(new Date(month.getFullYear(), month.getMonth() + n, 1));
  const addNote = () => { const v = note.trim(); if (!v) return; update(st => { ((st.notes ||= {})[sel] ||= []).push({ text: v }); }); setNote(''); };

  return (
    <div className="page cal-page">
      <header className="hero small"><h1>Exam calendar</h1>
        <p className="lead">{courses.filter(c => daysUntil(c.exam) >= 0).length} exams left. Pick a day to see its plan, exams and your notes; arrow keys move the selection.</p></header>
      <div className="cal-wrap">
        <section className="panel cal">
          <div className="cal-bar">
            <button className="icon" onClick={() => shift(-1)} aria-label="Previous month">‹</button>
            <h2>{month.toLocaleDateString('en-GB', { month: 'long', year: 'numeric' })}</h2>
            <button className="icon" onClick={() => shift(1)} aria-label="Next month">›</button>
            <button className="btn sm" onClick={() => { setSel(t); const d = parse(t); setMonth(new Date(d.getFullYear(), d.getMonth(), 1)); }}>Today</button>
            <button className="btn sm ghost" onClick={() => ics(courses)}>Add exams to my calendar (.ics)</button>
          </div>
          <div className="cal-grid" role="grid" aria-label="Month">
            {WD.map(w => <div key={w} className="cal-wd" role="columnheader">{w}</div>)}
            <AnimatePresence mode="popLayout">{cells.map((d, i) => {
              const k = iso(d), out = d.getMonth() !== month.getMonth(), es = examsOn(k), p = plan(k), f = focusOn[k] || 0, a = actsOn[k] || 0, nn = s.notes?.[k]?.length || 0;
              return <motion.button key={month.getMonth() + ':' + k} role="gridcell" aria-selected={sel === k}
                initial={{ opacity: 0, y: 4 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * .006, duration: .2 }}
                className={'cal-cell' + (out ? ' out' : '') + (k === t ? ' today' : '') + (sel === k ? ' sel' : '') + (k < t ? ' past' : '') + (es.length ? ' has-exam' : '')}
                onClick={() => setSel(k)}>
                <span className="cd-n">{d.getDate()}</span>
                {p && !es.length && <span className={'cd-plan hue-' + byId[p.course]?.hue}><i />{byId[p.course]?.short}</span>}
                {es.map(c => <span key={c.id} className={'cd-exam hue-' + c.hue}><b>{c.mono}</b>{c.time}</span>)}
                <span className="cd-meta">{f > 0 && <span title={`${f} min focused`}>◔ {f}m</span>}{a > 0 && <span title={`${a} study actions`}>✓ {a}</span>}{nn > 0 && <span title={`${nn} notes`}>✎ {nn}</span>}</span>
              </motion.button>;
            })}</AnimatePresence>
          </div>
          <div className="cal-legend">{courses.slice().sort((a, b) => a.exam.localeCompare(b.exam)).map(c => <span key={c.id} className={'hue-' + c.hue}><i />{c.short} · {parse(c.exam).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' })}</span>)}</div>
        </section>

        <AnimatePresence mode="wait">
          <motion.aside key={sel} className="panel cal-day" initial={{ opacity: 0, x: 10 }} animate={{ opacity: 1, x: 0 }} transition={{ duration: .18 }}>
            <small className="muted">{dn === 0 ? 'Today' : dn === 1 ? 'Tomorrow' : dn > 0 ? `In ${dn} days` : `${-dn} days ago`}</small>
            <h2>{sd.toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' })}</h2>
            {ex.map(c => <a key={c.id} href={href('/c/' + c.id)} className={'day-exam hue-' + c.hue}><span className="mono">{c.mono}</span><div><b>{c.name} exam</b><small>{c.time} · {c.examInfo || c.len + ' min'} · onsite at VGU</small></div></a>)}
            {pl ? <div className="day-plan">
              <h3>Plan</h3>
              <p><span className={'dot hue-' + byId[pl.course]?.hue} /> <a href={href('/c/' + pl.course)}><b>{byId[pl.course]?.name}</b></a>: {pl.main}</p>
              {pl.side && <p className="muted small">Side slot: {pl.side}</p>}
              {pl.check && <p className="muted small">Check: {pl.check}</p>}
            </div> : !ex.length && <p className="muted">No roadmap block on this day.</p>}
            {(focusOn[sel] || actsOn[sel]) ? <p className="small">You focused {focusOn[sel] || 0} min and did {actsOn[sel] || 0} study actions.</p> : null}
            <h3>My notes</h3>
            <ul className="day-notes">{notes.map((n, i) => <li key={i} className={n.done ? 'done' : ''}>
              <input type="checkbox" checked={!!n.done} onChange={() => update(st => { const x = st.notes![sel][i]; x.done = !x.done; })} aria-label="Done" />
              <span>{n.text}</span>
              <button className="x" aria-label="Delete note" onClick={() => update(st => { st.notes![sel].splice(i, 1); if (!st.notes![sel].length) delete st.notes![sel]; })}>✕</button></li>)}</ul>
            <form className="row" onSubmit={e => { e.preventDefault(); addNote(); }}><input className="sel grow" value={note} onChange={e => setNote(e.target.value)} placeholder="Add a note or to-do for this day" /><button className="btn" disabled={!note.trim()}>Add</button></form>
          </motion.aside>
        </AnimatePresence>
      </div>
    </div>
  );
}
