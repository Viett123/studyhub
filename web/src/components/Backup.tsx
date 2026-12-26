import { useRef, useState } from 'react';
import { useAppState } from '../lib/store';
import { apply, before, count, download, lastDownload, onlyHere, read, undo, type Backup as File } from '../lib/backup';

const when = (t: number) => new Date(t).toLocaleString('en-GB', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' });
const since = (t: number) => { const d = Math.floor((new Date().setHours(0, 0, 0, 0) - new Date(t).setHours(0, 0, 0, 0)) / 864e5); return d <= 0 ? 'today' : d === 1 ? 'yesterday' : `${d} days ago`; };

/** Download your progress, or load it from another device. */
export function Backup() {
  const s = useAppState(), pick = useRef<HTMLInputElement>(null), [file, setFile] = useState<File | null>(null), [err, setErr] = useState(''), [done, setDone] = useState(''), [busy, setBusy] = useState(false), [prev] = useState(before), last = lastDownload();
  const choose = async (f?: Blob) => { setErr(''); setDone(''); setFile(null); if (!f) return; try { setFile(read(await f.text())); } catch (e) { setErr((e as Error).message); } };
  const run = async (f: () => Promise<void>) => { setBusy(true); await f(); };
  const a = count(s), b = file && count(file.state), row = (l: string, x: number, y: number) => <tr><th scope="row">{l}</th><td>{x}</td><td>{y}</td></tr>;
  return <section className="panel bk" aria-labelledby="bk-h">
    <h2 id="bk-h">Save or move your progress</h2>
    <p>{onlyHere() ? 'Your progress is stored only in this browser. Download it now and then, and load the file on your phone or another computer to go on there.' : 'Your progress is stored on this computer. Download it to go on with the online version, or on your phone.'}</p>
    <div className="bk-do"><button type="button" className="btn primary" onClick={() => setDone(download())}>Download progress</button>
      <button type="button" className="btn" onClick={() => pick.current?.click()}>Load progress</button><input ref={pick} type="file" accept=".json,application/json,text/plain" hidden onChange={e => { choose(e.target.files?.[0]); e.target.value = ''; }} />
      <span className="muted small" role="status">{done ? `Saved as ${done}` : last ? `Last downloaded ${since(last)}` : 'Not downloaded yet'}</span></div>
    {err && <p className="bk-err" role="alert">{err}</p>}
    {file && b && <div className="bk-new"><p><b>File from {file.at ? when(file.at) : 'an unknown date'}</b></p>
      <table><thead><tr><td /><th scope="col">Here</th><th scope="col">In the file</th></tr></thead><tbody>{row('Lessons opened', a.lessons, b.lessons)}{row('Ovaltine questions', a.ov, b.ov)}{row('Multiple-choice questions', a.mcq, b.mcq)}</tbody></table>
      <div className="bk-do"><button type="button" className="btn primary" disabled={busy} onClick={() => run(() => apply(file, 'merge'))}>Combine both</button><button type="button" className="btn" disabled={busy} onClick={() => run(() => apply(file, 'replace'))}>Use only the file</button><button type="button" className="btn ghost" disabled={busy} onClick={() => setFile(null)}>Cancel</button></div>
      <p className="muted small">Combine keeps everything from both. Where they differ, the later answer counts.</p></div>}
    {!file && prev && <p className="bk-undo" role="status">Progress loaded. <button type="button" className="btn sm" disabled={busy} onClick={() => run(undo)}>Undo</button></p>}
  </section>;
}
