/** A pet that follows the mouse in the sidebar, sits and takes pats, and can be carried anywhere on the screen.
 *  Kept out of React. It only asks for animation frames while it walks or is carried. */
import './pet.css';
import { PETS, EYES, type Kind } from './petart';

type Pose = 'run' | 'sit' | 'nap' | 'held';
type Spot = { x: number; y: number }; // parts of the window, 0 to 1
const TOP = 300, NEAR = 7, REACH = 80, NAP = 6000, DRAG = 6; // px a second, px, px, ms, px
const SPOT = 'hub2-pet-spot';
// How each animal hangs: arm length in px (longer swings slower), air drag on the swing, and how springy its body is.
const BODY: Record<Kind, { len: number; drag: number; soft: number }> = {
  cat: { len: 30, drag: 2.4, soft: 1 }, dog: { len: 36, drag: 2.6, soft: .9 }, turtle: { len: 42, drag: 3.2, soft: .35 },
  slime: { len: 26, drag: 2, soft: 2.2 }, hamster: { len: 22, drag: 2.2, soft: 1.1 }, trex: { len: 46, drag: 3, soft: .5 },
};
const SHAKY = 7, DAZE = 3500; // reversals in quick succession that make a pet dizzy, ms it lasts
const G = 2400, PUSH = .9, THROW = 1800, // how hard the pointer flings the body, px a second needed for a throw
   cap = (v: number, m: number) => Math.max(-m, Math.min(m, v)); // px a second squared
const readSpot = (): Spot | null => { try { const s = JSON.parse(localStorage.getItem(SPOT) || 'null'); return s && isFinite(s.x) && isFinite(s.y) ? s : null; } catch { return null; } };
const saveSpot = (s: Spot | null) => { try { if (s) localStorage.setItem(SPOT, JSON.stringify(s)); else localStorage.removeItem(SPOT); } catch { /* private mode */ } };

/** Puts the pet on the page and returns a function that takes it away. */
export function start(side: HTMLElement, kind: Kind) {
  const el = document.createElement('div'); el.className = 'pet'; el.dataset.kind = kind; el.setAttribute('aria-hidden', 'true');
  el.innerHTML = `<span class="say">${PETS[kind].say}</span><span class="stars"><i>★</i><i>★</i><i>★</i></span><span class="dust"></span><span class="prop"></span><span class="burst"><i></i><i></i><i></i><i></i><i></i><i></i></span><svg viewBox="0 0 64 54"><path class="heart" d="M50 3c-2-3-6-1-5 2 .6 2 3 3.5 5 5 2-1.5 4.4-3 5-5 1-3-3-5-5-2z"/><g class="turn">${PETS[kind].art}</g></svg>`;
  const prop = el.querySelector<HTMLElement>('.prop')!, say = el.querySelector<HTMLElement>('.say')!;
  const svg = el.querySelector('svg')!, sit = el.querySelector<SVGGElement>('g[data-p=sit]')!, [ax1, ay1, ax2, ay2] = EYES[kind];
  const swirl = (x: number, y: number) => `<path d="M${x} ${y}a.8 .8 0 0 1 1.6 0a1.6 1.6 0 0 1-3.2 0a2.4 2.4 0 0 1 4.8 0"/>`;
  sit.insertAdjacentHTML('beforeend', `<g class="swirl">${swirl(ax1, ay1)}${swirl(ax2, ay2)}</g>`);
  const limbs = [...el.querySelectorAll<SVGElement>('[data-p=run] .leg, [data-p=run] .tail')];
  const turn = el.querySelector<SVGGElement>('.turn')!, eyes = [...el.querySelectorAll<SVGGElement>('.eyes')];
  let x = 0, y = 0, tx = 0, ty = 0, mx = 0, my = 0, raf = 0, was = 0, timer = 0, dir = 1, pose: Pose = 'sit', shown = false;
  let placed: Spot | null = readSpot(), sitting = false, flying = false, busy = false, acts = 0, act = '', speed = { x: 0, y: 0, angle: 0, spin: 0 }, dizzy = false, daze = 0, shake = 0, down: { id: number; x: number; y: number; dx: number; dy: number; far: boolean } | null = null;

  const bar = () => { const b = side.getBoundingClientRect(), s = getComputedStyle(side); return s.visibility === 'hidden' || b.right < 40 ? null : b; };
  const clamp = () => { x = Math.max(28, Math.min(innerWidth - 28, x)); y = Math.max(44, Math.min(innerHeight - 4, y)); };
  const draw = (tilt = 0) => { el.style.transform = `translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`; turn.style.transform = pose === 'run' ? `scaleX(${dir}) rotate(${tilt.toFixed(0)}deg)` : pose === 'held' ? `rotate(${kind === 'slime' ? 0 : kind === 'trex' ? -30 : -55}deg)` : ''; };
  const show = (p: Pose) => { pose = p; el.dataset.pose = p; draw(); };
  const look = () => { const a = Math.atan2(my - y + 26, mx - x); for (const e of eyes) e.style.transform = `translate(${(Math.cos(a) * 1.8).toFixed(1)}px,${(Math.sin(a) * 1.5).toFixed(1)}px)`; };
  const later = (f: () => void, ms: number) => { clearTimeout(timer); timer = window.setTimeout(f, ms); };
  const halt = () => { cancelAnimationFrame(raf); raf = 0; clearTimeout(timer); };
  let tidy = 0; // the class comes off again, so it doesn't hold back the next animation
  const flash = (c: string) => { clearTimeout(tidy); el.classList.remove('hop', 'land', 'bounce', 'shakeoff'); void el.offsetWidth; el.classList.add(c); tidy = window.setTimeout(() => el.classList.remove(c), 1200); };
  const appear = () => { if (!shown) { shown = true; document.body.append(el); el.classList.add('in'); setTimeout(() => el.classList.remove('in'), 400); } };
  const calm = () => { if (act) el.classList.remove(act); act = ''; prop.textContent = ''; say.textContent = PETS[kind].say; };
  const perform = (name: string, thing = '', words = '') => { calm(); void el.offsetWidth; act = 'act-' + name; el.classList.add(act); prop.textContent = thing; if (words) say.textContent = words; };
  const vanish = () => { halt(); shown = false; el.remove(); };

  /** Waiting: sits, finds small things to do, and dozes off. A placed pet also goes for walks around its spot.
   *  A pet told to sit (clicked) just sits, then sleeps. */
  const rest = () => {
    if (flying || busy) return; halt(); calm(); show('sit'); if (dizzy) return; look(); acts = 0;
    later(sitting ? () => show('nap') : play, sitting ? NAP : 1800 + Math.random() * 1800);
  };
  const play = () => {
    calm(); if (document.hidden) return later(play, 4000);
    if (!placed && ++acts > 5) return show('nap'); // beside the mouse it tires after a few; a placed pet keeps going
    if (placed && Math.random() < .35) { // off for a walk
      const hx = placed.x * innerWidth, hy = placed.y * innerHeight; tx = hx + Math.random() * 280 - 140; ty = hy + Math.random() * 24 - 12; return go();
    }
    show('sit'); look(); let ms = 2600;
    const list = ['hop', 'look', 'butterfly', 'ball', 'dance', 'roll', 'stretch', 'sneeze', 'spin', 'snack', 'doze'];
    switch (list[Math.floor(Math.random() * list.length)]) {
      case 'hop': flash('bounce'); ms = 900; break;
      case 'look': mx = x + (Math.random() < .5 ? -200 : 200); my = y - 40; look(); ms = 1600; break;
      case 'butterfly': perform('butterfly', '🦋'); ms = 3600; break;
      case 'ball': perform('ball', '⚽'); ms = 3200; break;
      case 'dance': perform('dance', '🎵'); ms = 3200; break;
      case 'roll': perform('roll'); ms = 1200; break;
      case 'stretch': perform('stretch'); ms = 1700; break;
      case 'sneeze': perform('sneeze', '', 'achoo!'); flash('hop'); ms = 1500; break;
      case 'spin': perform('spin'); ms = 1600; break;
      case 'snack': perform('snack', kind === 'dog' || kind === 'trex' ? '🍖' : kind === 'cat' ? '🐟' : '🍎', 'nom nom'); flash('hop'); ms = 2800; break;
      default: show('nap'); ms = 5000;
    }
    later(play, ms + 700 + Math.random() * 1500);
  };
  /** Study buddy: says something about the answer you just gave. */
  const react = (e: Event) => {
    const mood = (e as CustomEvent<'cheer' | 'comfort' | 'nudge' | 'party'>).detail;
    if (down || flying || dizzy) return;
    const home = bar(), borrowed = !shown;
    if (borrowed) { x = home ? home.right - 40 : 44; y = innerHeight - 70; appear(); }
    halt(); busy = false; show('sit'); look(); busy = true;
    const pick = (a: string[]) => a[Math.floor(Math.random() * a.length)];
    perform(mood, mood === 'party' ? '🎉' : mood === 'comfort' ? '💙' : '', pick(mood === 'party' ? ['Class done!', 'You did it!'] : mood === 'cheer' ? ['Yes!', 'Nice one!', 'Correct!'] : mood === 'nudge' ? ['Almost!', 'So close!'] : ["It's okay", 'Next one!', 'You will get it']));
    later(() => { busy = false; calm(); if (borrowed && !home && !placed) vanish(); else rest(); }, mood === 'party' ? 4200 : 2400);
  };
  const setDizzy = (on: boolean) => { dizzy = on; clearTimeout(daze); el.classList.toggle('dizzy', on); };
  const recover = () => { daze = window.setTimeout(() => { setDizzy(false); shake = 0; if (!down && !flying) { flash('shakeoff'); rest(); } }, DAZE); };
  const step = (t: number) => {
    const d0 = Math.min(.05, (t - was) / 1000 || .016); was = t; const dx = tx - x, dy = ty - y, d = Math.hypot(dx, dy);
    if (d < NEAR) { raf = 0; return rest(); }
    const top = (placed ? 45 : TOP) * (kind === 'turtle' ? .55 : 1), v = Math.min(top, 60 + d * 3.2) * d0, k = Math.min(1, v / d);
    x += dx * k; y += dy * k; if (Math.abs(dx) > 3) dir = dx > 0 ? 1 : -1;
    draw(kind === 'slime' ? 0 : Math.max(-38, Math.min(38, Math.atan2(dy, Math.abs(dx) + 12) * 57.3))); raf = requestAnimationFrame(step);
  };
  const go = () => { clearTimeout(timer); calm(); clamp(); if (raf) return; show('run'); was = performance.now(); raf = requestAnimationFrame(step); };

  /** Sidebar mode: walk to beside the pointer, but stand still while it is close enough to reach the pet. */
  const move = (e: PointerEvent) => {
    if (e.pointerType === 'touch' || placed || down || flying || busy || dizzy) return;
    const b = bar(); if (!b) return; mx = e.clientX; my = e.clientY;
    const right = mx + 40 < b.right - 24; tx = Math.max(b.left + 26, Math.min(b.right - 26, mx + (right ? 40 : -44))); ty = Math.max(b.top + 44, Math.min(b.bottom - 4, my + 26));
    if (!shown) { x = tx; y = ty; appear(); rest(); return; }
    if (sitting) { look(); return; }
    if (Math.hypot(mx - x, my - (y - 20)) > REACH) go(); else if (!raf && pose !== 'run') { if (pose === 'nap') rest(); else look(); }
  };
  /** The pet and the sidebar count as one area: stepping from one to the other is neither leaving nor coming back. */
  const outside = (e: PointerEvent) => { const n = e.relatedTarget as Node | null; return !n || (!side.contains(n) && !el.contains(n)); };
  const enter = (e: PointerEvent) => { if (outside(e)) sitting = false; };
  const leave = (e: PointerEvent) => { if (outside(e) && !placed && !down && !flying && shown) rest(); };

  /** Picked up, the pet is a ragdoll: a loose pendulum hanging from the pointer that can go right over the top,
   *  a very springy body, and legs and tail that each swing on their own. All are pushed by how hard the pointer speeds up. */
  const dangle = () => {
    const b = BODY[kind]; let px = x, py = y, vx = 0, vy = 0, a = 0, va = 0, s = .12, vs = 0, wx = 0, wy = 0, last = performance.now();
    const flop = limbs.map((_, i) => ({ a: 0, v: 0, len: 9 + (i % 3) * 3 })); // different lengths, so they never move in step
    const frame = (t: number) => {
      const dt = Math.max(.001, Math.min(.033, (t - last) / 1000)); last = t;
      const k = 1 - Math.exp(-dt * 25), nvx = vx + ((x - px) / dt - vx) * k, nvy = vy + ((y - py) / dt - vy) * k; // smoothed: mouse events are uneven
      const ax = cap((nvx - vx) / dt, 16000), ay = cap((nvy - vy) / dt, 16000); vx = nvx; vy = nvy; px = x; py = y;
      // shaking: count how often a fast movement turns back on itself
      const sx = Math.abs(vx) > 350 ? Math.sign(vx) : 0, sy = Math.abs(vy) > 350 ? Math.sign(vy) : 0;
      if (sx) { if (wx && sx !== wx) shake++; wx = sx; }
      if (sy) { if (wy && sy !== wy) shake++; wy = sy; }
      shake = Math.max(0, shake - 2.5 * dt); if (shake > SHAKY && !dizzy) setDizzy(true);
      const va0 = va;
      va += (-((G - ay) * Math.sin(a) + ax * PUSH * Math.cos(a)) / b.len - b.drag * .35 * va) * dt; va = cap(va, 28); a += va * dt;
      const whip = (va - va0) / dt;
      limbs.forEach((el, i) => {
        const f = flop[i];
        f.v += (-(70 + i * 35) * f.a - 3 * f.v - whip * 1.4 - (ax * Math.cos(a) - (ay - va * va * 30) * Math.sin(a)) / f.len * .5 - va * 4) * dt; f.v = cap(f.v, 40); f.a += f.v * dt;
        if (Math.abs(f.a) > 2.3) { f.a = cap(f.a, 2.3); f.v *= -.5; }
        el.style.transform = `rotate(${(f.a * 57.3).toFixed(0)}deg)`;
      });
      // the faster it whirls, the more it is pulled long
      vs += (-320 * (s - .05 - Math.min(.1, va * va * .0002)) - 24 * vs - ay * .007 * b.soft) * dt; s = Math.max(-.1, Math.min(.2, s + vs * dt));
      svg.style.transform = `rotate(${(-a * 57.3).toFixed(1)}deg) scale(${(1.12 * (1 - s * .4)).toFixed(3)},${(1.12 * (1 + s)).toFixed(3)})`;
      speed = { x: vx, y: vy, angle: -a * 57.3, spin: -va * 57.3 };
      raf = requestAnimationFrame(frame);
    };
    raf = requestAnimationFrame(frame);
  };

  /** Let go: the pet is where it is from now on, or back in the sidebar if that is where it came down. */
  const settle = () => {
    flying = false; el.classList.remove('held', 'flying'); svg.style.transform = ''; for (const l of limbs) l.style.transform = '';
    const sb = bar(), home = !!sb && x >= sb.left && x <= sb.right;
    placed = home ? null : { x: x / innerWidth, y: y / innerHeight }; saveSpot(placed); sitting = false; rest(); flash('land'); if (dizzy) recover();
  };
  /** Thrown: flies, spins, bounces off the edges of the window and comes to rest at the bottom. Hard knocks daze it. */
  const fly = () => {
    flying = true; el.classList.remove('held'); el.classList.add('flying');
    let vx = cap(speed.x, 2600), vy = cap(speed.y, 2600), turned = speed.angle, spin = cap(speed.spin + speed.x * .5, 1400), squash = 0, knocks = 0, age = 0, last = performance.now();
    const knock = (v: number) => { squash = Math.min(.18, v / 6000); if (v > 800 && ++knocks >= 3 && !dizzy) setDizzy(true); };
    const frame = (t: number) => {
      const dt = Math.max(.001, Math.min(.033, (t - last) / 1000)); last = t; age += dt;
      vy += 2200 * dt; x += vx * dt; y += vy * dt;
      const floor = innerHeight - 4;
      if (x < 28 || x > innerWidth - 28) { knock(Math.abs(vx)); x = x < 28 ? 28 : innerWidth - 28; vx *= -.75; spin *= -.7; }
      if (y < 44) { knock(Math.abs(vy)); y = 44; vy *= -.6; }
      if (y >= floor) { if (vy > 120) knock(vy); y = floor; vy = vy > 260 ? -vy * .62 : 0; vx *= .82; spin = vx * 1.2; }
      turned += spin * dt; squash *= Math.exp(-dt * 12); draw();
      svg.style.transform = `rotate(${turned.toFixed(0)}deg) scale(${(1.12 * (1 + squash)).toFixed(3)},${(1.12 * (1 - squash)).toFixed(3)})`;
      limbs.forEach((l, i) => { l.style.transform = `rotate(${(Math.sin(age * (13 + i * 3)) * Math.min(75, Math.hypot(vx, vy) * .08)).toFixed(0)}deg)`; });
      if (age > 6 || (y >= floor && vy === 0 && Math.abs(vx) < 60)) { raf = 0; return settle(); }
      raf = requestAnimationFrame(frame);
    };
    raf = requestAnimationFrame(frame);
  };

  const lift = () => {
    down!.far = true; down!.dx = 0; down!.dy = 36; flying = false;
    el.classList.remove('hop', 'land', 'bounce', 'shakeoff', 'in', 'flying'); el.classList.add('held'); show('held'); clearTimeout(daze);
    speed = { x: 0, y: 0, angle: 0, spin: 0 }; dangle();
  };
  const press = (e: PointerEvent) => {
    if (e.button !== 0) return; e.preventDefault(); e.stopPropagation(); halt(); busy = false; calm(); el.setPointerCapture(e.pointerId);
    down = { id: e.pointerId, x: e.clientX, y: e.clientY, dx: x - e.clientX, dy: y - e.clientY, far: false };
    if (flying) { lift(); x = e.clientX; y = e.clientY + 36; draw(); } // caught in mid-air
  };
  const drag = (e: PointerEvent) => {
    if (!down || e.pointerId !== down.id) return;
    if (!down.far && Math.hypot(e.clientX - down.x, e.clientY - down.y) < DRAG) return;
    if (!down.far) lift();
    x = e.clientX + down.dx; y = e.clientY + down.dy; clamp(); draw();
  };
  const release = (e: PointerEvent) => {
    if (!down || e.pointerId !== down.id) return;
    const d = down; down = null; halt();
    if (d.far) { if (e.type === 'pointerup' && Math.hypot(speed.x, speed.y) > THROW) fly(); else settle(); }
    else if (e.type === 'pointercancel' || dizzy) rest();
    else if (!sitting) { sitting = true; rest(); } // first click: sit
    else { calm(); show('sit'); look(); flash('hop'); later(() => show('nap'), NAP); } // more clicks: pats
  };
  const size = () => {
    if (flying || (!el.isConnected && !placed)) return;
    if (placed) { x = placed.x * innerWidth; y = placed.y * innerHeight; clamp(); appear(); if (!down) rest(); }
    else if (!bar()) vanish(); else if (!down) rest();
  };
  const settled = () => { setTimeout(() => { if (!placed && !flying && !bar()) vanish(); }, 300); }, watch = new MutationObserver(settled);

  el.addEventListener('pointerdown', press); el.addEventListener('pointermove', drag); el.addEventListener('pointerup', release); el.addEventListener('pointercancel', release);
  el.addEventListener('pointerenter', enter); el.addEventListener('pointerleave', leave); el.addEventListener('click', e => e.stopPropagation());
  side.addEventListener('pointerenter', enter); side.addEventListener('pointermove', move, { passive: true }); side.addEventListener('pointerleave', leave);
  addEventListener('resize', size, { passive: true }); addEventListener('hub-pet', react); if (side.parentElement) watch.observe(side.parentElement, { attributes: true, attributeFilter: ['class'] });
  if (placed) size();

  return () => {
    vanish(); clearTimeout(daze); watch.disconnect(); removeEventListener('resize', size); removeEventListener('hub-pet', react);
    side.removeEventListener('pointerenter', enter); side.removeEventListener('pointermove', move); side.removeEventListener('pointerleave', leave);
  };
}
