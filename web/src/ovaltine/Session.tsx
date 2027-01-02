import { useEffect, useMemo, useState } from 'react';
import { go, href } from '../lib/router';
import { chapter, COURSES, mistakes, ofKind, prep, similar, topic, type CourseId, type Deck, type Outcome, type Q } from './data.ts';
import { Mug, type Mood } from './Mug';
import { Beads, Row } from './Sprint';
import { Card, Question } from './Question';

interface Saved { path: string; ids: string[]; i: number; got: Outcome[] }
const KEY = 'ov-session';
const read = (path: string): Saved | null => { try { const s = JSON.parse(sessionStorage.getItem(KEY) || 'null'); return s?.path === path && s.i < s.ids.length ? s : null; } catch { return null; } };

/** A run of questions: one chapter, one topic, or a single question. Survives a refresh. */
export function Session({ deck, course, mode, arg, exam }: { deck: Deck; course: CourseId; mode: string; arg: string; exam?: string }) {
  const path = [course, mode, arg].join('/'), by = useMemo(() => new Map(deck.q.map(q => [q.id, q])), [deck]);
  const start = (): Saved => { const l = mode === 'ch' ? chapter(deck, +arg) : mode === 'topic' ? topic(deck, +arg) : mode === 'tp' ? topic(deck, +arg, true) : mode === 'fix' ? mistakes(deck).slice(0, 15) : mode === 'prep' ? prep(deck) : mode === 'kind' ? ofKind(deck, arg) : deck.q.filter(q => q.id === arg); return { path, ids: l.map(q => q.id), i: 0, got: [] }; };
  const [s, set] = useState<Saved>(() => read(path) || start());
  useEffect(() => { try { sessionStorage.setItem(KEY, JSON.stringify(s)); } catch { } }, [s]);
  const q = by.get(s.ids[s.i]), back = `/ovaltine/${course}`;
  const [mark, setMark] = useState<Outcome | 'wrong' | ''>(''), [beat, setBeat] = useState(0), over = mark && mark !== 'wrong';
  const like = useMemo(() => q && similar(deck, q, s.ids), [q]); // before answering, so it does not change under the learner
  const onMark = (m: Outcome | 'wrong') => { setMark(m); if (m === 'clean' || m === 'helped') setBeat(b => b + 1); };
  const next = (o: Outcome, more?: Q) => { setMark(''); set(x => ({ ...x, i: x.i + 1, got: [...x.got, o], ids: more ? [...x.ids.slice(0, x.i + 1), more.id, ...x.ids.slice(x.i + 1)] : x.ids })); scrollTo({ top: 0 }); };
  const seq = over ? [...s.got, mark as Outcome] : s.got; let row = 0; for (let j = seq.length - 1; j >= 0 && seq[j] === 'clean'; j--) row++;
  const mood: Mood = mark === 'clean' || mark === 'helped' ? 'happy' : mark ? 'hmm' : 'calm';
  if (!s.ids.length) return <div className="page ov"><h1 className="ov-h">{mode === 'fix' ? 'No mistakes to fix' : 'Nothing to practise here'}</h1>{mode === 'fix' && <p className="ov-lead">Questions you miss are collected here until you get them right.</p>}<a className="btn" href={href(back)}>Back to {COURSES[course].name}</a></div>;
  if (!q) return <End deck={deck} course={course} s={s} by={by} again={() => { set(start()); scrollTo({ top: 0 }); }} />;
  return <div className="page ov ov-run">
    <div className="ov-top"><button type="button" className="btn sm ghost" onClick={() => go(back)}>Stop</button>
      <div className="ov-bar" role="progressbar" aria-valuemin={0} aria-valuemax={s.ids.length} aria-valuenow={s.i} aria-label="Session progress"><i style={{ transform: `scaleX(${seq.length / s.ids.length})` }} /></div><Row n={row} />
      <span className="ov-count">{s.i + 1} of {s.ids.length}</span><Mug value={seq.length / s.ids.length} size={60} mood={mood} beat={beat} hot={row >= 3} label={`${seq.length} of ${s.ids.length} done`} /></div>
    <Question key={s.i + q.id} deck={deck} q={q} course={course} exam={exam} onNext={next} onMark={onMark} like={like} last={s.i === s.ids.length - 1} />
  </div>;
}

function End({ deck, course, s, by, again }: { deck: Deck; course: CourseId; s: Saved; by: Map<string, Q>; again: () => void }) {
  const n = (o: Outcome) => s.got.filter(x => x === o).length, [full, setFull] = useState(0), [beat, setBeat] = useState(0), left = s.got.length > 0 ? mistakes(deck).length : 0; const miss = s.ids.filter((_, i) => s.got[i] === 'missed').map(id => by.get(id)!);
  useEffect(() => { const t = setTimeout(() => { setFull(1); setBeat(1); }, 120); return () => clearTimeout(t); }, []);
  return <div className="page ov ov-end"><Mug value={full} size={148} mood={full ? 'happy' : 'calm'} beat={beat} label="Session finished" />
    <h1 className="ov-h">Mug's full.</h1>
    <p className="ov-lead">{s.got.length} question{s.got.length === 1 ? '' : 's'} done: {n('clean')} right on your own{n('helped') ? `, ${n('helped')} with help` : ''}{n('missed') ? `, ${n('missed')} to come back to` : ''}.</p>
    <Beads list={s.got} />
    <div className="ov-do center">{left > 0 && <a className="btn" href={href(`/ovaltine/${course}/go/fix`)} onClick={() => { if (s.path === course + '/fix/') again(); }}>Fix {left} mistake{left === 1 ? '' : 's'}</a>}<a className="btn primary" href={href('/ovaltine/' + course)}>Back to {COURSES[course].name}</a><button type="button" className="btn" onClick={again}>Practise more</button></div>
    {miss.length > 0 && <section className="ov-miss"><h2>To come back to</h2><ul>{miss.map(q => <li key={q.id}><a href={href(`/ovaltine/${course}/go/q/${q.id}`)}><small>{deck.chapters[q.c].name}</small><Card html={q.q} /></a></li>)}</ul></section>}
  </div>;
}
