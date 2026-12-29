import { Sheet } from './Sheet';
import { useEffect, useMemo, useRef, useState } from 'react';
import { Answer, givenText } from './Answer';
import { checkPart, type Given, type Result } from './check.ts';
import { withUnit } from './unit.ts';
import { copy, forAI } from './copy.ts';
import { dispute, record, type CourseId, type Deck, type Outcome, type Q } from './data.ts';
import { card } from './tex.ts';
import { MOVES, moveFor, useVideo } from './links.ts';
import { Move } from './Moves';
import { href } from '../lib/router';

export const Card = ({ html, className = '' }: { html: string; className?: string }) => { const h = useMemo(() => card(html), [html]); return <div className={'ov-card ' + className} dangerouslySetInnerHTML={{ __html: h }} />; };
const mathsOf = (html: string) => [...html.matchAll(/\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g)].map(m => m[1] ?? m[2]);
/** Checks every blank. verdict: need = something to fix first (never counts as a miss). */
export function check(q: Q, given: Given[]) {
  const qm = mathsOf(q.q), r: Result[] = q.p!.map((p, i) => given[i] == null || given[i] === '' ? { ok: false, need: p.s.t === 'pick' ? 'Choose one.' : 'Type an answer first.' } : withUnit(p.r, p.s.t === 'x' ? p.s.v : '', given[i], g => checkPart(p.s, g, qm)));
  return { r, verdict: r.every(x => x.ok) ? 'right' as const : r.some(x => x.need) ? 'need' as const : 'wrong' as const };
}

export function CopyAI({ deck, q, course, given, solved, feedback, primary }: { deck: Deck; q: Q; course: CourseId; given: string; solved: boolean; feedback?: string; primary?: boolean }) {
  const [st, set] = useState<'' | 'ok' | 'no'>(''); const pic = /<img/.test(q.q);
  return <span className="ov-copy"><button type="button" className={'btn' + (primary ? '' : ' sm ghost')} onClick={async () => { set(await copy(forAI(deck, q, course, { given, solved, feedback })) ? 'ok' : 'no'); setTimeout(() => set(''), pic ? 6000 : 2600); }}
    title="Copies the question so you can paste it into Claude or another AI and ask for an explanation">
    <svg viewBox="0 0 16 16" width="14" height="14" aria-hidden><rect x="5.5" y="5.5" width="8" height="8" rx="1.8" fill="none" stroke="currentColor" strokeWidth="1.4" /><path d="M10.5 3.2A1.7 1.7 0 0 0 9 2.5H4.2a1.7 1.7 0 0 0-1.7 1.7V9c0 .7.3 1.2.8 1.5" fill="none" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" /></svg>
    {st === 'ok' ? 'Copied' : 'Copy for AI'}</button>
    <span className="ov-copied" role="status">{st === 'ok' && pic ? 'Pictures are not copied. Add a screenshot.' : st === 'no' ? 'Copying is blocked in this browser.' : ''}</span></span>;
}

/** `steps`: show the working one step at a time. */
export function Solution({ q, open = true, steps = false }: { q: Q; open?: boolean; steps?: boolean }) {
  const [show, setShow] = useState(open), [n, setN] = useState(steps ? 1 : q.e.length), more = q.e.length - n;
  return <section className="ov-sol"><h3>Answer</h3><Card html={q.a} className="ov-a" />
    {q.e.length > 0 && (show ? <><h3>How to get there</h3>{q.e.slice(0, n).map((e, i) => <Card key={i} html={e} className={steps && i ? 'ov-in' : ''} />)}{more > 0 && <div className="ov-do ov-more"><button type="button" className="btn sm" onClick={() => setN(n + 1)}>Next step</button><button type="button" className="btn sm ghost" onClick={() => setN(q.e.length)}>Show all {q.e.length} steps</button></div>}</> : <button type="button" className="btn sm" onClick={() => setShow(true)}>Show how to get there</button>)}</section>;
}

/** The short lesson video and the moving picture that fit this question. */
function Aids({ deck, q, course, on, lead }: { deck: Deck; q: Q; course: CourseId; on: boolean; lead?: string }) {
  const vid = useVideo(course, deck, q, on), mv = moveFor(course, deck, q), [open, setOpen] = useState<'' | 'v' | 'm'>('');
  if (!on || (!vid && !mv)) return null;
  const b = (k: 'v' | 'm', l: string) => <button type="button" className={'btn sm' + (open === k ? ' on' : '')} aria-expanded={open === k} onClick={() => setOpen(open === k ? '' : k)}>{l}</button>;
  return <section className={'ov-aids' + (lead ? ' lead' : '')}>{lead && <p>{lead}</p>}<div className="ov-do">{vid && b('v', 'Watch: ' + vid.v.title)}{mv && b('m', 'See it move: ' + MOVES[mv].name)}</div>
    {open === 'v' && vid && <div className="ov-vid ov-in"><video controls autoPlay playsInline src={vid.v.src} poster={vid.v.src.replace(/\.mp4$/, '.jpg')} /><a href={href(`/c/${course}/t/${vid.t.id}`)}>Open the whole lesson</a></div>}
    {open === 'm' && mv && <div className="ov-in"><Move id={mv} /></div>}</section>;
}

export const WrittenBox = ({ value, set, locked }: { value: string; set: (v: string) => void; locked?: boolean }) => <textarea className="pl-write" rows={5} value={value} readOnly={locked} onChange={e => set(e.target.value)} placeholder="Write your answer here, or on paper" aria-label="Your answer" />;
/** What the written part should have, to compare with. */
export const Points = ({ q }: { q: Q }) => <section className="ov-sol"><h3>{q.p ? 'Your explanation should have' : 'Your answer should have'}</h3><ul className="pl-marks">{q.w!.map((x, i) => <li key={i}><Card html={x} /></li>)}</ul></section>;
/** Tick the points you had. All of them = right, at least half = partly. */
function Marks({ q, onDone }: { q: Q; onDone: (o: Outcome) => void }) {
  const [on, set] = useState<number[]>([]), n = q.w!.length;
  return <section className="ov-sol"><h3>Tick what your answer had</h3><ul className="pl-marks">{q.w!.map((x, i) => <li key={i}><label><input type="checkbox" checked={on.includes(i)} onChange={() => set(l => l.includes(i) ? l.filter(y => y !== i) : [...l, i])} /><Card html={x} /></label></li>)}</ul>
    <div className="ov-do"><button type="button" className="btn primary" onClick={() => onDone(on.length === n ? 'clean' : on.length * 2 >= n ? 'helped' : 'missed')}>{on.length} of {n} points. Next question</button></div></section>;
}

interface Props { deck: Deck; q: Q; course: CourseId; exam?: string; onNext: (o: Outcome, like?: Q) => void; onMark?: (m: Outcome | 'wrong', slip?: boolean) => void; like?: Q; last?: boolean;
  /** Arena: one = a boss question with one try and no hints; help = the topic missed twice in a row, so its video is offered first. */
  arena?: { one?: boolean; help?: string; onSkip?: () => void; onOut?: () => void; topic?: string } }
export function Question({ deck, q, course, exam, onNext, onMark, like, last, arena }: Props) {
  const [given, setGiven] = useState<Given[]>(() => (q.p || []).map(() => null)), [res, setRes] = useState<{ r: Result[]; verdict: string } | null>(null);
  const [tries, setTries] = useState(0), [steps, setSteps] = useState(0), [done, setDone] = useState<Outcome | null>(null), [shown, setShown] = useState(false);
  const [txt, setTxt] = useState(''), [sheet, setSheet] = useState(false); const next = useRef<HTMLButtonElement>(null), solved = !!done || shown, hints = q.h || 0, spent = !!arena?.one && tries > 0;
  const finish = (o: Outcome) => { if (done) return; const slip = o === 'helped' && tries > 0; setDone(o); record(course, q, o, exam, slip); onMark?.(o, slip); };
  const set = (i: number, g: Given) => { setGiven(x => x.map((y, j) => j === i ? g : y)); setRes(x => x && { ...x, verdict: '', r: x.r.map((y, j) => j === i ? null as any : y) }); };
  const submit = () => { if (done) return onNext(done); if (spent) return giveUp(); const c = check(q, given); setRes(c); if (c.verdict === 'right') finish(tries || steps ? 'helped' : 'clean'); else if (c.verdict === 'wrong') { setTries(t => t + 1); onMark?.('wrong'); } };
  const giveUp = () => { setShown(true); finish('missed'); };
  const step = () => { if (steps + 1 >= q.e.length) return giveUp(); setSteps(s => s + 1); };
  useEffect(() => { if (done) setTimeout(() => next.current?.focus({ preventScroll: true }), 40); }, [done]);
  useEffect(() => {
    const k = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement; if (e.ctrlKey || e.metaKey || e.altKey || /^(INPUT|TEXTAREA|MATH-FIELD)$/.test(t.tagName)) return;
      const p = q.p?.[0]; if (!done && p?.s.t === 'pick' && /^[1-9]$/.test(e.key) && +e.key <= p.s.o.length) { e.preventDefault(); set(0, p.s.ask ? { p: +e.key - 1, v: typeof given[0] === 'object' && given[0] && 'v' in given[0] ? given[0].v : '' } : +e.key - 1); }
      else if (!done && p?.s.t === 'many' && /^[1-9]$/.test(e.key) && +e.key <= p.s.o.length) { e.preventDefault(); const a = typeof given[0] === 'string' && given[0] ? given[0].split(',').map(Number) : [], i = +e.key - 1; set(0, (a.includes(i) ? a.filter(x => x !== i) : [...a, i]).sort((x, y) => x - y).join(',')); }
      else if (e.key === 'Enter' && t.tagName !== 'BUTTON' && t.tagName !== 'A') { e.preventDefault(); if (q.p) submit(); else if (!shown) setShown(true); }
    };
    addEventListener('keydown', k); return () => removeEventListener('keydown', k);
  });
  const one = q.p?.length === 1 ? res?.r[0] : undefined, text = q.p ? givenText(q.p, given) + (q.w && txt ? '\n' + txt : '') : txt;
  const wrongN = res?.verdict === 'wrong' ? res.r.filter(x => x && !x.ok).length : 0;
  const say = done === 'missed' ? '' : res?.verdict === 'right' ? (one?.note || (one?.round ? 'Rounded values count. The exact value is below.' : '')) : res?.verdict === 'wrong' ? one ? one.near || (spent ? 'Not this time.' : 'Not yet. Check your working and try again.') : `${q.p!.length - wrongN} of ${q.p!.length} blanks are right.` : '';

  return <article className="ov-question">
    <header className="ov-meta"><span>{deck.chapters[q.c].name}</span>{q.s && q.s !== 'Slides' && <span>{q.s}</span>}<CopyAI deck={deck} q={q} course={course} given={text} solved={solved} feedback={say} /></header>
    <Card html={q.q} className="ov-q" />
    {q.p ? <><Answer parts={q.p} given={given} set={set} results={res?.r} locked={!!done || spent} onEnter={submit} />{q.w && <WrittenBox value={txt} set={setTxt} locked={!!done} />}</> : q.w ? <WrittenBox value={txt} set={setTxt} locked={shown} /> : !shown && <p className="ov-self">Work this one out on paper, then compare it with the solution.</p>}

    {steps > 0 && !solved && <section className="ov-steps" aria-live="polite"><h3>{steps <= hints ? 'Hint' : 'First steps'}</h3>{q.e.slice(0, steps).map((e, i) => <Card key={i} html={e} />)}</section>}

    {(res?.verdict === 'right' || res?.verdict === 'wrong' || done === 'missed') && q.p && <div key={res?.verdict === 'right' ? 'ok' : done ? 'end' : 'no' + tries} className={'ov-verdict ' + (res?.verdict === 'right' ? 'ok' : done ? 'end' : 'no')} role="status">
      {res?.verdict === 'right' && <svg className="ov-check" viewBox="0 0 20 20" width="20" height="20" aria-hidden><path pathLength={1} d="M4 10.5l4 4 8-9" /></svg>}
      <b>{res?.verdict === 'right' ? (tries ? 'Right now, but not at first. It comes back.' : steps ? 'Right, with some help.' : 'Right.') : done === 'missed' ? 'This one comes back soon.' : spent ? 'Not this time.' : 'Not yet.'}</b>{say && <span>{say.replace(/^Not (yet|this time)\. ?/, '')}</span>}</div>}

    <div className="ov-do">
      {!done && q.p && <>{!spent && <button type="button" className="btn primary" onClick={submit}>Check answer</button>}
        {!arena?.one && steps + 1 < q.e.length && <button type="button" className="btn" onClick={step}>{steps < hints ? (steps ? 'Another hint' : 'Get a hint') : 'Show a step'}</button>}
        <button type="button" className={'btn ' + (spent ? 'primary' : arena ? '' : 'ghost')} onClick={giveUp}>{arena && !tries ? "I don't know" : 'Show the solution'}</button>
        {tries > 0 && <button type="button" className="btn ghost ov-dispute" onClick={() => { dispute(q, course, text); setShown(true); finish('clean'); }}>My answer is right</button>}</>}
      {!q.p && !shown && <><button type="button" className="btn primary" onClick={() => setShown(true)}>Show the solution</button>{!arena?.one && hints > steps && <button type="button" className="btn" onClick={() => setSteps(s => s + 1)}>{steps ? 'Another hint' : 'Get a hint'}</button>}</>}
      {q.cs && <button type="button" className={'btn' + (sheet ? ' on' : '')} aria-expanded={sheet} onClick={() => setSheet(!sheet)}>Where on the cheat sheet?</button>}
      {arena?.onSkip && !solved && !tries && <button type="button" className="btn ghost" onClick={arena.onSkip}>Skip for now</button>}
      {arena?.onOut && !solved && !tries && <button type="button" className="btn ghost" title={arena.topic} onClick={arena.onOut}>Leave out this topic</button>}
      {!q.p && !q.w && shown && !done && <div className="ov-grade"><span>How did yours compare?</span>{([['missed', 'Missed it'], ['helped', 'Partly right'], ['clean', 'Got it']] as [Outcome, string][]).map(([o, l]) => <button type="button" key={o} className={'btn g-' + o} onClick={() => { finish(o); onNext(o); }}>{l}</button>)}</div>}
      {done && q.p && <><button type="button" className="btn primary" ref={next} onClick={() => onNext(done)}>{last ? 'Finish' : 'Next question'}</button>{like && done !== 'clean' && <button type="button" className="btn" onClick={() => onNext(done, like)}>Try one like it</button>}<CopyAI primary deck={deck} q={q} course={course} given={text} solved feedback={say} /></>}
    </div>
    {sheet && q.cs && <Sheet q={q} />}
    {done && q.m && res?.verdict === 'right' && <p className="ov-how">Only the main result was checked. Compare the rest with the full answer below.</p>}
    {!solved && !tries && arena?.help ? <Aids deck={deck} q={q} course={course} on lead={`You've missed ${arena.help} twice in a row. Two minutes of video first may save you time.`} /> : <Aids deck={deck} q={q} course={course} on={solved || tries > 0} lead={done === 'missed' && arena?.help ? `That's two misses in a row on ${arena.help}. Watch this before you go on.` : undefined} />}
    {q.w && shown && !done && <Marks q={q} onDone={o => { finish(o); onNext(o); }} />}
    {solved && q.p && q.w && <Points q={q} />}
    {solved && <Solution q={q} open={done !== 'clean' || !q.p} steps={!!q.p && done !== 'clean' && q.e.length > 2} />}
  </article>;
}
