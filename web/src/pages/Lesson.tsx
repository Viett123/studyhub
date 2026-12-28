import { useEffect, useMemo, useRef, useState } from 'react';
import { motion } from 'motion/react';
import type { Course, Topic } from '../lib/types';
import { bodyHTML, cardsFor, pairsFor, objectivesFor, mistakesFor, summaryFor, mastery, plain, tkey, MASTERY_NAMES } from '../lib/learn';
import { update, useAppState } from '../lib/store';
import { href } from '../lib/router';
import { F, Html, MasteryDots } from '../components/ui';
import { Deck } from '../components/Flashcards';
import { Match } from '../components/Match';
import { Exercise, levelOf } from '../components/Exercise';
import { Checkpoint } from '../components/Checkpoint';
import { TopicMcqs } from '../components/Mcq';
import { LessonVideos, videosOf } from '../components/MicroVideos';
import { LessonFormats } from '../components/Formats';
import { WrittenPractice } from '../components/Written';

const STAGES: { k: string; n: string }[] = [
  { k: 'watch', n: 'Watch' }, { k: 'goals', n: 'Objectives' }, { k: 'prereq', n: 'Before you start' }, { k: 'intuition', n: 'Intuition' }, { k: 'formal', n: 'Explanation' }, { k: 'quick', n: 'Check yourself' },
  { k: 'visual', n: 'See it' }, { k: 'examples', n: 'Worked examples' }, { k: 'formats', n: 'How to write it' }, { k: 'mistakes', n: 'Common mistakes' }, { k: 'real', n: 'Real world' },
  { k: 'check', n: 'Knowledge check' }, { k: 'exam', n: 'Exam-style questions' }, { k: 'written', n: 'Written answers' }, { k: 'summary', n: 'Summary' }, { k: 'cards', n: 'Flashcards' }, { k: 'match', n: 'Match it' },
];

export function Lesson({ course, topic }: { course: Course; topic: Topic }) {
  const s = useAppState();
  const cards = useMemo(() => cardsFor(course.id, topic), [course.id, topic]);
  const pairs = useMemo(() => pairsFor(topic), [topic]);
  const m = mastery(s, course.id, topic, cards);
  const ts = s.topics[tkey(course.id, topic.id)];
  const i = course.topics.indexOf(topic), prev = course.topics[i - 1], next = course.topics[i + 1];
  const pre = (course.prereq[topic.id] || []).map(id => course.topics.find(t => t.id === id)).filter(Boolean) as Topic[];
  const mistakes = mistakesFor(topic);
  const real = topic.real ? (typeof topic.real === 'string' ? [topic.real] : topic.real) : [];
  const tools = (topic.tools || []).map(k => course.toolLinks[k]).filter(Boolean);
  const has: Record<string, boolean> = {
    watch: videosOf(topic).length > 0, goals: true, prereq: pre.length > 0, intuition: !!topic.nutshell, formal: !!topic.explain?.length, quick: cards.filter(c => c.kind === 'term' || c.kind === 'cloze').length >= 2 || cards.filter(c => c.kind === 'table').length >= 4, visual: !!topic.visual?.length || tools.length > 0,
    examples: !!topic.example?.length, formats: !!course.formats?.some(f => f.t.includes(topic.id)), mistakes: mistakes.length > 0, real: real.length > 0, check: !!topic.exercises?.length, exam: course.mcq.some(q => q.topic === topic.id), written: !!topic.written?.length, summary: true, cards: cards.length > 0, match: pairs.length >= 3,
  };
  if (topic.tutorial) for (const k of ['goals', 'prereq', 'quick', 'mistakes', 'real', 'check', 'exam', 'written', 'summary', 'cards', 'match']) has[k] = false;
  const stages = STAGES.filter(x => has[x.k]);
  const [active, setActive] = useState('goals');
  const main = useRef<HTMLDivElement>(null);

  useEffect(() => {
    update(st => { const k = tkey(course.id, topic.id); const t = (st.topics[k] ||= {}); t.opened ||= Date.now(); st.last = { course: course.id, topic: topic.id }; });
    window.scrollTo({ top: 0 });
  }, [course.id, topic.id]);
  useEffect(() => {
    const root = main.current; if (!root) return;
    const seen = new Set<string>();
    const io = new IntersectionObserver(es => {
      es.forEach(e => {
        const k = (e.target as HTMLElement).dataset.stage!;
        if (e.isIntersecting) { setActive(k); if (!seen.has(k)) { seen.add(k); update(st => { const t = (st.topics[tkey(course.id, topic.id)] ||= { opened: Date.now() }); (t.seen ||= {})[k] = 1; }); } }
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    root.querySelectorAll('[data-stage]').forEach(el => io.observe(el));
    return () => io.disconnect();
  }, [course.id, topic.id]);

  const sec = (k: string, children: React.ReactNode, extra?: React.ReactNode) => has[k] ? (
    <section className={'stage st-' + k} id={'st-' + k} data-stage={k} key={k}>
      <h2><span className="st-num">{stages.findIndex(x => x.k === k) + 1}</span>{STAGES.find(x => x.k === k)!.n}{extra}</h2>
      {children}
    </section>) : null;

  return (
    <div className="lesson">
      <nav className="rail" aria-label="Lesson parts">
        <ol>{stages.map((x, j) => <li key={x.k} className={(active === x.k ? 'on ' : '') + (ts?.seen?.[x.k] ? 'seen' : '')}>
          <a href={'#st-' + x.k} onClick={e => { e.preventDefault(); document.getElementById('st-' + x.k)?.scrollIntoView({ behavior: 'smooth', block: 'start' }); }}><i>{j + 1}</i>{x.n}</a></li>)}</ol>
        {!topic.tutorial && <div className="rail-m"><MasteryDots m={m} /><small>{MASTERY_NAMES[m]}</small></div>}
      </nav>
      <div className="lesson-main" ref={main}>
        <motion.header className="lesson-head" initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: .35 }}>
          <div className="crumb"><a href={href('/c/' + course.id)}>{course.short}</a><span>›</span><span>{topic.part}</span></div>
          <h1><span className="tid">{topic.id}</span><F s={topic.title} /></h1>
          <div className="lesson-tools">
            {!topic.tutorial && <a className="btn primary" href={href(`/c/${course.id}/learn/${topic.id}`)}>{ts?.classAt ? 'Take the class again' : 'Start class'}</a>}
            {tools.map(([id, label]) => <a key={id} className="btn ghost" href={href(`/c/${course.id}/lab?tool=${id}`)}>{label}</a>)}
          </div>
        </motion.header>

        {sec('watch', <LessonVideos course={course} topic={topic} />)}
        {sec('goals', <ul className="goals">{objectivesFor(topic).map((o, j) => <F key={j} s={o} as="li" />)}</ul>)}
        {sec('prereq', <div className="prereq">{pre.map(p => { const pm = mastery(s, course.id, p, cardsFor(course.id, p)); return (
          <a key={p.id} href={href(`/c/${course.id}/t/${p.id}`)} className={'pq' + (pm < 3 ? ' weak' : '')}><b>{p.id}</b><F s={p.title} /><MasteryDots m={pm} /></a>); })}
          {pre.some(p => mastery(s, course.id, p, cardsFor(course.id, p)) < 3) && <p className="pq-warn">Some prerequisites are below level 3. A 5-minute look at them first will make this lesson faster.</p>}</div>)}
        {sec('intuition', <div className="nutshell"><F s={topic.nutshell} as="p" /></div>)}
        {sec('formal', <Html html={bodyHTML(topic.explain)} className="body" runnable={course.id === 'prog'} />)}
        {sec('quick', <Checkpoint course={course.id} topic={topic.id} cards={cards} />, <small className="h-note">Answer before moving on; misses point you back to the right paragraph.</small>)}
        {sec('visual', <>{topic.visual?.length ? <Html html={bodyHTML(topic.visual)} className="body" /> : null}
          {tools.length > 0 && <p className="tools-line">Interactive tools: {tools.map(([id, label]) => <a key={id} href={href(`/c/${course.id}/lab?tool=${id}`)}>{label}</a>)}</p>}</>)}
        {sec('examples', <Html html={bodyHTML(topic.example)} className="body" runnable={course.id === 'prog'} />)}
        {sec('formats', <LessonFormats key={topic.id} course={course} topic={topic.id} />, <small className="h-note">The format for each exercise type in this lesson. Copy the lines and fill the gaps.</small>)}
        {sec('mistakes', <ul className="mistakes">{mistakes.map((x, j) => <F key={j} s={x} as="li" />)}</ul>)}
        {sec('real', <div className="real">{real.map((r: any, j) => typeof r === 'string' ? <F key={j} s={r} as="p" /> : <Html key={j} html={bodyHTML([r])} />)}</div>)}
        {sec('check', <div className="exs">{topic.exercises!.map((e, j) => <Exercise key={topic.id + j} ex={e} i={j} course={course.id} topic={topic.id} level={levelOf(e)} />)}</div>,
          <small className="h-note">Try first, then open the solution and grade yourself honestly. Misses go to your mistake log.</small>)}
        {sec('exam', <TopicMcqs course={course} topic={topic.id} />, <small className="h-note">Multiple choice as in the exam. Each answer shows why it is right and why the others are wrong.</small>)}
        {sec('written', <WrittenPractice course={course.id} topic={topic.id} items={topic.written || []} />, <small className="h-note">The exam has written questions too. Write your answer, then mark it against the model answer and the mark scheme.</small>)}
        {sec('summary', <ul className="summary">{summaryFor(topic).map((x, j) => <F key={j} s={x} as="li" />)}</ul>)}
        {sec('cards', <Deck cards={cards} compact title={`${cards.length} cards from this lesson`} />)}
        {sec('match', <Match pairs={pairs} title="Nối từ" onFinish={r => update(st => { const t = (st.topics[tkey(course.id, topic.id)] ||= { opened: Date.now() }); t.matchBest = Math.max(t.matchBest || 0, Math.round(100 * r.n / (r.n + r.mistakes))); })} />)}

        <footer className="lesson-foot">
          {prev ? <a className="nav-prev" href={href(`/c/${course.id}/t/${prev.id}`)}><small>Previous</small><span>{prev.id} · {plain(prev.title)}</span></a> : <span />}
          {next ? <a className="nav-next" href={href(`/c/${course.id}/t/${next.id}`)}><small>Next lesson</small><span>{next.id} · {plain(next.title)}</span></a> : <span />}
        </footer>
      </div>
    </div>
  );
}
