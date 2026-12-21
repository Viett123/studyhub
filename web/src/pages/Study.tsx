import { useEffect, useMemo, useRef, useState } from 'react';
import { clearSaved, readSaved, sigOf, writeSaved } from '../lib/saved';
import { AnimatePresence, motion } from 'motion/react';
import type { Course, Mcq, Mock } from '../lib/types';
import { cardsFor, dueCards, newCards, pairsFor, plain, shuffle, tkey, type Card } from '../lib/learn';
import { getHealth, update, useAppState } from '../lib/store';
import { href } from '../lib/router';
import { CourseHeader, CourseTabs } from './CourseHome';
import { Deck } from '../components/Flashcards';
import { Match } from '../components/Match';
import { KeyBlock, Exercise, levelOf } from '../components/Exercise';
import { F, Empty, Rich } from '../components/ui';
import { McqFeedback, McqHints, McqMock, McqMockTile, mcqMockOpen, recordMcq } from '../components/Mcq';

function Frame({ course, tab, children }: { course: Course; tab: string; children: React.ReactNode }) {
  return <div className="page"><CourseHeader course={course} /><CourseTabs course={course} on={tab} />{children}</div>;
}
function PartPicker({ course, value, onChange, allLabel = 'All modules' }: { course: Course; value: string; onChange: (v: string) => void; allLabel?: string }) {
  return <select className="sel" value={value} onChange={e => onChange(e.target.value)} aria-label="Module"><option value="">{allLabel}</option>{course.parts.filter(p => course.topics.some(t => t.part === p)).map(p => <option key={p} value={p}>{p}</option>)}</select>;
}

// ---------- flashcards ----------
export function CardsPage({ course }: { course: Course }) {
  const s = useAppState();
  const [mode, setMode] = useState<'due' | 'module'>('due');
  const [part, setPart] = useState('');
  const [deck, setDeck] = useState<Card[] | null>(null);
  const due = useMemo(() => dueCards(s, course), [s, course]);
  const fresh = useMemo(() => newCards(s, course), [s, course]);
  const all = useMemo(() => course.topics.filter(t => !part || t.part === part).flatMap(t => cardsFor(course.id, t)), [course, part]);
  const total = useMemo(() => course.topics.flatMap(t => cardsFor(course.id, t)).length, [course]);
  if (deck) return <Frame course={course} tab="cards"><button className="btn ghost back" onClick={() => setDeck(null)}>← All decks</button><Deck cards={deck} title={mode === 'due' ? 'Review' : part || 'All modules'} /></Frame>;
  return (
    <Frame course={course} tab="cards">
      <div className="grid3">
        <div className="tile big">
          <small>Due now</small><b>{due.length}</b><p>Cards whose review date has come. Spaced at 1, 3, 7, 14, 30 days; a miss sends a card back to day 1.</p>
          <button className="btn primary" disabled={!due.length && !fresh.length} onClick={() => { setMode('due'); setDeck(shuffle(due).concat(fresh.slice(0, Math.max(0, 20 - due.length)))); }}>{due.length ? 'Review due cards' : fresh.length ? `Learn ${Math.min(20, fresh.length)} new cards` : 'Nothing due'}</button>
        </div>
        <div className="tile">
          <small>New from opened lessons</small><b>{fresh.length}</b><p>Cards appear here once you open their lesson.</p>
        </div>
        <div className="tile">
          <small>Cram a module</small><b>{all.length}</b><p>Every card of one module, scheduled as usual.</p>
          <div className="row"><PartPicker course={course} value={part} onChange={setPart} /><button className="btn" disabled={!all.length} onClick={() => { setMode('module'); setDeck(shuffle(all)); }}>Start</button></div>
        </div>
      </div>
      <p className="muted small">{total} cards in this course, made from each lesson's key terms, tables and first exercises.</p>
    </Frame>
  );
}

// ---------- matching ----------
export function MatchPage({ course }: { course: Course }) {
  const [part, setPart] = useState(course.parts[0]);
  const [key, setKey] = useState(0);
  const pairs = useMemo(() => shuffle(course.topics.filter(t => !part || t.part === part).flatMap(t => pairsFor(t))).slice(0, 18), [course, part, key]);
  return (
    <Frame course={course} tab="match">
      <div className="row"><PartPicker course={course} value={part} onChange={v => { setPart(v); setKey(k => k + 1); }} allLabel="Mixed: all modules" /><button className="btn" onClick={() => setKey(k => k + 1)}>New set</button></div>
      <Match key={key + part} pairs={pairs} title={part || 'All modules'} />
    </Frame>
  );
}

// ---------- practice ----------
export function PracticePage({ course }: { course: Course }) {
  return <Frame course={course} tab="practice">{course.mcq.length ? <McqPractice course={course} /> : null}<ExercisePractice course={course} /></Frame>;
}
function McqPractice({ course }: { course: Course }) {
  const s = useAppState();
  const [n, setN] = useState(15); const [part, setPart] = useState(''); const [wrongFirst, setWrongFirst] = useState(true); const [src, setSrc] = useState('');
  const [run, setRun] = useState<Mcq[] | null>(null);
  const srcs = useMemo(() => Array.from(new Set(course.mcq.map(q => (q.src || '').replace(/ · .*/, '')).filter(Boolean))), [course]);
  const pool = useMemo(() => course.mcq.filter(q => (!part || course.topics.find(t => t.id === q.topic)?.part === part) && (!src || (q.src || '').startsWith(src))), [course, part, src]);
  function start() {
    let p = shuffle(pool);
    if (wrongFirst) p.sort((a, b) => { const A = s.mcq[course.id + ':' + a.id], B = s.mcq[course.id + ':' + b.id]; const sa = A ? A.ok / A.n : .5, sb = B ? B.ok / B.n : .5; return sa - sb; });
    setRun(p.slice(0, n));
  }
  if (run) return <McqRun course={course} qs={run} onExit={() => setRun(null)} />;
  const seen = pool.filter(q => s.mcq[course.id + ':' + q.id]); const acc = seen.length ? seen.reduce((a, q) => { const x = s.mcq[course.id + ':' + q.id]; return a + x.ok / x.n; }, 0) / seen.length : 0;
  return (
    <section className="panel">
      <h2>Question bank <small>{pool.length} questions{seen.length ? ` · ${seen.length} tried · ${Math.round(acc * 100)}% right` : ''}</small></h2>
      <div className="row wrap">
        <PartPicker course={course} value={part} onChange={setPart} />
        {srcs.length > 0 && <select className="sel" value={src} onChange={e => setSrc(e.target.value)} aria-label="Question source"><option value="">All sources</option>{srcs.map(x => <option key={x} value={x}>{x} only</option>)}</select>}
        <select className="sel" value={n} onChange={e => setN(+e.target.value)} aria-label="Number of questions">{[10, 15, 25, 50].map(x => <option key={x} value={x}>{x} questions{x === 50 && course.id === 'prog' ? ' (exam length)' : ''}</option>)}</select>
        <label className="chk"><input type="checkbox" checked={wrongFirst} onChange={e => setWrongFirst(e.target.checked)} /> Weakest first</label>
        <button className="btn primary" onClick={start} disabled={!pool.length}>Start</button>
      </div>
    </section>
  );
}
function McqRun({ course, qs, onExit }: { course: Course; qs: Mcq[]; onExit: () => void }) {
  const [i, setI] = useState(0); const [pick, setPick] = useState<number | null>(null); const [score, setScore] = useState(0); const [hints, setHints] = useState(0);
  useEffect(() => setHints(0), [i]);
  const q = qs[i];
  const order = useMemo(() => q ? shuffle(q.options.map((o, j) => j)) : [], [q]);
  function choose(j: number) {
    if (pick != null) return; setPick(j); const ok = j === 0 ? 1 : 0; setScore(x => x + ok); recordMcq(course.id, q, ok);
  }
  useEffect(() => {
    const k = (e: KeyboardEvent) => { if (pick == null && /^[1-6]$/.test(e.key) && order[+e.key - 1] != null) choose(order[+e.key - 1]); else if (pick != null && (e.key === 'Enter' || e.key === 'ArrowRight')) { setPick(null); setI(x => x + 1); } };
    addEventListener('keydown', k); return () => removeEventListener('keydown', k);
  });
  if (!q) return <section className="panel done"><h2>{score} / {qs.length}</h2><p>{score === qs.length ? 'Perfect run.' : 'Wrong answers are now first in the queue next time.'}</p><button className="btn primary" onClick={onExit}>Back</button></section>;
  return (
    <section className="panel mcq">
      <div className="deck-head"><span className="deck-count">Question {i + 1} of {qs.length} · {score} right</span><span className="bar"><span style={{ width: (100 * i / qs.length) + '%' }} /></span><button className="btn ghost sm" onClick={onExit}>End</button></div>
      <AnimatePresence mode="wait"><motion.div key={q.id} initial={{ opacity: 0, x: 24 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: -24 }} transition={{ duration: .2 }}>
        {q.src && <span className="src-chip">{q.src}</span>}
        <F s={q.q} as="div" className="mcq-q" />
        {q.code && <pre className="mcq-code">{q.code}</pre>}
        <div className="opts">{order.map((j, k) => <button key={j} className={'opt' + (pick != null ? (j === 0 ? ' right' : j === pick ? ' wrong' : ' dim') : '')} onClick={() => choose(j)}><i>{k + 1}</i><F s={q.options[j]} /></button>)}</div>
        {pick == null && <McqHints q={q} open={hints} onOpen={setHints} />}
        {pick != null && <motion.div initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }}>
          <McqFeedback q={q} pick={pick}><button className="btn primary" onClick={() => { setPick(null); setI(i + 1); }}>Next →</button></McqFeedback></motion.div>}
      </motion.div></AnimatePresence>
    </section>
  );
}
function ExercisePractice({ course }: { course: Course }) {
  const s = useAppState();
  const [part, setPart] = useState(''); const [set, setSet] = useState<{ t: string; i: number }[] | null>(null); const [onlyOpened, setOnly] = useState(false);
  const pool = useMemo(() => course.topics.filter(t => (!part || t.part === part) && (!onlyOpened || s.topics[tkey(course.id, t.id)]?.opened)).flatMap(t => (t.exercises || []).map((_, i) => ({ t: t.id, i }))), [course, part, onlyOpened, s]);
  function start() {
    // interleave: no two in a row from the same topic, missed ones first
    const by: Record<string, { t: string; i: number }[]> = {};
    for (const x of shuffle(pool)) { const g = s.topics[tkey(course.id, x.t)]?.ex?.[x.i]; (by[x.t] ||= [])[g === 0 ? 'unshift' : 'push'](x); }
    const out: { t: string; i: number }[] = []; let last = '';
    while (out.length < 10) { const ks = Object.keys(by).filter(k => by[k].length).sort((a, b) => by[b].length - by[a].length); if (!ks.length) break; const k = ks.find(x => x !== last) || ks[0]; out.push(by[k].shift()!); last = k; }
    setSet(out);
  }
  return (
    <section className="panel">
      <h2>Mixed exercises <small>interleaved across topics, missed ones first</small></h2>
      <div className="row wrap"><PartPicker course={course} value={part} onChange={setPart} /><label className="chk"><input type="checkbox" checked={onlyOpened} onChange={e => setOnly(e.target.checked)} /> Only lessons I've opened</label><button className="btn primary" onClick={start} disabled={!pool.length}>New set of 10</button><span className="muted small">{pool.length} exercises available</span></div>
      {set && <div className="exs">{set.map((x, k) => { const t = course.topics.find(y => y.id === x.t)!; const e = t.exercises![x.i]; return (
        <div key={k}><a className="ex-from" href={href(`/c/${course.id}/t/${t.id}`)}>{t.id} · {plain(t.title)}</a><Exercise ex={e} i={x.i} course={course.id} topic={t.id} level={levelOf(e)} /></div>); })}</div>}
    </section>
  );
}

// ---------- mocks ----------
export function MocksPage({ course }: { course: Course }) {
  const s = useAppState();
  const openKey = `mock-open:${course.id}`;
  const [run, setRunRaw] = useState<Mock | null>(() => { const id = readSaved<string>(openKey, '1'); return course.mocks.find(m => m.id === id) || null; });
  const setRun = (m: Mock | null) => { writeSaved(openKey, '1', m ? m.id : null); if (!m) clearSaved(`mock:${course.id}:`); setRunRaw(m); };
  const [mcqRun, setMcqRun] = useState(() => mcqMockOpen(course.id));
  if (mcqRun) return <Frame course={course} tab="mocks"><McqMock course={course} onExit={() => setMcqRun(false)} /></Frame>;
  if (run) return <Frame course={course} tab="mocks"><MockRun course={course} mock={run} onExit={() => setRun(null)} /></Frame>;
  return (
    <Frame course={course} tab="mocks">
      {!course.mocks.length && !course.mcq.length && <Empty title="No mock exam for this course yet">Use mixed practice under Practice.</Empty>}
      <div className="grid2">{course.mcq.length >= 20 && <McqMockTile course={course} onStart={() => setMcqRun(true)} />}{[...course.mocks].sort((a, b) => Number(!!b.final) - Number(!!a.final)).map(m => { const hist = s.mocks.filter(x => x.course === course.id && x.id === m.id); const best = hist.reduce((a, x) => Math.max(a, x.score / x.max), 0); return (
        <div key={m.id} className={'tile' + (m.final ? ' final' : '')}>{m.final && <span className="final-tag">Same format as the final</span>}<small>{m.minutes} min · {m.questions.length} questions · {m.questions.reduce((a, q) => a + (q.points || 0), 0)} points</small><b className="t">{m.title}</b>{m.format && <p className="fmt">{m.format}</p>}{m.source && <p>{m.source}</p>}
          {hist.length > 0 && <p className="muted small">Taken {hist.length}× · best {Math.round(best * 100)}%</p>}<button className="btn primary" onClick={() => setRun(m)}>Start timed mock</button></div>); })}
      </div>
    </Frame>
  );
}
function MockRun({ course, mock, onExit }: { course: Course; mock: Mock; onExit: () => void }) {
  const sid = `mock:${course.id}:${mock.id}`; const sig = useMemo(() => sigOf(mock.questions.map(q => [q.q, q.a, q.points])), [mock]);
  const saved = useMemo(() => readSaved<any>(sid, sig) || {}, [sid, sig]);
  const [t0] = useState<number>(saved.t0 || Date.now()); const [now, setNow] = useState(Date.now()); const [submitted, setSub] = useState<boolean>(!!saved.submitted); const [pts, setPts] = useState<Record<number, number>>(saved.pts || {});
  const [ch, setCh] = useState<Record<number, number>>(saved.ch || {});
  useEffect(() => { writeSaved(sid, sig, { t0, submitted, pts, ch }); }, [sid, sig, t0, submitted, pts, ch]);
  useEffect(() => { const id = setInterval(() => setNow(Date.now()), 1000); return () => clearInterval(id); }, []);
  const left = Math.max(0, mock.minutes * 60 - Math.floor((now - t0) / 1000)); const max = mock.questions.reduce((a, q) => a + (q.points || 1), 0);
  const isMc = (q: Mock['questions'][0]) => !!q.options?.length && typeof q.correct === 'number';
  const finish = () => { const auto: Record<number, number> = { ...pts }; mock.questions.forEach((q, i) => { if (isMc(q)) auto[i] = ch[i] === q.correct ? (q.points || 1) : 0; }); setPts(auto); setSub(true); };
  useEffect(() => { if (left === 0 && !submitted) finish(); }, [left, submitted]); // eslint-disable-line
  const total = Object.values(pts).reduce((a, b) => a + b, 0);
  const mcN = mock.questions.filter(isMc).length;
  return (
    <section className="panel mock">
      <div className="mock-bar"><b>{mock.title}</b><span className={'clock' + (left < 300 ? ' low' : '')}>{String(Math.floor(left / 60)).padStart(2, '0')}:{String(left % 60).padStart(2, '0')}</span>
        {!submitted ? <button className="btn primary" onClick={finish}>Finish and mark</button> : <button className="btn" onClick={onExit}>Close</button>}</div>
      {mock.format && <p className="fmt">{mock.format}</p>}
      <p className="muted small">{mcN ? 'Tick one option per multiple-choice question: those are marked for you. ' : ''}{mcN < mock.questions.length ? 'Work the written questions on paper as in the real exam. After you finish, the solutions open and you give yourself points per written question.' : ''}</p>
      <ol className="mock-qs">{mock.questions.map((q, i) => {
        const head = q.part && q.part !== mock.questions[i - 1]?.part ? <h3 className="mock-part">{q.part}</h3> : null;
        return <li key={i}>{head}<div className="mq-h"><span>{q.points || 1} pt</span><a href={href(`/c/${course.id}/t/${q.topic}`)}>{q.topic}</a></div><Rich s={q.q} className="ex-q" />
          {isMc(q) && <ul className="mock-opts">{q.options!.map((o, j) => {
            const st = submitted ? (j === q.correct ? ' right' : ch[i] === j ? ' wrong' : '') : (ch[i] === j ? ' on' : '');
            return <li key={j}><label className={'mock-opt' + st}><input type="radio" name={`mq${i}`} disabled={submitted} checked={ch[i] === j} onChange={() => setCh({ ...ch, [i]: j })} /><span className="ol">{String.fromCharCode(65 + j)}</span><Rich s={o} as="span" /></label></li>;
          })}</ul>}
          {submitted && <div className="sol">{isMc(q) && <p className={ch[i] === q.correct ? 'ok' : 'no'}>{ch[i] === undefined ? 'Not answered.' : ch[i] === q.correct ? 'Correct.' : 'Not this one.'} The answer is {String.fromCharCode(65 + (q.correct as number))}.</p>}
            <ol>{(Array.isArray(q.a) ? q.a : [q.a]).map((a, j) => <li key={j}><Rich s={a} /></li>)}</ol><KeyBlock items={q.key} />
            {isMc(q) ? <p className="pts">{pts[i] ?? 0} / {q.points || 1}</p> :
              <label className="pts">My points <input type="number" min={0} max={q.points || 1} step={0.5} value={pts[i] ?? ''} onChange={e => setPts({ ...pts, [i]: Math.min(q.points || 1, Math.max(0, +e.target.value)) })} /> / {q.points || 1}</label>}</div>}</li>;
      })}</ol>
      {submitted && <div className="mock-end"><b>{total} / {max}</b><button className="btn primary" onClick={() => { update(st => { st.mocks.push({ course: course.id, id: mock.id, score: total, max, at: Date.now() }); }); onExit(); }}>Save result</button></div>}
    </section>
  );
}

// ---------- workbench (classic hub with generators, drills and tools) ----------
export function LabPage({ course }: { course: Course }) {
  const tool = new URLSearchParams(location.hash.split('?')[1] || '').get('tool') || '';
  const [ready, setReady] = useState(false);
  useEffect(() => { try { localStorage.setItem('hub-subject', JSON.stringify(course.id)); } catch { } setReady(true); }, [course.id]);
  return (
    <Frame course={course} tab="lab">
      <p className="muted small">The workbench is the previous hub with every simulator, generator and drill: {course.tools.map(t => t.name).join(', ') || 'drills and generators'}. Progress there is kept separately.</p>
      <div className="lab-links">{course.tools.map(t => <a key={t.id} className={'chip' + (tool === t.id ? ' on' : '')} href={href(`/c/${course.id}/lab?tool=${t.id}`)}>{t.name}</a>)}<a className={'chip' + (tool === 'gen' ? ' on' : '')} href={href(`/c/${course.id}/lab?tool=gen`)}>Question generator</a><a className={'chip' + (tool === 'drill' ? ' on' : '')} href={href(`/c/${course.id}/lab?tool=drill`)}>Drills</a></div>
      {ready && <iframe key={course.id + tool} className="lab" src={`legacy/index.html#${tool}`} title="Workbench" />}
    </Frame>
  );
}

// ---------- C runner ----------
export function RunPage({ course }: { course: Course }) {
  const [code, setCode] = useState(() => sessionStorage.getItem('cplay-code') || '#include <stdio.h>\n\nint main(void) {\n    int a = 5, b = 2;\n    printf("%d %d\\n", a / b, a % b);\n    return 0;\n}\n');
  const [predict, setPredict] = useState(''); const [stdin, setStdin] = useState(''); const [out, setOut] = useState<any>(null); const [busy, setBusy] = useState(false); const [gcc, setGcc] = useState(true);
  useEffect(() => { getHealth().then(h => setGcc(h.gcc)); }, []);
  async function run() { setBusy(true); setOut(null); try { const r = await fetch('/api/run-c', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ code, stdin }) }); setOut(await r.json()); } catch (e: any) { setOut({ error: e.message }); } setBusy(false); }
  const match = out && out.stage === 'run' && predict.trim() ? predict.trim().replace(/\s+/g, ' ') === String(out.out).trim().replace(/\s+/g, ' ') : null;
  return (
    <Frame course={course} tab="run">
      {!gcc && <div className="t-warn">No C compiler was found on this laptop. Install MinGW-w64 (the "Local Environment setup" document from Programming-1 explains it), then restart the hub.</div>}
      <div className="crun">
        <div><label className="lbl">Code</label><textarea className="code-ed" spellCheck={false} value={code} onChange={e => setCode(e.target.value)} onKeyDown={e => { if (e.key === 'Tab') { e.preventDefault(); const t = e.currentTarget, a = t.selectionStart; setCode(code.slice(0, a) + '    ' + code.slice(t.selectionEnd)); requestAnimationFrame(() => t.setSelectionRange(a + 4, a + 4)); } if (e.key === 'Enter' && e.ctrlKey) run(); }} /></div>
        <div className="crun-side">
          <label className="lbl">1. Predict the output first</label><textarea rows={4} value={predict} onChange={e => setPredict(e.target.value)} placeholder="What will it print?" />
          <label className="lbl">Input (stdin)</label><textarea rows={2} value={stdin} onChange={e => setStdin(e.target.value)} />
          <button className="btn primary" onClick={run} disabled={busy}>{busy ? 'Running…' : '2. Compile and run (Ctrl+Enter)'}</button>
          {out && <div className={'cout' + (match === true ? ' ok' : match === false ? ' no' : '')}>
            {out.error && <pre>{out.error}</pre>}
            {out.stage === 'compile' && <><b>Compile error</b><pre>{out.err}</pre></>}
            {out.stage === 'run' && <><b>Output{match === true ? ' — matches your prediction' : match === false ? ' — differs from your prediction' : ''}</b><pre>{out.out || '(nothing printed)'}</pre>{out.err && <pre className="err">{out.err}</pre>}{out.warnings && <details><summary>Compiler warnings</summary><pre>{out.warnings}</pre></details>}</>}
          </div>}
        </div>
      </div>
    </Frame>
  );
}
