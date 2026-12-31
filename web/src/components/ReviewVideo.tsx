import { media, poster, withCopy } from '../lib/media';
import { useEffect, useRef, useState } from 'react';

export interface Review { src: string; title: string; note?: string; chapters: [number, string][] }
const mmss = (s: number) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;

/** The course's full exam-review video, with chapter buttons. Remembers where you stopped. */
export function ReviewVideo({ id, review }: { id: string; review: Review }) {
  const ref = useRef<HTMLVideoElement>(null); const key = 'hub2-review-' + id;
  const [t, setT] = useState(0); const saved = useRef(0);
  useEffect(() => { try { const s = parseFloat(localStorage.getItem(key) || '0'); if (s > 5) { saved.current = s; setT(s); } } catch { /* private mode */ } }, [key]);
  const cur = review.chapters.reduce((a, [s], i) => (t >= s - 0.2 ? i : a), 0);
  const go = (s: number) => { const v = ref.current; if (!v) return; saved.current = 0; v.currentTime = s; setT(s); void v.play().catch(() => { /* the person can press play */ }); };
  return (
    <section className="rv" aria-label={review.title}>
      <div className="rv-head"><h2>{review.title}</h2>{review.note && <p>{review.note}</p>}</div>
      <div className="rv-body">
        <video ref={ref} controls playsInline preload="metadata" poster={poster(review.src)} src={media(review.src)} onError={withCopy(review.src)}
          onLoadedMetadata={e => { const v = e.currentTarget; if (saved.current && saved.current < v.duration - 5) v.currentTime = saved.current; }}
          onTimeUpdate={e => { const s = e.currentTarget.currentTime; setT(s); try { localStorage.setItem(key, String(Math.floor(s))); } catch { /* ignore */ } }} />
        <ol className="rv-ch">{review.chapters.map(([s, n], i) => (
          <li key={s}><button className={i === cur ? 'on' : ''} aria-current={i === cur} onClick={() => go(s)}><span>{mmss(s)}</span>{n}</button></li>))}</ol>
      </div>
    </section>
  );
}
