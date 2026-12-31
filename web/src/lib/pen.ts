/** Drawing pens (XP-Pen, Wacom …), for every page: a tapped text field keeps the keyboard, and a shaky tap on a button still counts.
 *  It listens on the whole document, so new fields and buttons get it by themselves. Maths boxes have the same rule in MathBox.tsx. */
const FIELD = 'textarea, input:not([type]), input[type=text], input[type=search], input[type=number], input[type=email]';
const PRESS = 'button, a[href], summary, label, [role=button], [role=radio], [role=checkbox], [role=option], [role=tab]';
type Field = HTMLInputElement | HTMLTextAreaElement;
const el = (e: Event) => { const t = e.composedPath()[0]; return t instanceof Element ? t : null; };

// 1. The field tapped last gets the keyboard, whatever the pen driver does: checked a few times after the tap, and once more at the first key.
let field: Field | null = null, timers: number[] = [];
const drop = () => { timers.forEach(clearTimeout); timers = []; };
const hold = () => { if (field?.isConnected && !field.disabled && !field.readOnly && document.activeElement !== field) field.focus({ preventScroll: true }); };
// 2. When the pen slides off the edge of a button, Chrome sends the click to the box around it. A few pixels of shaking are fine here.
type Press = { b: HTMLElement; x: number; y: number; at: number; type: string; hit?: boolean };
let press: Press | null = null, wait: Press[] = [];   // wait = released, no click seen yet

document.addEventListener('pointerdown', e => {
  drop(); const t = el(e), f = t?.closest<HTMLElement>(FIELD) || t?.closest('label')?.querySelector<HTMLElement>(FIELD); field = (f as Field) || null;
  const b = t?.closest<HTMLElement>(PRESS); press = b && !f && e.pointerType !== 'touch' && e.button === 0 ? { b, x: e.clientX, y: e.clientY, at: Date.now(), type: e.pointerType } : null;
}, true);
document.addEventListener('pointerup', e => {
  if (field) timers = [0, 90, 260, 600].map(ms => window.setTimeout(hold, ms));
  const p = press; press = null; if (!p || Date.now() - p.at > 900 || Math.hypot(e.clientX - p.x, e.clientY - p.y) > (p.type === 'pen' ? 16 : 8)) return;
  wait.push(p); window.setTimeout(() => { wait = wait.filter(x => x !== p); if (!p.hit && p.b.isConnected && !(p.b as HTMLButtonElement).disabled) p.b.click(); }, 60);
}, true);
document.addEventListener('pointercancel', () => { press = null; if (field) timers = [0, 90, 260].map(ms => window.setTimeout(hold, ms)); }, true);
document.addEventListener('click', e => { const path = e.composedPath(); for (const p of wait) if (path.includes(p.b)) p.hit = true; }, true);
document.addEventListener('dragstart', e => { if (press) e.preventDefault(); }, true); // otherwise a shaky tap on a link starts dragging it
document.addEventListener('contextmenu', () => { press = null; }, true);
document.addEventListener('keydown', e => {
  if (/^(Shift|Control|Alt|Meta|CapsLock)$/.test(e.key)) return; drop(); const f = field; field = null;
  if (f && e.key !== 'Tab' && e.key !== 'Escape' && !e.ctrlKey && !e.metaKey && f.isConnected && !f.disabled && !f.readOnly && document.activeElement !== f) f.focus({ preventScroll: true }); // the key goes to the field that has the focus now
}, true);
export {};
