import { useEffect, useMemo, useState } from 'react';
import type { Course, Mcq } from '../lib/types';
import { plain, shuffle } from '../lib/learn';
import { update, useAppState } from '../lib/store';
import { href } from '../lib/router';
import { readSaved, writeSaved, sigOf, clearSaved } from '../lib/saved';
import { F } from './ui';
import { KeyBlock, Walkthrough } from './Exercise';

const LETTERS = 'abcdef';
const qsig = (q: Mcq) => sigOf([q.q, q.options]);

/** Progress stats, the activity log and the mistake log for one answered question. */
export function recordMcq(course: string, q: Mcq, ok: number) {
  update(st => {
    const k = course + ':' + q.id; const r = (st.mcq[k] ||= { n: 0, ok: 0, last: 0 }); r.n++; r.ok += ok; r.last = Date.now(); if (!ok) r.wrong = (r.wrong || 0) + 1;
    st.log.push({ at: Date.now(), course, kind: 'mcq', topic: q.topic, ok });
    if (!ok) st.mistakes.push({ at: Date.now(), course, topic: q.topic, text: plain(q.q).slice(0, 200) + ' → ' + plain(q.options[0]).slice(0, 100) });
  });
}

/** What you see after answering: the verdict, why your pick is wrong, the detailed key, and the other options. */
export function McqFeedback({ q, pick, children }: { q: Mcq; pick: number | null; children?: React.ReactNode }) {
  const ok = pick === 0; const none = pick == null;
  const others = (q.whyNot || []).map((w, i) => ({ w, i })).filter(x => x.i > 0 && x.i !== pick && x.w);
  return (
    <div className={'mfb ' + (ok ? 'ok' : 'no')}>
      <div className="mfb-h"><b>{ok ? 'Right.' : none ? 'Not answered.' : 'Not quite.'}</b>{!ok && <span> The answer is <F s={q.options[0]} />.</span>}{children}</div>
      {!ok && !none && q.whyNot?.[pick!] && <p className="mfb-pick"><b>Why “{plain(q.options[pick!])}” is wrong:</b> <F s={q.whyNot[pick!]} /></p>}
      {q.walk ? <Walkthrough walk={q.walk} shown={q.walk.steps.length} onShow={() => { }} /> : q.key?.length ? <KeyBlock items={q.key} /> : q.why ? <p className="mfb-why"><F s={q.why} /></p> : null}
      {others.length > 0 && <details className="mfb-others"><summary>Why the other options are wrong</summary><ul>{others.map(x => <li key={x.i}><span className="mfb-o"><F s={q.options[x.i]} /></span><F s={x.w} /></li>)}</ul></details>}
    </div>
  );
}

function Options({ q, order, pick, reveal, onPick }: { q: Mcq; order: number[]; pick: number | null; reveal: boolean; onPick: (j: number) => void }) {
  return <div className="opts">{order.map((j, k) => {
    const cls = reveal ? (j === 0 ? ' right' : j === pick ? ' wrong' : ' dim') : (j === pick ? ' picked' : '');
    return <button key={j} className={'opt' + cls} aria-pressed={j === pick} onClick={() => onPick(j)}><i>{LETTERS[k]}</i><F s={q.options[j]} /></button>;
  })}</div>;
}

/** Hints you can open one at a time before answering (not shown in the timed mock). */
export function McqHints({ q, open, onOpen }: { q: Mcq; open: number; onOpen: (n: number) => void }) {
  const hl = q.hint || []; if (!hl.length) return null;
  return <div className="mcq-hints">
    {open > 0 && <div className="hints">{hl.slice(0, open).map((h, j) => <p key={j}>{hl.length > 1 && <b className="hint-n">Hint {j + 1}</b>}<F s={h} /></p>)}</div>}
    {open < hl.length && <button className="btn ghost sm" onClick={() => onOpen(open + 1)}>{hl.length > 1 ? `Hint ${open + 1} of ${hl.length}` : 'Hint'}</button>}
  </div>;
}

// ---------------------------------------------------------------- in a lesson
/** All multiple-choice questions for one lesson, answered in place, kept across refreshes. */
export function TopicMcqs({ course, topic }: { course: Course; topic: string }) {
  const qs = useMemo(() => course.mcq.filter(q => q.topic === topic), [course, topic]);
  const [, bump] = useState(0);
  const st = (q: Mcq) => readSaved<{ order: number[]; pick: number | null }>(`mcqt:${course.id}:${q.id}`, qsig(q));
  const done = qs.filter(q => st(q)?.pick != null); const right = done.filter(q => st(q)!.pick === 0).length;
  return (
    <div className="tmcq">
      <p className="muted small">{qs.length} questions in exam style{done.length ? ` · ${done.length} answered · ${right} right` : ''}. Your answers stay after a refresh.
        {done.length > 0 && <button className="btn ghost sm" onClick={() => { clearSaved(`mcqt:${course.id}:`); bump(x => x + 1); }}>Clear my answers</button>}</p>
      <ol className="tmcq-list">{qs.map(q => <TopicMcq key={q.id} course={course.id} q={q} saved={st(q)} onChange={() => bump(x => x + 1)} />)}</ol>
    </div>
  );
}
function TopicMcq({ course, q, saved, onChange }: { course: string; q: Mcq; saved?: { order: number[]; pick: number | null }; onChange: () => void }) {
  const [order] = useState<number[]>(() => saved?.order?.length === q.options.length ? saved.order : shuffle(q.options.map((_, j) => j)));
  const pick = saved?.pick ?? null; const [hints, setHints] = useState<number>(0);
  function choose(j: number) {
    if (pick != null) return;
    writeSaved(`mcqt:${course}:${q.id}`, qsig(q), { order, pick: j }); recordMcq(course, q, j === 0 ? 1 : 0); onChange();
  }
  return (
    <li className="tmcq-q">
      {q.src && <span className="src-chip">{q.src}</span>}
      <F s={q.q} as="div" className="mcq-q" />
      <Options q={q} order={order} pick={pick} reveal={pick != null} onPick={choose} />
      {pick == null && <McqHints q={q} open={hints} onOpen={setHints} />}
      {pick != null && <McqFeedback q={q} pick={pick} />}
    </li>
  );
}

// ---------------------------------------------------------------- timed MCQ exam
interface MockState { ids: string[]; orders: number[][]; picks: Record<number, number>; flags: Record<number, 1>; t0: number; minutes: number; submitted?: boolean; saved?: boolean; cur: number; confirm?: boolean; label: string }
const defaults = (c: Course) => c.id === 'prog' ? { n: 50, min: 90 } : { n: 40, min: 45 };
const minutesFor = (c: Course, n: number) => c.id === 'prog' ? Math.round(n * 1.8) : Math.round(n * 1.125);

export function mcqMockOpen(course: string) { return !!readSaved<MockState>(`mcqmock:${course}`, '1'); }

export function McqMockTile({ course, onStart }: { course: Course; onStart: () => void }) {
  const s = useAppState(); const d = defaults(course);
  const hist = s.mocks.filter(x => x.course === course.id && x.id === 'mcq'); const best = hist.reduce((a, x) => Math.max(a, x.score / x.max), 0);
  return <div className="tile"><small>{d.min} min · {d.n} questions · from {course.mcq.length}</small><b className="t">Multiple-choice mock</b>
    <p>Exam conditions: no feedback until you submit, flag questions to come back to, then a full review with keys and a score per lesson.</p>
    {hist.length > 0 && <p className="muted small">Taken {hist.length}× · best {Math.round(best * 100)}%</p>}
    <button className="btn primary" onClick={onStart}>Set up</button></div>;
}

export function McqMock({ course, onExit }: { course: Course; onExit: () => void }) {
  const sid = `mcqmock:${course.id}`;
  const [m, setM] = useState<MockState | null>(() => readSaved<MockState>(sid, '1') || null);
  const set = (x: MockState | null) => { writeSaved(sid, '1', x); setM(x); };
  const byId = useMemo(() => Object.fromEntries(course.mcq.map(q => [q.id, q])), [course]);
  if (!m) return <McqMockSetup course={course} onStart={x => set(x)} onCancel={onExit} />;
  const qs = m.ids.map(id => byId[id]).filter(Boolean) as Mcq[];
  if (qs.length !== m.ids.length) { set(null); return null; } // questions changed since the mock began
  const close = () => { set(null); clearSaved(sid); onExit(); };
  return m.submitted ? <McqMockReview course={course} m={m} qs={qs} onSave={() => set({ ...m, saved: true })} onClose={close} />
    : <McqMockRun course={course} m={m} qs={qs} onChange={set} onQuit={close} />;
}

function McqMockSetup({ course, onStart, onCancel }: { course: Course; onStart: (m: MockState) => void; onCancel: () => void }) {
  const d = defaults(course);
  const srcs = useMemo(() => Array.from(new Set(course.mcq.map(q => (q.src || '').replace(/ · .*/, '')).filter(Boolean))), [course]);
  const [src, setSrc] = useState(''); const [part, setPart] = useState('');
  const pool = useMemo(() => course.mcq.filter(q => (!src || (q.src || '').startsWith(src)) && (!part || course.topics.find(t => t.id === q.topic)?.part === part)), [course, src, part]);
  const [n, setN] = useState(d.n); const [min, setMin] = useState(d.min);
  const count = Math.min(n, pool.length);
  useEffect(() => { setMin(n === d.n ? d.min : minutesFor(course, n)); }, [n]);
  function start() {
    const pick = shuffle(pool).slice(0, count);
    onStart({ ids: pick.map(q => q.id), orders: pick.map(q => shuffle(q.options.map((_, j) => j))), picks: {}, flags: {}, t0: Date.now(), minutes: min, cur: 0,
      label: [src || 'All questions', part].filter(Boolean).join(' · ') });
  }
  return (
    <section className="panel">
      <h2>Multiple-choice mock <small>{pool.length} questions available</small></h2>
      <div className="row wrap">
        {srcs.length > 0 && <select className="sel" value={src} onChange={e => setSrc(e.target.value)} aria-label="Question source"><option value="">All sources</option>{srcs.map(x => <option key={x} value={x}>{x} only</option>)}</select>}
        <select className="sel" value={part} onChange={e => setPart(e.target.value)} aria-label="Module"><option value="">All modules</option>{course.parts.filter(p => course.mcq.some(q => course.topics.find(t => t.id === q.topic)?.part === p)).map(p => <option key={p}>{p}</option>)}</select>
        <select className="sel" value={n} onChange={e => setN(+e.target.value)} aria-label="Number of questions">{Array.from(new Set([20, 40, 50, 60, 80, d.n])).sort((a, b) => a - b).map(x => <option key={x} value={x}>{x} questions</option>)}</select>
        <label className="chk">Minutes <input className="num" type="number" min={5} max={240} value={min} onChange={e => setMin(Math.max(5, Math.min(240, +e.target.value || d.min)))} /></label>
      </div>
      <p className="muted small">{count < n ? `Only ${count} questions match, so the mock has ${count}. ` : ''}You get no feedback until you submit. Flag questions to come back to them; the timer keeps running if you refresh or close the tab.</p>
      <div className="row"><button className="btn primary" onClick={start} disabled={!count}>Start {count} questions · {min} min</button><button className="btn ghost" onClick={onCancel}>Back</button></div>
    </section>
  );
}

function McqMockRun({ course, m, qs, onChange, onQuit }: { course: Course; m: MockState; qs: Mcq[]; onChange: (m: MockState) => void; onQuit: () => void }) {
  const [now, setNow] = useState(Date.now());
  useEffect(() => { const id = setInterval(() => setNow(Date.now()), 1000); return () => clearInterval(id); }, []);
  const left = Math.max(0, m.minutes * 60 - Math.floor((now - m.t0) / 1000));
  const submit = () => {
    qs.forEach((q, i) => recordMcq(course.id, q, m.picks[i] === 0 ? 1 : 0));
    onChange({ ...m, submitted: true, confirm: false });
  };
  useEffect(() => { if (left === 0) submit(); }, [left === 0]);
  const i = m.cur, q = qs[i];
  const go = (k: number) => onChange({ ...m, cur: Math.max(0, Math.min(qs.length - 1, k)), confirm: false });
  const pick = (j: number) => onChange({ ...m, picks: { ...m.picks, [i]: j } });
  const flag = () => { const f = { ...m.flags }; if (f[i]) delete f[i]; else f[i] = 1; onChange({ ...m, flags: f }); };
  useEffect(() => {
    const k = (e: KeyboardEvent) => {
      if ((e.target as HTMLElement)?.tagName === 'INPUT' || m.confirm) return;
      if (/^[1-6]$/.test(e.key) && m.orders[i][+e.key - 1] != null) pick(m.orders[i][+e.key - 1]);
      else if (e.key === 'ArrowRight') go(i + 1); else if (e.key === 'ArrowLeft') go(i - 1); else if (e.key === 'f' || e.key === 'F') flag();
    };
    addEventListener('keydown', k); return () => removeEventListener('keydown', k);
  });
  const answered = Object.keys(m.picks).length; const flagged = Object.keys(m.flags).length;
  const clock = `${String(Math.floor(left / 60)).padStart(2, '0')}:${String(left % 60).padStart(2, '0')}`;
  return (
    <section className="panel mock mm">
      <div className="mock-bar"><b>Multiple-choice mock <small className="muted">{m.label}</small></b><span className={'clock' + (left < 300 ? ' low' : '')} aria-label="Time left">{clock}</span>
        <button className="btn primary" onClick={() => onChange({ ...m, confirm: true })}>Finish attempt</button></div>
      <nav className="mm-nav" aria-label="Questions">{qs.map((_, k) => <button key={k} className={'mm-n' + (m.picks[k] != null ? ' done' : '') + (m.flags[k] ? ' flag' : '') + (k === i && !m.confirm ? ' cur' : '')} onClick={() => go(k)} aria-label={`Question ${k + 1}${m.picks[k] != null ? ', answered' : ''}${m.flags[k] ? ', flagged' : ''}`}>{k + 1}</button>)}</nav>
      {m.confirm ? (
        <div className="mm-confirm">
          <h3>Summary of attempt</h3>
          <p>{answered} of {qs.length} answered{qs.length - answered ? ` · ${qs.length - answered} not answered` : ''}{flagged ? ` · ${flagged} flagged` : ''}. Time left {clock}.</p>
          {qs.length - answered > 0 && <p className="muted small">Unanswered questions count as wrong. Click a number above to go back.</p>}
          <div className="row"><button className="btn primary" onClick={submit}>Submit all and finish</button><button className="btn" onClick={() => onChange({ ...m, confirm: false })}>Return to attempt</button></div>
        </div>
      ) : (
        <div className="mm-q">
          <div className="mm-qh"><span>Question {i + 1} of {qs.length}</span>{q.src && <span className="src-chip">{q.src}</span>}
            <button className={'btn ghost sm mm-flag' + (m.flags[i] ? ' on' : '')} onClick={flag} aria-pressed={!!m.flags[i]}>{m.flags[i] ? 'Flagged' : 'Flag question'}</button></div>
          <F s={q.q} as="div" className="mcq-q" />
          {q.code && <pre className="mcq-code">{q.code}</pre>}
          <Options q={q} order={m.orders[i]} pick={m.picks[i] ?? null} reveal={false} onPick={pick} />
          <div className="row mm-move">
            <button className="btn" onClick={() => go(i - 1)} disabled={i === 0}>Previous</button>
            {m.picks[i] != null && <button className="btn ghost sm" onClick={() => { const p = { ...m.picks }; delete p[i]; onChange({ ...m, picks: p }); }}>Clear my choice</button>}
            {i < qs.length - 1 ? <button className="btn primary" onClick={() => go(i + 1)}>Next</button> : <button className="btn primary" onClick={() => onChange({ ...m, confirm: true })}>Finish attempt</button>}
          </div>
          <p className="muted small kbd-hint">Keys: 1–{q.options.length} choose · ← → move · F flag</p>
        </div>
      )}
      <button className="btn ghost sm mm-quit" onClick={() => { if (confirm('Abandon this mock? Your answers will be discarded.')) onQuit(); }}>Abandon mock</button>
    </section>
  );
}

function McqMockReview({ course, m, qs, onSave, onClose }: { course: Course; m: MockState; qs: Mcq[]; onSave: () => void; onClose: () => void }) {
  const [only, setOnly] = useState<'all' | 'wrong' | 'flag'>('wrong');
  const score = qs.filter((_, i) => m.picks[i] === 0).length;
  const by: Record<string, { n: number; ok: number }> = {};
  qs.forEach((q, i) => { const r = (by[q.topic] ||= { n: 0, ok: 0 }); r.n++; if (m.picks[i] === 0) r.ok++; });
  const rows = Object.entries(by).sort((a, b) => a[1].ok / a[1].n - b[1].ok / b[1].n);
  const title = (id: string) => plain(course.topics.find(t => t.id === id)?.title || id);
  const save = () => { update(st => { st.mocks.push({ course: course.id, id: 'mcq', score, max: qs.length, at: Date.now() }); }); onSave(); };
  const show = qs.map((q, i) => ({ q, i })).filter(({ i }) => only === 'all' || (only === 'wrong' ? m.picks[i] !== 0 : m.flags[i]));
  return (
    <section className="panel mock mm">
      <div className="mock-bar"><b>Result <small className="muted">{m.label}</small></b><span className="mm-score">{score} / {qs.length} · {Math.round(100 * score / qs.length)}%</span>
        {!m.saved ? <button className="btn primary" onClick={save}>Save result</button> : <span className="muted small">Saved</span>}<button className="btn" onClick={onClose}>Close</button></div>
      <h3>By lesson <small className="muted">weakest first</small></h3>
      <table className="mm-by"><thead><tr><th>Lesson</th><th>Right</th><th></th></tr></thead><tbody>{rows.map(([t, r]) => <tr key={t} className={r.ok / r.n < .6 ? 'weak' : ''}>
        <td><a href={href(`/c/${course.id}/t/${t}`)}><b>{t}</b> {title(t)}</a></td><td>{r.ok}/{r.n}</td><td><span className="bar"><span style={{ width: (100 * r.ok / r.n) + '%' }} /></span></td></tr>)}</tbody></table>
      <div className="row wrap mm-filter"><span className="muted small">Show</span>{(['wrong', 'flag', 'all'] as const).map(k => <button key={k} className={'chip' + (only === k ? ' on' : '')} onClick={() => setOnly(k)}>{k === 'wrong' ? `Wrong or blank (${qs.length - score})` : k === 'flag' ? `Flagged (${Object.keys(m.flags).length})` : `All (${qs.length})`}</button>)}</div>
      <ol className="mm-review">{show.map(({ q, i }) => (
        <li key={q.id} value={i + 1}>
          <div className="mm-qh"><span>Question {i + 1}</span><a href={href(`/c/${course.id}/t/${q.topic}`)}>{q.topic}</a>{q.src && <span className="src-chip">{q.src}</span>}{m.flags[i] && <span className="src-chip flag">flagged</span>}</div>
          <F s={q.q} as="div" className="mcq-q" />
          <Options q={q} order={m.orders[i]} pick={m.picks[i] ?? null} reveal onPick={() => { }} />
          <McqFeedback q={q} pick={m.picks[i] ?? null} />
        </li>))}</ol>
      {!show.length && <p className="muted">Nothing to show here{only === 'wrong' ? ': every answer was right.' : '.'}</p>}
    </section>
  );
}
