/** The mug fills up as you practise. value: 0 to 1. */
export function Mug({ value, size = 96, label }: { value: number; size?: number; label?: string }) {
  const v = Math.max(0, Math.min(1, value)), y = 92 - 66 * v;
  return <svg className={'ov-mug' + (v >= 1 ? ' full' : '')} viewBox="0 0 120 112" width={size} height={size * 112 / 120} role="img" aria-label={label || `${Math.round(v * 100)}% full`}>
    <defs><clipPath id={'mugclip' + size}><path d="M20 24h64v52a18 18 0 0 1-18 18H38a18 18 0 0 1-18-18z" /></clipPath></defs>
    <path className="mug-in" d="M20 24h64v52a18 18 0 0 1-18 18H38a18 18 0 0 1-18-18z" />
    <g clipPath={`url(#mugclip${size})`}>{v > 0 && <g className="mug-milk" style={{ transform: `translateY(${y}px)` }}><path d="M-40 4q15-7 30 0t30 0 30 0 30 0 30 0 30 0V110H-40z" /></g>}</g>
    <path className="mug-line" d="M20 24h64v52a18 18 0 0 1-18 18H38a18 18 0 0 1-18-18zM84 36h8a14 14 0 0 1 0 34h-9" />
    <path className="mug-steam" d="M40 15q-5-5 0-10M53 15q-5-5 0-10M66 15q-5-5 0-10" />
  </svg>;
}
