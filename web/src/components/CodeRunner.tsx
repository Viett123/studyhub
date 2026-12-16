import { useEffect, useMemo, useRef, useState } from 'react';
import { Html } from './ui';

/** Live MIPS runner for exercises that ask you to write code.
 *  Your code is re-run every time you change it (after a short pause): every register it uses
 *  appears in the table with its starting value, and Step / Run show how each line changes them.
 *  After an edit the runner replays to the step you were on, so you keep your place. */

const M = () => (window as any).MTRACE;
const BASE = 0x10010000;

const READS_D = new Set(['sw', 'sb', 'beq', 'bne', 'blt', 'bgt', 'ble', 'bge', 'mult', 'jr']);
const BYTE = new Set(['lb', 'lbu', 'sb']);
const MEMOPS = new Set(['lw', 'sw', 'lb', 'lbu', 'sb']);

/** Labels a snippet jumps to but does not define (e.g. "j L1" to a far-away label) get a stand-in
 *  "L1: nop" at the end, so the snippet still runs. Returns the code to run and the added labels. */
export function withLabels(code: string): { code: string; added: string[] } {
  const m = M(); const added: string[] = []; let c = code;
  for (let i = 0; i < 6; i++) {
    try { m.parse(c); return { code: c, added }; }
    catch (e: any) { const l = /label (\w+) is not defined/.exec(e.message)?.[1]; if (!l) return { code: c, added }; added.push(l); c += `\n${l}: nop`; }
  }
  return { code: c, added };
}
const runnable = (t: string) => { try { return M().parse(withLabels(t).code).prog.length > 0; } catch { return false; } };

/** The MIPS code of an exercise's model answer, or null if it is not a MIPS-writing exercise. */
export function modelCode(ex: { q: string; a: any }): string | null {
  const m = M(); if (!m) return null;
  const items: any[] = Array.isArray(ex.a) ? ex.a : [ex.a];
  for (const it of items) {
    const t = it && typeof it === 'object' && it.code?.text;
    if (t && /\$/.test(t) && runnable(t)) return t;
  }
  // answers written inline, e.g. "`slt $t0, $s1, $s2` / `bne $t0, $zero, L`", for questions that ask you to write code
  if (!/translate|write|implement|rewrite|load .* into|set bit|clear|how do you|compute/i.test(ex.q) || /encode|decode/i.test(ex.q)) return null;
  const snips: string[] = [];
  for (const it of items) if (typeof it === 'string') for (const mm of it.matchAll(/`([^`]+)`/g)) if (/^[a-z]+\s+\$/.test(mm[1].trim())) snips.push(mm[1].trim());
  const t = snips.join('\n');
  return t && runnable(t) ? t : null;
}

export interface Start { regs: string; mem: string; strings: { base: number; text: string }[] }

/** Guess sensible starting values: every register the model answer reads before writing it. */
export function guessStart(code: string): Start {
  const m = M(); const out: Start = { regs: '', mem: '', strings: [] };
  let P: any; try { P = m.parse(withLabels(code).code); } catch { return out; }
  const written = new Set<number>(), inputs: number[] = [], addr = new Set<number>(), bytes = new Set<number>();
  for (const p of P.prog) {
    const reads = READS_D.has(p.op) ? [p.d, p.s, p.t] : [p.s, p.t];
    if (MEMOPS.has(p.op)) { addr.add(p.s); if (BYTE.has(p.op)) bytes.add(p.s); }
    for (const r of reads) if (r != null && r !== 0 && r !== 28 && r !== 29 && r !== 31 && !written.has(r) && !inputs.includes(r)) inputs.push(r);
    if (!READS_D.has(p.op) && p.d != null) written.add(p.d);
  }
  // a register that is added into an address later used by lw/sw is itself an address (an array base),
  // unless it reached the address through a shift (then it is an index): follow the data flow backwards
  const shifted = new Set<number>(), shiftSrc = new Set<number>();
  for (const p of P.prog) if (p.op === 'sll' || p.op === 'mult' || p.op === 'mul') { if (p.d != null) shifted.add(p.d); if (p.s != null) shiftSrc.add(p.s); }
  const ADDS = new Set(['add', 'addu', 'addi', 'addiu', 'sub', 'subu', 'move']);
  for (let changed = true; changed;) {
    changed = false;
    for (const p of P.prog) if (ADDS.has(p.op) && addr.has(p.d)) for (const r of [p.s, p.t]) {
      if (r == null || r === 0 || addr.has(r) || shifted.has(r) || shiftSrc.has(r)) continue;
      addr.add(r); changed = true;
    }
  }
  const small = [7, 3, 5, 2, 4, 6, 8, 9, 1];
  const parts: string[] = []; let si = 0, block = 0;
  for (const r of inputs) {
    const name = '$' + m.names[r];
    if (bytes.has(r)) { const b = BASE + 0x40 * (out.strings.length + 1); out.strings.push({ base: b, text: 'VGU!' }); parts.push(`${name} = 0x${b.toString(16)}`); }
    else if (addr.has(r)) { parts.push(`${name} = 0x${(BASE + 0x20 * block).toString(16)}`); block++; }
    else parts.push(`${name} = ${small[si++ % small.length]}`);
  }
  // a destination that is only an address (e.g. the second array of strcpy) gets its own place too
  out.regs = parts.join(', ');
  if (block) out.mem = Array.from({ length: 8 * block }, (_, i) => String(10 * (i % 8 + 1) + 100 * Math.floor(i / 8))).join(' ');
  return out;
}

function parseStart(s: Start) {
  const regs: Record<string, number> = {};
  for (const x of s.regs.split(/[,\n]/)) {
    const t = x.trim(); if (!t) continue;
    const mm = /^(\$\w+)\s*=\s*(-?(?:0x[0-9a-f]+|\d+))$/i.exec(t);
    if (!mm) throw new Error(`Start values: write them like $s0 = 5, $s3 = 0x10010000 (problem near "${t}").`);
    M().regNum(mm[1]);
    regs[mm[1]] = /0x/i.test(mm[2]) ? (mm[2][0] === '-' ? -parseInt(mm[2].slice(1), 16) : parseInt(mm[2], 16)) : parseInt(mm[2], 10);
  }
  const words = s.mem.split(/[,\s]+/).filter(Boolean).map(w => { const v = /0x/i.test(w) ? parseInt(w, 16) : parseInt(w, 10); if (isNaN(v)) throw new Error(`Memory: "${w}" is not a number.`); return v; });
  return { regs, mem: words.length ? { base: BASE, words } : null, strings: s.strings, show: Object.keys(regs) };
}

function useDebounced<T>(v: T, ms: number) {
  const [d, setD] = useState(v);
  useEffect(() => { const id = setTimeout(() => setD(v), ms); return () => clearTimeout(id); }, [v, ms]);
  return d;
}

export function CodeRunner({ code, start, title }: { code: string; start: Start; title?: string }) {
  const dcode = useDebounced(code, 350);
  const prevId = useRef<string | null>(null);
  const keep = useRef(0);
  const { html, err } = useMemo(() => {
    const m = M();
    if (!m) return { html: '', err: 'The runner is still loading.' };
    if (prevId.current) keep.current = m.pos(prevId.current);
    if (!dcode.trim()) return { html: '', err: '' };
    try {
      const w = withLabels(dcode);
      const note = w.added.length ? `<p class="runner-note">Label ${w.added.join(', ')} is outside this snippet, so the runner added <code>${w.added.map(l => l + ': nop').join(', ')}</code> at the end.</p>` : '';
      return { html: note + m.render({ ...parseStart(start), code: w.code, title }), err: '' };
    }
    catch (e: any) { return { html: '', err: e.message }; }
  }, [dcode, start, title]);
  useEffect(() => {
    const id = /id="(mt\d+)"/.exec(html)?.[1] || null;
    if (id && keep.current > 0) M().goTo(id, keep.current);
    prevId.current = id;
  }, [html]);
  if (!dcode.trim()) return <p className="runner-empty">Type your MIPS code in the box above. It runs here as you type: every register you use appears with its value, then press Step to watch it change.</p>;
  return <div className="runner">{err ? <div className="runner-err">⚠ {err}</div> : <Html html={html} />}</div>;
}

/** The editable start values shared by your runner and the model-answer runner. */
export function StartEditor({ value, onChange, onReset }: { value: Start; onChange: (s: Start) => void; onReset: () => void }) {
  return (
    <details className="runner-start">
      <summary>Start values: <code>{value.regs || 'all registers 0'}</code></summary>
      <label>Registers <input value={value.regs} spellCheck={false} onChange={e => onChange({ ...value, regs: e.target.value })} placeholder="$s1 = 7, $s2 = 3" /></label>
      <label>Memory words from 0x10010000 <input value={value.mem} spellCheck={false} onChange={e => onChange({ ...value, mem: e.target.value })} placeholder="10 20 30 40" /></label>
      {value.strings.length > 0 && <p className="muted small">Text in memory: {value.strings.map(s => `"${s.text}" at 0x${s.base.toString(16)}`).join(', ')}</p>}
      <button type="button" className="btn sm ghost" onClick={onReset}>Reset to the suggested values</button>
    </details>
  );
}

/** Tab inserts spaces in the code box instead of leaving it. */
export function codeKeys(e: React.KeyboardEvent<HTMLTextAreaElement>, set: (v: string) => void) {
  if (e.key !== 'Tab' || e.shiftKey) return;
  e.preventDefault();
  const el = e.currentTarget, a = el.selectionStart, b = el.selectionEnd, v = el.value;
  set(v.slice(0, a) + '    ' + v.slice(b));
  requestAnimationFrame(() => { el.selectionStart = el.selectionEnd = a + 4; });
}
