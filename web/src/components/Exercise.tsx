import { useEffect, useMemo, useState } from 'react';
import { readSaved, sigOf, writeSaved } from '../lib/saved';
import { CodeRunner, StartEditor, codeKeys, guessStart, modelCode, type Start } from './CodeRunner';
import { AnimatePresence, motion } from 'motion/react';
import type { Exercise as Ex } from '../lib/types';
import { plain, tkey, bodyHTML } from '../lib/learn';
import { update, useAppState } from '../lib/store';
import { F, Html } from './ui';

/** "Detailed key": the method and reasoning behind a solution. */
export function KeyBlock({ items }: { items?: any[] }) {
  if (!items || !items.length) return null;
  return <div className="key"><div className="key-h">Detailed key</div>{items.map((a, j) => typeof a === 'string' ? <F key={j} s={a} as="p" /> : <Html key={j} html={bodyHTML([a])} />)}</div>;
}
function Step({ a }: { a: any }) { return typeof a === 'string' ? <F s={a} /> : <Html html={bodyHTML([a])} />; }

/** An exercise with a built-in coach: try it, then check your work one step at a time.
 *  The first step that does not match is recorded, so the mistake log says where you went wrong. */
export function Exercise({ ex, i, course, topic, level }: { ex: Ex; i: number; course: string; topic: string; level?: number }) {
  const s = useAppState();
  const prev = s.topics[tkey(course, topic)]?.ex?.[String(i)];
  // what you typed / revealed survives a refresh; it resets only if this question is edited
  const sid = `ex:${course}:${topic}:${i}`;
  const sig = useMemo(() => sigOf([ex.q, ex.a]), [ex]);
  const saved = useMemo(() => readSaved<any>(sid, sig) || {}, [sid, sig]);
  const [attempt, setAttempt] = useState<string>(saved.attempt || '');
  const [hints, setHints] = useState<number>(saved.hints || 0);
  const [mode, setMode] = useState<null | 'steps' | 'full'>(saved.mode || null);
  const [k, setK] = useState<number>(saved.k || 0);
  const [stuck, setStuck] = useState<number | null>(saved.stuck ?? null);
  const [wrongAt, setWrongAt] = useState<number | null>(saved.wrongAt ?? null);
  // exercises whose answer is MIPS code get a live runner
  const model = useMemo(() => modelCode(ex), [ex]);
  const suggested = useMemo(() => model ? guessStart(model) : null, [model]);
  const [start, setStart] = useState<Start | null>(saved.start || suggested);
  const [showModel, setShowModel] = useState<boolean>(!!saved.showModel);
  useEffect(() => {
    const custom = start && suggested && JSON.stringify(start) !== JSON.stringify(suggested) ? start : undefined;
    writeSaved(sid, sig, attempt || hints || mode || custom ? { attempt, hints, mode, k, stuck, wrongAt, start: custom, showModel: showModel || undefined } : null);
  }, [sid, sig, attempt, hints, mode, k, stuck, wrongAt, start, showModel, suggested]);
  const hl = ex.hint ? (Array.isArray(ex.hint) ? ex.hint : [ex.hint]) : [];
  const ans = Array.isArray(ex.a) ? ex.a : [ex.a];
  const done = mode === 'steps' && k >= ans.length;
  function grade(g: number, at?: number | null) {
    update(st => {
      const kk = tkey(course, topic); const t = (st.topics[kk] ||= { opened: Date.now() }); (t.ex ||= {})[String(i)] = g; t.exAt = Date.now();
      st.log.push({ at: Date.now(), course, kind: 'ex', topic, ok: g });
      if (g < 1) st.mistakes.push({ at: Date.now(), course, topic, text: plain(ex.q).slice(0, 200) + (at != null ? ` — went wrong at step ${at + 1}: ${plain(typeof ans[at] === 'string' ? ans[at] : '(diagram step)').slice(0, 120)}` : '') + (attempt ? ` — my attempt: ${attempt.slice(0, 120)}` : '') });
    });
  }
  function match(ok: boolean) {
    if (!ok) { if (stuck == null) setStuck(k); setWrongAt(k); } else setWrongAt(null);
    const nk = k + 1; setK(nk);
    if (nk >= ans.length) { const first = ok ? stuck : (stuck ?? k); grade(first == null ? 1 : first === 0 ? 0 : .5, first); }
  }
  const reset = () => { setMode(null); setK(0); setStuck(null); setWrongAt(null); };
  return (
    <div className={'ex' + (prev === 1 ? ' good' : prev === 0 ? ' miss' : prev != null ? ' part' : '')}>
      <div className="ex-top">
        <span className="ex-n">{i + 1}</span>
        {level != null && <span className={'lvl l' + level} title="Difficulty level 1–5">L{level}</span>}
        {ex.src && <span className="src">{ex.src}</span>}
        {ex.board && <span className="src">board</span>}
        {prev != null && <span className="ex-prev">{prev === 1 ? 'Solved' : prev === 0 ? 'Missed last time' : 'Partly'}</span>}
      </div>
      <F s={ex.q} as="div" className="ex-q" />
      {model && start ? <>
        <textarea className="ex-try code" rows={Math.max(4, Math.min(16, attempt.split('\n').length + 1))} spellCheck={false} value={attempt}
          onChange={e => setAttempt(e.target.value)} onKeyDown={e => codeKeys(e, setAttempt)} placeholder={'Write your MIPS here, one instruction per line, e.g.\nadd $t0, $s1, $s2'} aria-label="Your MIPS code" />
        <StartEditor value={start} onChange={setStart} onReset={() => setStart(suggested)} />
        <CodeRunner code={attempt} start={start} title="Your code" />
      </> : <textarea className="ex-try" rows={2} value={attempt} onChange={e => setAttempt(e.target.value)} placeholder="Work it out on paper or here first…" />}
      {!mode && <div className="ex-actions">
        {hints < hl.length && <button className="btn ghost" onClick={() => setHints(h => h + 1)}>{hints ? 'Next hint' : 'Hint'}</button>}
        <button className="btn primary" onClick={() => { setMode('steps'); setK(0); }}>Check my work step by step</button>
        <button className="btn ghost" onClick={() => setMode('full')}>Show full solution</button>
      </div>}
      <AnimatePresence>
        {hints > 0 && !mode && <motion.div className="hints" initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }} exit={{ opacity: 0, height: 0 }}>
          {hl.slice(0, hints).map((h, j) => <F key={j} s={h} as="p" />)}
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
        {done && <KeyBlock items={ex.key} />}
        {done && <motion.div className="coach-end" initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
          {stuck == null ? <b>Every step matched. Marked as solved.</b> : <b>You first went off at step {stuck + 1}. Logged in your mistakes so this exercise comes back.</b>}
          <div className="self"><span>Change the mark:</span>
            <button className={'btn s-miss' + (prev === 0 ? ' on' : '')} onClick={() => grade(0, stuck)}>Missed</button>
            <button className={'btn s-part' + (prev === .5 ? ' on' : '')} onClick={() => grade(.5, stuck)}>Partly</button>
            <button className={'btn s-good' + (prev === 1 ? ' on' : '')} onClick={() => grade(1)}>Got it</button>
            <button className="btn ghost" onClick={reset}>Try again</button></div>
        </motion.div>}
      </div>}
      {mode === 'full' && <motion.div className="sol" initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }}>
        <ol>{ans.map((a, j) => <li key={j}><Step a={a} /></li>)}</ol>
        {model && start && (showModel
          ? <><CodeRunner code={model} start={start} title="Model answer (same start values as yours)" /><button type="button" className="btn sm ghost" onClick={() => setShowModel(false)}>Hide the model run</button></>
          : <button type="button" className="btn sm" onClick={() => setShowModel(true)}>Run the model answer with the same start values</button>)}
        <KeyBlock items={ex.key} />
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
