// Headless Node environment for the 2-D film engine: native canvas, fonts, and the few browser globals motion.js reads.
import path from 'node:path'; import { createRequire } from 'node:module';
export const HOME = process.env.REELS_HOME || '/home/claude/reels';
export const need = createRequire(path.join(HOME, 'package.json'));
globalThis.location = { search: '?render=1&blur=0&fps=30&format=hd&w=1280&h=720' };
export const NC = need('@napi-rs/canvas');
globalThis.Path2D = NC.Path2D;
// one family per weight: the native canvas has no variable-font weights
for (const w of [600, 700, 760]) NC.GlobalFonts.registerFromPath(path.join(HOME, '_fonts', `display${w}.ttf`), `Display${w}`);
NC.GlobalFonts.registerFromPath(path.join(HOME, '_fonts', 'ui.ttf'), 'UI');
/** Same signature as motion.font(size, weight, family), resolved to the static font files. */
export function font(size, weight, family) {
  const s = Math.round(size * 10) / 10;
  if (family === 'UI') return `${s}px UI`;
  return `${s}px Display${weight >= 740 ? 760 : weight >= 650 ? 700 : 600}`;
}
