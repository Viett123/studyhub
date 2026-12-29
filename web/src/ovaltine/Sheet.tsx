import type { Q } from './data';
/** Where the answer is on the printed open-book cheat sheet. It trains looking things up, so it never counts as help. */
export function Sheet({ q }: { q: Q }) {
  const way = (page: number, group: string) => { const ch = group.match(/^(\d+)\. /); return ch ? <>page 1, “Facts, chapter by chapter”, <b>{group}</b> (edge tab {ch[1]})</> : page === 9 || page === 10 ? <>page 1, “Sentences you can copy” (edge tab SAY)</> : <>page 1, box <b>{group}</b> (edge tab DO)</>; };
  return <section className="ov-sheet ov-in" aria-label="Place on the cheat sheet"><ul>{q.cs!.map(([p, title, at, group, tip], i) => <li key={i}><span className="pg"><small>Page</small>{p}</span><div><b>{title}</b><span>{at[0].toUpperCase() + at.slice(1)}{tip ? '. ' + tip : ''}</span><em>Find it: {way(p, group)}</em></div></li>)}</ul>
    {q.csx && <p className="gap"><b>Missing on the sheet.</b> {q.csx} Write it on your copy.</p>}</section>;
}
