import { useState } from 'react';
import type { Deck, Q } from './data.ts';
import { Card } from './Question';

/** Questions you answer by reading the law: fill in and written ones. Everywhere else the text is a hint. */
export const reads = (q: Q) => !!q.law && (!q.p || q.p.some(p => p.s.t === 'word'));
const MEM = 'ov-law-hidden', hidden = () => { try { return localStorage.getItem(MEM) === '1'; } catch { return false; } }, keep = (x: boolean) => { try { localStorage.setItem(MEM, x ? '1' : '0'); } catch { } };
/** The articles a question is about, with the citation, and the other articles of the same group. */
export function Law({ deck, q, onOpen, solved }: { deck: Deck; q: Q; onOpen?: () => void; solved: boolean }) {
  const read = reads(q), [open, setOpen] = useState(() => read && !hidden()), [all, setAll] = useState(false); if (!q.law || !deck.laws) return null;
  const rest = (deck.tp?.[q.g?.[0] ?? -1]?.law || []).filter(k => !q.law!.includes(k)), list = all ? [...q.law, ...rest] : q.law;
  const flip = () => { if (!open && !read && !solved) onOpen?.(); if (read && !solved) keep(open); setOpen(!open); };
  return <section className={'ov-law' + (open ? ' open' : '')} aria-label="The law">
    <button type="button" className="ov-lawh" aria-expanded={open} onClick={flip}><span className="mono" aria-hidden>§</span><b>{open ? 'The law' : 'Read the law'}</b><em>{open ? read && !solved ? 'Hide it and try from memory' : 'Close' : !read && !solved ? 'Counts as a hint' : 'Open'}</em></button>
    {open && <div className="ov-lawb">{list.map(k => { const [cite, name, html] = deck.laws![k]; return <article key={k}><header><b>{cite}</b><span>{name}</span></header><Card html={html} /></article>; })}
      {rest.length > 0 && <button type="button" className="btn sm" aria-expanded={all} onClick={() => setAll(!all)}>{all ? 'Show only the main article' : `Show the whole group: ${rest.map(k => deck.laws![k][0].replace(/^GDPR, |^PDPL \(Vietnam\), /, '')).slice(0, 4).join(', ')}${rest.length > 4 ? ' …' : ''}`}</button>}</div>}
  </section>;
}
