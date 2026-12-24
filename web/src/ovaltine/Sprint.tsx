import { useEffect, useRef, useState } from 'react';
import { href } from '../lib/router';
import { update, useAppState } from '../lib/store';
import { Answer } from './Answer';
import type { Given } from './check.ts';
import { COURSES, quick, record, type CourseId, type Deck, type Q } from './data.ts';
import { Mug, type Mood } from './Mug';
import { Card, check } from './Question';

const LEN = 180000, FULL = 12;
/** Three minutes of short questions, one try each. The clock stops while you read a correction. */
export function Sprint({ deck, course, exam }: { deck: Deck; course: CourseId; exam?: string }) {
  const s = useAppState(), best = s.ovBest?.[course] || 0;
  const [qs, setQs] = useState<Q[] | null>(null), [i, setI] = useState(0), [left, setLeft] = useState(LEN), [given, setGiven] = useState<Given[]>([null]), [res, setRes] = useState<ReturnType<typeof check> | null>(null);
  const [got, setGot] = useState<{ q: Q; ok: boolean }[]>([]), [old, setOld] = useState(0), saved = useRef(false), next = useRef<HTMLButtonElement>(null), clock = useRef(0);
  const q = qs?.[i], judged = !!res && res.verdict !== 'need', wrong = judged && res!.verdict === 'wrong', over = !!qs && (!q || (left <= 0 && !judged)), score = got.filter(x => x.ok).length;
  let row = 0; for (let j = got.length - 1; j >= 0 && got[j].ok; j--) row++;
  useEffect(() => { if (!qs || over || judged) return; let t0 = performance.now(); clock.current = window.setInterval(() => { const t = performance.now(), d = t - t0; t0 = t; setLeft(x => Math.max(0, x - d)); }, 100); return () => clearInterval(clock.current); }, [qs, over, judged]);
  const go = () => { setGiven([null]); setRes(null); setI(x => x + 1); };
  const begin = () => { setQs(quick(deck)); setI(0); setLeft(LEN); setGot([]); setRes(null); setGiven([null]); setOld(best); saved.current = false; scrollTo({ top: 0 }); };
  const submit = (g: Given[] = given) => { if (!q || over) return; if (judged) { if (wrong) go(); return; } const r = check(q, g); setRes(r); if (r.verdict === 'need') return; const ok = r.verdict === 'right'; setGot(x => [...x, { q, ok }]); record(course, q, ok ? 'clean' : 'missed', exam); };
  useEffect(() => { if (judged && !wrong) { const t = setTimeout(go, 650); return () => clearTimeout(t); } if (wrong) next.current?.focus({ preventScroll: true }); }, [judged, wrong, i]);
  useEffect(() => { if (over && !saved.current) { saved.current = true; if (score > best) update(x => { (x.ovBest ||= {})[course] = score; }); } }, [over]);
  useEffect(() => { const k = (e: KeyboardEvent) => { const p = q?.p?.[0], t = e.target as HTMLElement; if (over || judged || e.ctrlKey || e.metaKey || e.altKey || !p || p.s.t !== 'pick' || p.s.ask || /^(INPUT|MATH-FIELD)$/.test(t.tagName)) return; if (/^[1-9]$/.test(e.key) && +e.key <= p.s.o.length) { e.preventDefault(); const g = [+e.key - 1]; setGiven(g); submit(g); } }; addEventListener('keydown', k); return () => removeEventListener('keydown', k); });
  const back = href('/ovaltine/' + course), mood: Mood = judged ? wrong ? 'hmm' : 'happy' : 'calm';
  if (!qs) return <div className="page ov ov-end"><Mug value={best / FULL} size={132} label="Mug" /><h1 className="ov-h">3-minute sprint</h1><p className="ov-lead">Short {COURSES[course].name} questions, one try each. The clock stops while you read a correction, and anything you miss comes back in your reviews.{best > 0 && ` Your best is ${best}.`}</p>
    <div className="ov-do center"><button type="button" className="btn primary" autoFocus onClick={begin}>Start the clock</button><a className="btn" href={back}>Back to {COURSES[course].name}</a></div></div>;
  if (over) { const miss = got.filter(x => !x.ok); return <div className="page ov ov-end"><Mug value={score / FULL} size={132} mood={score > old ? 'happy' : 'calm'} hot={score > old} label={`${score} right`} /><h1 className="ov-h">{score} right in 3 minutes</h1>
    <p className="ov-lead">{score > old ? old ? `A new best. The old one was ${old}.` : 'That is the score to beat.' : `Your best is ${old}.`}</p><Beads list={got.map(x => x.ok ? 'clean' : 'missed')} />
    <div className="ov-do center"><button type="button" className="btn primary" onClick={begin}>Go again</button><a className="btn" href={back}>Back to {COURSES[course].name}</a></div>
    {miss.length > 0 && <section className="ov-miss"><h2>To come back to</h2><ul>{miss.map(({ q }) => <li key={q.id}><a href={href(`/ovaltine/${course}/go/q/${q.id}`)}><small>{deck.chapters[q.c].name}</small><Card html={q.q} /></a></li>)}</ul></section>}</div>; }
  const pick = q!.p![0].s.t === 'pick' && !(q!.p![0].s as any).ask, sec = Math.ceil(left / 1000);
  return <div className="page ov ov-run ov-sprint"><div className="ov-top"><a className="btn sm ghost" href={back}>Stop</a><span className={'ov-secs' + (sec <= 20 ? ' low' : '')} role="timer">{Math.floor(sec / 60)}:{String(sec % 60).padStart(2, '0')}</span>
      <div className="ov-bar time" aria-hidden><i style={{ transform: `scaleX(${left / LEN})` }} /></div><Row n={row} /><span className="ov-count"><b>{score}</b> right</span><Mug value={score / FULL} size={60} mood={mood} beat={score} hot={row >= 3} label={`${score} right`} /></div>
    <article className="ov-question" key={i}><header className="ov-meta"><span>{deck.chapters[q!.c].name}</span></header><Card html={q!.q} className="ov-q" />
      <Answer parts={q!.p!} given={given} set={(_, g) => { if (judged) return; setGiven([g]); setRes(null); if (pick) submit([g]); }} results={res?.r} locked={judged} onEnter={() => submit()} />
      {wrong && <div className="ov-verdict no" role="status"><b>Not this time.</b><span>{res!.r[0].near}</span></div>}{wrong && <section className="ov-sol"><h3>Answer</h3><Card html={q!.a} className="ov-a" /></section>}
      <div className="ov-do">{wrong ? <button type="button" className="btn primary" ref={next} onClick={go}>Next question</button> : <>{!pick && <button type="button" className="btn primary" disabled={judged} onClick={() => submit()}>Check answer</button>}<button type="button" className="btn ghost" disabled={judged} onClick={go}>Skip</button></>}</div></article></div>;
}
/** Shown from three right in a row. */
export const Row = ({ n }: { n: number }) => n >= 3 ? <span className="ov-row" key={n} role="status">{n} in a row</span> : null;
/** One bead per question, in order. */
export const Beads = ({ list }: { list: string[] }) => <div className="ov-beads" role="img" aria-label={`${list.filter(x => x === 'clean').length} right on your own, ${list.filter(x => x === 'helped').length} with help, ${list.filter(x => x === 'missed').length} missed`}>{list.map((o, i) => <i key={i} className={o} style={{ animationDelay: Math.min(i * 45, 1200) + 'ms' }} />)}</div>;
