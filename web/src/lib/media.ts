import type { SyntheticEvent } from 'react';
import { isStatic } from './store';
/** Address of the Cloudflare Pages project with the lesson videos, without a slash at the end. Empty = take them from this site. See tools/VIDEOS.md */
const BASE: string = import.meta.env.VITE_MEDIA ?? 'https://studyhub-videos.pages.dev';
const DIR = 'content/media/reels/', STAYS = ['ca-ULT'];   // larger than Cloudflare's 25 MB per file
/** Where a video or its picture is loaded from. On the laptop (start.bat) always the local file. */
export const media = (src: string) => BASE && isStatic() && src.startsWith(DIR) && !STAYS.some(x => src.startsWith(DIR + x + '.')) ? `${BASE}/reels/${src.slice(DIR.length)}` : src;
export const poster = (src: string) => media(src.replace(/\.mp4$/, '.jpg'));
/** Cloudflare not reachable: go on with the copy of this site, at the same second. */
export const withCopy = (src: string) => (e: SyntheticEvent<HTMLVideoElement>) => {
  const x = e.currentTarget; if (!BASE || !x.src.startsWith(BASE)) return;
  const t = x.currentTime, was = !x.paused; x.poster = src.replace(/\.mp4$/, '.jpg'); x.src = src; if (t) x.currentTime = t; if (was) x.play().catch(() => { });
};
