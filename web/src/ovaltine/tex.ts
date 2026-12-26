import katex from 'katex';

const COLOURS: Record<string, string> = { blue: '#3b82f6', red: '#e5484d', green: '#2f9e6e', orange: '#d97706', purple: '#8b5cf6', magenta: '#c026d3', teal: '#0d9488', gray: '#8a8f98', brown: '#a16207', cyan: '#0891b2', violet: '#8b5cf6' };
const cache = new Map<string, string>();
const un = (s: string) => s.replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');

/** One formula. Colours are mapped to tones that stay readable on light and dark palettes. */
export function tex(src: string, display = false): string {
  const key = (display ? 'D' : 'I') + src; const hit = cache.get(key); if (hit) return hit;
  let s = un(src).replace(/\\bbox\[[^\]]*\]\s*/g, '\\htmlClass{ov-key}').replace(/\\color\{(\w+)\}/g, (m, c) => COLOURS[c] ? `\\color{${COLOURS[c]}}` : m);
  if (/\\begin\{([bpvBV]?matrix|array)\}(?:(?!\\end\{)[\s\S])*\\[dt]?frac/.test(s)) s = '\\def\\arraystretch{1.55}' + s; // rows with fractions need air
  let out: string;
  try { out = katex.renderToString(s, { displayMode: display, throwOnError: true, strict: false, trust: true, output: 'html' }); }
  catch (e) { if ((globalThis as any).__texErrors) (globalThis as any).__texErrors.push([src, String(e)]); out = katex.renderToString(s, { displayMode: display, throwOnError: false, strict: false, trust: true, output: 'html' }); }
  if (cache.size > 4000) cache.clear(); cache.set(key, out); return out;
}
/** Card HTML with \( … \) and \[ … \] inside. The HTML was cleaned to a short list of tags by tools/ovaltine/build.mjs. */
export function card(html: string): string {
  return html.replace(/\\\[([\s\S]*?)\\\]/g, (_, m) => `<div class="ov-disp">${tex(m, true)}</div>`).replace(/\\\(([\s\S]*?)\\\)/g, (_, m) => tex(m));
}
