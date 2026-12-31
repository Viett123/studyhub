// publish.bat runs this: uploads new videos to Cloudflare if there are any, then git push. Never deletes anything.
import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process';
const SITE = process.env.HUB_SITE || 'https://studyhub-videos.pages.dev', PROJECT = 'studyhub-videos', MAX = 25 * 1024 * 1024;
const WRANGLER = process.env.HUB_WRANGLER || 'npx --yes wrangler@4';
const SRC = 'content/media/reels', OUT = '_old/cloudflare-videos', HELP = 'tools/videos', FILES = ['_worker.js', '_routes.json', '_headers', 'robots.txt', 'index.html', '404.html'];
const say = (s = '') => console.log(s), size = f => { try { return fs.statSync(f).size; } catch { return -1; } };
const git = (...a) => { const r = spawnSync('git', a, { encoding: 'utf8' }); return { ok: r.status === 0, out: (r.stdout || '').trim() }; };
const sleep = ms => new Promise(r => setTimeout(r, ms));

/** 1. The upload folder gets everything that is new. It must always be the complete set, because an upload replaces the one before. */
function fill() {
  fs.mkdirSync(path.join(OUT, 'reels'), { recursive: true }); let n = 0;
  const put = (a, b) => { if (size(a) === size(b) && fs.readFileSync(a).equals(fs.readFileSync(b))) return; fs.copyFileSync(a, b); n++; };
  for (const f of FILES) put(`${HELP}/${f}`, `${OUT}/${f}`);
  for (const f of fs.readdirSync(SRC)) if (/\.(mp4|jpg)$/.test(f)) { if (size(`${SRC}/${f}`) > MAX) { say(`  ${f} is over 25 MB, so it stays on GitHub.`); continue; } put(`${SRC}/${f}`, `${OUT}/reels/${f}`); }
  return n;
}
/** 2. Which local videos are not online yet, or are online in another version (other size)? */
async function missing() {
  const all = fs.readdirSync(`${OUT}/reels`).filter(f => f.endsWith('.mp4')), bad = [];
  const one = async f => {
    for (let k = 0; ; k++) try {
      const r = await fetch(`${SITE}/reels/${f}`, { headers: { Range: 'bytes=0-1' }, cache: 'no-store', signal: AbortSignal.timeout(20000) }); await r.arrayBuffer();
      if (r.status >= 500 && k < 2) { await sleep(1000); continue; }
      if (r.status !== 206 || +(r.headers.get('content-range') || '').split('/')[1] !== size(`${OUT}/reels/${f}`)) bad.push(f); return;
    } catch (e) { if (k >= 2) throw e; await sleep(1000); }
  };
  for (let i = 0; i < all.length; i += 10) await Promise.all(all.slice(i, i + 10).map(one));
  return { all: all.length, bad: bad.sort() };
}
async function videos() {
  say('1/2  Videos'); const n = fill(); if (n) say(`  ${n} new or changed files copied to the upload folder.`);
  let m; try { m = await missing(); } catch { say('  Cloudflare could not be reached. Check your internet.'); return { ok: false, bad: null }; }
  if (!m.bad.length) { say(`  All ${m.all} videos are already online. Nothing to upload.`); return { ok: true }; }
  say(`  To upload: ${m.bad.length} (${m.bad.slice(0, 6).join(', ')}${m.bad.length > 6 ? ', ...' : ''})`);
  const [x, y] = process.versions.node.split('.').map(Number);
  if (x < 22 || (x === 22 && y < 19)) { say(`  The upload needs Node.js 22.19 or newer, and this computer has ${process.versions.node}. Install the LTS version from https://nodejs.org and run this again.`); return { ok: false, bad: m.bad }; }
  say('  The first time, your browser opens: log in to Cloudflare and press Allow.\n');
  for (const branch of ['main', 'production']) {      // the name of the live version depends on how the project was made
    const r = spawnSync(`${WRANGLER} pages deploy ${OUT} --project-name ${PROJECT} --branch ${branch} --commit-dirty=true`, { shell: true, stdio: 'inherit' });
    if (r.status !== 0) { say('\n  The upload did not work. The message above says why.'); return { ok: false, bad: m.bad }; }
    say('\n  Checking the videos online ...');
    for (let k = 0; k < 8; k++) { await sleep(process.env.HUB_FAST ? 50 : 5000); const x = await missing().catch(() => null); if (x && !x.bad.length) { say(`  Done: all ${x.all} videos are online.`); return { ok: true }; } }
  }
  say('  The upload finished, but the new videos are not visible yet. Try again in a few minutes.'); return { ok: false, bad: m.bad };
}
function push(v) {
  say('\n2/2  Website');
  if (!v.ok) {
    const tracked = new Set(git('ls-files', SRC).out.split('\n').map(f => path.posix.basename(f)));
    if (!v.bad || v.bad.some(f => !tracked.has(f))) { say('  Not sent, because the new videos are missing online. Run publish.bat again.'); return false; }
    say('  Sent anyway: the new videos come from GitHub until the upload works.');
  }
  if (git('status', '--porcelain').out) say('  Note: some changes on this computer are not saved as a version yet. They are not sent.');
  if (git('rev-list', '--count', '@{u}..HEAD').out === '0') { say('  The website is already up to date.'); return true; }
  if (spawnSync('git', ['push'], { stdio: 'inherit' }).status !== 0) { say('  git push did not work. The message above says why.'); return false; }
  say('  Sent. The website updates itself in a few minutes.'); return true;
}
const v = await videos(), p = push(v);
say(v.ok && p ? '\nEverything is online.' : '\nNot everything worked. Send Claude a screenshot of this window.');
process.exitCode = v.ok && p ? 0 : 1;
