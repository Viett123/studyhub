import { useEffect, useMemo, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import type { Card } from '../lib/learn';
import { schedule, nextIntervalLabel, type Grade } from '../lib/learn';
import { update, useAppState } from '../lib/store';
import { F, Kbd } from './ui';

const KIND: Record<Card['kind'], string> = { term: 'Recall', cloze: 'Fill the gap', table: 'Recall the row', problem: 'Solve it' };

export function Deck({ cards, title, onFinish, compact = false }: { cards: Card[]; title?: string; onFinish?: (stats: { good: number; again: number }) => void; compact?: boolean }) {
  const s = useAppState();
  const [queue, setQueue] = useState<Card[]>(() => cards.slice());
  const [flip, setFlip] = useState(false);
  const [stats, setStats] = useState({ good: 0, again: 0 });
  const [dir, setDir] = useState(1);
  useEffect(() => { setQueue(cards.slice()); setFlip(false); setStats({ good: 0, again: 0 }); }, [cards]);
  const card = queue[0];
  const total = cards.length, done = total - queue.filter((c, i) => queue.indexOf(c) === i && cards.includes(c)).length;

  function grade(g: Grade) {
    if (!card) return;
    update(st => {
      st.cards[card.id] = schedule(st.cards[card.id], g);
      st.log.push({ at: Date.now(), course: card.course, kind: 'card', topic: card.topic, ok: g === 'again' ? 0 : 1 });
    });
    setDir(g === 'again' ? -1 : 1);
    setStats(x => g === 'again' ? { ...x, again: x.again + 1 } : { ...x, good: x.good + 1 });
    setFlip(false);
    setQueue(q => { const rest = q.slice(1); if (g === 'again') rest.splice(Math.min(3, rest.length), 0, card); if (!rest.length) setTimeout(() => onFinish?.(stats), 0); return rest; });
  }
  useEffect(() => {
    const k = (e: KeyboardEvent) => {
      if ((e.target as HTMLElement)?.closest('input,textarea,[contenteditable]')) return;
      if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); setFlip(f => !f); }
      else if (flip && ['1', '2', '3', '4'].includes(e.key)) grade((['again', 'hard', 'good', 'easy'] as Grade[])[+e.key - 1]);
    };
    addEventListener('keydown', k); return () => removeEventListener('keydown', k);
  });
  const st = card ? s.cards[card.id] : undefined;
  const pct = total ? Math.round(100 * (total - new Set(queue.map(c => c.id)).size) / total) : 0;

  if (!total) return <div className="deck-empty">No cards here yet.</div>;
  if (!card) return (
    <motion.div className="deck-done" initial={{ opacity: 0, scale: .96 }} animate={{ opacity: 1, scale: 1 }}>
      <div className="burst" aria-hidden>{Array.from({ length: 14 }).map((_, i) => <i key={i} style={{ ['--a' as any]: `${i * 360 / 14}deg` }} />)}</div>
      <h3>Deck finished</h3>
      <p>{stats.good} recalled · {stats.again} to see again soon. Each card now has its next review date.</p>
      <button className="btn" onClick={() => setQueue(cards.slice())}>Go through again</button>
    </motion.div>
  );
  return (
    <div className={'deck' + (compact ? ' compact' : '')}>
      <div className="deck-head">
        {title && <span className="deck-title">{title}</span>}
        <span className="deck-count">{new Set(queue.map(c => c.id)).size} left</span>
        <span className="bar"><span style={{ width: pct + '%' }} /></span>
      </div>
      <div className="card-stage" onClick={() => setFlip(f => !f)}>
        <AnimatePresence mode="wait" custom={dir}>
          <motion.div key={card.id + ':' + stats.good + ':' + stats.again} className="fcard" custom={dir}
            initial={{ opacity: 0, x: 40 * dir, rotate: 1.5 * dir }} animate={{ opacity: 1, x: 0, rotate: 0 }} exit={{ opacity: 0, x: -60 * dir, rotate: -2 * dir }}
            transition={{ type: 'spring', stiffness: 380, damping: 32 }}>
            <motion.div className="fcard-in" animate={{ rotateY: flip ? 180 : 0 }} transition={{ duration: .45, ease: [.2, .8, .2, 1] }}>
              <div className="face front">
                <span className="kind">{KIND[card.kind]}</span>
                <F s={card.front} as="div" className="q" />
                {card.hint && <F s={card.hint} as="div" className="ctx" />}
                <span className="tap">Tap or press <Kbd>Space</Kbd> to flip</span>
              </div>
              <div className="face back">
                <span className="kind">Answer</span>
                <div className="a">{card.back.split('\n').map((l, i) => <F key={i} s={l} as="p" />)}</div>
                {card.why && <div className="fwhy">{card.why.split('\n').map((l, i) => <F key={i} s={l} as="p" />)}</div>}
              </div>
            </motion.div>
          </motion.div>
        </AnimatePresence>
      </div>
      <div className={'grades' + (flip ? ' on' : '')} aria-hidden={!flip}>
        {(['again', 'hard', 'good', 'easy'] as Grade[]).map((g, i) => (
          <button key={g} className={'g g-' + g} disabled={!flip} onClick={() => grade(g)}>
            <b>{g[0].toUpperCase() + g.slice(1)}</b><small>{nextIntervalLabel(st, g)} · <Kbd>{i + 1}</Kbd></small>
          </button>
        ))}
      </div>
    </div>
  );
}

export function useStable<T>(f: () => T, deps: any[]) { return useMemo(f, deps); }
