import 'katex/dist/katex.min.css';
import './ovaltine.css';
import type { Course } from '../lib/types';
import { daysUntil, isPast } from '../lib/learn';
import { href } from '../lib/router';
import { useAppState } from '../lib/store';
import { answeredToday, COURSES, due, isPrep, KINDS, kindOf, type KindId, mistakes, weakTopics, GOAL, isCourse, isSolid, stateOf, undispute, useDeck, type CourseId, type Deck } from './data.ts';
import { Mug } from './Mug';
import { Paper } from './Paper';
import { Card } from './Question';
import { Session } from './Session';
import { Sprint } from './Sprint';
import { MovePage } from './Moves';
import { Arena, ArenaDoor, TopicMap } from './Arena';
import { Climb, ClimbList } from './Climb';
import { MOVES, type MoveId } from './links.ts';

const examLine = (past: boolean, d: number) => past ? 'Exam done' : d > 1 ? `Exam in ${d} days` : d === 1 ? 'Exam tomorrow' : d === 0 ? 'Exam today' : 'Exam done';
const stats = (s: ReturnType<typeof useAppState>, d: Deck) => { let seen = 0, solid = 0, rev = 0, all = 0; for (const q of d.q) { if (q.d) continue; all++; const c = stateOf(s, q); if (c) { seen++; if (isSolid(c)) solid++; if (due(c)) rev++; } } return { seen, solid, rev, all }; };

export default function Ovaltine({ route, courses }: { route: string[]; courses: Course[] }) {
  const [, c, a, mode, arg] = route;
  if (!c) return <Home courses={courses} />;
  if (!isCourse(c)) return <div className="page"><h1>Not found</h1><a href="#/ovaltine">Back to Ovaltine</a></div>;
  return <InCourse key={c} c={c} a={a} mode={mode} arg={arg} course={courses.find(x => x.id === c)} />;
}

function InCourse({ c, a, mode, arg, course }: { c: CourseId; a?: string; mode?: string; arg?: string; course?: Course }) {
  const { deck, err } = useDeck(c), s = useAppState();  const exam = course && !isPast(s, course) ? course.exam : undefined;
  if (a === 'see') return <MovePage c={c} id={mode} />;
  if (err) return <div className="page ov"><h1 className="ov-h">The questions did not load</h1><p className="ov-lead">Check your connection and refresh the page.</p></div>;
  if (!deck) return <div className="loading"><span /><span /><span /></div>;
  if (a === 'arena' || (a === 'go' && mode === 'mix')) return <Arena key={mode} deck={deck} course={c} exam={exam} pickFocus={mode === 'focus'} startReview={mode === 'review'} />;
  if (a === 'climb' && mode) return <Climb key={mode} deck={deck} course={c} topic={+mode} exam={exam} />;
  if (a === 'sprint') return <Sprint deck={deck} course={c} exam={exam} />;
  if (a === 'go' && mode) return <Session key={mode + arg} deck={deck} course={c} mode={mode} arg={arg || ''} exam={exam} />;
  if (a === 'paper' && mode && deck.chapters[+mode]?.exam) return <Paper key={mode} deck={deck} course={c} c={+mode} exam={exam} />;
  return <CoursePage deck={deck} c={c} course={course} />;
}

function Home({ courses }: { courses: Course[] }) {
  const s = useAppState(), n = answeredToday(s);
  return <div className="page ov">
    <header className="ov-hero"><div><h1 className="ov-h big">Ovaltine</h1><p className="ov-lead">Warm up with questions from your slides, textbook and past papers. Type the maths, connect the words, switch the circuits. Any correct form of the answer counts.</p>
      <p className="ov-goal">{n >= GOAL ? `${n} questions today. The mug is full.` : `${n} of ${GOAL} questions today`}</p></div><Mug value={n / GOAL} size={168} label={`${n} of ${GOAL} questions answered today`} /></header>
    <div className="ov-doors">{(Object.keys(COURSES) as CourseId[]).map(c => <Door key={c} c={c} course={courses.find(x => x.id === c)} />)}</div>
  </div>;
}
function Door({ c, course }: { c: CourseId; course?: Course }) {
  const { deck } = useDeck(c), s = useAppState(), m = COURSES[c], st = deck && stats(s, deck);
  return <section className={'ov-door hue-' + m.hue}><a className="ov-doorlink" href={href('/ovaltine/' + c)}><span className="mono">{m.mono}</span><h2>{m.name}</h2></a>
    {course && <p className="ov-ex">{examLine(isPast(s, course), daysUntil(course.exam))}</p>}
    <Bar seen={st ? st.seen / st.all : 0} solid={st ? st.solid / st.all : 0} />
    <p className="ov-nums">{st ? <>{st.seen} of {st.all} questions tried{st.rev > 0 && <>, <b>{st.rev} to review</b></>}</> : 'Loading…'}</p>
    <div className="ov-do"><a className="btn primary" href={href(`/ovaltine/${c}/arena`)}>{s.arena?.[c]?.n ? 'Continue Arena' : 'Play Arena'}</a><a className="btn" href={href('/ovaltine/' + c)}>Choose a chapter</a></div></section>;
}
const Bar = ({ seen, solid }: { seen: number; solid: number }) => <span className="ov-prog" aria-hidden><i style={{ width: seen * 100 + '%' }} /><b style={{ width: solid * 100 + '%' }} /></span>;

function CoursePage({ deck, c, course }: { deck: Deck; c: CourseId; course?: Course }) {
  const s = useAppState(), m = COURSES[c], st = stats(s, deck), n = answeredToday(s, c);
  const flags = (s.ovFlags || []).filter(f => f.course === c), auto = deck.q.filter(q => q.p && !q.d).length;
  const fix = mistakes(deck, s).length, weak = weakTopics(deck, s), best = s.ovBest?.[c];
  const row = (i: number) => { const all = deck.q.filter(q => q.c === i), cs = all.map(q => stateOf(s, q)), seen = cs.filter(Boolean).length, solid = cs.filter(isSolid).length, rev = cs.filter(due).length; return { all: all.length, seen, solid, rev }; };
  return <div className={'page ov hue-' + m.hue}>
    <header className="ov-chead"><div><a className="ov-back" href="#/ovaltine">Ovaltine</a><h1 className="ov-h"><span className="mono">{m.mono}</span>{m.name}</h1>
      <p className="ov-lead">{course && examLine(isPast(s, course), daysUntil(course.exam)) + '. '}{st.all} questions. {auto} check your answer for you, and for the rest you compare with a worked solution.</p></div>
      <Mug value={n / GOAL} size={104} label={`${n} questions today`} /></header>

    <ArenaDoor deck={deck} course={c} />
    <div className="ov-two"><section><h2>3-minute sprint</h2><p>Short questions against the clock.{best ? ` Your best is ${best} right.` : ''}</p><a className="btn" href={href(`/ovaltine/${c}/sprint`)}>Start a sprint</a></section>
      <section><h2>Fix your mistakes</h2><p>{fix ? `${fix} question${fix === 1 ? '' : 's'} you got wrong and have not got right at the first try since.` : 'Nothing to fix. Questions you get wrong wait here until you get them right at the first try.'}</p>{fix > 0 && <a className="btn" href={href(`/ovaltine/${c}/go/fix`)}>Fix {Math.min(fix, 15)} now</a>}</section></div>

    <ClimbList deck={deck} course={c} />

    {deck.q.some(isPrep) && <><h2 className="ov-sub">Final Exam Prep</h2><ul className="ov-papers"><li><div><b>Multiple choice on every exam topic</b><span>{deck.q.filter(q => isPrep(q) && stateOf(s, q)).length} of {deck.q.filter(isPrep).length} tried. They come up in Arena and Climb too</span></div><a className="btn sm" href={href(`/ovaltine/${c}/go/prep`)}>Do 15 questions</a></li></ul></>}

    <TopicMap deck={deck} course={c} />

    {weak.length > 0 && <><h2 className="ov-sub">Topics to work on</h2><ul className="ov-papers">{weak.map(w => <li key={w.k}><div><b>{w.name}</b><span>Missed {w.miss} of {w.tries} tries</span></div><a className="btn sm" href={href(`/ovaltine/${c}/go/topic/${w.k}`)}>Practise this topic</a></li>)}</ul></>}

    <h2 className="ov-sub">Chapters</h2>
    <ul className="ov-rows">{deck.chapters.map((ch, i) => { if (ch.exam) return null; const r = row(i); return <li key={i}><a href={href(`/ovaltine/${c}/go/ch/${i}`)}><span className="ov-rn">{ch.name}</span><Bar seen={r.seen / r.all} solid={r.solid / r.all} /><span className="ov-rc">{r.seen} of {r.all}{r.rev > 0 && <b>{r.rev} to review</b>}</span></a></li>; })}</ul>
    <p className="ov-key-line"><span><i className="a" />Tried</span><span><i className="b" />Solid (right three times)</span></p>

    {(c === 'ics' || c === 'law') && <>{c === 'ics' ? <p className="ov-csn">Practise with your printed cheat sheet next to you. Every question has a button <b>Where on the cheat sheet?</b> with the page and the place. It does not count as help.</p> : <p className="ov-csn">Fill in and written questions show the article next to them, with its citation. Everywhere else you can open it as a hint. Want it harder? Hide the text and answer from memory: that is what makes it stay. The lecturer's quizzes have official answers. His class sheets have no answer key, so those answers are ours.</p>}<h2 className="ov-sub">Practise one kind of question</h2><div className="pl-kinds">{(Object.keys(KINDS) as KindId[]).filter(k => deck.q.some(q => kindOf(q) === k)).map(k => { const l = deck.q.filter(q => !deck.chapters[q.c].exam && kindOf(q) === k), t = l.filter(q => stateOf(s, q)).length; return <a key={k} href={href(`/ovaltine/${c}/go/kind/${k}`)}><b>{KINDS[k]}</b><span>{t} of {l.length} tried</span></a>; })}</div></>}

    {Object.values(MOVES).some(x => x.c === c) && <><h2 className="ov-sub">See it move</h2><ul className="ov-papers">{(Object.keys(MOVES) as MoveId[]).filter(k => MOVES[k].c === c).map(k => <li key={k}><div><b>{MOVES[k].name}</b><span>{MOVES[k].line}</span></div><a className="btn sm" href={href(`/ovaltine/${c}/see/${k}`)} aria-label={'Open ' + MOVES[k].name}>Open</a></li>)}</ul></>}

    {deck.chapters.some(x => x.exam) && <><h2 className="ov-sub">{c === 'ics' || c === 'law' ? 'Mock tests in the format of the final' : c === 'calc' ? 'Mock tests: one question per exam topic' : 'Past papers'}</h2><ul className="ov-papers">{deck.chapters.map((ch, i) => { if (!ch.exam) return null; const r = row(i); return <li key={i}><div><b>{ch.name}</b><span>{r.seen} of {r.all} questions tried</span></div><a className="btn sm" href={href(`/ovaltine/${c}/paper/${i}`)}>Take as an exam</a><a className="btn sm" href={href(`/ovaltine/${c}/go/ch/${i}`)}>Practise with help</a></li>; })}</ul></>}

    {flags.length > 0 && <><h2 className="ov-sub">Answers you disagreed with</h2><ul className="ov-flags">{flags.map(f => { const q = deck.q.find(x => x.id === f.id); return q && <li key={f.id}><small>{q.id}</small><Card html={q.q} /><Card html={'<p><b>Yours:</b> ' + f.given.replace(/[<>&]/g, x => ({ '<': '&lt;', '>': '&gt;', '&': '&amp;' }[x]!)).replace(/\$([^$]*)\$/g, '\\($1\\)') + '</p>'} /><Card html={'<p><b>Deck:</b></p>' + q.a} /><button type="button" className="btn sm" onClick={() => undispute(f.id)}>Remove</button></li>; })}</ul></>}
  </div>;
}
