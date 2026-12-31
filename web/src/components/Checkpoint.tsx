import { useEffect, useMemo, useState } from 'react';
import { readSaved, sigOf, writeSaved } from '../lib/saved';
import { motion } from 'motion/react';
import type { Card } from '../lib/learn';
import { plain, schedule, shuffle } from '../lib/learn';
import { update } from '../lib/store';
import { typedOk } from '../lib/typed';
import { F } from './ui';
import { WordBox } from './WordBox';

export type Q = { card: Card; type: 'mcq'; options: string[]; answer: string } | { card: Card; type: 'type'; answer: string };
export const norm = (s: string) => plain(s).toLowerCase().replace(/[\s.,;:'"()\[\]]+/g, ' ').trim();
export const firstLine = (s: string) => s.split('\n')[0];

/** A typed term counts when it says the same as the answer, however its symbols are typed (lib/typed.ts). */
export const sameTerm = (given: string, ans: string) => typedOk(plain(given), plain(ans));

export function build(cards: Card[], n = 5): Q[] {
  // distractors only come from the same family: authored terms with terms, rows of one table with rows of that table
  const fam = (c: Card) => c.kind === 'table' ? 'table:' + (c.hint || '') : c.kind;
  const pool = cards.filter(c => c.kind !== 'problem');
  const out: Q[] = [];
  const order = [...shuffle(pool.filter(c => c.kind === 'term' || c.kind === 'cloze')), ...shuffle(pool.filter(c => c.kind === 'table'))];
  for (const c of order) {
    if (out.length >= n) break;
    const ans = firstLine(c.back);
    if (c.kind === 'cloze') { if (plain(ans).length <= 40) out.push({ card: c, type: 'type', answer: ans }); continue; }
    if (plain(ans).length > 160) continue;
    const others = shuffle([...new Set(pool.filter(x => x !== c && fam(x) === fam(c)).map(x => firstLine(x.back)))].filter(b => norm(b) !== norm(ans) && plain(b).length <= 160)).slice(0, 3);
    if (others.length < 2) continue;
    out.push({ card: c, type: 'mcq', answer: ans, options: shuffle([ans, ...others]) });
  }
  return out;
}

/** Retrieval checkpoint inside the lesson: auto-marked, feeds the flashcard schedule. */
export function Checkpoint({ course, topic, cards }: { course: string; topic: string; cards: Card[] }) {
  // the questions, their option order and your answers survive a refresh; any edit to this lesson's cards starts fresh
  const sid = `cq:${course}:${topic}`;
  const sig = useMemo(() => sigOf(cards.map(c => c.id + c.back)), [cards]);
  const saved = useMemo(() => readSaved<any>(sid, sig), [sid, sig]);
  const [seed, setSeed] = useState(0);
  const qs = useMemo<Q[]>(() => {
    if (seed === 0 && saved?.qs) {
      const by = new Map(cards.map(c => [c.id, c]));
      const back = (saved.qs as any[]).map(x => by.get(x.id) ? { ...x, card: by.get(x.id)! } : null);
      if (back.every(Boolean)) return back.map(({ id, ...q }: any) => q) as Q[];
    }
    return build(cards);
  }, [cards, seed]);
  const first = seed === 0 && saved?.qs ? saved : null;
  const [res, setRes] = useState<Record<number, { ok: boolean; pick?: string }>>(first?.res || {});
  const [typed, setTyped] = useState<Record<number, string>>(first?.typed || {});
  const answered = Object.keys(res).length, right = Object.values(res).filter(r => r.ok).length;
  const [tried, setTried] = useState<Record<number, 1>>(first?.tried || {});
  useEffect(() => {
    writeSaved(sid, sig, { qs: qs.map(q => ({ id: q.card.id, type: q.type, answer: q.answer, ...(q.type === 'mcq' ? { options: q.options } : {}) })), res, typed, tried });
  }, [sid, sig, qs, res, typed, tried]);
  const retry = (i: number) => { setRes(r => { const n = { ...r }; delete n[i]; return n; }); setTyped(t => ({ ...t, [i]: '' })); };
  const retryWrong = () => Object.entries(res).forEach(([i, r]) => { if (!r.ok) retry(+i); });
  function mark(i: number, ok: boolean, pick?: string) {
    if (res[i]) return; setRes(r => ({ ...r, [i]: { ok, pick } }));
    const c = qs[i].card;
    if (tried[i]) return; setTried(t => ({ ...t, [i]: 1 }));   // only the first attempt counts for the flashcard schedule
    update(st => { st.cards[c.id] = schedule(st.cards[c.id], ok ? 'good' : 'again'); st.log.push({ at: Date.now(), course: c.course, kind: 'check', topic: c.topic, ok: ok ? 1 : 0 }); });
  }
  /** Same words, but the checker didn't see it: count it as right. */
  function mineWasRight(i: number) {
    setRes(r => ({ ...r, [i]: { ok: true } })); const c = qs[i].card;
    update(st => { const s = st.cards[c.id]; st.cards[c.id] = schedule(s && { ...s, reps: Math.max(0, s.reps - 1), lapses: Math.max(0, s.lapses - 1) }, 'good'); const l = [...st.log].reverse().find(x => x.kind === 'check' && x.topic === c.topic); if (l) l.ok = 1; });
  }
  const checkTyped = (i: number, ans: string) => mark(i, sameTerm(typed[i] || '', ans));
  if (!qs.length) return null;
  return (
    <div className="checkpoint">
      {qs.map((q, i) => { const r = res[i]; return (
        <div key={seed + ':' + i} className={'cq' + (r ? (r.ok ? ' ok' : ' no') : '')}>
          <div className="cq-q"><span className="cq-n">{i + 1}</span><F s={q.card.front} />{q.card.hint && q.type === 'mcq' && <small className="muted"> ({plain(q.card.hint)})</small>}</div>
          {q.type === 'mcq' ? <div className="cq-opts">{q.options.map(o => (
            <button key={o} disabled={!!r} className={'cq-opt' + (r ? (o === q.answer ? ' right' : o === r.pick ? ' wrong' : ' dim') : '')} onClick={() => mark(i, o === q.answer, o)}><F s={o} /></button>))}</div>
            : <form className="cq-type" onSubmit={e => { e.preventDefault(); checkTyped(i, q.answer); }}>
              <WordBox ans={q.answer} value={typed[i] || ''} disabled={!!r} onChange={v => setTyped(t => ({ ...t, [i]: v }))} onEnter={() => checkTyped(i, q.answer)} />
              {!r && <><button className="btn">Check</button><button type="button" className="btn ghost" onClick={() => mark(i, false)}>I don't know</button></>}
            </form>}
          {r && <motion.div className="cq-fb" initial={{ opacity: 0, y: -4 }} animate={{ opacity: 1, y: 0 }}>
            {r.ok ? <b>Right.</b> : <><b>Not quite.</b> {q.type === 'type' && (typed[i] || '').trim() && <button className="btn sm" onClick={() => mineWasRight(i)}>I typed the same thing</button>} <button className="btn sm" onClick={() => retry(i)}>Try again</button></>}
            {!r.ok && r.pick && (() => { const o = cards.find(x => x !== q.card && norm(firstLine(x.back)) === norm(r.pick!)); return o ? <p className="cq-whyno">Your pick, “<F s={r.pick} />”, is the answer to a different question: <F s={o.front} /></p> : null; })()}
            {r.ok ? <KeyBox q={q} /> : <details className="cq-show"><summary>Show the key</summary><KeyBox q={q} /></details>}
          </motion.div>}
        </div>); })}
      <div className="cq-end">
        <span>{answered < qs.length ? `${answered}/${qs.length} answered` : right === qs.length ? `All ${qs.length} right. Move on.` : `${right}/${qs.length} right. Re-read, then try a new set.`}</span>
        <span className="row" style={{ margin: 0 }}>{answered > right && <button className="btn" onClick={retryWrong}>Try the wrong ones again</button>}
        <button className="btn ghost" onClick={() => { setSeed(x => x + 1); setRes({}); setTyped({}); setTried({}); }}>New questions</button></span>
      </div>
    </div>
  );
}

function KeyBox({ q }: { q: Q }) {
  const full = q.card.back.split('\n');
  return <div className="key"><div className="key-h">Key</div>
    <p><b>Answer:</b> <F s={full[0]} /></p>
    {full.slice(1).map((l, j) => <F key={j} s={l} as="p" />)}
    {q.card.why ? q.card.why.split('\n').map((l, j) => <F key={'w' + j} s={l} as="p" />) : null}
  </div>;
}
