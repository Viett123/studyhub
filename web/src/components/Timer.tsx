import { useEffect, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { update, useAppState } from '../lib/store';
import { today } from '../lib/learn';

type Phase = 'focus' | 'short' | 'long';
interface Preset { k: string; n: string; focus: number; short: number; long: number }
const PRESETS: Preset[] = [
  { k: 'pomo', n: 'Pomodoro 25 / 5', focus: 25, short: 5, long: 15 },
  { k: 'deep', n: 'Deep work 50 / 10', focus: 50, short: 10, long: 20 },
  { k: 'ex90', n: 'Exam 90 min', focus: 90, short: 10, long: 15 },
  { k: 'ex120', n: 'Exam 120 min', focus: 120, short: 10, long: 15 },
];
interface T { preset: string; custom: number; phase: Phase; endAt: number | null; left: number; round: number; course?: string }
const KEY = 'hub2-timer';
function load(): T { try { const t = JSON.parse(localStorage.getItem(KEY) || 'null'); if (t) return t; } catch { } return { preset: 'pomo', custom: 30, phase: 'focus', endAt: null, left: 25 * 60, round: 1 }; }
const save = (t: T) => { try { localStorage.setItem(KEY, JSON.stringify(t)); } catch { } };
const fmt = (s: number) => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
function mins(t: T, ph: Phase = t.phase) {
  const p = PRESETS.find(x => x.k === t.preset); const f = p ? p.focus : t.custom;
  return ph === 'focus' ? f : ph === 'short' ? (p ? p.short : 5) : (p ? p.long : 15);
}
function chime() {
  try {
    const A = new (window.AudioContext || (window as any).webkitAudioContext)();
    [660, 880, 990].forEach((f, i) => { const o = A.createOscillator(), g = A.createGain(); o.frequency.value = f; o.type = 'sine';
      g.gain.setValueAtTime(0, A.currentTime + i * .22); g.gain.linearRampToValueAtTime(.18, A.currentTime + i * .22 + .02); g.gain.exponentialRampToValueAtTime(.0001, A.currentTime + i * .22 + .6);
      o.connect(g).connect(A.destination); o.start(A.currentTime + i * .22); o.stop(A.currentTime + i * .22 + .65); });
  } catch { }
}

export function TimerClock({ course }: { course?: string }) {
  const s = useAppState();
  const [t, setT] = useState<T>(load);
  const [now, setNow] = useState(Date.now());
  const [open, setOpen] = useState(false);
  const box = useRef<HTMLDivElement>(null);
  useEffect(() => { const id = setInterval(() => setNow(Date.now()), 500); return () => clearInterval(id); }, []);
  useEffect(() => save(t), [t]);
  useEffect(() => { const f = (e: MouseEvent) => { if (open && box.current && !box.current.contains(e.target as Node)) setOpen(false); }; addEventListener('mousedown', f); return () => removeEventListener('mousedown', f); }, [open]);
  useEffect(() => { const f = (e: KeyboardEvent) => { if (e.key === 'Escape') setOpen(false); }; addEventListener('keydown', f); return () => removeEventListener('keydown', f); }, []);
  const running = t.endAt != null;
  const left = running ? Math.max(0, (t.endAt! - now) / 1000) : t.left;
  const total = mins(t) * 60;

  // phase finished
  useEffect(() => {
    if (!running || left > 0) return;
    chime();
    const done = t.phase;
    if (done === 'focus') update(st => { (st.focus ||= []).push({ at: Date.now(), min: mins(t, 'focus'), course: t.course || course }); });
    try { if ('Notification' in window && Notification.permission === 'granted') new Notification(done === 'focus' ? 'Focus block done — take a break' : 'Break over — back to it', { body: 'Study Hub timer' }); } catch { }
    const next: Phase = done === 'focus' ? (t.round % 4 === 0 ? 'long' : 'short') : 'focus';
    const round = done === 'focus' ? t.round : t.round + 1;
    const auto = !t.preset.startsWith('ex');
    setT({ ...t, phase: next, round, endAt: auto ? Date.now() + mins(t, next) * 60000 : null, left: mins(t, next) * 60 });
  }, [left <= 0 && running]);

  function start() {
    try { if ('Notification' in window && Notification.permission === 'default') Notification.requestPermission(); } catch { }
    setT({ ...t, course: t.course || course, endAt: Date.now() + left * 1000 });
  }
  const pause = () => setT({ ...t, endAt: null, left });
  const reset = () => setT({ ...t, endAt: null, phase: 'focus', round: 1, left: mins(t, 'focus') * 60 });
  const skip = () => { const next: Phase = t.phase === 'focus' ? 'short' : 'focus'; setT({ ...t, endAt: null, phase: next, round: t.phase === 'focus' ? t.round : t.round + 1, left: mins(t, next) * 60 }); };
  const choose = (k: string) => { const n = { ...t, preset: k, phase: 'focus' as Phase, endAt: null, round: 1 }; n.left = mins(n, 'focus') * 60; setT(n); };
  const t0 = today(); const todayMin = (s.focus || []).filter(f => f.at >= t0).reduce((a, f) => a + f.min, 0);
  const sessions = (s.focus || []).filter(f => f.at >= t0).length;
  const R = 86, C = 2 * Math.PI * R, frac = total ? left / total : 0;
  const clock = new Date(now).toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' });

  return (
    <div className="timer" ref={box}>
      <button className={'clockbtn' + (running ? ' run ' + t.phase : '')} onClick={() => setOpen(o => !o)} aria-expanded={open} aria-label="Clock and focus timer">
        {running ? <><span className="tdot" />{fmt(left)}</> : <><svg viewBox="0 0 16 16" width="15" height="15" aria-hidden><circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" strokeWidth="1.4" /><path d="M8 4.5V8l2.4 1.6" fill="none" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" /></svg>{clock}</>}
      </button>
      <AnimatePresence>{open && (
        <motion.div className="timer-pop" role="dialog" aria-label="Focus timer" initial={{ opacity: 0, y: -6, scale: .98 }} animate={{ opacity: 1, y: 0, scale: 1 }} exit={{ opacity: 0, y: -6, scale: .98 }} transition={{ duration: .16 }}>
          <div className="tp-head"><b>{new Date(now).toLocaleTimeString('en-GB')}</b><small>{new Date(now).toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' })}</small></div>
          <div className={'tp-dial ' + t.phase}>
            <svg viewBox="0 0 200 200" aria-hidden>
              <circle cx="100" cy="100" r={R} className="tp-track" />
              {Array.from({ length: 60 }).map((_, i) => <line key={i} x1="100" y1={i % 5 ? 20 : 17} x2="100" y2="22" className="tp-tick" transform={`rotate(${i * 6} 100 100)`} />)}
              <circle cx="100" cy="100" r={R} className="tp-arc" strokeDasharray={C} strokeDashoffset={C * (1 - frac)} transform="rotate(-90 100 100)" />
            </svg>
            <div className="tp-mid"><span className="tp-ph">{t.phase === 'focus' ? `Focus · round ${t.round}` : t.phase === 'short' ? 'Short break' : 'Long break'}</span><span className="tp-left">{fmt(left)}</span></div>
          </div>
          <div className="tp-btns">
            {running ? <button className="btn" onClick={pause}>Pause</button> : <button className="btn primary" onClick={start}>{left < total ? 'Resume' : 'Start'}</button>}
            <button className="btn ghost" onClick={skip}>Skip</button>
            <button className="btn ghost" onClick={reset}>Reset</button>
          </div>
          <div className="tp-presets">{PRESETS.map(p => <button key={p.k} className={'chip' + (t.preset === p.k ? ' on' : '')} onClick={() => choose(p.k)}>{p.n}</button>)}
            <label className={'chip' + (t.preset === 'custom' ? ' on' : '')}>Custom <input type="number" min={1} max={240} value={t.custom} onChange={e => { const n = { ...t, preset: 'custom', custom: Math.max(1, Math.min(240, +e.target.value || 1)), endAt: null, phase: 'focus' as Phase }; n.left = n.custom * 60; setT(n); }} /> min</label></div>
          <div className="tp-foot"><span>Today: <b>{todayMin} min</b> focused in {sessions} block{sessions === 1 ? '' : 's'}</span>
            <span className="tp-dots">{Array.from({ length: Math.min(8, sessions) }).map((_, i) => <i key={i} />)}</span></div>
        </motion.div>)}</AnimatePresence>
    </div>
  );
}
