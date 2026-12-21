import { bodyHTML } from '../lib/learn';
import React, { useEffect, useRef } from 'react';
import { fmt } from '../lib/learn';

export function F({ s, as = 'span', className }: { s: any; as?: any; className?: string }) {
  const T = as; return <T className={className} dangerouslySetInnerHTML={{ __html: fmt(s) }} />;
}

/** Renders legacy body HTML (tables, diagrams, simulators) inside the scoped .lx container. */
export function Html({ html, className = '', runnable = false }: { html: string; className?: string; runnable?: boolean }) {
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const el = ref.current; if (!el) return;
    try { (window as any).VIZ?.initAll(el); } catch { }
    if (runnable) el.querySelectorAll('pre.code').forEach(pre => {
      if (pre.parentElement?.querySelector('.run-c') || (window as any).__hubStatic) return;
      const code = pre.textContent || ''; if (!/\bmain\s*\(/.test(code)) return;
      const b = document.createElement('button'); b.className = 'run-c'; b.type = 'button'; b.textContent = 'Open in C runner';
      b.onclick = () => { sessionStorage.setItem('cplay-code', code); location.hash = '/c/prog/run'; };
      pre.after(b);
    });
  }, [html, runnable]);
  return <div ref={ref} className={'lx ' + className} dangerouslySetInnerHTML={{ __html: html }} />;
}

export function Ring({ value, size = 34, stroke = 4, label }: { value: number; size?: number; stroke?: number; label?: React.ReactNode }) {
  const r = (size - stroke) / 2, c = 2 * Math.PI * r, v = Math.max(0, Math.min(1, value));
  return (
    <span className="ring" style={{ width: size, height: size }}>
      <svg viewBox={`0 0 ${size} ${size}`} width={size} height={size} aria-hidden>
        <circle cx={size / 2} cy={size / 2} r={r} className="ring-bg" strokeWidth={stroke} />
        <circle cx={size / 2} cy={size / 2} r={r} className="ring-fg" strokeWidth={stroke} strokeDasharray={c} strokeDashoffset={c * (1 - v)} transform={`rotate(-90 ${size / 2} ${size / 2})`} />
      </svg>
      {label != null && <span className="ring-l">{label}</span>}
    </span>
  );
}

export function MasteryDots({ m }: { m: number }) {
  return <span className="mdots" title={`Mastery ${m}/5`} aria-label={`Mastery ${m} of 5`}>{[1, 2, 3, 4, 5].map(i => <i key={i} className={i <= m ? 'on m' + m : ''} />)}</span>;
}

export function Empty({ title, children }: { title: string; children?: React.ReactNode }) {
  return <div className="empty"><h3>{title}</h3>{children}</div>;
}

export function Kbd({ children }: { children: React.ReactNode }) { return <kbd className="kbd">{children}</kbd>; }

/** Text or lesson blocks: strings use the inline formatter, objects/arrays (code, proofs, lists, tables) use the lesson renderer. */
export function Rich({ s, as = 'div', className }: { s: any; as?: any; className?: string }) {
  if (typeof s === 'string' || typeof s === 'number') return <F s={s} as={as} className={className} />;
  return <Html html={bodyHTML(Array.isArray(s) ? s : [s])} className={className} />;
}
