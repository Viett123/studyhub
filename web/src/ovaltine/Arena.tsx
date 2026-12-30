import { useEffect, useMemo, useState } from 'react';
import { go, href } from '../lib/router';
import { getState, update, useAppState } from '../lib/store';
import type { AppState } from '../lib/types';
import { answeredToday, COURSES, GOAL, type CourseId, type Deck, type Outcome, type Q } from './data.ts';
import { fresh, leave, main, next, pool, reviewNow, setFocus, settle, skip, status, topics, unseen, upgrade, type ArenaSave, type TopicState, type Turn } from './arena.ts';
import { canClimb } from './climb.ts';
import { Mug, type Mood } from './Mug';
import { Question } from './Question';
import { Beads, Row } from './Sprint';

const saved = (s: AppState, c: CourseId): ArenaSave => { s.arena ||= {}; return s.arena[c] = { ...fresh(), ...s.arena[c] }; };
/** Topic names from the deck are long titles; in a sentence the leading "The" goes. */
const lower = (n: string) => n.replace(/^The /, 'the ');
const ago = (t: Turn) => t.ago !== undefined ? `${t.ago} question${t.ago === 1 ? '' : 's'} ago` : !t.days ? 'earlier today' : t.days === 1 ? 'yesterday' : `${t.days} days ago`;
function why(t: Turn): string {
  if (t.kind === 'boss') return 'One try, no hints.'; if (t.kind === 'again') return 'One more time, weakest questions first.'; if (t.kind === 'new') return ''; if (t.kind === 'basic' && t.ago === undefined && t.days === undefined) return 'Still got it?';
  const w = t.why === 'missed' ? `You missed this ${ago(t)}.` : t.why === 'slip' ? `You got this wrong on the first try ${ago(t)}.` : t.why === 'helped' ? `You had this partly right ${ago(t)}.` : t.of ? `You got one like this right ${ago(t)}.` : `You got this right ${ago(t)}. Still got it?`;
  return t.of ? w.replace('You had this', 'You had one like this') + ' Same idea, new question.' : w;
}
const label = (t: Turn, q: Q) => t.kind === 'boss' ? 'Boss' : t.kind === 'review' ? ((t.len || 0) > 1 ? `Review ${t.i! + 1} of ${t.len}` : 'Review') : t.kind === 'again' ? 'Again' : q.b ? 'Basics' : 'New';

export function useArena(deck: Deck, course: CourseId) { const s = useAppState(), a = { ...fresh(), ...s.arena?.[course] }; return useMemo(() => ({ s, a, todo: status(deck, s, a).n, t: topics(deck, s), left: unseen(deck, s, a).length, all: pool(deck, a.focus, a.out).length }), [s, deck, course]); }
/** How far the run is: one count from the first question to the last. */
export const progress = (left: number, all: number) => left ? { v: (all - left) / Math.max(all, 1), text: `${all - left} of ${all} questions seen` } : { v: 1, text: `All ${all} questions seen` };

export function Arena({ deck, course, exam, pickFocus, startReview }: { deck: Deck; course: CourseId; exam?: string; pickFocus?: boolean; startReview?: boolean }) {
  const { s, a, t, left, all } = useArena(deck, course), back = `/ovaltine/${course}`;
  const [turn, setTurn] = useState<Turn | null | undefined>(undefined), [mark, setMark] = useState<Outcome | 'wrong' | ''>(''), [got, setGot] = useState<Outcome[]>([]), [won, setWon] = useState<string[]>([]);
  const [news, setNews] = useState<string[]>([]), [beaten, setBeaten] = useState<Outcome | null>(null), [gone, setGone] = useState(-1), [over, setOver] = useState(false), [focusing, setFocusing] = useState(!!pickFocus), [beat, setBeat] = useState(0), [k, setK] = useState(0);
  const advance = (review?: boolean) => { let x: Turn | null = null; update(st => { const v = saved(st, course); upgrade(deck, st, v); if (review) reviewNow(deck, st, v); x = v.cur && deck.q.some(q => q.id === v.cur!.id) ? v.cur : next(deck, st, v); v.cur = x || undefined; }); setMark(''); setNews([]); setBeaten(null); setTurn(x); setK(i => i + 1); scrollTo({ top: 0 }); };
  useEffect(() => advance(startReview), [deck, course]);
  const onMark = (m: Outcome | 'wrong', slip = false) => {
    setMark(m); if (m === 'wrong' || !turn) return; if (m !== 'missed') setBeat(b => b + 1);
    setGone(-1); const had = new Set(t.filter(x => x.st === 'passed').map(x => x.i));
    update(st => settle(deck, st, saved(st, course), turn, m, Date.now(), slip));
    const now = topics(deck, getState()).filter(x => x.st === 'passed' && !had.has(x.i)).map(x => x.name); setNews(now); setWon(w => [...w, ...now]); setGot(g => [...g, m]); if (turn.kind === 'boss') setBeaten(m);
  };
  const focus = (f: number[]) => { update(st => setFocus(saved(st, course), f)); setFocusing(false); setOver(false); advance(); };
  const wait = status(deck, s, a), r = progress(left, all), day = answeredToday(s, course); let row = 0; for (let j = got.length - 1; j >= 0 && got[j] === 'clean'; j--) row++;
  if (turn === undefined) return null;

  if (focusing) return <div className="page ov ov-run"><Focus deck={deck} t={t} now={a.focus} set={focus} close={() => pickFocus ? go(back) : setFocusing(false)} /></div>;
  if (over || !turn) {
    const free = !turn && !over;
    return <div className="page ov ov-end"><Mug value={Math.max(day / GOAL, .12)} size={148} mood="happy" label={`${day} questions today`} />
      <h1 className="ov-h">{free ? (a.focus.length ? 'Everything in your focus is done.' : `All ${all} questions done.`) : got.length ? 'Good work.' : 'See you soon.'}</h1>
      <p className="ov-lead">{got.length > 0 && <>{got.length} question{got.length === 1 ? '' : 's'} this time, {got.filter(x => x === 'clean').length} right on your own. </>}{free ? 'Nothing is waiting for review right now. Come back tomorrow, or go over your weakest questions once more.' : `${r.text}. ${wait.n ? `${wait.n} question${wait.n === 1 ? '' : 's'} will come back as reviews.` : ''} Arena continues right here next time.`}</p>
      {got.length > 0 && <Beads list={got.slice(-60)} />}
      {won.length > 0 && <p className="ar-won"><b>{won.length === 1 ? 'Topic passed' : `${won.length} topics passed`}</b>{won.slice(0, 8).join(' · ')}{won.length > 8 ? ` and ${won.length - 8} more` : ''}</p>}
      <div className="ov-do center">{free ? <><button type="button" className="btn primary" onClick={() => { update(st => { saved(st, course).again = 1; }); advance(); }}>Go over the weakest</button><button type="button" className="btn" onClick={() => setFocusing(true)}>Change focus</button></> : <button type="button" className="btn primary" onClick={() => { setOver(false); if (!a.cur) advance(); }}>Keep going</button>}{!free && wait.n > 0 && <button type="button" className="btn" onClick={() => { setOver(false); advance(true); }}>Review {Math.min(wait.n, 10)} now</button>}
        <a className="btn" href={href(back)}>Back to {COURSES[course].name}</a></div></div>;
  }
  const q = deck.q.find(x => x.id === turn.id)!, m = t[main(q)], twice = m && (a.miss[String(m.i)] || 0) >= 2 ? lower(m.name) : undefined, mood: Mood = mark === 'clean' || mark === 'helped' ? 'happy' : mark ? 'hmm' : 'calm', ended = mark && mark !== 'wrong';
  return <div className={'page ov ov-run ar k-' + turn.kind}>
    <div className="ov-top"><button type="button" className="btn sm ghost" onClick={() => setOver(true)}>Stop</button>
      <div className="ar-round"><span>{r.text}</span><div className="ov-bar" role="progressbar" aria-valuemin={0} aria-valuemax={100} aria-valuenow={Math.round(r.v * 100)} aria-label={r.text}><i style={{ transform: `scaleX(${r.v})` }} /></div></div>
      <Row n={row} /><button type="button" className="btn sm" onClick={() => setFocusing(true)}>{a.focus.length === 0 ? 'Focus: everything' : a.focus.length === 1 ? 'Focus: ' + deck.chapters[a.focus[0]].name : `Focus: ${a.focus.length} chapters`}</button>
      <Mug value={day / GOAL} size={60} mood={mood} beat={beat} hot={row >= 3} label={`${day} of ${GOAL} questions today`} /></div>
    <div className="ar-line"><p className="ar-tag" key={k}><b>{label(turn, q)}</b>{why(turn) && <span>{why(turn)}</span>}</p>
      {gone >= 0 && t[gone] && <p className="ar-gone" role="status"><span>Left out: <b>{t[gone].name}</b></span><button type="button" className="btn sm" onClick={() => { const g = gone; setGone(-1); update(st => leave(deck, saved(st, course), g, false)); }}>Bring back</button></p>}
      {turn.kind !== 'boss' && !a.chain?.all && <p className="ar-wait">{wait.n ? <><span><b>{wait.n} to review</b>{!a.chain && left > 0 && (wait.next < 2 ? ', starting after this question' : `, next in ${wait.next} questions`)}</span><button type="button" className="btn sm" onClick={() => advance(true)}>Review now</button></> : <span>Nothing to review</span>}</p>}</div>
    <Question key={k + q.id} deck={deck} q={q} course={course} exam={exam} onNext={() => advance()} onMark={onMark}
      arena={{ one: turn.kind === 'boss', help: turn.kind === 'boss' && !ended ? undefined : twice, onSkip: () => { update(st => skip(saved(st, course), turn, main(q))); advance(); },
        topic: m?.name, onOut: m ? () => { const g = m.i; update(st => leave(deck, saved(st, course), g)); advance(); setGone(g); } : undefined }} />
    {mark === 'missed' && twice && canClimb(deck, m.i) && <p className="ar-climb"><span>Missed twice in a row. Easy questions first might help.</span><a className="btn sm" href={href(`/ovaltine/${course}/climb/${m.i}`)}>Climb this topic</a></p>}
    {ended && (news.length > 0 || beaten) && <div className="ar-news" role="status">
      {beaten && <p><b>{beaten === 'clean' ? 'Boss beaten.' : 'The boss wins this one.'}</b>{beaten !== 'clean' && 'It comes back as a review.'}</p>}
      {news.map(n => <p key={n}><b>Topic passed</b>{n}</p>)}</div>}
  </div>;
}

function Focus({ deck, t, now, set, close }: { deck: Deck; t: TopicState[]; now: number[]; set: (f: number[]) => void; close: () => void }) {
  const s = useAppState(), course = deck.course as CourseId, out = s.arena?.[course]?.out || [], [f, setF] = useState(now), chs = [...new Set(t.map(x => x.c))].sort((x, y) => x - y), qs = pool(deck, f, out), left = qs.filter(q => !s.ov?.[q.id]).length;
  return <section className="ar-focus" aria-labelledby="ar-f"><h1 className="ov-h" id="ar-f">What do you want to practise?</h1><p className="ov-lead">Pick everything, or only the chapters you need. Your progress stays either way.</p>
    <button type="button" className={'ar-ch all' + (f.length ? '' : ' on')} aria-pressed={!f.length} onClick={() => setF([])}><b>Everything</b><span>{t.filter(x => x.st === 'passed').length} of {t.length} topics passed</span></button>
    {chs.map(c => { const l = t.filter(x => x.c === c), p = l.filter(x => x.st === 'passed').length, on = f.includes(c); return <button type="button" key={c} className={'ar-ch' + (on ? ' on' : '')} aria-pressed={on} onClick={() => setF(on ? f.filter(x => x !== c) : [...f, c])}><i style={{ width: 100 * p / l.length + '%' }} aria-hidden /><b>{deck.chapters[c].name}</b><span>{p} of {l.length} passed</span></button>; })}
    {deck.ex && (() => { const off = t.map(x => x.i).filter(i => !deck.ex!.includes(i)), on = off.length === out.length && off.every(i => out.includes(i)); return <button type="button" className={'ar-ch all' + (on ? ' on' : '')} aria-pressed={on} onClick={() => { setF([]); update(st => { const a = saved(st, course); a.out = on ? [] : off; a.cur = undefined; }); }}><b>Only the topics on the final</b><span>{on ? 'On. Every other topic is left out until you switch it off.' : `Leaves out ${off.length} topics that aren't on the lecturer's list. Your progress stays.`}</span></button>; })()}
    {out.length > 0 && <p className="ar-outs"><span><b>{out.length} topic{out.length === 1 ? '' : 's'} left out:</b> {out.map(i => t[i]?.name).filter(Boolean).join(', ')}</span><button type="button" className="btn sm" onClick={() => update(st => { saved(st, course).out = []; })}>Bring back all</button></p>}
    <div className="ov-do"><button type="button" className="btn primary" onClick={() => set(f.length === chs.length ? [] : f)}>Start</button><button type="button" className="btn" onClick={close}>Cancel</button><span className="ov-count">{left ? `${left} new question${left === 1 ? '' : 's'}` : 'All seen, reviews only'}</span></div></section>;
}

const SAY: Record<TopicState['st'], string> = { new: 'Not met yet', started: 'Started', weak: 'Missed, not put right yet', passed: 'Passed' };
/** One tile per topic, grouped by chapter. */
export function TopicMap({ deck, course }: { deck: Deck; course: CourseId }) {
  const { t: every, a } = useArena(deck, course), out = a.out || [], t = every.filter(x => !out.includes(x.i)), [at, setAt] = useState<number | null>(null), chs = [...new Set(every.map(x => x.c))].sort((x, y) => x - y), cur = at === null ? undefined : every[at], off = !!cur && out.includes(cur.i), n = (st: TopicState['st']) => t.filter(x => x.st === st).length;
  if (!every.length) return null;
  return <section className="ar-map"><h2 className="ov-sub">Topic map</h2><p className="ar-mapline">{n('passed')} of {t.length} topics passed{n('weak') ? `, ${n('weak')} to put right` : ''}{out.length ? `, ${out.length} left out` : ''}. A topic is passed once you get two different questions on it right on your own.</p>
    <div className="ar-tiles">{chs.map(c => <div key={c}><h3>{deck.chapters[c].name}</h3><ul>{every.filter(x => x.c === c).map(x => <li key={x.i}><button type="button" className={'s-' + (out.includes(x.i) ? 'out' : x.st) + (at === x.i ? ' on' : '')} title={x.name} aria-label={`${x.name}. ${out.includes(x.i) ? 'Left out' : SAY[x.st]}`} aria-pressed={at === x.i} onClick={() => setAt(at === x.i ? null : x.i)} /></li>)}</ul></div>)}</div>
    <p className="ov-key-line ar-key">{(['passed', 'started', 'weak', 'new'] as const).map(k => <span key={k}><i className={'s-' + k} />{SAY[k]}</span>)}{out.length > 0 && <span><i className="s-out" />Left out</span>}</p>
    {cur && <div className="ar-pick"><div><b>{cur.name}</b><span>{off ? 'Left out of Arena' : SAY[cur.st]}. {cur.right} of {cur.all} question{cur.all === 1 ? '' : 's'} right on your own.</span></div><button type="button" className="btn sm" onClick={() => update(st => leave(deck, saved(st, course), cur.i, !off))}>{off ? 'Bring back into Arena' : 'Leave out of Arena'}</button>{canClimb(deck, cur.i) && <a className="btn sm" href={href(`/ovaltine/${course}/climb/${cur.i}`)}>Climb this topic</a>}<a className="btn sm" href={href(`/ovaltine/${course}/go/tp/${cur.i}`)}>Practise this topic</a></div>}</section>;
}

/** The big way in, on the course page and the Ovaltine home. */
export function ArenaDoor({ deck, course }: { deck: Deck; course: CourseId }) {
  const { a, left, all, todo } = useArena(deck, course), r = progress(left, all);
  return <section className="ar-door"><a className="ar-play" href={href(`/ovaltine/${course}/arena`)}><svg viewBox="0 0 24 24" width="30" height="30" aria-hidden><path d="M8 5.2v13.6a.8.8 0 0 0 1.2.7l11-6.8a.8.8 0 0 0 0-1.4l-11-6.8a.8.8 0 0 0-1.2.7z" fill="currentColor" /></svg><span className="ar-sr">{a.n ? 'Continue Arena' : 'Play Arena'}</span></a>
    <div><h2>Arena</h2><p>{a.n ? `${r.text}.` : `All ${all} questions in one run. Everything is mixed, so halfway through you've met every topic. The basics come up most often, and what you miss comes back.`}{a.focus.length > 0 && ` Focus: ${a.focus.map(c => deck.chapters[c].name).join(', ')}.`}</p>
      <span className="ov-bar" aria-hidden><i style={{ transform: `scaleX(${a.n ? r.v : 0})` }} /></span>
      <div className="ov-do"><a className="btn primary" href={href(`/ovaltine/${course}/arena`)}>{a.n ? 'Continue' : 'Play'}</a>{todo > 0 && <a className="btn" href={href(`/ovaltine/${course}/arena/review`)}>Review {Math.min(todo, 10)} now</a>}<a className="btn" href={href(`/ovaltine/${course}/arena/focus`)}>Change focus</a></div></div></section>;
}
