import { useState } from 'react';
import { F } from './ui';
import { plain, shuffle } from '../lib/learn';

const HARD = /[^\x20-\x7e’‘“”–—éüöäß]/, TWIN: Record<string, string> = { '→': '↔', '⇒': '⇐', '↔': '→', '⇔': '⇒', '≤': '≥', '≥': '≤', '<': '>', '>': '<', '=': '≠', '≠': '=', '≈': '=', '∧': '∨', '∨': '∧', '∪': '∩', '∩': '∪', '⊆': '∈', '+': '−', '−': '+' };
/** An answer with signs in it, cut into pieces to tap, plus one wrong sign. Nothing for plain words: those you type. */
export function pieces(ans: string): string[] {
  const s = plain(ans); if (!HARD.test(s) && !/[=<>^]/.test(s)) return [];
  const out: string[] = []; let d = 0; for (const w of s.split(/\s+/)) { if (d > 0) out[out.length - 1] += ' ' + w; else out.push(w); d += (w.match(/[([{]/g) || []).length - (w.match(/[)\]}]/g) || []).length; }
  if (out.length < 3 || out.length > 12) return []; const twin = out.map(w => TWIN[w]).find(w => w && !out.includes(w)); return twin ? [...out, twin] : out;
}

/** The one field for a missing word or formula, everywhere in the hub. Checked with sameTerm(). */
export function WordBox({ ans, value, onChange, onEnter, disabled, auto, className }: { ans: string; value: string; onChange: (v: string) => void; onEnter?: () => void; disabled?: boolean; auto?: boolean; className?: string }) {
  const [bits] = useState(() => shuffle(pieces(ans))), signs = HARD.test(plain(ans));
  const undo = () => { const v = value.trimEnd(), b = [...bits].sort((x, y) => y.length - x.length).find(x => v.endsWith(x)); onChange(b ? v.slice(0, -b.length).trimEnd() : v.slice(0, -1)); };
  return <div className="wbox">
    <input className={className} value={value} disabled={disabled} autoFocus={auto} spellCheck={false} autoComplete="off" autoCapitalize="off" onChange={e => onChange(e.target.value)} placeholder="Type the missing words" aria-label="Missing words"
      onKeyDown={e => { if (e.key === 'Enter' && onEnter && value.trim()) { e.preventDefault(); onEnter(); } }} />
    {!disabled && bits.length > 0 && <div className="wbox-bits"><span>Or tap the pieces:</span>{bits.map((b, i) => <button type="button" key={i} onClick={() => onChange((value.trimEnd() + ' ' + b).trim())}><F s={b} /></button>)}<button type="button" className="undo" disabled={!value} onClick={undo} aria-label="Take back the last piece">⌫</button></div>}
    {!disabled && signs && <small className="muted asis">Type signs the easy way: =&gt; for ⇒, &lt;= for ≤, ^2 for ², inf for ∞.</small>}
  </div>;
}
