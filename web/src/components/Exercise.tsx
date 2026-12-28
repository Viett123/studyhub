import { lazy, Suspense, useEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { readSaved, sigOf, writeSaved } from '../lib/saved';
import { CodeRunner, StartEditor, codeKeys, guessStart, modelCode, type Start } from './CodeRunner';
import { AnimatePresence, motion } from 'motion/react';
import type { Exercise as Ex, Walk } from '../lib/types';
import { plain, tkey, bodyHTML } from '../lib/learn';
import { update, useAppState } from '../lib/store';
import { F, Html } from './ui';
import type { Given } from '../answer/kinds';
import { copy } from '../ovaltine/copy';
import { forTeacher } from '../lib/teacher';

const AnswerBox = lazy(() => import('../answer/AnswerBox')); // brings its own maths input, so it loads only when an exercise needs it
/** Mounts its content only when it comes near the screen: a lesson can hold many answer boxes. */
function Near({ children }: { children: ReactNode }) {
  const ref = useRef<HTMLDivElement>(null), [on, set] = useState(false);
  useEffect(() => { const o = new IntersectionObserver(e => { if (e.some(x => x.isIntersecting)) { set(true); o.disconnect(); } }, { rootMargin: '700px' }); o.observe(ref.current!); return () => o.disconnect(); }, []);
  return <div ref={ref}>{on ? <Suspense fallback={<div className="ex-wait" />}>{children}</Suspense> : <div className="ex-wait" />}</div>;
}

/** "Detailed key": the method and reasoning behind a solution. */
export function KeyBlock({ items }: { items?: any[] }) {
  if (!items || !items.length) return null;
  return <div className="key"><div className="key-h">Detailed key</div>{items.map((a, j) => typeof a === 'string' ? <F key={j} s={a} as="p" /> : <Html key={j} html={bodyHTML([a])} />)}</div>;
}
function Step({ a }: { a: any }) { return typeof a === 'string' ? <F s={a} /> : <Html html={bodyHTML([a])} />; }
const Body = ({ b }: { b: any }) => <>{(Array.isArray(b) ? b : [b]).map((x, j) => typeof x === 'string' ? <F key={j} s={x} as="p" /> : <Html key={j} html={bodyHTML([x])} />)}</>;

/** Tutor-style walkthrough: the words you need, then one step at a time (what to do and why), then a check and the usual trap. */
export function Walkthrough({ walk, shown, onShow }: { walk: Walk; shown: number; onShow: (n: number) => void }) {
  const n = Math.max(1, Math.min(shown, walk.steps.length)); const all = n >= walk.steps.length;
  return (
    <div className="walk">
      <div className="walk-h">Walk me through it</div>
      {walk.terms?.length ? <dl className="walk-terms"><div className="walk-sub">Words you need</div>{walk.terms.map(([t, d], j) => <div key={j}><dt><F s={t} /></dt><dd><F s={d} /></dd></div>)}</dl> : null}
      <ol className="walk-steps">{walk.steps.slice(0, n).map((st, j) => (
        <motion.li key={j} initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }} className={j === n - 1 && !all ? 'cur' : ''}>
          <div className="walk-t"><F s={st.t} /></div><div className="walk-b"><Body b={st.b} /></div></motion.li>))}</ol>
      {!all ? <div className="walk-more"><button className="btn primary sm" onClick={() => onShow(n + 1)}>Next step ({n + 1} of {walk.steps.length})</button><button className="btn ghost sm" onClick={() => onShow(walk.steps.length)}>Show all steps</button>
        <span className="muted small">Try the next step yourself before you open it.</span></div>
        : <>{walk.check && <div className="walk-check"><b>Check your answer.</b> <F s={walk.check} /></div>}
          {walk.trap && <div className="walk-trap"><b>Common trap.</b> <F s={walk.trap} /></div>}</>}
    </div>
  );
}

/** An exercise with a built-in coach: try it, then check your work one step at a time.
 *  The first step that does not match is recorded, so the mistake log says where you went wrong. */
export function Exercise({ ex, i, course, topic, level, slot = 'ex', onGrade }: { ex: Ex; i: number; course: string; topic: string; level?: number; /** a separate sheet of paper: a class or drill starts clean, the lesson keeps what you wrote there */ slot?: string; onGrade?: (g: number, alone: boolean) => void }) {
  const s = useAppState();
  const prev = s.topics[tkey(course, topic)]?.ex?.[String(i)];
  // what you typed / revealed survives a refresh; it resets only if this question is edited
  const sid = `${slot}:${course}:${topic}:${i}`;
  const sig = useMemo(() => sigOf([ex.q, ex.a]), [ex]);
  const saved = useMemo(() => readSaved<any>(sid, sig) || {}, [sid, sig]);
  const [attempt, setAttempt] = useState<string>(saved.attempt || '');
  const boxes = ex.p?.length ? ex.p : null;
  const [given, setGiven] = useState<Given[] | null>(saved.given || null);
  const [tries, setTries] = useState<number>(saved.tries || 0);
  const [solved, setSolved] = useState<boolean>(!!saved.solved);
  const [notes, setNotes] = useState<boolean>(!!saved.attempt);
  const [hints, setHints] = useState<number>(saved.hints || 0);
  const [mode, setMode] = useState<null | 'steps' | 'full' | 'walk'>(saved.mode || null);
  const [wk, setWk] = useState<number>(saved.wk || 1);
  const [k, setK] = useState<number>(saved.k || 0);
  const [helped, setHelped] = useState<boolean>(!!saved.helped); // the walkthrough was open before you solved it
  const [copied, setCopied] = useState(false);
  const [stuck, setStuck] = useState<number | null>(saved.stuck ?? null);
  const [wrongAt, setWrongAt] = useState<number | null>(saved.wrongAt ?? null);
  // exercises whose answer is MIPS code get a live runner
  const model = useMemo(() => modelCode(ex), [ex]);
  const suggested = useMemo(() => model ? guessStart(model) : null, [model]);
  const [start, setStart] = useState<Start | null>(saved.start || suggested);
  const [showModel, setShowModel] = useState<boolean>(!!saved.showModel);
  useEffect(() => {
    const custom = start && suggested && JSON.stringify(start) !== JSON.stringify(suggested) ? start : undefined;
    writeSaved(sid, sig, attempt || hints || mode || custom || given ? { attempt, given: given || undefined, tries: tries || undefined, solved: solved || undefined, hints, mode, k, stuck, wrongAt, helped: helped || undefined, start: custom, showModel: showModel || undefined, wk: wk > 1 ? wk : undefined } : null);
  }, [sid, sig, attempt, hints, mode, k, stuck, wrongAt, start, showModel, suggested, wk, given, tries, solved, helped]);
  const hl = ex.hint ? (Array.isArray(ex.hint) ? ex.hint : [ex.hint]) : [];
  const ans = Array.isArray(ex.a) ? ex.a : [ex.a];
  const done = mode === 'steps' && k >= ans.length;
  function grade(g: number, at?: number | null) {
    const alone = g === 1 && !hints && !helped && mode !== 'walk'; onGrade?.(g, alone);
    update(st => {
      const kk = tkey(course, topic); const t = (st.topics[kk] ||= { opened: Date.now() }); (t.ex ||= {})[String(i)] = g; t.exAt = Date.now(); if (g === 1 && !alone) (t.helped ||= {})[String(i)] = 1; else if (t.helped) delete t.helped[String(i)];
      st.log.push({ at: Date.now(), course, kind: 'ex', topic, ok: g });
      if (g < 1) st.mistakes.push({ at: Date.now(), course, topic, text: plain(ex.q).slice(0, 200) + (at != null ? ` — went wrong at step ${at + 1}: ${plain(typeof ans[at] === 'string' ? ans[at] : '(diagram step)').slice(0, 120)}` : '') + (attempt ? ` — my attempt: ${attempt.slice(0, 120)}` : '') });
    });
  }
  function match(ok: boolean) {
    if (!ok) { if (stuck == null) setStuck(k); setWrongAt(k); } else setWrongAt(null);
    const nk = k + 1; setK(nk);
    if (nk >= ans.length) { const first = ok ? stuck : (stuck ?? k); grade(first == null ? 1 : first === 0 ? 0 : .5, first); }
  }
  const reset = () => { setMode(null); setK(0); setStuck(null); setWrongAt(null); setWk(1); };
  return (
    <div className={'ex' + (prev === 1 ? ' good' : prev === 0 ? ' miss' : prev != null ? ' part' : '')}>
      <div className="ex-top">
        <span className="ex-n">{i + 1}</span>
        {level != null && <span className={'lvl l' + level} title="Difficulty level 1–5">L{level}</span>}
        {ex.src && <span className="src">{ex.src}</span>}
        {ex.board && <span className="src">board</span>}
        {prev != null && <span className="ex-prev">{prev === 1 ? (s.topics[tkey(course, topic)]?.helped?.[String(i)] ? 'Solved with help' : 'Solved') : prev === 0 ? 'Missed last time' : 'Partly'}</span>}
      </div>
      <F s={ex.q} as="div" className="ex-q" />
      {ex.pre && <Html html={bodyHTML([ex.pre])} className="ex-pre body" />}
      {model && start ? <>
        <textarea className="ex-try code" rows={Math.max(4, Math.min(16, attempt.split('\n').length + 1))} spellCheck={false} value={attempt}
          onChange={e => setAttempt(e.target.value)} onKeyDown={e => codeKeys(e, setAttempt)} placeholder={'Write your MIPS here, one instruction per line, e.g.\nadd $t0, $s1, $s2'} aria-label="Your MIPS code" />
        <StartEditor value={start} onChange={setStart} onReset={() => setStart(suggested)} />
        <CodeRunner code={attempt} start={start} title="Your code" />
      </> : boxes ? <><Near><AnswerBox parts={boxes} note={ex.pn} given={given} onGiven={setGiven} tries={tries} solved={solved} onTry={() => setTries(t => t + 1)}
        onSolved={() => { if (!solved) { setSolved(true); grade(tries || hints || mode ? .5 : 1); } }} onAgain={() => { setGiven(null); setTries(0); setSolved(false); setHints(0); setHelped(false); reset(); }}
        actions={!notes && !solved && <button type="button" className="btn ghost sm" onClick={() => setNotes(true)}>Write notes</button>} /></Near>
        {notes && <textarea className="ex-try ex-notes" rows={2} value={attempt} onChange={e => setAttempt(e.target.value)} placeholder="Your working…" />}</>
      : <textarea className="ex-try" rows={2} value={attempt} onChange={e => setAttempt(e.target.value)} placeholder="Work it out on paper or here first…" />}
      {!mode && <div className="ex-actions">
        {hints < hl.length && <button className="btn ghost" onClick={() => setHints(h => h + 1)}>{hl.length > 1 ? `Hint ${hints + 1} of ${hl.length}` : 'Hint'}</button>}
        {ex.walk && <button className="btn ghost" onClick={() => { setHelped(true); setMode('walk'); }}>Walk me through it</button>}
        <button className={'btn ' + (boxes ? 'ghost' : 'primary')} onClick={() => { setMode('steps'); setK(0); }}>{boxes ? 'Compare step by step' : 'Check my work step by step'}</button>
        <button className="btn ghost" onClick={() => setMode('full')}>Show full solution</button>
      </div>}
      <button type="button" className="ask-teacher" onClick={async () => { setCopied(await copy(forTeacher({ course, topic, ex, attempt: attempt || (given ? given.map(x => typeof x === 'string' ? x : JSON.stringify(x)).join(' ; ') : ''), hints, stuck, seen: !!mode || solved }))); setTimeout(() => setCopied(false), 4000); }}>{copied ? 'Copied. Paste it into Claude.' : 'Ask my teacher'}</button>
      <AnimatePresence>
        {hints > 0 && !mode && <motion.div className="hints" initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }} exit={{ opacity: 0, height: 0 }}>
          {hl.slice(0, hints).map((h, j) => <p key={j}>{hl.length > 1 && <b className="hint-n">Hint {j + 1}</b>}<F s={h} /></p>)}
        </motion.div>}
      </AnimatePresence>
      {mode === 'steps' && <div className="coach">
        <ol className="steps">{ans.slice(0, Math.min(k + 1, ans.length)).map((a, j) => (
          <motion.li key={j} initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }} className={(j === stuck ? 'stuck ' : '') + (j < k ? 'past' : 'cur')}>
            <Step a={a} />
          </motion.li>))}</ol>
        {!done && <div className="coach-q">
          <span>Step {k + 1} of {ans.length}: does your work match this step?</span>
          <button className="btn s-good" onClick={() => match(true)}>Yes, same</button>
          <button className="btn s-miss" onClick={() => match(false)}>No, mine differs</button>
        </div>}
        {wrongAt != null && !done && <div className="coach-tip">Step {wrongAt + 1} is where your work went off. Re-do it from that step on paper with the line above in mind, then compare the next step.{hl.length > 0 && <> Hint: <F s={hl[0]} /></>}</div>}
        {done && (ex.walk ? <Walkthrough walk={ex.walk} shown={wk} onShow={setWk} /> : <KeyBlock items={ex.key} />)}
        {done && <motion.div className="coach-end" initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
          {stuck == null ? <b>Every step matched. Marked as solved.</b> : <b>You first went off at step {stuck + 1}. Logged in your mistakes so this exercise comes back.</b>}
          <div className="self"><span>Change the mark:</span>
            <button className={'btn s-miss' + (prev === 0 ? ' on' : '')} onClick={() => grade(0, stuck)}>Missed</button>
            <button className={'btn s-part' + (prev === .5 ? ' on' : '')} onClick={() => grade(.5, stuck)}>Partly</button>
            <button className={'btn s-good' + (prev === 1 ? ' on' : '')} onClick={() => grade(1)}>Got it</button>
            <button className="btn ghost" onClick={reset}>Try again</button></div>
        </motion.div>}
      </div>}
      {mode === 'walk' && ex.walk && <motion.div className="sol" initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }}>
        <Walkthrough walk={ex.walk} shown={wk} onShow={setWk} />
        {wk >= ex.walk.steps.length && <div className="self"><span>How did you do?</span>
          <button className={'btn s-miss' + (prev === 0 ? ' on' : '')} onClick={() => grade(0)}>Needed the walkthrough</button>
          <button className={'btn s-part' + (prev === .5 ? ' on' : '')} onClick={() => grade(.5)}>Partly</button>
          <button className={'btn s-good' + (prev === 1 ? ' on' : '')} onClick={() => grade(1)}>Had it already</button>
          <button className="btn ghost" onClick={() => setMode('full')}>Show the model answer</button>
          <button className="btn ghost" onClick={reset}>Hide</button></div>}
      </motion.div>}
      {mode === 'full' && <motion.div className="sol" initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }}>
        <ol>{ans.map((a, j) => <li key={j}><Step a={a} /></li>)}</ol>
        {model && start && (showModel
          ? <><CodeRunner code={model} start={start} title="Model answer (same start values as yours)" /><button type="button" className="btn sm ghost" onClick={() => setShowModel(false)}>Hide the model run</button></>
          : <button type="button" className="btn sm" onClick={() => setShowModel(true)}>Run the model answer with the same start values</button>)}
        {ex.walk ? <Walkthrough walk={ex.walk} shown={wk} onShow={setWk} /> : <KeyBlock items={ex.key} />}
        <div className="self"><span>How did you do?</span>
          <button className={'btn s-miss' + (prev === 0 ? ' on' : '')} onClick={() => grade(0)}>Missed it</button>
          <button className={'btn s-part' + (prev === .5 ? ' on' : '')} onClick={() => grade(.5)}>Partly</button>
          <button className={'btn s-good' + (prev === 1 ? ' on' : '')} onClick={() => grade(1)}>Got it</button>
          <button className="btn ghost" onClick={reset}>Hide</button></div>
      </motion.div>}
    </div>
  );
}

/** Difficulty 1–5 estimate from the exercise text and solution length. */
export function levelOf(ex: Ex) {
  const q = plain(ex.q), n = (Array.isArray(ex.a) ? ex.a : [ex.a]).length;
  let l = n <= 1 ? 1 : n <= 2 ? 2 : n <= 4 ? 3 : 4;
  if (/exam|past paper|sheet|final|prove|show that|design/i.test(q + (ex.src || ''))) l = Math.max(l, 4);
  if (/trap|variant|why does|explain why|which of/i.test(q) && l >= 3) l = 5;
  return Math.min(5, l);
}
