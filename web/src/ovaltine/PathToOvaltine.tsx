import { useRef, useState, type MouseEvent } from 'react';
import { go } from '../lib/router';
import { useAppState } from '../lib/store';
import { answeredToday, due, GOAL } from './data.ts';
import { Mug } from './Mug';

const spot = (t: number) => [14 + 532 * t, 50 + 27 * Math.sin(t * Math.PI * 3.5 + .5)];
const ROAD = 'M' + Array.from({ length: 81 }, (_, i) => spot(i / 80).map(x => x.toFixed(1)).join(' ')).join('L');
const STONES = Array.from({ length: GOAL }, (_, i) => spot((i + .5) / GOAL));

/** The way from Today to Ovaltine: one stone per question of today's goal. The drink runs as far as you got, and all the way when you go in. */
export function PathToOvaltine() {
  const s = useAppState(), n = answeredToday(s), rev = Object.values(s.ov || {}).filter(due).length, [near, setNear] = useState(false), [pour, setPour] = useState(false), left = useRef(false);
  const warm = () => { setNear(true); import('./Ovaltine').catch(() => { }); }; // fetched early, so the page is ready after the pour
  const enter = (e: MouseEvent) => {
    if (e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    e.preventDefault(); if (left.current) return; left.current = true; setPour(true); setTimeout(() => go('/ovaltine'), 750);
  };
  const done = Math.min(n, GOAL), run = pour ? 1 : done / GOAL;
  return <a href="#/ovaltine" className={'ov-path' + (pour ? ' pouring' : '')} onClick={enter} onMouseEnter={warm} onMouseLeave={() => setNear(false)} onFocus={warm} onBlur={() => setNear(false)}>
    <span className="op-t"><b>Ovaltine</b><span>{n >= GOAL ? `${n} maths questions today. The mug is full.` : n ? `${n} of ${GOAL} maths questions today. ${GOAL - n} more fill${GOAL - n === 1 ? 's' : ''} the mug.` : `${GOAL} stones to the mug, one for each maths question.`}</span>
      <span className="op-go">{rev ? `${rev} to review` : n ? 'Keep going' : 'Take the first step'}</span></span>
    <svg className="op-road" viewBox="0 0 560 100" aria-hidden><path className="op-bed" d={ROAD} /><path className="op-run" d={ROAD} pathLength={1} style={{ strokeDashoffset: 1 - run, opacity: run ? 1 : 0 }} />
      {STONES.map(([x, y], i) => <circle key={i} className={'op-stone' + (i < done ? ' on' : '')} cx={x} cy={y} r="6.5" style={pour ? { transitionDelay: i * 26 + 'ms' } : undefined} />)}</svg>
    <Mug value={pour ? 1 : n / GOAL} size={104} mood={near || pour ? 'happy' : 'calm'} beat={+pour} label="" /></a>;
}
