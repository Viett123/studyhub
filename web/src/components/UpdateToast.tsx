import { useCallback, useEffect, useRef, useState } from 'react';

interface Entry { n: number; date: string; title: string; parts: string[]; items?: string[] }
interface Remote { build: string; version?: string; latest: number; entries: Entry[] }

const POLL_MS = 3 * 60 * 1000;
const SKIP_KEY = 'hub2-upd-skip';

/** Hard reload: drop every cache, then reload the page under a fresh URL so the newest index.html is fetched.
 *  Progress lives in localStorage / the server state file, so it is not touched. */
async function hardReload(build: string) {
  try { const regs = await navigator.serviceWorker?.getRegistrations?.(); await Promise.all((regs || []).map(r => r.unregister())); } catch { /* none */ }
  try { const keys = await caches?.keys?.(); await Promise.all((keys || []).map(k => caches.delete(k))); } catch { /* none */ }
  const u = new URL(location.href);
  u.searchParams.set('v', build);
  location.replace(u.toString());
}

/** Pop-up that appears when a newer build of the site has been published. */
export function UpdateToast() {
  const [remote, setRemote] = useState<Remote | null>(null);
  const [busy, setBusy] = useState(false);
  const timer = useRef<number>();

  const check = useCallback(async () => {
    if (__BUILD__ === 'dev') return;
    try {
      const r = await fetch(`version.json?t=${Date.now()}`, { cache: 'no-store' });
      if (!r.ok) return;
      const j: Remote = await r.json();
      if (!j?.build || j.build === __BUILD__) { setRemote(null); return; }
      let skipped = ''; try { skipped = sessionStorage.getItem(SKIP_KEY) || ''; } catch { /* private mode */ }
      if (skipped === j.build) return;
      setRemote(j);
    } catch { /* offline: try again later */ }
  }, []);

  useEffect(() => {
    check();
    timer.current = window.setInterval(check, POLL_MS);
    const vis = () => { if (document.visibilityState === 'visible') check(); };
    document.addEventListener('visibilitychange', vis);
    window.addEventListener('online', check);
    window.addEventListener('hub-check-update', check);
    return () => { clearInterval(timer.current); document.removeEventListener('visibilitychange', vis); window.removeEventListener('online', check); window.removeEventListener('hub-check-update', check); };
  }, [check]);

  if (!remote) return null;
  const fresh = remote.entries.filter(e => e.n > __LATEST__).sort((a, b) => b.n - a.n);
  const parts = [...new Set(fresh.flatMap(e => e.parts))];
  const later = () => { try { sessionStorage.setItem(SKIP_KEY, remote.build); } catch { /* ignore */ } setRemote(null); };

  return (
    <div className="upd" role="status" aria-live="polite">
      <div className="upd-head"><span className="upd-dot" aria-hidden="true" /><strong>The site has an update</strong>{remote.version && remote.version !== __VERSION__ && <span className="upd-ver">v{__VERSION__} → v{remote.version}</span>}</div>
      {parts.length > 0 ? (
        <>
          <p className="upd-sub">New in: {parts.map((p, i) => <span key={p} className="upd-part">{p}{i < parts.length - 1 ? ', ' : ''}</span>)}</p>
          <ul className="upd-list">{fresh.slice(0, 4).map(e => <li key={e.n}>{e.title}</li>)}{fresh.length > 4 && <li className="muted">and {fresh.length - 4} more</li>}</ul>
        </>
      ) : <p className="upd-sub">A newer version is online. Reload to get the latest fixes.</p>}
      <p className="upd-note">Your progress is kept.</p>
      <div className="upd-actions">
        <button className="btn primary" disabled={busy} onClick={() => { setBusy(true); hardReload(remote.build); }}>{busy ? 'Reloading…' : 'Reload with latest'}</button>
        <button className="btn" onClick={later}>Later</button>
      </div>
    </div>
  );
}
