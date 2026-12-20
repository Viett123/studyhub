// "Pip": the reels' original sidekick, a little chip-robot who reacts to the lesson.
// Drawn on top of both kits (after the scrims, before captions). Pure function of t.
// Spec: top-level "bot": false hides it. Events: [f, "bot", {mood, x, y, s, look:[x,y], say, dur}].
// Moods: idle, talk (default while narrating), wave, point, think, worried, cheer, nod, write, wow.
import * as M from './motion.js';
const { clamp, lerp, spring, SPRING, hash01, TAU } = M;

const C = { body: '#33507A', edge: '#6FA3E0', face: '#0E1724', pin: '#E2B24C', eye: '#F4F1E8', pupil: '#0B121C',
  cheek: '#E58A9B', led: { idle: '#45D4F0', talk: '#45D4F0', wave: '#7CF2A0', point: '#45D4F0', think: '#B79CF0', worried: '#F08A5D',
    cheer: '#7CF2A0', nod: '#7CF2A0', write: '#45D4F0', wow: '#F2D36B' } };
// arm angles (radians, 0 = straight down, positive = outward/up), eye squash, bounce
const POSE = {
  idle:    { l: 0.25, r: 0.25, eye: 1, mouth: 0.15 },
  talk:    { l: 0.35, r: 0.55, eye: 1, mouth: 0.15 },
  wave:    { l: 0.3, r: 2.6, eye: 0.85, mouth: 0.5, waveR: 1 },
  point:   { l: 0.3, r: 1.75, eye: 1, mouth: 0.3 },
  think:   { l: 0.3, r: 2.35, eye: 0.9, mouth: 0.05, chin: 1 },
  worried: { l: 0.9, r: 0.9, eye: 1.25, mouth: -0.4, shake: 1 },
  cheer:   { l: 2.8, r: 2.8, eye: 0.6, mouth: 0.9, jump: 1 },
  nod:     { l: 0.35, r: 0.35, eye: 0.8, mouth: 0.6, nod: 1 },
  write:   { l: 0.3, r: 1.3, eye: 1, mouth: 0.2, scribble: 1 },
  wow:     { l: 1.6, r: 1.6, eye: 1.35, mouth: 0.8 },
};

export function makeBot(spec, lines, events) {
  if (spec.bot === false) return null;
  const home = { x: 1750, y: 1010, s: 1.15 };
  const evs = events.filter((e) => e.verb === 'bot').map((e) => ({ t: e.t, ...e.args }));
  return { home, evs, lines };
}

const latest = (list, t, key) => { let v = null; for (const s of list) if (s.t <= t && s[key] !== undefined) v = s; return v; };

export function drawBot(ctx, B, t) {
  if (!B) return;
  // position (springs between targets)
  let x = B.home.x, y = B.home.y, s = B.home.s;
  for (const e of B.evs) if (e.t <= t && (e.x !== undefined || e.y !== undefined || e.s !== undefined)) {
    const k = spring(t - e.t, SPRING.gentle); x = lerp(x, e.x ?? x, k); y = lerp(y, e.y ?? y, k); s = lerp(s, e.s ?? s, k); }
  // entrance: hops in from the right during the first second
  const kin = spring(t - 0.2, SPRING.bouncy); x += (1 - clamp(kin, 0, 1.2)) * 260;
  // mood: explicit, else talk while a line is spoken, else idle
  const speaking = B.lines.some((l) => t >= l.t0 && t <= l.t1);
  const me = latest(B.evs, t, 'mood');
  const moodDur = me ? (me.dur ?? (me.mood === 'cheer' || me.mood === 'wow' || me.mood === 'nod' ? 2.2 : 3.2)) : 0;
  const active = me && t - me.t < moodDur;
  const mood = active ? me.mood : speaking ? 'talk' : 'idle';
  const since = active ? t - me.t : 0;
  // blend from the previous pose
  const prevMood = active ? (B.evs.filter((e) => e.mood && e.t < me.t).pop()?.mood ?? 'talk') : 'talk';
  const kp = active ? clamp(spring(since, SPRING.snappy), 0, 1.15) : clamp(spring(t - ((me?.t ?? -9) + moodDur), SPRING.snappy), 0, 1);
  const A = POSE[active ? prevMood : (me ? me.mood : 'talk')] || POSE.talk, P = POSE[mood] || POSE.talk;
  const g = (k) => lerp(A[k] ?? 0, P[k] ?? 0, kp);

  let armL = g('l'), armR = g('r'); const eyeS = g('eye'); let mouth = g('mouth');
  if (P.waveR && active) armR += Math.sin(since * 11) * 0.35;
  if (P.scribble && active) armR += Math.sin(since * 17) * 0.12;
  if (mood === 'talk') armR += Math.sin(t * 3.1) * 0.15, armL += Math.sin(t * 2.3 + 1) * 0.08;
  if (speaking && mood !== 'worried') { const ph = Math.floor(t * 9); mouth = Math.max(mouth, 0.15 + 0.75 * hash01(ph, 7)); }

  let bob = Math.sin(t * 2.4) * 4, tilt = Math.sin(t * 1.3) * 0.03, sq = 1;
  if (P.jump && active) { const j = Math.abs(Math.sin(since * 6)) * Math.exp(-since * 0.8); bob -= j * 60; sq = 1 + 0.06 * Math.cos(since * 12) * Math.exp(-since); }
  if (P.nod && active) tilt += Math.sin(since * 9) * 0.12 * Math.exp(-since * 1.2);
  if (P.shake && active) x += Math.sin(since * 40) * 3 * Math.exp(-since * 1.5);
  if (mood === 'think') tilt -= 0.12 * kp;

  // look target
  let lx = 0, ly = 0; const lk = latest(B.evs, t, 'look');
  if (lk && t - lk.t < (lk.dur ?? 3.2)) { const dx = lk.look[0] - x, dy = lk.look[1] - (y - 110 * s); const d = Math.hypot(dx, dy) || 1; lx = (dx / d) * 9; ly = (dy / d) * 7; }
  else if (mood === 'think') { lx = 6; ly = -7; }
  // blink every ~3.4 s (not while cheering)
  const bph = (t + 0.7) % 3.4; const blink = bph < 0.13 && mood !== 'cheer' ? 0.12 : 1;

  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  // shadow
  ctx.fillStyle = 'rgba(0,0,0,0.35)'; ctx.beginPath(); ctx.ellipse(0, 0, 70 * (1 + bob / 200), 12, 0, 0, TAU); ctx.fill();
  ctx.translate(0, bob); ctx.rotate(tilt); ctx.scale(1 / sq, sq);
  const bw = 150, bh = 128, by = -40 - bh;  // body top-left y
  // legs
  ctx.fillStyle = C.edge; for (const lxx of [-34, 22]) { M.rrect(ctx, lxx, -44, 14, 38, 7); ctx.fill(); M.rrect(ctx, lxx - 8, -12, 30, 12, 6); ctx.fill(); }
  // arms (behind the body edge, from the shoulders)
  const arm = (side, ang) => {
    const sx = side * (bw / 2 - 4), sy = by + 58; const len = 58;
    const hx = sx + side * Math.sin(ang) * len, hy = sy + Math.cos(ang) * len;
    ctx.strokeStyle = C.edge; ctx.lineWidth = 14; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(hx, hy); ctx.stroke();
    ctx.fillStyle = C.pin; ctx.beginPath(); ctx.arc(hx, hy, 11, 0, TAU); ctx.fill();
    return [hx, hy];
  };
  arm(-1, armL); const hand = arm(1, armR);
  // marker in the writing hand
  if (mood === 'write') { ctx.save(); ctx.translate(hand[0], hand[1]); ctx.rotate(-0.6); ctx.fillStyle = C.led.write; M.rrect(ctx, -5, -34, 10, 34, 4); ctx.fill(); ctx.restore(); }
  // antenna + LED
  const led = C.led[mood] || C.led.idle; const ledPulse = 0.6 + 0.4 * Math.sin(t * 5);
  ctx.strokeStyle = C.edge; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(0, by); ctx.quadraticCurveTo(6, by - 22, 2 + Math.sin(t * 3) * 5, by - 38); ctx.stroke();
  ctx.save(); ctx.shadowColor = led; ctx.shadowBlur = 18 * ledPulse; ctx.fillStyle = led; ctx.beginPath(); ctx.arc(2 + Math.sin(t * 3) * 5, by - 42, 9, 0, TAU); ctx.fill(); ctx.restore();
  // chip pins on top and bottom edges
  ctx.fillStyle = C.pin; for (let i = 0; i < 4; i++) { const px = -bw / 2 + 26 + i * 33; M.rrect(ctx, px, by - 8, 12, 12, 3); ctx.fill(); M.rrect(ctx, px, by + bh - 4, 12, 12, 3); ctx.fill(); }
  // body
  ctx.fillStyle = C.body; M.rrect(ctx, -bw / 2, by, bw, bh, 30); ctx.fill(); ctx.strokeStyle = C.edge; ctx.lineWidth = 4; ctx.stroke();
  // face screen
  ctx.fillStyle = C.face; M.rrect(ctx, -bw / 2 + 16, by + 16, bw - 32, bh - 40, 20); ctx.fill();
  // eyes
  const ey = by + 52;
  for (const ex of [-28, 28]) {
    ctx.save(); ctx.translate(ex, ey); ctx.scale(1, eyeS * blink);
    if (mood !== 'cheer') { ctx.fillStyle = C.eye; ctx.beginPath(); ctx.ellipse(0, 0, 15, 18, 0, 0, TAU); ctx.fill(); }
    if (mood === 'cheer') { ctx.restore(); ctx.save(); ctx.translate(ex, ey); ctx.strokeStyle = C.eye; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.arc(0, 6, 13, Math.PI * 1.15, Math.PI * 1.85); ctx.stroke(); }
    else { ctx.fillStyle = C.pupil; ctx.beginPath(); ctx.arc(lx, ly, 8, 0, TAU); ctx.fill(); ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(lx + 3, ly - 4, 2.6, 0, TAU); ctx.fill(); }
    ctx.restore();
  }
  // brows when worried / thinking
  if (mood === 'worried' || mood === 'think') { ctx.strokeStyle = C.eye; ctx.lineWidth = 4; ctx.lineCap = 'round';
    for (const sd of [-1, 1]) { ctx.beginPath(); const tiltB = mood === 'worried' ? -0.35 : (sd < 0 ? -0.2 : 0.25); ctx.moveTo(sd * 28 - 13, ey - 27 + sd * tiltB * 10); ctx.lineTo(sd * 28 + 13, ey - 27 - sd * tiltB * 10); ctx.stroke(); } }
  // cheeks
  if (mood === 'cheer' || mood === 'wave' || mood === 'nod') { ctx.fillStyle = C.cheek; ctx.globalAlpha = 0.6 * kp; for (const ex of [-46, 46]) { ctx.beginPath(); ctx.ellipse(ex, ey + 20, 9, 5, 0, 0, TAU); ctx.fill(); } ctx.globalAlpha = 1; }
  // mouth
  const my = by + 86; ctx.strokeStyle = C.eye; ctx.fillStyle = '#E86A7C'; ctx.lineWidth = 4; ctx.lineCap = 'round';
  if (mouth > 0.3) { ctx.beginPath(); ctx.ellipse(0, my, 11 + mouth * 4, 3 + mouth * 9, 0, 0, TAU); ctx.fill(); }
  else { ctx.beginPath(); ctx.arc(0, my - 14 - mouth * 20, 16, Math.PI * (0.25 - mouth * 0.6), Math.PI * (0.75 + mouth * 0.6) , mouth < 0); ctx.stroke(); }
  // sweat drop
  if (mood === 'worried') { ctx.fillStyle = '#7FC8F0'; ctx.globalAlpha = kp; const dy = (since * 30) % 30; ctx.beginPath(); ctx.ellipse(bw / 2 - 18, by + 26 + dy, 6, 9, 0, 0, TAU); ctx.fill(); ctx.globalAlpha = 1; }
  ctx.restore();

  // confetti on cheer
  if (me && me.mood === 'cheer' && t - me.t < 2.6) {
    const ct = t - me.t; const cols = ['#5E86C9', '#8C6FC2', '#D07A4A', '#4FA383', '#C95F78', '#45D4F0', '#F2D36B'];
    for (let i = 0; i < 46; i++) {
      const a = -Math.PI / 2 + (hash01(i, 3) - 0.5) * 2.2, v = 420 + hash01(i, 5) * 520;
      const px = x + Math.cos(a) * v * ct, py = y - 150 * s + Math.sin(a) * v * ct + 600 * ct * ct;
      ctx.save(); ctx.globalAlpha = clamp(1 - ct / 2.6); ctx.translate(px, py); ctx.rotate(ct * (4 + hash01(i, 9) * 8));
      ctx.fillStyle = cols[i % cols.length]; ctx.fillRect(-7, -4, 14, 8); ctx.restore();
    }
  }
  // "think" dots and speech bubble
  const sb = latest(B.evs, t, 'say');
  let bubble = sb && t - sb.t < (sb.dur ?? 2.4) ? { text: sb.say, k: spring(t - sb.t, SPRING.bouncy), out: clamp((t - sb.t - (sb.dur ?? 2.4) + 0.3) / 0.3) } : null;
  if (!bubble && mood === 'think') bubble = { text: '?', k: kp, out: 0 };
  if (!bubble && mood === 'worried') bubble = { text: '!', k: kp, out: 0 };
  if (bubble) {
    ctx.save(); ctx.font = M.font(54, 760, 'Display'); const w = Math.max(84, ctx.measureText(bubble.text).width + 48), h = 84;
    const bx = x - 70 * s - w, byy = y + (by - 40) * s - h + bob;
    ctx.globalAlpha = clamp(bubble.k) * (1 - bubble.out); ctx.translate(bx + w, byy + h); ctx.scale(clamp(bubble.k, 0, 1.2), clamp(bubble.k, 0, 1.2)); ctx.translate(-(bx + w), -(byy + h));
    ctx.fillStyle = '#F4F1E8'; M.rrect(ctx, bx, byy, w, h, 26); ctx.fill();
    ctx.beginPath(); ctx.moveTo(bx + w - 28, byy + h - 2); ctx.lineTo(bx + w + 6, byy + h + 16); ctx.lineTo(bx + w - 8, byy + h - 2); ctx.fill();
    M.text(ctx, bubble.text, bx + w / 2, byy + 61, M.font(54, 760, 'Display'), '#0B121C', 'center');
    ctx.restore();
  }
}
