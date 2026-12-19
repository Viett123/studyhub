// Study Hub local server: static files, progress store, AI tutor proxy, C runner. No npm dependencies.
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os';
import { spawn } from 'node:child_process'; import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DATA = path.join(ROOT, 'data'); fs.mkdirSync(DATA, { recursive: true });
const STATE = path.join(DATA, 'progress.json');
if (!fs.existsSync(path.join(ROOT, '.env')) && fs.existsSync(path.join(ROOT, '.env.example'))) fs.copyFileSync(path.join(ROOT, '.env.example'), path.join(ROOT, '.env'));
loadEnv(path.join(ROOT, '.env'));
const PORT = +(process.env.PORT || 4317);
const MODEL = process.env.MODEL || 'claude-sonnet-5-5';
const KEY = () => (process.env.ANTHROPIC_API_KEY || '').trim();

function loadEnv(f) {
  if (!fs.existsSync(f)) return;
  for (const line of fs.readFileSync(f, 'utf8').split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z_][A-Z0-9_]*)\s*=\s*(.*)\s*$/); if (!m) continue;
    let v = m[2]; if (/^".*"$|^'.*'$/.test(v)) v = v.slice(1, -1);
    if (!process.env[m[1]]) process.env[m[1]] = v;
  }
}
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.mjs': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.woff': 'font/woff', '.pdf': 'application/pdf', '.ico': 'image/x-icon', '.mp4': 'video/mp4', '.webm': 'video/webm', '.mp3': 'audio/mpeg' };
const MOUNTS = [['/legacy/', path.join(ROOT, 'legacy')], ['/content/', path.join(ROOT, 'content')], ['/', path.join(ROOT, 'web', 'dist')]];

function send(res, code, body, type = 'application/json; charset=utf-8') {
  res.writeHead(code, { 'Content-Type': type, 'Cache-Control': 'no-store' }); res.end(typeof body === 'string' || Buffer.isBuffer(body) ? body : JSON.stringify(body));
}
function readBody(req, limit = 5e6) {
  return new Promise((ok, bad) => { let n = 0, b = []; req.on('data', c => { n += c.length; if (n > limit) { bad(new Error('too large')); req.destroy(); } else b.push(c); }); req.on('end', () => ok(Buffer.concat(b).toString('utf8'))); req.on('error', bad); });
}
function serveStatic(req, res) {
  const url = decodeURIComponent(req.url.split('?')[0]);
  for (const [pre, dir] of MOUNTS) {
    if (!url.startsWith(pre)) continue;
    let f = path.normalize(path.join(dir, url.slice(pre.length)));
    if (!f.startsWith(dir)) return send(res, 403, 'no', 'text/plain');
    if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
    if (!fs.existsSync(f)) { if (pre === '/' ) f = path.join(dir, 'index.html'); else continue; }
    if (!fs.existsSync(f)) break;
    const type = TYPES[path.extname(f).toLowerCase()] || 'application/octet-stream';
    const size = fs.statSync(f).size, m = /bytes=(\d*)-(\d*)/.exec(req.headers.range || '');
    if (m) { // byte ranges, so videos can seek
      const a = m[1] ? +m[1] : Math.max(0, size - +m[2]), b = m[1] && m[2] ? Math.min(+m[2], size - 1) : size - 1;
      if (a >= size || a > b) { res.writeHead(416, { 'Content-Range': `bytes */${size}` }); return res.end(); }
      res.writeHead(206, { 'Content-Type': type, 'Content-Range': `bytes ${a}-${b}/${size}`, 'Accept-Ranges': 'bytes', 'Content-Length': b - a + 1, 'Cache-Control': 'no-cache' });
      return fs.createReadStream(f, { start: a, end: b }).pipe(res);
    }
    res.writeHead(200, { 'Content-Type': type, 'Accept-Ranges': 'bytes', 'Content-Length': size, 'Cache-Control': /assets[\\/]/.test(f) ? 'max-age=31536000' : 'no-cache' });
    return fs.createReadStream(f).pipe(res);
  }
  send(res, 404, 'Not found', 'text/plain');
}

// ---------- progress store (single user, atomic writes) ----------
function readState() { try { return JSON.parse(fs.readFileSync(STATE, 'utf8')); } catch { return {}; } }
function writeState(obj) {
  const tmp = STATE + '.tmp'; fs.writeFileSync(tmp, JSON.stringify(obj)); fs.renameSync(tmp, STATE);
  const day = new Date().toISOString().slice(0, 10), bak = path.join(DATA, `backup-${day}.json`);
  if (!fs.existsSync(bak)) fs.copyFileSync(STATE, bak);
}

// ---------- Claude ----------
async function claude(res, { system, messages, max_tokens = 2000, model }) {
  if (!KEY()) return send(res, 400, { error: 'No API key yet. Open the .env file in the Studyhub folder and paste your key after ANTHROPIC_API_KEY=, then restart the hub.' });
  const r = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST', headers: { 'content-type': 'application/json', 'x-api-key': KEY(), 'anthropic-version': '2023-06-01' },
    body: JSON.stringify({ model: model || MODEL, max_tokens, system, messages, stream: true })
  });
  if (!r.ok) { const t = await r.text(); return send(res, r.status, { error: `Claude API error ${r.status}: ${t.slice(0, 400)}` }); }
  res.writeHead(200, { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store', 'X-Accel-Buffering': 'no' });
  const dec = new TextDecoder(); let buf = '';
  for await (const chunk of r.body) {
    buf += dec.decode(chunk, { stream: true }); let i;
    while ((i = buf.indexOf('\n')) >= 0) {
      const line = buf.slice(0, i).trim(); buf = buf.slice(i + 1);
      if (!line.startsWith('data:')) continue;
      try { const ev = JSON.parse(line.slice(5)); if (ev.type === 'content_block_delta' && ev.delta?.text) res.write(ev.delta.text); } catch { }
    }
  }
  res.end();
}

// ---------- C runner ----------
function which(cmd) { const exts = process.platform === 'win32' ? ['.exe', '.cmd', ''] : ['']; for (const d of (process.env.PATH || '').split(path.delimiter)) for (const e of exts) { const f = path.join(d, cmd + e); if (fs.existsSync(f)) return f; } return null; }
const GCC = process.env.GCC || which('gcc') || which('clang');
function run(cmd, args, input, ms) {
  return new Promise(ok => {
    const p = spawn(cmd, args, { windowsHide: true }); let out = '', err = '', done = false;
    const t = setTimeout(() => { if (!done) { p.kill('SIGKILL'); err += `\n[stopped after ${ms / 1000} s: infinite loop?]`; } }, ms);
    p.stdout.on('data', d => { if (out.length < 2e5) out += d; }); p.stderr.on('data', d => { if (err.length < 2e5) err += d; });
    p.on('error', e => { err += e.message; }); p.on('close', code => { done = true; clearTimeout(t); ok({ code, out, err }); });
    if (input) p.stdin.write(input); p.stdin.end();
  });
}
async function runC(code, stdin) {
  if (!GCC) return { error: 'No C compiler found. Install MinGW-w64 gcc (see "Local Environment setup" from Programming-1) or set GCC=C:\\path\\to\\gcc.exe in .env.' };
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'hubc-')), src = path.join(dir, 'main.c'), exe = path.join(dir, process.platform === 'win32' ? 'main.exe' : 'main');
  fs.writeFileSync(src, code);
  const c = await run(GCC, ['-std=c11', '-Wall', '-O0', src, '-o', exe, '-lm'], '', 15000);
  if (c.code !== 0) return { stage: 'compile', ...c };
  const r = await run(exe, [], stdin || '', 5000);
  try { fs.rmSync(dir, { recursive: true, force: true }); } catch { }
  return { stage: 'run', warnings: c.err, ...r };
}

// ---------- routes ----------
http.createServer(async (req, res) => {
  try {
    const u = req.url.split('?')[0];
    if (u === '/api/health') return send(res, 200, { ok: true, hasKey: !!KEY(), model: MODEL, gcc: !!GCC, version: 1 });
    if (u === '/api/state' && req.method === 'GET') return send(res, 200, readState());
    if (u === '/api/state' && req.method === 'PUT') { writeState(JSON.parse(await readBody(req))); return send(res, 200, { ok: true }); }
    if (u === '/api/claude' && req.method === 'POST') return await claude(res, JSON.parse(await readBody(req)));
    if (u === '/api/run-c' && req.method === 'POST') { const b = JSON.parse(await readBody(req)); return send(res, 200, await runC(String(b.code || ''), String(b.stdin || ''))); }
    if (req.method === 'GET') return serveStatic(req, res);
    send(res, 405, 'Method not allowed', 'text/plain');
  } catch (e) { if (!res.headersSent) send(res, 500, { error: String(e.message || e) }); else res.end(); }
}).listen(PORT, '127.0.0.1', () => {
  console.log(`\n  Study Hub is running:  http://localhost:${PORT}\n  AI tutor: ${KEY() ? 'ready (' + MODEL + ')' : 'no API key yet (.env)'}    C compiler: ${GCC || 'not found'}\n  Keep this window open while you study. Close it to stop the hub.\n`);
});
