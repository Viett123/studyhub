import { useEffect, useRef } from 'react';
import { MathfieldElement } from 'mathlive';

MathfieldElement.fontsDirectory = null;   // the same fonts already come with KaTeX
MathfieldElement.soundsDirectory = null;
const SHORT = { oo: '\\infty', inf: '\\infty', infinity: '\\infty', union: '\\cup', cup: '\\cup', arcsin: '\\arcsin', arccos: '\\arccos', arctan: '\\arctan' };
let last: MathfieldElement | null = null;
/** Types into the box used last (for the symbol buttons). */
export function insert(tex: string) { if (!last?.isConnected) return; last.dispatchEvent(new Event('an-insert')); last.executeCommand(['insert', tex, { focus: true, scrollIntoView: false } as any]); last.focus(); }

/** Opens or closes the on-screen maths keyboard for the box used last. */
export function keyboard() { const k = window.mathVirtualKeyboard; if (k.visible) { k.hide(); return; } if (!last?.isConnected) return; last.focus(); k.show({ animate: true });
  // it can cover its own button, so Esc or a tap anywhere else closes it too
  const off = (e: Event) => { if (e instanceof KeyboardEvent ? e.key !== 'Escape' : (e.composedPath() as Element[]).some(x => x.matches?.('math-field, .ML__keyboard, .an-syms'))) return; k.hide(); end(); };
  const end = () => { document.removeEventListener('pointerdown', off, true); document.removeEventListener('keydown', off, true); };
  document.addEventListener('pointerdown', off, true); document.addEventListener('keydown', off, true);
}

/** One pair of round brackets around everything? */
const whole = (g: string) => { let d = 0; for (let i = 0; i < g.length; i++) { if (g[i] === '(') d++; else if (g[i] === ')' && !--d) return i === g.length - 1; } return false; };

interface Props { value: string; onChange: (v: string) => void; onEnter?: () => void; onMove?: (d: 'forward' | 'backward' | 'upward' | 'downward') => void; label: string; disabled?: boolean; mark?: 'ok' | 'no' | ''; small?: boolean; auto?: boolean; colon?: boolean; /** a comma separates values: it first leaves the root or fraction */ list?: boolean }

/** A maths input: / and : make fractions, ^ makes powers, sqrt and pi turn into symbols. */
export function MathBox({ value, onChange, onEnter, onMove, label, disabled, mark = '', small, auto, colon = true, list }: Props) {
  const host = useRef<HTMLSpanElement>(null), mf = useRef<MathfieldElement | null>(null), cb = useRef({ onChange, onEnter, onMove }); cb.current = { onChange, onEnter, onMove };
  useEffect(() => {
    const m = new MathfieldElement(); mf.current = m; host.current!.append(m);
    m.smartSuperscript = false; m.smartFence = false; // brackets stay exactly as typed
    m.mathVirtualKeyboardPolicy = matchMedia('(pointer: coarse)').matches ? 'auto' : 'manual'; m.menuItems = [];
    m.inlineShortcuts = { ...m.inlineShortcuts, ...SHORT }; m.setAttribute('aria-label', label); m.value = value;
    let sent = value; const input = () => { const v = m.getValue('latex'); if (v !== sent) { sent = v; cb.current.onChange(v); } }, // the input event can arrive after Enter: never report the same value twice
      focus = () => { last = m; };
    let typed = true; const visual = () => { typed = false; };
    // A drawing pen (XP-Pen, Wacom …) can take the focus away again right after the tap: the box looks active but ignores the keyboard.
    // So after every tap, make sure that the box really has it.
    const timers: number[] = []; const live = () => document.activeElement === m && !!m.shadowRoot?.activeElement;
    const settle = () => {
      timers.splice(0).forEach(clearTimeout); for (const t of [90, 260]) timers.push(window.setTimeout(() => { if (!m.isConnected || m.readOnly || live()) return; const a = document.activeElement; if (a && a !== m && a.matches('input,textarea,button,math-field')) return; m.blur(); m.focus(); }, t));
    };
    /** what stands before the cursor in this root, power, numerator …; start is 0 on the main line */
    const here = () => { const p = m.position; m.executeCommand('moveToGroupStart'); const start = m.position, before = m.getValue(start, p, 'latex').trim(); m.position = p; return { start, before }; };
    const open = (g: string) => { let d = 0; for (const c of g) d += c === '(' || c === '[' ? 1 : c === ')' || c === ']' ? -1 : 0; return d > 0; };
    /** is the cursor inside a fraction (not a root or a power)? */
    const inFraction = () => { const p = m.position, inner = `{${here().before}}`; m.executeCommand('moveAfterParent'); const t = here().before; m.position = p; return t.endsWith(inner) && !/(\\sqrt(\[[^\]]*\])?|\^|_)$/.test(t.slice(0, -inner.length)); };
    /** the term before the cursor becomes the numerator: 2(x+1)^2/ takes all of 2(x+1)^2 */
    const fraction = () => {
      const p = m.position, { start } = here(); let best: [number, number] | null = null, was = p;
      for (let i = 0; i < 300; i++) {
        m.executeCommand('extendSelectionBackward'); const r = m.selection.ranges[0]; if (r[0] === was || r[0] < start) break; was = r[0];
        const g = m.getValue(m.selection, 'latex').trim(); if (!g) continue; let d = 0, un = false; for (let j = g.length - 1; j >= 0; j--) { if (')]'.includes(g[j])) d++; else if ('(['.includes(g[j]) && --d < 0) un = true; } if (un) break; if (d) continue;
        if (/^([-+=,<>]|\\(le|ge|ne|lt|gt|cup|vert|lbrace)(?![a-z]))/.test(g) || /^\\(arc)?(sin|cos|tan|cot|sec|csc|ln|log)h?(?!\s*(\(|\^))(?![a-z])/.test(g)) break;
        best = [r[0], p];
      }
      m.position = p; if (best) m.selection = { ranges: [best] }; m.executeCommand(['insert', best ? '\\frac{#0}{#?}' : '\\frac{#?}{#?}']);
    };
    const stop = (e: Event) => { e.preventDefault(); e.stopPropagation(); };
    const keys = (e: KeyboardEvent) => {
      if (e.ctrlKey || e.metaKey || m.mode !== 'math') return;
      if (/^Arrow|^Home$|^End$/.test(e.key)) typed = false; else if (e.key === '^') typed = true;
      // like on a calculator: x^2+1 is (x^2)+1 and 1/x+2 is (1/x)+2 unless brackets say otherwise. Not after an arrow key or a symbol button.
      if ((typed && /^[-+*/:÷]$/.test(e.key)) || (list && e.key === ',')) for (let i = 0; i < 6; i++) { const { start, before } = here(); if (!start || !before || open(before)) break; m.executeCommand('moveAfterParent'); }
      if (e.key === 'Enter' && !e.shiftKey) { stop(e); input(); cb.current.onEnter?.(); }
      else if (e.key === '/' || (colon && (e.key === ':' || e.key === '÷'))) { stop(e); fraction(); typed = true; }
      else if (e.key === '|') { stop(e); m.executeCommand(['insert', '\\vert']); }
      // a space steps out of a power, root or fraction, but never out of an open bracket or right after "sin"
      else if (e.key === ' ') { stop(e); const { start, before } = here(); if (start > 0 && before && !open(before) && !/(\\(a?r?c?(sin|cos|tan|cot|sec|csc)h?|ln|log|exp|cdot|times)|[-+=,<>])$/.test(before)) m.executeCommand('moveAfterParent'); }
      // ")" first steps out to where its "(" is: x^(4/3) is x to the power 4/3
      else if (e.key === ')' || e.key === ']') { for (let i = 0; i < 6; i++) { const { start, before } = here(); if (open(before) || !start) break; m.executeCommand('moveAfterParent'); } }
    };
    // sqrt(…), 1/(…) and x^(…): the closing bracket also leaves the root, fraction or power, so typing on works as expected
    const close = (e: KeyboardEvent) => { if (e.key !== ')') return; const { start, before } = here(); if (start > 0 && before[0] === '(' && whole(before) && !inFraction()) m.executeCommand('moveAfterParent'); };
    const out = (e: Event) => { const d = (e as CustomEvent).detail?.direction; if (cb.current.onMove && d) { e.preventDefault(); cb.current.onMove(d); } };
    m.addEventListener('input', input); m.addEventListener('focusin', focus); m.addEventListener('keydown', keys, { capture: true }); m.addEventListener('keyup', close); m.addEventListener('pointerdown', visual); m.addEventListener('an-insert', visual); for (const t of ['pointerdown', 'pointerup', 'pointercancel', 'click']) m.addEventListener(t, settle); m.addEventListener('move-out', out);
    if (auto && !matchMedia('(pointer: coarse)').matches) setTimeout(() => m.isConnected && m.focus(), 60);
    return () => { timers.forEach(clearTimeout); m.remove(); if (last === m) last = null; };
  }, []);
  useEffect(() => { const m = mf.current; if (m && m.getValue('latex') !== value && !m.hasFocus()) m.setValue(value, { silenceNotifications: true } as any); }, [value]);
  useEffect(() => { if (mf.current) mf.current.readOnly = !!disabled; }, [disabled]);
  return <span ref={host} className={'an-box' + (small ? ' small' : '') + (mark ? ' ' + mark : '') + (disabled ? ' off' : '')} />;
}
