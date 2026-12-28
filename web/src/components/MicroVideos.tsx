import { useEffect, useRef, useState } from 'react';
import type { Course, Micro, Topic } from '../lib/types';
import { href, go } from '../lib/router';
import { update, useAppState } from '../lib/store';
import { plain, shuffle, tkey } from '../lib/learn';
import { CourseHeader, CourseTabs } from '../pages/CourseHome';
import { F } from './ui';

const mmss = (s: number) => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, '0')}`;

/** Every short video of a lesson. A lesson with one older `reel` counts as one video. */
export function videosOf(t: Topic): Micro[] {
  if (t.videos?.length) return t.videos;
  return t.reel ? [{ id: t.id, src: t.reel, title: plain(t.title) }] : [];
}

const pausesOn = () => { try { return localStorage.getItem('hub2-pauses') !== 'off'; } catch { return true; } };
/** The question a video stops for. Answer it, then the video goes on. */
function Stop({ a, go }: { a: NonNullable<Micro['ask']>[0]; go: () => void }) {
  const [opts] = useState(() => shuffle(a.o)); const [pick, setPick] = useState<string | null>(null);
  return <div className="vstop" role="dialog" aria-label="Question"><div className="vstop-in"><small>Your turn</small><F s={a.q} as="p" className="vstop-q" />
    <div className="ask-opts">{opts.map(o => <button key={o} disabled={pick != null} className={pick == null ? '' : o === a.o[0] ? 'right' : o === pick ? 'wrong' : 'dim'} onClick={() => setPick(o)}><F s={o} /></button>)}</div>
    {pick != null && <F s={(pick === a.o[0] ? '**Right.** ' : '**Not quite.** ') + a.why} as="p" />}
    <button className={'btn' + (pick != null ? ' primary' : ' ghost')} onClick={go}>{pick != null ? 'Go on' : 'Skip'}</button></div></div>;
}
export function Player({ course, v, onEnd, auto }: { course: string; v: Micro; onEnd?: () => void; auto?: boolean }) {
  const done = useRef(false), vid = useRef<HTMLVideoElement>(null), asked = useRef(new Set<number>());
  const [stop, setStop] = useState<number | null>(null), [part, setPart] = useState(0), [on, setOn] = useState(pausesOn);
  useEffect(() => { done.current = false; asked.current.clear(); setStop(null); setPart(0); }, [v.src]);
  const tick = (x: HTMLVideoElement) => {
    const t = x.currentTime; if (v.ch) { let k = 0; while (v.ch[k + 1] && v.ch[k + 1][0] <= t + .05) k++; setPart(k); }
    if (on && !x.paused && !x.seeking) { const k = (v.ask || []).findIndex((a, j) => !asked.current.has(j) && t >= a.t - .45 && t < a.t + .6); if (k >= 0) { asked.current.add(k); x.pause(); if (document.fullscreenElement) document.exitFullscreen().catch(() => { }); setStop(k); } }
  };
  const jump = (t: number) => { const x = vid.current; if (!x) return; setStop(null); x.currentTime = t; x.play().catch(() => { }); };
  const seen = () => { if (done.current) return; done.current = true; update(s => { (s.watched ||= {})[tkey(course, v.id)] = Date.now(); }); };
  return <div className="vbox"><div className="vwrap"><video ref={vid} key={v.src} controls playsInline autoPlay={auto} preload="none" poster={v.src.replace(/\.mp4$/, '.jpg')} src={v.src}
    onTimeUpdate={e => { const x = e.currentTarget; tick(x); if (x.duration && x.currentTime > x.duration * .85) seen(); }} onEnded={() => { seen(); onEnd?.(); }} />
    {stop != null && v.ask?.[stop] && <Stop key={stop} a={v.ask[stop]} go={() => { setStop(null); vid.current?.play().catch(() => { }); }} />}</div>
    {v.ch && v.ch.length > 1 && <ol className="vch" aria-label="Parts of this video">{v.ch.map(([t, n], k) => <li key={k}><button className={k === part ? 'on' : ''} onClick={() => jump(t)}><small>{mmss(t)}</small><F s={n} /></button></li>)}</ol>}
    {!!v.ask?.length && <label className="chk small muted"><input type="checkbox" checked={on} onChange={e => { setOn(e.target.checked); try { localStorage.setItem('hub2-pauses', e.target.checked ? 'on' : 'off'); } catch { /* ignore */ } }} /> Stop the video and ask me questions</label>}</div>;
}

/** What the video taught: what it means, what to know for the exam, the usual trap, one question. */
function Notes({ v }: { v: Micro }) {
  const [open, setOpen] = useState(false);
  useEffect(() => setOpen(false), [v.id]);
  if (!v.understand && !v.remember?.length && !v.trap && !v.check) return null;
  return <div className="mv-notes">
    {v.understand && <div className="mv-n"><h3>Understand</h3><F s={v.understand} as="p" /></div>}
    {!!v.remember?.length && <div className="mv-n"><h3>Remember for the exam</h3><ul>{v.remember.map((x, i) => <F key={i} s={x} as="li" />)}</ul></div>}
    {v.trap && <div className="mv-n trap"><h3>Common trap</h3><F s={v.trap} as="p" /></div>}
    {v.check && <div className="mv-n check"><h3>Quick self-check</h3><F s={v.check[0]} as="p" />
      {open ? <F s={v.check[1]} as="p" className="mv-a" /> : <button className="btn sm" onClick={() => setOpen(true)}>Show answer</button>}</div>}
  </div>;
}

/** After the video in a class: its exam-style question, answer hidden until you ask. */
export function VideoCheck({ v }: { v: Micro }) {
  const [open, setOpen] = useState(false); if (!v.check) return null;
  return <div className="mv-notes one"><div className="mv-n check"><h3>Try this on paper</h3><F s={v.check[0]} as="p" />{open ? <F s={v.check[1]} as="p" className="mv-a" /> : <button className="btn sm" onClick={() => setOpen(true)}>I have an answer, show me</button>}</div></div>;
}

/** The Watch step of a lesson: one player, with a button per part when the lesson has several videos. */
export function LessonVideos({ course, topic }: { course: Course; topic: Topic }) {
  const s = useAppState(); const vs = videosOf(topic);
  const [i, setI] = useState(0); const [auto, setAuto] = useState(false);
  useEffect(() => { setI(0); setAuto(false); }, [topic.id]);
  const v = vs[Math.min(i, vs.length - 1)]; if (!v) return null;
  return <div className="mv">
    {vs.length > 1 && <div className="mv-parts" role="group" aria-label="Videos in this lesson">{vs.map((x, k) => (
      <button key={x.id} className={k === i ? 'on' : ''} aria-pressed={k === i} onClick={() => { setI(k); setAuto(true); }}>
        <span className="mv-k">{s.watched?.[tkey(course.id, x.id)] ? '✓' : k + 1}</span>{x.title}{x.sec ? <small>{mmss(x.sec)}</small> : null}</button>))}</div>}
    <Player course={course.id} v={v} auto={auto} />
    {vs.length === 1 && !v.understand && <p className="mv-cap">A short narrated overview. Sound on.</p>}
    <Notes v={v} />
    {vs[i + 1] && <button className="btn" onClick={() => { setI(i + 1); setAuto(true); }}>Play part {i + 2}: {vs[i + 1].title}</button>}
  </div>;
}

/** All the course's videos in lesson order, with ticks for the ones you have watched. */
export function VideosPage({ course, vid }: { course: Course; vid?: string }) {
  const s = useAppState();
  const all = course.topics.flatMap(t => videosOf(t).map(v => ({ v, t })));
  const seen = (id: string) => !!s.watched?.[tkey(course.id, id)];
  const first = useRef(all.find(x => !seen(x.v.id)) || all[0]);
  const [auto, setAuto] = useState(false);
  const [chain, setChain] = useState(() => { try { return localStorage.getItem('hub2-chain') === '1'; } catch { return false; } });
  const list = useRef<HTMLDivElement>(null);
  const cur = all.find(x => x.v.id === vid) || first.current; const at = cur ? all.indexOf(cur) : -1; const next = all[at + 1];
  useEffect(() => { const box = list.current, el = box?.querySelector<HTMLElement>('.on'); if (box && el && box.scrollHeight > box.clientHeight) box.scrollTop = el.offsetTop - box.clientHeight / 2; }, [cur?.v.id]);
  if (!cur) return <div className="page"><CourseHeader course={course} /><CourseTabs course={course} on="videos" /><p>No videos for this course yet.</p></div>;
  const play = (id: string) => { setAuto(true); go(`/c/${course.id}/videos/${id}`); };
  const n = all.filter(x => seen(x.v.id)).length; const total = all.reduce((a, x) => a + (x.v.sec || 0), 0);
  return <div className="page">
    <CourseHeader course={course} /><CourseTabs course={course} on="videos" />
    <p className="mv-count">{n} of {all.length} watched{total ? ` · ${Math.round(total / 60)} minutes in total` : ''}</p>
    <div className="mv-page">
      <div className="mv-main mv">
        <h2><span className="tid">{cur.t.id}</span>{cur.v.title}{cur.v.part && <small>{cur.v.part}</small>}</h2>
        <Player course={course.id} v={cur.v} auto={auto} onEnd={() => { if (chain && next) play(next.v.id); }} />
        <div className="mv-bar">
          {next && <button className="btn primary" onClick={() => play(next.v.id)}>Next: {next.v.title}</button>}
          <a className="btn ghost" href={href(`/c/${course.id}/t/${cur.t.id}`)}>Open lesson {cur.t.id}</a>
          <label><input type="checkbox" checked={chain} onChange={e => { setChain(e.target.checked); try { localStorage.setItem('hub2-chain', e.target.checked ? '1' : '0'); } catch { /* ignore */ } }} /> Play the next one by itself</label>
        </div>
        <Notes v={cur.v} />
      </div>
      <div className="mv-list" ref={list}>{course.parts.map(p => { const xs = all.filter(x => x.t.part === p); if (!xs.length) return null; return (
        <section key={p}><h3>{p}</h3><ol>{xs.map(({ v, t }) => <li key={v.id}><button className={v === cur.v ? 'on' : ''} aria-current={v === cur.v} onClick={() => play(v.id)}>
          <span className={'mv-k' + (seen(v.id) ? ' ok' : '')} aria-label={seen(v.id) ? 'Watched' : undefined}>{seen(v.id) ? '✓' : ''}</span>
          <span className="tid">{course.mustStudy?.includes(t.id) && <span className="star" title="Must study to pass">★</span>}{t.id}</span><span className="tt">{v.title}</span>{v.sec ? <small>{mmss(v.sec)}</small> : null}</button></li>)}</ol></section>); })}</div>
    </div>
  </div>;
}
