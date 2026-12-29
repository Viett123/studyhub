import { useEffect, useMemo, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import type { Course, Topic } from '../lib/types';
import { bodyHTML, objectivesFor, plain, summaryFor, tkey } from '../lib/learn';
import { exStatus, nextLesson, planClass, trapsFor, type Phase, type Step } from '../lib/coach';
import { getState, update, useAppState } from '../lib/store';
import { href } from '../lib/router';
import { clearSaved, readSaved, writeSaved } from '../lib/saved';
import { F, Html } from '../components/ui';
import { Pip, type Mood } from '../components/Pip';
import { AskRun } from '../components/Ask';
import { HalfDone } from '../components/HalfDone';
import { Exercise, levelOf } from '../components/Exercise';
import { Player, VideoCheck } from '../components/MicroVideos';

const PH: [Phase, string][] = [['warm', 'Warm up'], ['learn', 'Learn'], ['together', 'Together'], ['alone', 'Alone'], ['exit', 'Last check']];
type Tally = { ask: number; right: number; sure: number; alone: number; tried: number };
const ZERO: Tally = { ask: 0, right: 0, sure: 0, alone: 0, tried: 0 };

/** A lesson as a class: one thing on screen, a question after each bite, then example → half-done → alone. */
export function ClassPage({ course, topic }: { course: Course; topic: Topic }) {
  const sid = `class:${course.id}:${topic.id}`; const [run, setRun] = useState(0);
  return <Run key={sid + run} course={course} topic={topic} sid={sid} again={() => { writeSaved(sid, '1', null); clearSaved(`cls:${course.id}:${topic.id}:`); setRun(run + 1); }} />;
}
function Run({ course, topic, sid, again }: { course: Course; topic: Topic; sid: string; again: () => void }) {
  const [steps] = useState<Step[]>(() => planClass(getState(), course, topic));
  const saved = useMemo(() => readSaved<{ id: string; tally: Tally }>(sid, '1'), [sid]);
  const [i, setI] = useState(() => Math.max(0, steps.findIndex(x => x.id === saved?.id)));
  const [ok, setOk] = useState<Record<string, 1>>({}); const [tally, setTally] = useState<Tally>(saved?.tally || ZERO); const [mood, setMood] = useState<[Mood, string] | null>(null);
  const st = steps[i], top = useRef<HTMLDivElement>(null);
  useEffect(() => { update(s => { const t = (s.topics[tkey(course.id, topic.id)] ||= {}); t.opened ||= Date.now(); s.last = { course: course.id, topic: topic.id }; }); }, []); // eslint-disable-line
  useEffect(() => {
    writeSaved(sid, '1', st.k === 'done' ? null : { id: st.id, tally }); setMood(null); window.scrollTo({ top: 0 });
    update(s => { const t = (s.topics[tkey(course.id, topic.id)] ||= {}); if (st.stage) (t.seen ||= {})[st.stage] = 1; if (st.k === 'done') t.classAt = Date.now(); });
  }, [i]); // eslint-disable-line
  useEffect(() => { if (st.k !== 'done') writeSaved(sid, '1', { id: st.id, tally }); }, [tally]); // eslint-disable-line
  const finish = () => setOk(o => ({ ...o, [st.id]: 1 }));
  const each = (right: boolean, c: number) => { setTally(t => ({ ...t, ask: t.ask + 1, right: t.right + +right, sure: t.sure + +(!right && c === 2) })); setMood(right ? ['happy', 'Got it.'] : ['oops', c === 2 ? 'Good catch. Better here than in the exam.' : 'Read the answer once more, slowly.']); };
  const needs = st.k === 'recall' || st.k === 'exit' || st.k === 'mcq' || st.k === 'together' || st.k === 'alone' || (st.k === 'teach' && !!st.q); const ready = !needs || ok[st.id];
  const go = (d: number) => setI(x => Math.min(steps.length - 1, Math.max(0, x + d)));
  useEffect(() => { const k = (e: KeyboardEvent) => { if (e.key === 'Enter' && e.target === document.body && ready && i < steps.length - 1) go(1); }; addEventListener('keydown', k); return () => removeEventListener('keydown', k); });
  const [m, line] = mood || LINES(st);
  return <div className="class" ref={top}>
    <header className="class-top">
      <a className="btn ghost sm" href={href(`/c/${course.id}/t/${topic.id}`)}>Leave class</a>
      <ol className="phases">{PH.filter(([p]) => steps.some(x => x.ph === p)).map(([p, n]) => { const xs = steps.filter(x => x.ph === p), at = xs.indexOf(st), past = steps.lastIndexOf(xs[xs.length - 1]) < i; return (
        <li key={p} className={at >= 0 ? 'on' : past ? 'past' : ''}><span>{n}</span><i><b style={{ width: past ? '100%' : at >= 0 ? `${100 * (at + 1) / xs.length}%` : 0 }} /></i></li>); })}</ol>
    </header>
    <p className="class-name"><span className="tid">{topic.id}</span><F s={topic.title} /></p>
    <AnimatePresence mode="wait"><motion.section key={st.id} className={'cstep k-' + st.k} initial={{ opacity: 0, x: 18 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: -14 }} transition={{ duration: .18 }}>
      <Body st={st} course={course} topic={topic} finish={finish} each={each} tally={tally} setTally={setTally} setMood={setMood} again={again} />
    </motion.section></AnimatePresence>
    {st.k !== 'done' && <footer className="class-bar"><Pip mood={m} say={line} /><div className="class-go">{i > 0 && <button className="btn ghost" onClick={() => go(-1)}>Back</button>}
      <button className={'btn ' + (ready ? 'primary' : 'ghost')} onClick={() => go(1)}>{ready ? 'Continue' : 'Skip this'}</button></div></footer>}
  </div>;
}
const LINES = (st: Step): [Mood, string] => {
  switch (st.k) {
    case 'recall': return ['hi', "First, what's still there from last time? No peeking."];
    case 'goal': return ['hi', "This is where we're going."];
    case 'watch': return ['hi', 'Watch it once. It may stop and ask you something.'];
    case 'idea': return ['think', 'The whole lesson in a few lines. Details come next.'];
    case 'teach': return st.q ? ['think', 'Read this bit, then answer the question below it.'] : ['think', 'One bit at a time.'];
    case 'see': return ['think', 'Same idea, as a picture.'];
    case 'example': return ['hi', 'I do this one. Just follow why each step happens.'];
    case 'together': return ['think', "I did the first half. The rest is yours."];
    case 'trap': return ['oops', 'This is where marks get lost.'];
    case 'alone': return ['hi', 'On your own now. Paper out.'];
    case 'mcq': return ['think', 'Exam style. Decide before you look for clues.'];
    default: return ['hi', 'Last check, then you are done.'];
  }
};

function Body({ st, course, topic, finish, each, tally, setTally, setMood, again }: { st: Step; course: Course; topic: Topic; finish: () => void; each: (ok: boolean, c: number) => void; tally: Tally; setTally: (f: (t: Tally) => Tally) => void; setMood: (m: [Mood, string]) => void; again: () => void }) {
  const run = course.id === 'prog';
  switch (st.k) {
    case 'recall': return <><h1>What do you remember?</h1><AskRun qs={st.qs} course={course.id} topic={topic.id} onEnd={finish} onEach={each} /></>;
    case 'goal': return <><h1>After this class you can</h1><ul className="goals">{objectivesFor(topic).map((o, j) => <F key={j} s={o} as="li" />)}</ul></>;
    case 'watch': return <><h1><F s={st.v.title} /></h1><div className="mv"><Player course={course.id} v={st.v} /><VideoCheck v={st.v} /></div></>;
    case 'idea': return <><h1>The idea</h1><div className="nutshell"><F s={topic.nutshell} as="p" /></div></>;
    case 'teach': return <>{st.of > 1 && <p className="cstep-n">Part {st.n} of {st.of}</p>}<Html html={bodyHTML(st.items)} className="body" runnable={run} />{st.q && <AskRun qs={[st.q]} course={course.id} topic={topic.id} onEnd={finish} onEach={each} />}</>;
    case 'see': return <><h1>See it</h1><Html html={bodyHTML(topic.visual)} className="body" /></>;
    case 'example': return <><h1>Watch one being solved</h1><Html html={bodyHTML(topic.example)} className="body" runnable={run} /></>;
    case 'together': return <><h1>Finish this one</h1><HalfDone course={course.id} topic={topic} i={st.ex} onEnd={(a, b) => { finish(); setMood(a === b ? ['happy', 'Every step matched.'] : ['think', 'Now you know which step to watch.']); }} /></>;
    case 'trap': return <><h1>Common mistakes</h1><ul className="mistakes">{trapsFor(topic).map((x, j) => <F key={j} s={x} as="li" />)}</ul></>;
    case 'mcq': return <><h1>Exam-style questions</h1><AskRun mcqs={st.qs} course={course.id} topic={topic.id} onEnd={finish} onEach={each} /></>;
    case 'alone': return <Alone course={course} topic={topic} pool={st.pool} finish={finish} setTally={setTally} setMood={setMood} />;
    case 'exit': return <><h1>Last check</h1><p className="muted">These come back in a few days, so they stick.</p><AskRun qs={st.qs} course={course.id} topic={topic.id} onEnd={finish} onEach={each} /></>;
    default: return <Done course={course} topic={topic} tally={tally} again={again} />;
  }
}

/** Two solved without any help and you move on. A miss or a hint just means one more. */
function Alone({ course, topic, pool, finish, setTally, setMood }: { course: Course; topic: Topic; pool: number[]; finish: () => void; setTally: (f: (t: Tally) => Tally) => void; setMood: (m: [Mood, string]) => void }) {
  const need = Math.min(2, pool.length), [k, setK] = useState(0), [res, setRes] = useState<Record<number, boolean>>({}), won = Object.values(res).filter(Boolean).length, over = won >= need || Object.keys(res).length >= pool.length;
  function graded(g: number, alone: boolean) {
    const first = !(k in res), r = { ...res, [k]: alone }; setRes(r); setTally(t => ({ ...t, tried: t.tried + +first, alone: t.alone + +alone - +(!first && res[k]) }));
    const w = Object.values(r).filter(Boolean).length; setMood(alone ? [w >= need ? 'cheer' : 'happy', w >= need ? 'Two on your own. That is the real thing.' : 'Solved alone. One more like that.'] : g === 1 ? ['think', 'Right, with some help. Try the next one without.'] : ['think', 'Fine. See where it broke, then take a fresh one.']);
    if (w >= need || Object.keys(r).length >= pool.length) finish();
  }
  const ex = topic.exercises![pool[k]];
  return <><h1>On your own</h1>
    <div className="alone-h"><span className="pips" aria-label={`${won} of ${need} solved alone`}>{Array.from({ length: need }, (_, j) => <i key={j} className={j < won ? 'on' : ''} />)}</span><span>{won} of {need} solved without help. Hints are allowed, but then it counts as "with help".</span></div>
    <Exercise key={pool[k]} slot="cls" ex={ex} i={pool[k]} course={course.id} topic={topic.id} level={levelOf(ex)} onGrade={graded} />
    {k in res && !over && <button className="btn primary" onClick={() => setK(k + 1)}>Next exercise</button>}</>;
}

function Done({ course, topic, tally, again }: { course: Course; topic: Topic; tally: Tally; again: () => void }) {
  const s = useAppState(), ts = s.topics[tkey(course.id, topic.id)], n = topic.exercises?.length || 0; const alone = (topic.exercises || []).filter((_, i) => exStatus(ts, i) === 'alone').length;
  const next = nextLesson(s, course), missed = !!next && !s.topics[tkey(course.id, next.id)]?.classAt && course.topics.indexOf(next) < course.topics.indexOf(topic);
  return <div className="cdone"><Pip mood="cheer" size={92} /><h1>Class finished</h1>
    <ul className="cdone-n">{tally.ask > 0 && <li><b>{tally.right}/{tally.ask}</b>questions right</li>}{tally.tried > 0 && <li><b>{tally.alone}</b>solved without help just now</li>}{n > 0 && <li><b>{alone}/{n}</b>of this lesson's exercises solved alone so far</li>}</ul>
    {tally.sure > 0 && <p className="cdone-w">{tally.sure === 1 ? 'Once' : `${tally.sure} times`} you were sure and it was wrong. {tally.sure === 1 ? 'That question is' : 'Those questions are'} first in your next study session.</p>}
    <h2>Take this with you</h2><ul className="summary">{summaryFor(topic).map((x, j) => <F key={j} s={x} as="li" />)}</ul>
    {missed && <p className="cdone-w">You reached the end of the course. {next!.id} is the first class you left out.</p>}
    <div className="row wrap">{next && next !== topic && <a className="btn primary" href={href(`/c/${course.id}/learn/${next.id}`)}>Next class: {next.id} · {plain(next.title)}</a>}
      {n > alone && <a className="btn" href={href(`/c/${course.id}/check`)}>See what's still open</a>}<a className="btn ghost" href={href(`/c/${course.id}/t/${topic.id}`)}>Open the full lesson</a><button className="btn ghost" onClick={again}>Take the class again</button></div></div>;
}
