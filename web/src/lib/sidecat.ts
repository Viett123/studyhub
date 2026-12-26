/** A small cat that chases the mouse in the sidebar. Loaded on the first click there, kept out of React, and idle (no frames, no timers but one) whenever it sits. */
import './sidecat.css';

const ART = `<svg viewBox="0 0 64 54" aria-hidden="true"><path class="heart" d="M50 3c-2-3-6-1-5 2 .6 2 3 3.500 5 5 2-1.500 4.400-3 5-5 1-3-3-5-5-2z"/><g class="turn">
<g data-p="run"><path class="l b leg o" d="M20 35v11"/><path class="l b leg" d="M40 35v11"/><g class="bob"><path class="l tail" d="M12 28C4 25 3 15 9 10"/><rect class="f" x="9" y="19" width="37" height="19" rx="9.500"/><path class="c" d="M17 38a6 4 0 0 1 4-4h16a6 4 0 0 1 4 4z"/><path class="s" d="M20 20v6M27 19.500v7M34 20v6"/>
<path class="f" d="M40.500 14 41.500 3l8 6zM51 9l7.500-5.500L59.500 14z"/><circle class="f" cx="50" cy="18" r="11"/><ellipse class="c" cx="53.500" cy="22.500" rx="6" ry="4.500"/><circle class="d" cx="48.500" cy="17" r="1.900"/><circle class="d" cx="57" cy="17" r="1.900"/><path class="p" d="M52.300 20.300h3.400l-1.700 2z"/></g><path class="l leg" d="M15 35v11"/><path class="l leg o" d="M36 35v11"/></g>
<g data-p="sit"><path class="l wag" d="M43 47c11 2 14-7 9-13"/><path class="f" d="M17 51c-3-14 3-24 15-24s18 10 15 24z"/><path class="c" d="M25 51c-1-9 2-15 7-15s8 6 7 15z"/><path class="s" d="M20 36l4 1.500M19 42l4 1M44 36l-4 1.500M45 42l-4 1"/><path class="f" d="M19.500 14 20 1.500l10 6zM34 7.500l10-6 .500 12.500z"/><path class="p" d="M22 9l.300-4 3.500 2.300zM42 9l-.300-4-3.500 2.300z"/><circle class="f" cx="32" cy="18" r="13"/><path class="s" d="M32 6v4M27.500 7l1 3M36.500 7l-1 3"/><ellipse class="c" cx="32" cy="23" rx="7" ry="5"/>
<g class="eyes"><ellipse class="d blink" cx="26.500" cy="17.500" rx="2.300" ry="2.700"/><ellipse class="d blink" cx="37.500" cy="17.500" rx="2.300" ry="2.700"/></g><path class="p" d="M30 20.500h4l-2 2.400z"/><path class="m" d="M29 25q1.500 1.200 3-.800 1.500 2 3 .800"/><ellipse class="f" cx="27" cy="50" rx="4.500" ry="3"/><ellipse class="f" cx="37" cy="50" rx="4.500" ry="3"/></g>
<g data-p="nap"><ellipse class="f" cx="30" cy="42" rx="23" ry="11.500"/><path class="s" d="M20 33.500l2 6M28 31l1.500 6"/><path class="f" d="M38 33 38 23l8 5zM49 28l8-4-.500 10z"/><circle class="f" cx="47" cy="38" r="10.500"/><ellipse class="c" cx="48" cy="42" rx="5.500" ry="4"/><path class="m" d="M40.500 37.500q2 2 4 0M50 37.500q2 2 4 0"/><path class="p" d="M46.300 39.500h3l-1.500 1.800z"/><path class="l b" d="M12 48c8 6 22 6 32 3"/><text class="z" x="55" y="24">z</text><text class="z" x="58" y="19" style="animation-delay:.8s">z</text></g></g></svg>`;

type Pose = 'run' | 'sit' | 'nap';
const TOP = 300, NEAR = 7, FAR = 30, NAP = 6000, LEAVE = 5000; // px a second, px, px, ms, ms
let cat: { hop(): void } | null = null;

/** Click in the sidebar: the cat pops up there. Click again: it hops. */
export function call(side: HTMLElement, x0: number, y0: number) {
  if (cat) return cat.hop();
  const el = document.createElement('div'); el.className = 'cat in'; el.innerHTML = ART; const turn = el.querySelector<SVGGElement>('.turn')!, eyes = el.querySelector<SVGGElement>('.eyes')!; document.body.append(el);
  let x = x0, y = y0, tx = x0, ty = y0, mx = x0, my = y0, raf = 0, was = 0, timer = 0, dir = 1, away = false, pose: Pose = 'sit', box = side.getBoundingClientRect();
  const show = (p: Pose) => { if (pose !== p || !el.dataset.pose) { pose = p; el.dataset.pose = p; } };
  const draw = (tilt = 0) => { el.style.transform = `translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`; turn.style.transform = pose === 'run' ? `scaleX(${dir}) rotate(${tilt.toFixed(0)}deg)` : ''; };
  const look = () => { const a = Math.atan2(my - y + 26, mx - x); eyes.style.transform = `translate(${(Math.cos(a) * 1.8).toFixed(1)}px,${(Math.sin(a) * 1.5).toFixed(1)}px)`; };
  const later = (f: () => void, ms: number) => { clearTimeout(timer); timer = window.setTimeout(f, ms); };
  const rest = () => { show('sit'); draw(); look(); if (away) later(() => { tx = box.left - 40; ty = y; go(); }, LEAVE); else later(() => { show('nap'); draw(); }, NAP); };
  const step = (t: number) => {
    const dt = Math.min(.05, (t - was) / 1000 || .016); was = t; const dx = tx - x, dy = ty - y, d = Math.hypot(dx, dy);
    if (d < NEAR) { raf = 0; if (x < box.left - 20) return gone(); return rest(); }
    const v = Math.min(TOP, 60 + d * 3.2) * dt, k = Math.min(1, v / d); x += dx * k; y += dy * k; if (Math.abs(dx) > 3) dir = dx > 0 ? 1 : -1;
    draw(Math.max(-38, Math.min(38, Math.atan2(dy, Math.abs(dx) + 12) * 57.3))); raf = requestAnimationFrame(step);
  };
  const go = () => { clearTimeout(timer); if (raf) return; show('run'); was = performance.now(); raf = requestAnimationFrame(step); };
  /** Beside the pointer, on the side with more room, so it doesn't cover what you're about to click. */
  const aim = () => { const right = mx + 34 < box.right - 24; tx = Math.max(box.left + 26, Math.min(box.right - 26, mx + (right ? 34 : -38))); ty = Math.max(box.top + 44, Math.min(box.bottom - 4, my + 24)); };
  const move = (e: PointerEvent) => { if (e.pointerType === 'touch') return; mx = e.clientX; my = e.clientY; away = false; aim(); const d = Math.hypot(tx - x, ty - y); if (raf) return; if (d > FAR) go(); else if (pose === 'sit') look(); };
  const leave = () => { away = true; if (!raf) rest(); };
  const size = () => { if (!el.isConnected) return; box = side.getBoundingClientRect(); if (box.right < 40 || getComputedStyle(side).visibility === 'hidden') gone(); };
  const settled = () => { setTimeout(size, 300); }, watch = new MutationObserver(settled), gone = () => { cancelAnimationFrame(raf); clearTimeout(timer); side.removeEventListener('pointermove', move); side.removeEventListener('pointerleave', leave); removeEventListener('resize', settled); watch.disconnect(); el.remove(); cat = null; };
  side.addEventListener('pointermove', move, { passive: true }); side.addEventListener('pointerleave', leave); addEventListener('resize', settled, { passive: true }); if (side.parentElement) watch.observe(side.parentElement, { attributes: true, attributeFilter: ['class'] });
  cat = { hop() { el.classList.remove('hop', 'in'); void el.offsetWidth; el.classList.add('hop'); if (!raf) { show('sit'); draw(); look(); later(() => { show('nap'); draw(); }, NAP); } } };
  aim(); x = tx; y = ty; rest(); setTimeout(() => el.classList.remove('in'), 400);
}
