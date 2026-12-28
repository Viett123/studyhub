export type Mood = 'hi' | 'think' | 'happy' | 'oops' | 'cheer';
/** Pip, the chip robot from the videos. One short line at a time. */
export function Pip({ mood = 'hi', say, size = 58 }: { mood?: Mood; say?: string; size?: number }) {
  const eye = mood === 'happy' || mood === 'cheer' ? <><path d="M22 31q4-5 8 0" /><path d="M36 31q4-5 8 0" /></> : mood === 'oops' ? <><path d="M22 31l7-3" /><path d="M44 31l-7-3" /></> : <><circle cx="26" cy="30" r="2.6" className="f" /><circle cx="40" cy={mood === 'think' ? 27.5 : 30} r="2.6" className="f" /></>;
  const mouth = mood === 'oops' ? 'M29 40q4-4 8 0' : mood === 'think' ? 'M30 39h7' : 'M28 37q5 5 10 0';
  return <div className={'pip ' + mood}>
    <svg viewBox="0 0 66 62" width={size} height={size * .94} aria-hidden>
      <path className="pin" d="M10 24H4M10 34H4M10 44H4M56 24h6M56 34h6M56 44h6M33 12V6" /><circle className="ant" cx="33" cy="5" r="3" />
      <rect className="bod" x="10" y="12" width="46" height="42" rx="11" /><rect className="scr" x="16" y="19" width="34" height="27" rx="7" /><g className="face">{eye}<path d={mouth} /></g>
    </svg>
    {say && <p key={say}>{say}</p>}
  </div>;
}
