import { useEffect, useState, type RefObject } from 'react';
import { PETS, type Kind } from '../lib/petart';

const read = (k: string, d: string) => { try { return localStorage.getItem(k) || d; } catch { return d; } };
const write = (k: string, v: string) => { try { localStorage.setItem(k, v); } catch { /* private mode */ } };

/** Turns the sidebar pet on and off and picks the animal. Pets need a mouse or pen, and stay away if the system asks for less motion. */
export function PetBar({ side }: { side: RefObject<HTMLElement | null> }) {
  const [able] = useState(() => matchMedia('(hover: hover) and (pointer: fine)').matches && !matchMedia('(prefers-reduced-motion: reduce)').matches);
  const [on, setOn] = useState(() => read('hub2-pet', 'on') !== 'off');
  const [kind, setKind] = useState<Kind>(() => { const k = read('hub2-pet-kind', 'cat'); return k in PETS ? k as Kind : 'cat'; });
  useEffect(() => {
    if (!able || !on || !side.current) return;
    let stop: (() => void) | undefined, gone = false;
    import('../lib/pet').then(m => { if (!gone && side.current) stop = m.start(side.current, kind); }).catch(() => { });
    return () => { gone = true; stop?.(); };
  }, [able, on, kind]);
  if (!able) return null;
  return <div className="petbar">
    <label><input type="checkbox" checked={on} onChange={e => { setOn(e.target.checked); write('hub2-pet', e.target.checked ? 'on' : 'off'); }} /> Pet</label>
    <select aria-label="Which pet" value={kind} disabled={!on} onChange={e => { setKind(e.target.value as Kind); write('hub2-pet-kind', e.target.value); }}>
      {Object.entries(PETS).map(([k, p]) => <option key={k} value={k}>{p.name}</option>)}
    </select>
  </div>;
}
