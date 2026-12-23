import { useEffect, useMemo, useState } from 'react';
import { go, href } from '../lib/router';
import { chapter, COURSES, mix, type CourseId, type Deck, type Outcome, type Q } from './data.ts';
import { Mug } from './Mug';
import { Card, Question } from './Question';

interface Saved { path: string; ids: string[]; i: number; got: Outcome[] }
const KEY = 'ov-session';
const read = (path: string): Saved | null => { try { const s = JSON.parse(sessionStorage.getItem(KEY) || 'null'); return s?.path === path && s.i < s.ids.length ? s : null; } catch { return null; } };

/** A run of questions: a timed mix, one chapter, or a single question. Survives a refresh. */
export function Session({ deck, course, mode, arg, exam }: { deck: Deck; course: CourseId; mode: string; arg: string; exam?: string }) {
  const path = [course, mode, arg].join('/'), by = useMemo(() => new Map(deck.q.map(q => [q.id, q])), [deck]);
  const start = (): Saved => { const l = mode === 'mix' ? mix(deck, +arg || 10) : mode === 'ch' ? chapter(deck, +arg) : deck.q.filter(q => q.id === arg); return { path, ids: l.map(q => q.id), i: 0, got: [] }; };
  const [s, set] = useState<Saved>(() => read(path) || start());
  useEffect(() => { try { sessionStorage.setItem(KEY, JSON.stringify(s)); } catch { } }, [s]);
  const q = by.get(s.ids[s.i]), back = `/ovaltine/${course}`;
  const next = (o: Outcome) => { set(x => ({ ...x, i: x.i + 1, got: [...x.got, o] })); scrollTo({ top: 0 }); };
  if (!s.ids.length) return <div className="page ov"><h1 className="ov-h">Nothing to practise here</h1><a className="btn" href={href(back)}>Back to {COURSES[course].name}</a></div>;
  if (!q) return <End deck={deck} course={course} s={s} by={by} again={() => { set(start()); scrollTo({ top: 0 }); }} />;
  return <div className="page ov ov-run">
    <div className="ov-top"><button type="button" className="btn sm ghost" onClick={() => go(back)}>Stop</button>
      <div className="ov-bar" role="progressbar" aria-valuemin={0} aria-valuemax={s.ids.length} aria-valuenow={s.i} aria-label="Session progress"><i style={{ width: 100 * s.i / s.ids.length + '%' }} /></div>
      <span className="ov-count">{s.i + 1} of {s.ids.length}</span><Mug value={s.i / s.ids.length} size={40} label={`${s.i} of ${s.ids.length} done`} /></div>
    <Question key={s.i + q.id} deck={deck} q={q} course={course} exam={exam} onNext={next} last={s.i === s.ids.length - 1} />
  </div>;
}

function End({ deck, course, s, by, again }: { deck: Deck; course: CourseId; s: Saved; by: Map<string, Q>; again: () => void }) {
  const n = (o: Outcome) => s.got.filter(x => x === o).length, [full, setFull] = useState(0); const miss = s.ids.filter((_, i) => s.got[i] === 'missed').map(id => by.get(id)!);
  useEffect(() => { const t = setTimeout(() => setFull(1), 120); return () => clearTimeout(t); }, []);
  return <div className="page ov ov-end"><Mug value={full} size={132} label="Session finished" />
    <h1 className="ov-h">Mug's full.</h1>
    <p className="ov-lead">{s.got.length} question{s.got.length === 1 ? '' : 's'} done: {n('clean')} right on your own{n('helped') ? `, ${n('helped')} with help` : ''}{n('missed') ? `, ${n('missed')} to come back to` : ''}.</p>
    <div className="ov-do center"><a className="btn primary" href={href('/ovaltine/' + course)}>Back to {COURSES[course].name}</a><button type="button" className="btn" onClick={again}>Practise more</button></div>
    {miss.length > 0 && <section className="ov-miss"><h2>To come back to</h2><ul>{miss.map(q => <li key={q.id}><a href={href(`/ovaltine/${course}/go/q/${q.id}`)}><small>{deck.chapters[q.c].name}</small><Card html={q.q} /></a></li>)}</ul></section>}
  </div>;
}
