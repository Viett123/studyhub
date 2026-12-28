/** A pet that follows the mouse in the sidebar, sits and takes pats, and can be carried anywhere on the screen.
 *  Kept out of React. It only asks for animation frames while it walks or is carried. */
import './pet.css';
import { PETS, type Kind } from './petart';

type Pose = 'run' | 'sit' | 'nap' | 'held';
type Spot = { x: number; y: number }; // parts of the window, 0 to 1
const TOP = 300, NEAR = 7, REACH = 80, NAP = 6000, DRAG = 6; // px a second, px, px, ms, px
const SPOT = 'hub2-pet-spot';
const readSpot = (): Spot | null => { try { const s = JSON.parse(localStorage.getItem(SPOT) || 'null'); return s && isFinite(s.x) && isFinite(s.y) ? s : null; } catch { return null; } };
const saveSpot = (s: Spot | null) => { try { if (s) localStorage.setItem(SPOT, JSON.stringify(s)); else localStorage.removeItem(SPOT); } catch { /* private mode */ } };

/** Puts the pet on the page and returns a function that takes it away. */
export function start(side: HTMLElement, kind: Kind) {
  const el = document.createElement('div'); el.className = 'pet'; el.dataset.kind = kind; el.setAttribute('aria-hidden', 'true');
  el.innerHTML = `<span class="say">${PETS[kind].say}</span><svg viewBox="0 0 64 54"><path class="heart" d="M50 3c-2-3-6-1-5 2 .6 2 3 3.5 5 5 2-1.5 4.4-3 5-5 1-3-3-5-5-2z"/><g class="turn">${PETS[kind].art}</g></svg>`;
  const turn = el.querySelector<SVGGElement>('.turn')!, eyes = [...el.querySelectorAll<SVGGElement>('.eyes')];
  let x = 0, y = 0, tx = 0, ty = 0, mx = 0, my = 0, raf = 0, was = 0, timer = 0, dir = 1, pose: Pose = 'sit', shown = false;
  let placed: Spot | null = readSpot(), sitting = false, down: { id: number; x: number; y: number; dx: number; dy: number; far: boolean } | null = null;

  const bar = () => { const b = side.getBoundingClientRect(), s = getComputedStyle(side); return s.visibility === 'hidden' || b.right < 40 ? null : b; };
  const clamp = () => { x = Math.max(28, Math.min(innerWidth - 28, x)); y = Math.max(44, Math.min(innerHeight - 4, y)); };
  const draw = (tilt = 0) => { el.style.transform = `translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`; turn.style.transform = pose === 'run' ? `scaleX(${dir}) rotate(${tilt.toFixed(0)}deg)` : pose === 'held' ? `rotate(${kind === 'slime' ? 0 : -55}deg)` : ''; };
  const show = (p: Pose) => { pose = p; el.dataset.pose = p; draw(); };
  const look = () => { const a = Math.atan2(my - y + 26, mx - x); for (const e of eyes) e.style.transform = `translate(${(Math.cos(a) * 1.8).toFixed(1)}px,${(Math.sin(a) * 1.5).toFixed(1)}px)`; };
  const later = (f: () => void, ms: number) => { clearTimeout(timer); timer = window.setTimeout(f, ms); };
  const halt = () => { cancelAnimationFrame(raf); raf = 0; clearTimeout(timer); };
  const flash = (c: string) => { el.classList.remove('hop', 'land', 'bounce'); void el.offsetWidth; el.classList.add(c); };
  const appear = () => { if (!shown) { shown = true; document.body.append(el); el.classList.add('in'); setTimeout(() => el.classList.remove('in'), 400); } };
  const vanish = () => { halt(); shown = false; el.remove(); };

  /** Waiting: sits, then falls asleep. A placed pet keeps finding small things to do around its spot. */
  const rest = () => { halt(); show('sit'); look(); later(placed && !sitting ? play : () => show('nap'), placed ? 2500 + Math.random() * 2500 : NAP); };
  const play = () => {
    if (!placed || document.hidden) return later(play, 4000);
    const n = Math.random();
    if (n < .4) { const hx = placed.x * innerWidth, hy = placed.y * innerHeight; tx = hx + Math.random() * 80 - 40; ty = hy + Math.random() * 16 - 8; return go(); }
    if (n < .6) { show('sit'); flash('bounce'); }
    else if (n < .75) show('nap');
    else { show('sit'); mx = x + (Math.random() < .5 ? -200 : 200); my = y - 40; look(); }
    later(play, 2500 + Math.random() * 3500);
  };
  const step = (t: number) => {
    const d0 = Math.min(.05, (t - was) / 1000 || .016); was = t; const dx = tx - x, dy = ty - y, d = Math.hypot(dx, dy);
    if (d < NEAR) { raf = 0; return rest(); }
    const top = (placed ? 45 : TOP) * (kind === 'turtle' ? .55 : 1), v = Math.min(top, 60 + d * 3.2) * d0, k = Math.min(1, v / d);
    x += dx * k; y += dy * k; if (Math.abs(dx) > 3) dir = dx > 0 ? 1 : -1;
    draw(kind === 'slime' ? 0 : Math.max(-38, Math.min(38, Math.atan2(dy, Math.abs(dx) + 12) * 57.3))); raf = requestAnimationFrame(step);
  };
  const go = () => { clearTimeout(timer); clamp(); if (raf) return; show('run'); was = performance.now(); raf = requestAnimationFrame(step); };

  /** Sidebar mode: walk to beside the pointer, but stand still while it is close enough to reach the pet. */
  const move = (e: PointerEvent) => {
    if (e.pointerType === 'touch' || placed || down) return;
    const b = bar(); if (!b) return; mx = e.clientX; my = e.clientY;
    const right = mx + 40 < b.right - 24; tx = Math.max(b.left + 26, Math.min(b.right - 26, mx + (right ? 40 : -44))); ty = Math.max(b.top + 44, Math.min(b.bottom - 4, my + 26));
    if (!shown) { x = tx; y = ty; appear(); rest(); return; }
    if (sitting) { look(); return; }
    if (Math.hypot(mx - x, my - (y - 20)) > REACH) go(); else if (!raf && pose !== 'run') { if (pose === 'nap') rest(); else look(); }
  };
  /** The pet and the sidebar count as one area: stepping from one to the other is neither leaving nor coming back. */
  const outside = (e: PointerEvent) => { const n = e.relatedTarget as Node | null; return !n || (!side.contains(n) && !el.contains(n)); };
  const enter = (e: PointerEvent) => { if (outside(e)) sitting = false; };
  const leave = (e: PointerEvent) => { if (outside(e) && !placed && !down && shown) rest(); };

  const press = (e: PointerEvent) => {
    if (e.button !== 0) return; e.preventDefault(); e.stopPropagation(); halt(); el.setPointerCapture(e.pointerId);
    down = { id: e.pointerId, x: e.clientX, y: e.clientY, dx: x - e.clientX, dy: y - e.clientY, far: false };
  };
  const drag = (e: PointerEvent) => {
    if (!down || e.pointerId !== down.id) return;
    if (!down.far && Math.hypot(e.clientX - down.x, e.clientY - down.y) < DRAG) return;
    if (!down.far) { down.far = true; down.dx = 0; down.dy = 36; el.classList.remove('hop', 'land', 'bounce', 'in'); el.classList.add('held'); show('held'); }
    x = e.clientX + down.dx; y = e.clientY + down.dy; clamp(); draw();
  };
  const release = (e: PointerEvent) => {
    if (!down || e.pointerId !== down.id) return;
    const d = down; down = null; el.classList.remove('held');
    if (d.far) {
      const b = bar(), home = !!b && e.clientX >= b.left && e.clientX <= b.right;
      placed = home ? null : { x: x / innerWidth, y: y / innerHeight }; saveSpot(placed); sitting = false; rest(); flash('land');
    } else if (e.type === 'pointercancel') rest();
    else if (!sitting) { sitting = true; rest(); } // first click: sit
    else { show('sit'); look(); flash('hop'); later(() => show('nap'), NAP); } // more clicks: pats
  };
  const size = () => {
    if (!el.isConnected && !placed) return;
    if (placed) { x = placed.x * innerWidth; y = placed.y * innerHeight; clamp(); appear(); if (!down) rest(); }
    else if (!bar()) vanish(); else if (!down) rest();
  };
  const settled = () => { setTimeout(() => { if (!placed && !bar()) vanish(); }, 300); }, watch = new MutationObserver(settled);

  el.addEventListener('pointerdown', press); el.addEventListener('pointermove', drag); el.addEventListener('pointerup', release); el.addEventListener('pointercancel', release);
  el.addEventListener('pointerenter', enter); el.addEventListener('pointerleave', leave); el.addEventListener('click', e => e.stopPropagation());
  side.addEventListener('pointerenter', enter); side.addEventListener('pointermove', move, { passive: true }); side.addEventListener('pointerleave', leave);
  addEventListener('resize', size, { passive: true }); if (side.parentElement) watch.observe(side.parentElement, { attributes: true, attributeFilter: ['class'] });
  if (placed) size();

  return () => {
    vanish(); watch.disconnect(); removeEventListener('resize', size);
    side.removeEventListener('pointerenter', enter); side.removeEventListener('pointermove', move); side.removeEventListener('pointerleave', leave);
  };
}
