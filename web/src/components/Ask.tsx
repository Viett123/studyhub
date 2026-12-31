import { useRef, useState } from 'react';
import { motion } from 'motion/react';
import type { Conf, Mcq } from '../lib/types';
import { plain, schedule, shuffle } from '../lib/learn';
import { update } from '../lib/store';
import { recordMcq, McqFeedback } from './Mcq';
import { firstLine, norm, sameTerm, type Q } from './Checkpoint';
import { F } from './ui';
import { WordBox } from './WordBox';

const SURE: [Conf['c'], string][] = [[2, "I'm sure"], [1, 'I think so'], [0, 'Guessing']];
export const NOTE = (c: number, ok: boolean) => ok ? (c === 2 ? 'Right, and you knew it.' : c === 1 ? 'Right. You know this better than you think.' : 'Right, but it was a guess, so it comes back soon.') : c === 2 ? "You were sure, and it's wrong. This is the most useful kind of mistake: it goes to the top of your list." : 'Not yet. It comes back soon.';

/** One question: choose, say how sure you are, then see. The answer is only shown after you commit. */
export function Ask({ q, mcq, course, topic, n, auto, onDone }: { q?: Q; mcq?: Mcq; course: string; topic: string; n?: string; auto?: boolean; onDone?: (ok: boolean, sure: number) => void }) {
  const [opts] = useState<string[]>(() => mcq ? shuffle(mcq.options) : q!.type === 'mcq' ? q!.options : []);
  const ans = mcq ? mcq.options[0] : q!.answer; const [pick, setPick] = useState(''); const [res, setRes] = useState<{ ok: boolean; c: number } | null>(null);
  const sure = useRef<HTMLButtonElement>(null);
  const typed = !!q && q.type === 'type'; const before = useRef<ReturnType<typeof schedule> | undefined>(undefined);
  /** He typed the same thing in other words: count it as right and take the miss back. */
  function mineWasRight() {
    if (!res || res.ok || !q) return; const id = q.card.id, c = res.c as Conf['c'];
    update(st => {
      const last = (st.conf || []).filter(x => x.id === id).pop(); if (last) { last.ok = 1; last.c = c; }
      st.cards[id] = schedule(before.current, c === 0 ? 'hard' : 'good'); const l = [...st.log].reverse().find(x => x.kind === 'check' && x.course === course); if (l) l.ok = 1;
    });
    setRes({ ok: true, c });
  }
  function commit(c: Conf['c'], none = false) {
    if (res || (!none && !pick.trim())) return;
    const ok = !none && (typed ? sameTerm(pick, ans) : pick === ans); setRes({ ok, c });
    const id = mcq ? 'm:' + mcq.id : q!.card.id, tp = mcq ? mcq.topic : q!.card.topic || topic;
    if (mcq) recordMcq(course, mcq, ok ? 1 : 0);
    update(st => {
      if (q) before.current = st.cards[id] && { ...st.cards[id] };
      (st.conf ||= []).push({ at: Date.now(), course, topic: tp, id, q: plain(mcq ? mcq.q : q!.card.front).slice(0, 240), a: plain(ans).slice(0, 200), c: none ? 0 : c, ok: ok ? 1 : 0 });
      if (q) { st.cards[id] = schedule(st.cards[id], !ok ? 'again' : c === 0 ? 'hard' : 'good'); st.log.push({ at: Date.now(), course, kind: 'check', topic: tp, ok: ok ? 1 : 0 }); }
    });
    onDone?.(ok, c);
  }
  const full = q ? q.card.back.split('\n') : [];
  return <div className={'ask' + (res ? (res.ok ? ' ok' : ' no') : '')}>
    <div className="ask-q">{n && <span className="ask-n">{n}</span>}<div><F s={mcq ? mcq.q : q!.card.kind === 'table' ? `What belongs to **${q!.card.front.replace(/\*\*/g, '')}**?` : q!.card.front} />{q?.card.hint && !typed && <small className="muted"> ({plain(q.card.hint)})</small>}{mcq?.code && <pre className="mcq-code">{mcq.code}</pre>}</div></div>
    {typed ? <WordBox className="ask-in" ans={ans} value={pick} disabled={!!res} auto={auto} onChange={setPick} onEnter={() => sure.current?.focus()} />
      : <div className="ask-opts" role="radiogroup">{opts.map(o => <button key={o} role="radio" aria-checked={pick === o} disabled={!!res} className={res ? (o === ans ? 'right' : o === pick ? 'wrong' : 'dim') : pick === o ? 'on' : ''} onClick={() => setPick(o)}><F s={o} /></button>)}</div>}
    {!res ? <div className="ask-sure"><span>{pick.trim() ? 'How sure are you?' : typed ? 'Type an answer, then say how sure you are.' : 'Pick an answer, then say how sure you are.'}</span>
      {SURE.map(([c, l]) => <button key={c} ref={c === 2 ? sure : undefined} className={'btn sm' + (c === 2 ? ' primary' : '')} disabled={!pick.trim()} onClick={() => commit(c)}>{l}</button>)}
      <button className="btn sm ghost" onClick={() => commit(0, true)}>I don't know</button></div>
      : <motion.div className="ask-fb" initial={{ opacity: 0, y: 4 }} animate={{ opacity: 1, y: 0 }}>
        <p className="ask-v">{NOTE(res.c, res.ok)}</p>
        {typed && !res.ok && pick.trim() && <button className="btn sm mine" onClick={mineWasRight}>I typed the same thing</button>}
        {mcq ? <McqFeedback q={mcq} pick={pick ? mcq.options.indexOf(pick) : null} /> : <>
          <p><b>Answer:</b> <F s={full[0]} /></p>{full.slice(1).map((l, i) => <F key={i} s={l} as="p" />)}
          {(q!.card.why || '').split('\n').filter(l => l && norm(l) !== norm(firstLine(q!.card.back))).map((l, i) => <F key={'w' + i} s={l} as="p" className="muted" />)}</>}
      </motion.div>}
  </div>;
}

/** A few questions, one on screen at a time. */
export function AskRun({ qs, mcqs, course, topic, onEnd, onEach }: { qs?: Q[]; mcqs?: Mcq[]; course: string; topic: string; onEnd: () => void; onEach?: (ok: boolean, sure: number) => void }) {
  const [i, setI] = useState(0), [done, setDone] = useState(false); const N = (qs || mcqs)!.length; const next = i + 1 < N;
  return <><Ask key={i} auto={i > 0} q={qs?.[i]} mcq={mcqs?.[i]} course={course} topic={topic} n={`${i + 1}/${N}`} onDone={(ok, c) => { setDone(true); onEach?.(ok, c); if (!next) onEnd(); }} />
    {done && next && <button className="btn" autoFocus onClick={() => { setI(i + 1); setDone(false); }}>Next question</button>}</>;
}
