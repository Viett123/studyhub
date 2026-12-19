// 3-D circuit-board kit. Layout comes from the spec; data flows left (-x) to right (+x).
// Screen right = +x, screen up = -z. update() is a pure function of t.
import * as G from '../lib/gl.js';
import * as M from '../lib/motion.js';
const { THREE } = G;
const { clamp, lerp, E, spring, SPRING, bump } = M;

export const PAL = { board: '#152030', ink: '#EDE6D6', chip: '#262C35', copper: '#B9824F', cyan: '#45D4F0',
  stage: ['#5E86C9', '#8C6FC2', '#D07A4A', '#4FA383', '#C95F78'] };
const scol = (c) => (typeof c === 'number' ? PAL.stage[c % 5] : c || PAL.cyan);
const V = (x, z, y = 0.07) => new THREE.Vector3(x, y, z);

export function polyLen(p) { let L = 0; for (let i = 1; i < p.length; i++) L += p[i].distanceTo(p[i - 1]); return L; }
export function polyAt(p, f) { const L = polyLen(p) * clamp(f); let a = 0; for (let i = 1; i < p.length; i++) { const d = p[i].distanceTo(p[i - 1]); if (a + d >= L) return p[i - 1].clone().lerp(p[i], d ? (L - a) / d : 0); a += d; } return p[p.length - 1].clone(); }

function canvasTex(w, h, draw) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; draw(cv.getContext('2d'), w, h); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
function labelTex(w, d, label, c) {
  return canvasTex(Math.round(w * 220), Math.round(d * 220), (g, W, H) => {
    g.fillStyle = PAL.chip; g.fillRect(0, 0, W, H); g.fillStyle = c; g.fillRect(0, 0, W, 10);
    const lines = String(label).split('\n'); let size = Math.min(H / (lines.length * 1.35 + 0.4), 92);
    g.font = `600 ${size}px UI`; const wid = Math.max(...lines.map((l) => g.measureText(l).width));
    if (wid > W * 0.86) { size *= (W * 0.86) / wid; g.font = `600 ${size}px UI`; }
    g.fillStyle = PAL.ink; g.textAlign = 'center'; g.textBaseline = 'middle';
    lines.forEach((l, i) => g.fillText(l, W / 2, H / 2 + (i - (lines.length - 1) / 2) * size * 1.2 + 4));
  });
}

// ------------------------------------------------------------------ events -> per-frame state
export function compile(events) {
  const S = { rise: {}, drop: {}, draw: {}, pulses: [], glows: [], sels: {}, bands: [], cams: [], ons: [], comets: [], dims: [] };
  for (const e of events) {
    const g = e.args, t = e.t;
    if (e.verb === 'rise') for (const id of [].concat(g.id)) S.rise[id] = t;
    else if (e.verb === 'drop') for (const id of [].concat(g.id)) S.drop[id] = t;
    else if (e.verb === 'draw') for (const id of [].concat(g.id)) S.draw[id] = [t, g.dur ?? 0.5];
    else if (e.verb === 'pulse') S.pulses.push({ t, ...g, dur: g.dur ?? 0.6 });
    else if (e.verb === 'glow') S.glows.push({ t, ids: [].concat(g.id), d: g.dur ?? 1.6 });
    else if (e.verb === 'dim') S.dims.push({ t, ids: [].concat(g.id), d: g.dur ?? 1.6 });
    else if (e.verb === 'sel') (S.sels[g.id] ||= []).push({ t, v: g.v });
    else if (e.verb === 'band') S.bands.push({ t, i: g.i });
    else if (e.verb === 'cam') S.cams.push({ t, ...g });
    else if (e.verb === 'on') S.ons.push({ t, id: g.id, d: g.dur ?? 1.5 });
    else if (e.verb === 'comet') S.comets.push({ t, ...g, dur: g.dur ?? 3 });
  }
  return S;
}
export function hitsFor(events) {
  const h = [];
  for (const e of events) {
    const g = e.args;
    if (e.verb === 'rise') h.push([e.t, 'thud', { pitch: 'D3' }]);
    else if (e.verb === 'drop') h.push([e.t + 0.05, 'click']);
    else if (e.verb === 'draw') h.push([e.t, 'tick']);
    else if (e.verb === 'pulse') h.push([e.t, 'whoosh', { len: Math.min(0.7, g.dur ?? 0.6), from: 1200, to: 3200 }]);
    else if (e.verb === 'sel') h.push([e.t, 'click']);
    else if (e.verb === 'on') h.push([e.t, 'bell', { pitch: 'A5' }]);
    else if (e.verb === 'cam' && (g.big || g.top)) h.push([e.t, 'whoosh', { len: 0.8, from: 500, to: 2400 }]);
    else if (e.verb === 'comet') h.push([e.t, 'whoosh', { len: 1.2, from: 400, to: 3000 }]);
  }
  return h;
}

// camera preset: look at [x, z] from distance d, pitch in degrees (90 = straight down)
const camPose = (c) => { const d = c.d ?? 14, p = ((c.top ? 84 : c.pitch ?? 52) * Math.PI) / 180, [x, z] = c.at ?? [0, 0];
  return [x, d * Math.sin(p), z + d * Math.cos(p), x, 0, z]; };

export function boardSet(L) {
  const [BW, BD] = L.size ?? [32, 16];
  const scene = new THREE.Scene(); scene.environment = G.ENV; scene.background = new THREE.Color('#0B121C'); scene.fog = new THREE.Fog('#0B121C', 45, 100);
  const cam = G.camera(40, 0.1, 220);
  G.keyLights(scene, { key: 1.6, rim: 1.1, fill: 0.55, keyPos: [-8, 14, 8], rimPos: [10, 6, -8], rimColor: 0xcfe6ff });
  const bands = L.bands || [];
  // board
  const s = 70;
  const tex = canvasTex(BW * s, BD * s, (g, W, H) => {
    g.fillStyle = PAL.board; g.fillRect(0, 0, W, H);
    const rnd = M.mulberry32(7); g.strokeStyle = 'rgba(185,130,79,0.13)'; g.lineWidth = 3; g.lineCap = 'round';
    for (let i = 0; i < 90; i++) { let x = Math.round(rnd() * BW * 2) * s / 2, y = Math.round(rnd() * BD * 2) * s / 2; g.beginPath(); g.moveTo(x, y);
      for (let k = 0; k < 3; k++) { if (rnd() < 0.5) x += (rnd() < 0.5 ? -1 : 1) * (1 + Math.floor(rnd() * 4)) * s / 2; else y += (rnd() < 0.5 ? -1 : 1) * (1 + Math.floor(rnd() * 3)) * s / 2; g.lineTo(x, y); }
      g.stroke(); g.fillStyle = 'rgba(185,130,79,0.22)'; g.beginPath(); g.arc(x, y, 6, 0, M.TAU); g.fill(); }
    g.fillStyle = 'rgba(237,230,214,0.07)'; for (let y = s / 2; y < H; y += s / 2) for (let x = s / 2; x < W; x += s / 2) g.fillRect(x - 1.5, y - 1.5, 3, 3);
    bands.forEach((b, i) => { g.font = '600 44px UI'; g.fillStyle = scol(b.color ?? i); g.globalAlpha = 0.85; g.fillText(b.name, (b.x0 + BW / 2) * s + 0.35 * s, 0.8 * s); g.globalAlpha = 1;
      if (i) { g.fillStyle = 'rgba(237,230,214,0.10)'; g.fillRect((b.x0 + BW / 2) * s - 2, 0.3 * s, 4, H - 0.6 * s); } });
  });
  const board = new THREE.Mesh(new THREE.BoxGeometry(BW, 0.4, BD), [0, 0, new THREE.MeshStandardMaterial({ map: tex, roughness: 0.75, metalness: 0.1 }), 0, 0, 0].map((m) => m || new THREE.MeshStandardMaterial({ color: '#0F1824' })));
  board.position.y = -0.2; scene.add(board);
  const bandMesh = bands.map((b, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(b.x1 - b.x0 - 0.15, BD - 0.4), new THREE.MeshBasicMaterial({ color: scol(b.color ?? i), transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending }));
    m.rotation.x = -Math.PI / 2; m.position.set((b.x0 + b.x1) / 2, 0.012, 0); scene.add(m); return m; });

  const blob = canvasTex(128, 128, (g) => { const r = g.createRadialGradient(64, 64, 10, 64, 64, 64); r.addColorStop(0, 'rgba(0,0,0,0.55)'); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); });
  const ringT = canvasTex(256, 256, (g) => { g.strokeStyle = '#fff'; g.lineWidth = 10; g.beginPath(); g.arc(128, 128, 110, 0, M.TAU); g.stroke(); });
  const chipMat = new THREE.MeshStandardMaterial({ color: PAL.chip, roughness: 0.45, metalness: 0.35 });
  const pinMat = new THREE.MeshStandardMaterial({ color: '#C7CDD6', metalness: 0.9, roughness: 0.3 });

  // units: id: [x, z, w, d, h, label, color, shape]
  const units = {};
  for (const [id, [x, z, w, d, h = 0.6, label = id, c = 0, shape = 'box']] of Object.entries(L.units || {})) {
    const g = new THREE.Group(); g.position.set(x, 0, z); const cc = scol(c);
    if (shape === 'lamp') {
      const m = new THREE.Mesh(new THREE.SphereGeometry(Math.min(w, d) / 2, 24, 16), new THREE.MeshStandardMaterial({ color: '#3A3F48', emissive: new THREE.Color(cc), emissiveIntensity: 0 }));
      m.position.y = Math.min(w, d) / 2; g.add(m); g.userData.lamp = m.material;
    } else if (shape === 'alu') {
      // wide input side (with the notch) faces -x
      const sh = new THREE.Shape(); sh.moveTo(-w / 2, -d / 2); sh.lineTo(w / 2, -d * 0.28); sh.lineTo(w / 2, d * 0.28); sh.lineTo(-w / 2, d / 2); sh.lineTo(-w / 2, d * 0.1); sh.lineTo(-w * 0.32, 0); sh.lineTo(-w / 2, -d * 0.1); sh.closePath();
      const geo = new THREE.ExtrudeGeometry(sh, { depth: h, bevelEnabled: true, bevelSize: 0.04, bevelThickness: 0.04, bevelSegments: 2 }); geo.rotateX(Math.PI / 2); geo.translate(0, h, 0);
      g.add(new THREE.Mesh(geo, chipMat));
      const top = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.6, d * 0.45), new THREE.MeshBasicMaterial({ map: labelTex(w * 0.6, d * 0.45, label, cc) }));
      top.rotation.x = -Math.PI / 2; top.position.set(w * 0.06, h + 0.05, 0); g.add(top);
    } else {
      const body = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), chipMat); body.position.y = h / 2; g.add(body);
      const top = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.96, d * 0.96), new THREE.MeshBasicMaterial({ map: labelTex(w * 0.96, d * 0.96, label, cc) }));
      top.rotation.x = -Math.PI / 2; top.position.y = h + 0.003; g.add(top);
      const n = Math.max(2, Math.round(w / 0.32));
      if (d > 0.8) for (let k = 0; k < n; k++) for (const sz of [-1, 1]) { const p = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.06, 0.12), pinMat); p.position.set(-w / 2 + (k + 0.5) * (w / n), 0.06, sz * (d / 2 + 0.05)); g.add(p); }
    }
    const shadow = new THREE.Mesh(new THREE.PlaneGeometry(w * 1.6, d * 1.6), new THREE.MeshBasicMaterial({ map: blob, transparent: true, depthWrite: false }));
    shadow.rotation.x = -Math.PI / 2; shadow.position.set(x, 0.006, z); scene.add(shadow);
    const ring = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: ringT, color: cc, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
    ring.rotation.x = -Math.PI / 2; ring.position.set(x, 0.02, z); scene.add(ring);
    scene.add(g); units[id] = { g, h, w, d, shadow, ring };
  }
  // muxes: id: [x, z, label, in0Wire, in1Wire, rot]  (rot 0: inputs on the left; 90: inputs at the top)
  const muxes = {};
  for (const [id, [x, z, label = 'MUX', , , rot = 0]] of Object.entries(L.muxes || {})) {
    const w = 0.7, d = 1.3, h = 0.45;
    const sh = new THREE.Shape(); sh.moveTo(-w / 2, -d / 2); sh.lineTo(w / 2, -d * 0.3); sh.lineTo(w / 2, d * 0.3); sh.lineTo(-w / 2, d / 2); sh.closePath();
    const geo = new THREE.ExtrudeGeometry(sh, { depth: h, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.03, bevelSegments: 2 }); geo.rotateX(Math.PI / 2); geo.translate(0, h, 0);
    const mat = new THREE.MeshStandardMaterial({ color: '#2E3440', roughness: 0.4, metalness: 0.4, emissive: new THREE.Color(PAL.cyan), emissiveIntensity: 0 });
    const g = new THREE.Group(); g.add(new THREE.Mesh(geo, mat));
    const top = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.9, d * 0.9), new THREE.MeshBasicMaterial({ transparent: true, map: canvasTex(200, 370, (c) => { c.font = '700 84px UI'; c.fillStyle = PAL.ink; c.textAlign = 'center'; c.fillText('0', 70, 110); c.fillText('1', 70, 320); }) }));
    top.rotation.x = -Math.PI / 2; top.position.y = h + 0.035; g.add(top);
    const lever = new THREE.Group(); lever.position.set(0.12, h + 0.03, 0);
    const stick = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.55, 10), new THREE.MeshStandardMaterial({ color: '#D9DEE6', metalness: 0.8, roughness: 0.25 })); stick.position.y = 0.27;
    const knob = new THREE.Mesh(new THREE.SphereGeometry(0.1, 20, 14), new THREE.MeshStandardMaterial({ color: PAL.cyan, emissive: PAL.cyan, emissiveIntensity: 1.2 })); knob.position.y = 0.55;
    lever.add(stick, knob); g.add(lever);
    g.position.set(x, 0, z); g.rotation.y = (-rot * Math.PI) / 180; scene.add(g);
    muxes[id] = { g, lever, mat };
  }
  // wires
  const wires = {}; const W3 = {};
  for (const [id, pts] of Object.entries(L.wires || {})) {
    const p = pts.map(([x, z]) => V(x, z)); W3[id] = p;
    const cp = new THREE.CurvePath(); for (let i = 1; i < p.length; i++) cp.add(new THREE.LineCurve3(p[i - 1], p[i]));
    const segs = Math.max(8, Math.round(polyLen(p) * 14));
    const mat = new THREE.MeshStandardMaterial({ color: PAL.copper, metalness: 0.85, roughness: 0.3, emissive: new THREE.Color(PAL.cyan), emissiveIntensity: 0 });
    const mesh = new THREE.Mesh(new THREE.TubeGeometry(cp, segs, 0.055, 6, false), mat); scene.add(mesh); wires[id] = { mesh, segs, mat };
  }
  const route = (r) => r.flatMap((n) => (typeof n === 'string' ? W3[n] || [] : [V(n[0], n[1])]));
  const pool = []; for (let i = 0; i < 10; i++) { const grp = new THREE.Group(); const balls = [];
    for (let k = 0; k < 7; k++) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.14 * (1 - k * 0.11), 14, 10), new THREE.MeshBasicMaterial({ transparent: true, opacity: 1 - k * 0.13, depthWrite: false })); grp.add(b); balls.push(b); }
    grp.visible = false; scene.add(grp); pool.push({ grp, balls }); }
  const grey = new THREE.Color('#3A4250'), copper = new THREE.Color(PAL.copper);

  const set = {
    scene, camera: cam, bloom: 0.55, bloomThreshold: 0.82, bloomRadius: 0.45,
    update(t, u, S) {
      // camera: eased steps between presets
      let c = camPose(S.cams[0] || { at: [0, 0], d: 30, top: true });
      for (const k of S.cams.slice(1)) { const p = E.inOutCubic(clamp((t - k.t) / (k.dur ?? 1.0))); if (p <= 0) break; const n = camPose(k); c = c.map((v, i) => lerp(v, n[i], p)); }
      for (const cm of S.comets) if (t >= cm.t - 0.05 && t <= cm.t + cm.dur && cm.follow) { const x = lerp(cm.from, cm.to, E.inOutSine(clamp((t - cm.t) / cm.dur))); c = [x - 6, 3.4, (cm.z ?? 0) + 4.4, x + 1.8, 0, cm.z ?? 0]; }
      cam.position.set(c[0], c[1], c[2]); cam.up.set(0, 1, 0); cam.lookAt(c[3], c[4], c[5]);
      // bands: the latest band event wins ('all' lights every band)
      let bi = null, bt = -1; for (const b of S.bands) if (b.t <= t) { bi = b.i; bt = b.t; }
      bandMesh.forEach((m, i) => { let o = bi === 'all' || bi === i ? clamp((t - bt) / 0.4) : 0;
        for (const cm of S.comets) if (t >= cm.t && t <= cm.t + cm.dur + 0.6) { const x = lerp(cm.from, cm.to, E.inOutSine(clamp((t - cm.t) / cm.dur))); if (x > bands[i].x0) o = Math.max(o, clamp((x - bands[i].x0) / 1.5) * clamp((cm.t + cm.dur + 0.6 - t) / 0.6)); }
        m.material.opacity = 0.15 * o; });
      for (const [id, q] of Object.entries(units)) {
        const t0 = S.rise[id] ?? -1e9; const k = t0 < -1e8 ? 1 : spring(t - t0, SPRING.bouncy);
        q.g.position.y = (k - 1) * (q.h + 0.1); q.g.visible = k > 0; q.shadow.material.opacity = clamp(k);
        const rp = clamp((t - t0) / 0.7); q.ring.visible = rp > 0 && rp < 1; const rs = lerp(Math.max(q.w, q.d), Math.max(q.w, q.d) * 2.6, E.outCubic(rp)); q.ring.scale.set(rs, rs, 1); q.ring.material.opacity = (1 - rp) * 0.9;
        if (q.g.userData.lamp) q.g.userData.lamp.emissiveIntensity = 2.5 * S.ons.filter((o) => o.id === id).reduce((m, o) => Math.max(m, clamp((t - o.t) / 0.12) * clamp((o.t + o.d - t) / 0.3)), 0);
      }
      const glowOf = (id) => S.glows.reduce((m, gl) => (gl.ids.includes(id) ? Math.max(m, clamp((t - gl.t) / 0.15) * clamp((gl.t + gl.d - t) / 0.4)) : m), 0);
      const dimOf = (id) => S.dims.reduce((m, gl) => (gl.ids.includes(id) ? Math.max(m, clamp((t - gl.t) / 0.15) * clamp((gl.t + gl.d - t) / 0.4)) : m), 0);
      const extraGlow = {}, extraDim = {};
      for (const [id, q] of Object.entries(muxes)) {
        const t0 = S.drop[id] ?? -1e9; const k = t0 < -1e8 ? 1 : spring(t - t0, SPRING.bouncy);
        q.g.visible = k > 0; q.g.position.y = (1 - k) * 7;
        let v = 0; let lastT = -1; for (const s2 of S.sels[id] || []) { v += ((s2.v ? 1 : 0) - v) * spring(t - s2.t, SPRING.snappy); if (s2.t <= t) lastT = s2.t; }
        q.lever.rotation.x = lerp(-0.55, 0.55, v);
        q.mat.emissiveIntensity = 0.07 * (lastT >= 0 ? bump(t, lastT + 0.6, 1.4) : 0);
        const [, , , w0, w1] = L.muxes[id];
        if (lastT >= 0 && t - lastT < 2.4) { const a = clamp((t - lastT) / 0.2) * clamp((lastT + 2.4 - t) / 0.4);
          if (w0) { extraGlow[w0] = (1 - v) * a; extraDim[w0] = v * a * 0.8; } if (w1) { extraGlow[w1] = v * a; extraDim[w1] = (1 - v) * a * 0.8; } }
      }
      for (const [id, q] of Object.entries(wires)) {
        const d = S.draw[id]; const f = d ? E.outCubic(clamp((t - d[0]) / d[1])) : 1;
        q.mesh.visible = f > 0; q.mesh.geometry.setDrawRange(0, Math.ceil(f * q.segs) * 36);
        const drawGlow = d ? 0.8 * bump(t, d[0] + d[1] * 0.6, 0.9) : 0;
        q.mat.emissiveIntensity = 0.6 * Math.max(drawGlow, glowOf(id), extraGlow[id] ?? 0);
        q.mat.color.copy(copper).lerp(grey, Math.max(dimOf(id), extraDim[id] ?? 0));
      }
      const live = [];
      for (const p of S.pulses) if (t >= p.t && t <= p.t + p.dur + 0.45) live.push({ pts: route(p.route), f: E.inOutSine(clamp((t - p.t) / p.dur)) + Math.max(0, t - p.t - p.dur) * 0.3, grey: p.grey, scale: p.scale, trail: p.trail });
      for (const cm of S.comets) if (t >= cm.t && t <= cm.t + cm.dur) live.push({ pts: [V(cm.from, cm.z ?? 0), V(cm.to, cm.z ?? 0)], f: E.inOutSine(clamp((t - cm.t) / cm.dur)), scale: 0.9, trail: 0.006 });
      pool.forEach((p, i) => { const q = live[i]; p.grp.visible = !!q; if (!q) return;
        p.balls.forEach((b, k) => { const f = q.f - k * (q.trail ?? 0.018); b.visible = f > 0 && f < 1.0001;
          if (b.visible) { const v = polyAt(q.pts, f); b.position.set(v.x, 0.14, v.z); }
          b.material.color.set(q.grey ? '#8C95A3' : PAL.cyan).multiplyScalar(q.grey ? 1 : 2.2); b.scale.setScalar(q.scale ?? 1); }); });
    },
  };
  return set;
}
