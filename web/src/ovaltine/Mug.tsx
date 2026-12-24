import './mug.css';
import { useEffect, useRef, useState } from 'react';

export type Mood = 'calm' | 'happy' | 'hmm';
const MOUTH: Record<Mood, string> = { calm: 'M46 69q6 4 12 0', happy: 'M44 67q8 11 16 0', hmm: 'M47 71q5-4 10 0' };
let n = 0;
/** The mug fills up as you practise. value: 0 to 1. A new `beat` pours some in; `hot` lets it steam. */
export function Mug({ value, size = 96, label, mood = 'calm', beat = 0, hot }: { value: number; size?: number; label?: string; mood?: Mood; beat?: number; hot?: boolean }) {
  const v = Math.max(0, Math.min(1, value)), y = 92 - 66 * v, [id] = useState(() => 'mug' + ++n), first = useRef(beat), [pour, setPour] = useState(false);
  useEffect(() => { if (beat === first.current) return; first.current = beat; setPour(false); const a = requestAnimationFrame(() => setPour(true)), t = setTimeout(() => setPour(false), 1300); return () => { cancelAnimationFrame(a); clearTimeout(t); }; }, [beat]);
  const eyes = useRef<SVGGElement>(null);
  // the pupils follow the mouse or pen; without one they look where the mood puts them
  useEffect(() => {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    let raf = 0, x = 0, y = 0;
    const look = () => { raf = 0; const g = eyes.current; if (!g) return; const b = g.ownerSVGElement!.getBoundingClientRect(), k = b.width / 120, dx = x - b.left - 52 * k, dy = y - b.top - 56 * k, d = Math.hypot(dx, dy) || 1, far = 3 * Math.min(1, d / (45 * k)); g.style.transform = `translate(${(dx / d * far).toFixed(2)}px,${(dy / d * far).toFixed(2)}px)`; };
    const move = (e: PointerEvent) => { if (e.pointerType === 'touch') return; x = e.clientX; y = e.clientY; raf ||= requestAnimationFrame(look); };
    const rest = () => { cancelAnimationFrame(raf); raf = 0; if (eyes.current) eyes.current.style.transform = ''; };
    window.addEventListener('pointermove', move, { passive: true }); document.documentElement.addEventListener('pointerleave', rest);
    return () => { cancelAnimationFrame(raf); window.removeEventListener('pointermove', move); document.documentElement.removeEventListener('pointerleave', rest); };
  }, []);
  return <svg className={`ov-mug m-${mood}${v >= 1 || hot ? ' full' : ''}${pour ? ' pour' : ''}`} viewBox="0 0 120 112" width={size} height={size * 112 / 120} role="img" aria-label={label || `${Math.round(v * 100)}% full`}>
    <defs><clipPath id={id}><path d="M20 24h64v52a18 18 0 0 1-18 18H38a18 18 0 0 1-18-18z" /></clipPath></defs>
    <path className="mug-in" d="M20 24h64v52a18 18 0 0 1-18 18H38a18 18 0 0 1-18-18z" />
    <g clipPath={`url(#${id})`}><rect className="mug-stream" x="49" y="-14" width="6" height="110" rx="3" />
      <g className="mug-milk" style={{ transform: `translateY(${v > 0 ? y : 104}px)` }}><path className="mug-wave" d="M-40 4q15-7 30 0t30 0 30 0 30 0 30 0 30 0V110H-40z" /></g></g>
    <rect className="mug-stream" x="49" y="-14" width="6" height="40" rx="3" />
    <g className="mug-face"><g className="mug-eyes"><circle cx="39" cy="56" r="7" /><circle cx="65" cy="56" r="7" /><g className="mug-pupils" ref={eyes}><circle cx="39" cy="56" r="3.8" /><circle cx="65" cy="56" r="3.8" /></g></g><path className="mug-mouth" d={MOUTH[mood]} /></g>
    <path className="mug-line" d="M20 24h64v52a18 18 0 0 1-18 18H38a18 18 0 0 1-18-18zM84 36h8a14 14 0 0 1 0 34h-9" />
    <path className="mug-steam" d="M36 15q-5-5 0-10M52 15q-5-5 0-10M68 15q-5-5 0-10" />
  </svg>;
}
