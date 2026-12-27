import { createContext, useContext, useEffect, useMemo, useState } from 'react';
import type { Course, Format } from '../lib/types';
import { bodyHTML, fmt, plain } from '../lib/learn';
import { segments } from '../lib/mathtext';
import { href } from '../lib/router';
import { CourseHeader, CourseTabs } from '../pages/CourseHome';

/** "___" in a format is a gap to fill in. */
const gap = (h: string) => h.replace(/\uE010/g, '<span class="fo-gap" role="img" aria-label="fill in"></span>');
const SIGN: Record<string, string> = { '=': '=', '≡': '\\equiv', '≠': '\\neq', '≤': '\\leq', '≥': '\\geq', '<': '<', '>': '>', '→': '\\to', '↔': '\\leftrightarrow', '⇔': '\\Leftrightarrow', '↦': '\\mapsto', '∈': '\\in', '∉': '\\notin', '⊆': '\\subseteq', '∪': '\\cup', '∩': '\\cap', '∧': '\\wedge', '∨': '\\vee', '¬': '\\neg', '∀': '\\forall', '∃': '\\exists', '⊕': '\\oplus', '·': '\\cdot', '−': '-', '⁻¹': '{}^{-1}', 'ᵀ': '{}^{T}' };
const SIGNS = new RegExp(Object.keys(SIGN).join('|'), 'g');
/** Formulas are found by the usual reader. Signs that stand alone next to a gap or a word ("det A = ___") are drawn as maths too.
 *  In logic T and F are the values true and false, elsewhere T is a map. Long sets may break after a comma. */
const line = (s: string, logic: boolean) => gap(fmt(segments(s.replace(/___/g, '\uE010'), { lone: true }).map(x => {
  if (x.tex != null) { const t = x.tex.replace(/([)}\w]),\\,(?=[({\\\w])/g, '$1,\\allowbreak\\,'); return `\\(${logic ? t.replace(/(?<![A-Za-z\\{])([TF])(?![A-Za-z}])/g, '\\text{$1}') : t}\\)`; }
  return x.t.replace(SIGNS, m => `\\({${SIGN[m]}}\\)`).replace(/(?<![A-Za-z'’"“(\\-])T(?![A-Za-z'’"”-])/g, logic ? '\\(\\text{T}\\)' : '\\(T\\)');
}).join('')));
const Logic = createContext(false);
function Txt({ s, as: T = 'span', className }: { s: any; as?: any; className?: string }) {
  const logic = useContext(Logic);
  if (Array.isArray(s)) return <div className={className}>{s.map((x, i) => <Txt key={i} s={x} as="p" />)}</div>;
  if (typeof s === 'object') return <div className={'lx ' + (className || '')} dangerouslySetInnerHTML={{ __html: bodyHTML([s]) }} />;
  return <T className={className} dangerouslySetInnerHTML={{ __html: line(s, logic) }} />;
}

/** One exercise type: how to recognise it, what to write, and the same lines filled in. */
export function FormatCard({ course, f, open, onToggle, lessons = true }: { course: Course; f: Format; open: boolean; onToggle: () => void; lessons?: boolean }) {
  return <Logic.Provider value={f.p === 'Logic and proofs'}><article className={'fo' + (open ? ' open' : '')} id={'fo-' + f.id}>
    <h3><button type="button" onClick={onToggle} aria-expanded={open}><Txt s={f.n} />{f.x && <small>Past exam</small>}<i aria-hidden /></button></h3>
    {open && <div className="fo-b">
      <p className="fo-see"><b>The question says</b> <Txt s={f.see} /></p>
      <div className="fo-rec"><b>Recall</b>{f.rec.map((r, i) => <Txt key={i} s={r} as="p" />)}</div>
      <div className="fo-g">
        <div className="fo-h"><b>Write this</b><div><b>Example</b> <Txt s={f.q} /></div></div>
        <ol>{f.s.map(([l, w, e], i) => <li key={i}><div className="fo-w"><Txt s={l} as="b" /> <Txt s={w} /></div><Txt s={e} as="div" className="fo-e" /></li>)}</ol>
      </div>
      {f.chk && <p className="fo-chk"><b>Check</b> <Txt s={f.chk} /></p>}
      {f.note && <p className="fo-note"><b>Note</b> <Txt s={f.note} /></p>}
      <p className="fo-f">{f.x && <span>{f.x}</span>}{lessons && f.t.map(id => { const t = course.topics.find(x => x.id === id); return t && <a key={id} href={href(`/c/${course.id}/t/${id}`)}>Lesson {id}: {plain(t.title)}</a>; })}{!lessons && <a href={href(`/c/${course.id}/formats/${f.id}`)}>All formats</a>}</p>
    </div>}
  </article></Logic.Provider>;
}

/** The formats that belong to one lesson. */
export function LessonFormats({ course, topic }: { course: Course; topic: string }) {
  const l = (course.formats || []).filter(f => f.t.includes(topic)), [open, setOpen] = useState<string | null>(l.length === 1 ? l[0].id : null);
  return <div className="fos">{l.map(f => <FormatCard key={f.id} course={course} f={f} open={open === f.id} onToggle={() => setOpen(o => o === f.id ? null : f.id)} lessons={false} />)}</div>;
}

export function FormatsPage({ course, id }: { course: Course; id?: string }) {
  const all = course.formats || [], [open, setOpen] = useState<string | null>(id || null), [q, setQ] = useState(''), [exam, setExam] = useState(false);
  const hay = useMemo(() => new Map(all.map(f => [f.id, plain([f.n, f.see, ...f.rec.filter(x => typeof x === 'string'), f.q, f.t.join(' ')].join(' ')).toLowerCase()])), [all]);
  const w = q.toLowerCase().split(/\s+/).filter(Boolean), list = all.filter(f => (!exam || f.x) && w.every(k => hay.get(f.id)!.includes(k)));
  useEffect(() => { if (!id) return; setOpen(id); setTimeout(() => document.getElementById('fo-' + id)?.scrollIntoView({ block: 'start' }), 80); }, [id]);
  return <div className="page fo-page">
    <CourseHeader course={course} /><CourseTabs course={course} on="formats" />
    <p className="intro">One format for every exercise type. Find the type, copy the lines and fill the gaps. The example shows the same lines filled in.</p>
    <div className="fo-bar"><input type="search" value={q} onChange={e => setQ(e.target.value)} placeholder="Find a type: subspace, inverse, RSA…" aria-label="Find a format" />
      <button type="button" className={'btn' + (exam ? ' on' : '')} aria-pressed={exam} onClick={() => setExam(x => !x)}>Past exam only</button><span>{list.length} of {all.length}</span></div>
    {[...new Set(list.map(f => f.p))].map(p => <section key={p}><h2>{p}</h2><div className="fos">{list.filter(f => f.p === p).map(f => <FormatCard key={f.id} course={course} f={f} open={open === f.id} onToggle={() => setOpen(o => o === f.id ? null : f.id)} />)}</div></section>)}
    {!list.length && <p>No format matches “{q}”. Try one word, such as "matrix" or "relation".</p>}
  </div>;
}
