import { Sheet } from './Sheet';
import { Law } from './Law';
import { useEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { href } from '../lib/router';
import { readSaved, sigOf, writeSaved } from '../lib/saved';
import { Answer, givenText } from './Answer';
import type { Given } from './check.ts';
import { COURSES, record, type CourseId, type Deck, type Outcome } from './data.ts';
import { Card, check, CopyAI, Points, Solution, WrittenBox } from './Question';

/** Mounts its content only when it comes near the screen: a paper can hold a hundred maths inputs. */
function Near({ children }: { children: ReactNode }) {
  const ref = useRef<HTMLDivElement>(null), [on, set] = useState(false);
  useEffect(() => { const o = new IntersectionObserver(e => { if (e.some(x => x.isIntersecting)) { set(true); o.disconnect(); } }, { rootMargin: '900px' }); o.observe(ref.current!); return () => o.disconnect(); }, []);
  return <div ref={ref} style={on ? undefined : { minHeight: 90 }}>{on && children}</div>;
}
interface P { at: number; given: Record<string, Given[]>; done?: number; self: Record<string, Outcome>; r?: number }

/** A past paper as an exam: 90 or 120 minutes, no feedback until you hand it in. */
export function Paper({ deck, course, c, exam }: { deck: Deck; course: CourseId; c: number; exam?: string }) {
  const qs = useMemo(() => deck.q.filter(q => q.c === c), [deck, c]), id = `ov:paper:${course}:${c}`, sig = useMemo(() => sigOf(qs.map(q => q.id)), [qs]), rev = Math.max(0, ...qs.map(q => q.r || 0)); // questions that ask more than before start empty; a paper handed in before that can be taken again
  const [p, set] = useState<P>(() => { const x = readSaved<P>(id, sig), none: P = { at: 0, given: {}, self: {} }; if (!x || (x.r || 0) >= rev) return x || none; if (x.done) return none; const given = { ...x.given }, self = { ...x.self }; for (const q of qs) if ((q.r || 0) > (x.r || 0)) { delete given[q.id]; delete self[q.id]; } return { ...x, given, self, r: rev }; }), [now, tick] = useState(Date.now()), [ask, setAsk] = useState(false);
  useEffect(() => { writeSaved(id, sig, p.at ? p : null); }, [p, id, sig]);
  useEffect(() => { if (!p.at || p.done) return; const t = setInterval(() => tick(Date.now()), 1000); return () => clearInterval(t); }, [p.at, p.done]);
  const res = useMemo(() => p.done ? Object.fromEntries(qs.filter(q => q.p).map(q => [q.id, check(q, p.given[q.id] || q.p!.map(() => null))])) : {}, [p.done]);
  const MIN = deck.chapters[c].min || deck.min || 90, LEN = MIN * 60000, back = href('/ovaltine/' + course), name = deck.chapters[c].name, auto = qs.filter(q => q.p), left = Math.max(0, LEN - (now - p.at));
  const parts = [...new Set(qs.flatMap(q => q.pt || []))]; // the course final has named parts
  const filled = auto.filter(q => (p.given[q.id] || []).some(g => g != null && g !== '')).length;
  const handIn = () => { set(x => ({ ...x, done: Date.now() })); setAsk(false); for (const q of auto) record(course, q, check(q, p.given[q.id] || q.p!.map(() => null)).verdict === 'right' ? 'clean' : 'missed', exam); scrollTo({ top: 0 }); };
  if (!p.at) return <div className="page ov"><a className="ov-back" href={back}>{COURSES[course].name}</a><h1 className="ov-h">{name}</h1>
    <p className="ov-lead">{parts.length ? `${parts.length} parts with ${qs.length / parts.length} questions each: 2 multiple choice and 1 written. You have ${MIN} minutes.` : `${qs.length} questions in ${MIN} minutes.`} You see no feedback until you hand it in. {auto.length === qs.length ? 'All of them are checked for you.' : `${auto.length} are checked for you, and you compare the other ${qs.length - auto.length} with the solution.`} Your answers are kept if you close the page, but the clock keeps running.</p>
    <div className="ov-do"><button type="button" className="btn primary" onClick={() => { set({ at: Date.now(), given: {}, self: {}, r: rev }); tick(Date.now()); }}>Start the exam</button></div></div>;
  const right = auto.filter(q => res[q.id]?.verdict === 'right').length, mm = Math.floor(left / 60000), ss = Math.floor(left / 1000) % 60;
  return <div className="page ov ov-paper"><a className="ov-back" href={back}>{COURSES[course].name}</a><h1 className="ov-h">{name}</h1>
    {p.done ? <div className="ov-score"><p><b>{right} of {auto.length}</b> checked answers right.{qs.length > auto.length && ` ${Object.values(p.self).filter(x => x === 'clean').length} of ${qs.length - auto.length} marked right by you.`} It took {Math.max(1, Math.round((p.done - p.at) / 60000))} min.</p><button type="button" className="btn" onClick={() => set({ at: 0, given: {}, self: {} })}>Start again</button>{parts.length > 0 && <ul className="pl-parts">{parts.map(x => { const l = qs.filter(q => q.pt === x), ok = l.filter(q => q.p ? res[q.id]?.verdict === 'right' : p.self[q.id] === 'clean').length, open = l.filter(q => !q.p && !p.self[q.id]).length; return <li key={x} className={ok === l.length ? 'ok' : ''}><span>{x}</span><b>{ok} of {l.length}</b><em>{open > 0 ? 'compare the written one' : l.some(q => q.p && q.w) ? 'compare your explanation' : ''}</em></li>; })}</ul>}</div>
      : <div className="ov-clock"><span className={mm < 10 ? 'low' : ''} role="timer">{left ? `${mm}:${String(ss).padStart(2, '0')}` : 'Time is up'}</span><span className="muted">{filled} of {auto.length} answered</span>{ask ? <span className="ov-sure">Hand in now?<button type="button" className="btn sm primary" onClick={handIn}>Hand in</button><button type="button" className="btn sm" onClick={() => setAsk(false)}>Keep working</button></span> : <button type="button" className="btn sm primary" onClick={() => setAsk(true)}>Hand in</button>}</div>}
    <ol className="ov-list">{qs.map((q, n) => { const g = p.given[q.id] || (q.p || []).map(() => null), r = res[q.id], ok = r ? r.verdict === 'right' : p.self[q.id] === 'clean'; return <li key={q.id} className={p.done ? (q.p || p.self[q.id] ? ok ? 'ok' : 'no' : '') : ''}>{q.pt && q.pt !== qs[n - 1]?.pt && <h2 className="pl-part">{q.pt}</h2>}<Near>
      <Card html={q.q} className="ov-q" />
      {q.p ? <Answer parts={q.p} given={g} auto={false} locked={!!p.done} results={r?.r.map(x => x.need ? { ok: false } : x)} onEnter={() => { }} set={(i, v) => set(x => ({ ...x, given: { ...x.given, [q.id]: Object.assign([...g], { [i]: v }) } }))} /> : q.w ? <WrittenBox value={(g[0] as string) || ''} locked={!!p.done} set={v => set(x => ({ ...x, given: { ...x.given, [q.id]: [v] } }))} /> : !p.done && <p className="ov-self">Work this one out on paper.</p>}
      {q.p && q.w && <WrittenBox value={(g[q.p.length] as string) || ''} locked={!!p.done} set={v => set(x => ({ ...x, given: { ...x.given, [q.id]: [...q.p!.map((_, i) => g[i] ?? null), v] } }))} />}{p.done && q.w && <Points q={q} />}{p.done && <><Solution q={q} open={!q.p} />{q.law && <Law deck={deck} q={q} solved />}{q.cs && <details className="ov-csd"><summary>Where on the cheat sheet?</summary><Sheet q={q} /></details>}<div className="ov-do">{!q.p && <div className="ov-grade"><span>How did yours compare?</span>{([['missed', 'Missed it'], ['helped', 'Partly right'], ['clean', 'Got it']] as [Outcome, string][]).map(([o, l]) => <button type="button" key={o} className={'btn sm g-' + o + (p.self[q.id] === o ? ' on' : '')} onClick={() => { if (!p.self[q.id]) record(course, q, o, exam); set(x => ({ ...x, self: { ...x.self, [q.id]: o } })); }}>{l}</button>)}</div>}
        <CopyAI deck={deck} q={q} course={course} given={q.p ? givenText(q.p, g) + (q.w && g[q.p.length] ? '\n' + g[q.p.length] : '') : (g[0] as string) || ''} solved /></div></>}
    </Near></li>; })}</ol>
  </div>;
}
