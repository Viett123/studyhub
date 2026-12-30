import { useMemo, useState } from 'react';
import { go, href } from '../lib/router';
import { getState, update, useAppState } from '../lib/store';
import type { AppState } from '../lib/types';
import { answered, canClimb, example, freshClimb, levels, LEVELS, need, pick, readExample, type ClimbSave } from './climb.ts';
import { COURSES, type CourseId, type Deck, type Outcome, type Q } from './data.ts';
import { Mug, type Mood } from './Mug';
import { Aids, Card, Question, Solution } from './Question';

const of = (s: AppState, c: CourseId, t: number): ClimbSave => ({ ...freshClimb(), ...s.climb?.[c]?.[t] });
const save = (c: CourseId, t: number, f: (x: ClimbSave) => void) => update(s => { const x = of(s, c, t); x.used = [...x.used]; f(x); ((s.climb ||= {})[c] ||= {})[t] = x; });

const Ladder = ({ lv, ok, n, done }: { lv: number; ok: number; n: number; done?: boolean }) => <ol className="cl-ladder" aria-label="Levels">{LEVELS.map((l, i) => { const st = done || i < lv ? 'past' : i === lv ? 'now' : ''; return <li key={l} className={st} aria-current={i === lv && !done ? 'step' : undefined}><b>{l}</b>{i > 0 && <span aria-label={st === 'now' ? `${ok} of ${n} right` : undefined}>{Array.from({ length: i === lv ? n : 2 }, (_, k) => <i key={k} className={st === 'past' || (st === 'now' && k < ok) ? 'on' : ''} />)}</span>}</li>; })}</ol>;

export function Climb({ deck, course, topic, exam }: { deck: Deck; course: CourseId; topic: number; exam?: string }) {
  const s = useAppState(), t = deck.tp?.[topic], back = `/ovaltine/${course}`, l = useMemo(() => levels(deck, topic), [deck, topic]), now = of(s, course, topic);
  // the page keeps showing the state from before the answer until "Next question"
  const [c, setC] = useState(now), [k, setK] = useState(0), [mark, setMark] = useState<Outcome | 'wrong' | ''>(''), [news, setNews] = useState(''), [beat, setBeat] = useState(0);
  const step = () => { setC(of(getState(), course, topic)); setK(x => x + 1); setMark(''); scrollTo({ top: 0 }); };
  const q = useMemo(() => c.done ? undefined : c.lv ? pick(l, c, getState()) : example(l, c), [k, deck, topic]), n = c.lv ? need(l, c) : 0;
  if (!t || !canClimb(deck, topic)) return <div className="page ov"><h1 className="ov-h">There aren't enough questions to climb here</h1><a className="btn" href={href(back)}>Back to {COURSES[course].name}</a></div>;
  const again = () => { save(course, topic, x => { const u = x.used; Object.assign(x, freshClimb(), { used: u }); delete x.done; x.ex = undefined; }); setNews(''); step(); };
  if (c.done || !q) { const list = topicsToClimb(deck, s, course), nx = list.find(x => x.i !== topic && !x.c.done);
    return <div className="page ov ov-end"><Mug value={1} size={148} mood="happy" beat={1} label="Topic climbed" /><h1 className="ov-h">You're at the top.</h1>
      <p className="ov-lead"><b>{t.n}</b>: from the solved example to exam level. In Arena it now comes mixed with the other topics. There you have to see for yourself which kind of question it is, as in the exam.</p>
      <div className="ov-do center"><a className="btn primary" href={href(back + '/arena')}>Go to Arena</a>{nx && <a className="btn" href={href(`${back}/climb/${nx.i}`)}>Climb next: {nx.n}</a>}<button type="button" className="btn" onClick={again}>Climb it again</button></div></div>; }
  const mood: Mood = mark === 'clean' || mark === 'helped' ? 'happy' : mark ? 'hmm' : 'calm';
  const onMark = (m: Outcome | 'wrong', slip = false) => { setMark(m); if (m === 'wrong') return; if (m !== 'missed') setBeat(b => b + 1); let r = ''; save(course, topic, x => { r = answered(l, x, q, m, slip); });
    const to = of(getState(), course, topic).lv; setNews(r === 'up' ? `Level up. Next: ${LEVELS[to]}.` : r === 'done' ? 'That was the last one.' : r === 'down' ? to ? `Two misses, so one step back to ${LEVELS[to]}. Then up again.` : 'Two misses. Look at another solved example first.' : ''); };
  return <div className="page ov ov-run ov-climb">
    <div className="ov-top"><button type="button" className="btn sm ghost" onClick={() => go(back)}>Stop</button><h1 className="cl-h"><small>Climb</small>{t.n}</h1><Mug value={(c.lv + (n ? c.ok / n : 0)) / 4} size={60} mood={mood} beat={beat} label={`Level ${c.lv + 1} of 4`} /></div>
    <Ladder lv={c.lv} ok={Math.min(n, c.ok + (mark === 'clean' ? 1 : 0))} n={n} />
    {c.lv === 0 ? <Shown key={k} deck={deck} q={q} course={course} onNext={() => { save(course, topic, x => readExample(l, x, q)); setNews(''); step(); }} />
      : <Question key={k + q.id} deck={deck} q={q} course={course} exam={exam} onNext={step} onMark={onMark} />}
    {mark && mark !== 'wrong' && news && <div className={'ar-news' + (news.startsWith('Two') ? ' cl-back' : '')} role="status"><p><b>{news}</b></p></div>}
  </div>;
}

/** The solved example: you read it, nothing to type. */
function Shown({ deck, q, course, onNext }: { deck: Deck; q: Q; course: CourseId; onNext: () => void }) {
  return <article className="ov-question"><header className="ov-meta"><span>Solved example</span>{q.s && <span>{q.s}</span>}</header>
    <p className="cl-read">Read this one slowly and ask yourself why each step is allowed. The next ones are yours.</p>
    <Card html={q.q} className="ov-q" /><Solution q={{ ...q, e: q.e.slice(q.h || 0).length ? q.e.slice(q.h || 0) : q.e }} steps={q.e.length - (q.h || 0) > 2} />
    <Aids deck={deck} q={q} course={course} on /><div className="ov-do"><button type="button" className="btn primary" onClick={onNext}>Now let me try</button></div></article>;
}

interface Item { i: number; n: string; c: ClimbSave }
/** The topics on the final if the lecturer named them, or else the ones already started and then the next new ones. */
export function topicsToClimb(deck: Deck, s: AppState, course: CourseId): Item[] {
  const all = (deck.tp || []).map((t, i) => ({ i, n: t.n, c: of(s, course, i) })).filter(x => canClimb(deck, x.i));
  if (deck.ex) return deck.ex.map(i => all.find(x => x.i === i)).filter((x): x is Item => !!x);
  const begun = all.filter(x => x.c.used.length && !x.c.done).sort((x, y) => y.c.at - x.c.at); return [...begun, ...all.filter(x => !x.c.used.length)].slice(0, Math.max(5, begun.length));
}
/** On the course page. */
export function ClimbList({ deck, course }: { deck: Deck; course: CourseId }) {
  const s = useAppState(), list = topicsToClimb(deck, s, course); if (!list.length) return null;
  return <section><h2 className="ov-sub">Climb one topic</h2><p className="cl-line">For a topic that's new or shaky: a solved example first, then easy, medium and exam level. {deck.ex ? 'These are the topics on the final.' : 'Pick any other topic in the topic map below.'}</p>
    <ul className="ov-papers cl-list">{list.map(x => <li key={x.i}><div><b>{x.n}</b><span>{x.c.done ? 'At the top' : x.c.used.length ? `Next: ${LEVELS[x.c.lv]}` : 'Not started'}</span></div><i className="cl-pips" aria-hidden>{LEVELS.map((_, k) => <i key={k} className={x.c.done || k < x.c.lv ? 'on' : ''} />)}</i><a className="btn sm" href={href(`/ovaltine/${course}/climb/${x.i}`)} aria-label={`Climb ${x.n}`}>{x.c.done ? 'Open' : x.c.used.length ? 'Continue' : 'Start'}</a></li>)}</ul></section>;
}
