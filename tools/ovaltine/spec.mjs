// Reads a deck answer and decides how it can be checked. Anything unclear returns null: that card is self-graded.
import { tokens, parseTokens, ev, size, vars, decimals, same, clean } from '../../web/src/ovaltine/maths.ts';
import { readValue, splitTop, matrixCells, checkPart } from '../../web/src/ovaltine/check.ts';

export const unhtml = s => s.replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const strip = s => s.replace(/<[^>]+>/g, '');
export function segments(html) { // [{x:text}|{m:latex}]
  const out = []; let i = 0; const re = /\\\(([\s\S]*?)\\\)|\\\[([\s\S]*?)\\\]/g; let m;
  while ((m = re.exec(html))) { if (m.index > i) out.push({ x: strip(html.slice(i, m.index)) }); out.push({ m: m[1] ?? m[2] }); i = re.lastIndex; }
  if (i < html.length) out.push({ x: strip(html.slice(i)) }); return out.filter(s => s.m != null || s.x);
}
export const qMath = html => segments(html).filter(s => s.m).map(s => s.m);
/** {…} around the whole thing, left over from \bbox[..]{…} */
const unwrap = tex => tex.replace(/^\{([\s\S]*)\}$/, (a, b) => { let d = 0; for (let i = 0; i < b.length; i++) { const c = b[i]; if (c === '\\') { i++; continue; } if (c === '{') d++; if (c === '}') d--; if (d < 0) return a; } return b; });
/** splits a unit off the end: 5\%, 3\,\mathrm{m/s} */
function unit(tex) {
  let m = /^([\s\S]*?)\s*\\%$/.exec(tex); if (m) return [m[1], '%'];
  m = /^([\s\S]*?[\d})a-z])(?:\\[,;! ]|\s)*\\(?:mathrm|text|textrm)\{\s*((?:brightness |square |cubic )?(?:cm|m|km|ft|mg|h|in|L|mi|s|N|units|dollars|hours|miles)[^{}]*(?:\^\{?\d\}?[^{}]*)?)\}$/.exec(tex); if (m && !/\\(mathrm|text)\{[^}]*$/.test(m[1])) return [m[1], m[2].trim()];
  return [tex, ''];
}
const trim = s => s.replace(/(\\[,;!: ]\s*)+$/g, '').replace(/^(\\[,;!: ]|[\s~])+/g, '').replace(/^[\s~]+|[\s.,;~]+$/g, '').replace(/\\(?:quad|qquad)$/, '').trim();

/** split latex at top-level operator commands */
function splitTex(tex, ops) {
  const out = [{ s: '', op: null }]; let d = 0, env = 0, i = 0;
  while (i < tex.length) {
    const r = tex.slice(i); let m;
    if ((m = /^\\begin\{/.exec(r))) env++; else if ((m = /^\\end\{/.exec(r))) env--;
    if (d === 0 && env === 0) { const op = ops.find(o => r.startsWith(o) && !(/[a-z]$/.test(o) && /[a-zA-Z]/.test(r[o.length] || ''))); if (op) { out.push({ s: '', op }); i += op.length; continue; } }
    const c = tex[i];
    if (c === '\\') { const k = /^\\([a-zA-Z]+|.)/.exec(r); const w = k ? k[0] : c; if (w === '\\{' || w === '\\langle') d++; else if (w === '\\}' || w === '\\rangle') d--; out[out.length - 1].s += w; i += w.length; continue; }
    if ('([{'.includes(c)) d++; else if (')]}'.includes(c)) d--;
    out[out.length - 1].s += c; i++;
  }
  return out.map(o => ({ ...o, s: o.s.trim() }));
}
const FUNCY = /(^|[^a-zA-Z\\])(f|g|h|F|G|H|T|P|Q|S|p|q|r|s|u|v|w|y|A|R|L|N|M|V|C|E)\s*(\\left)?\(/;
/** a single value: returns a spec or null */
export function valueSpec(tex, ctx = {}) {
  tex = unwrap(trim(clean(tex))); if (!tex) return null;
  if (/\\(ldots|cdots|dots|vdots|sum|int|lim|prod|forall|exists|mid|equiv|sim|to|implies|iff|Rightarrow|text|textrm|mathbb\{?[ZQNC]|pmod|bmod|neg|vee|wedge|circ(?!\s*\})|checkmark|sigma|phi|langle|not|overline|bar|in(?![a-z])|subset|subseteq|perp|oplus|cong)\b/.test(tex) && !/^\d+(\.\d+)?\s*\^\{?\\circ/.test(tex)) return null;
  if (ctx.basis && /^(\\left)?\\\{[\s\S]*\\begin/.test(tex)) { // {column, column}
    const cols = [...tex.matchAll(/\\begin\{[bp]matrix\}[\s\S]*?\\end\{[bp]matrix\}/g)].map(m => matrixCells(m[0])); if (cols.every(c => c && c[0].length === 1)) return span(cols.map(c => c.map(r => r[0])), ctx); return null; }
  const mc = matrixCells(tex);
  if (mc) { if (mc.length * mc[0].length > 25) return null; try { for (const r of mc) for (const c of r) { const n = parseTokens(tokens(c)); if (FUNCY.test(c)) return null; if (!vars(n).size && Number.isNaN(ev(n))) return null; } } catch { return null; } return { t: 'mat', v: mc }; }
  if (/\\begin/.test(tex)) { // scalar * matrix
    const k = /^([\s\S]+?)(\\begin\{[bp]matrix\}[\s\S]*\\end\{[bp]matrix\})$/.exec(tex); const c = k && matrixCells(k[2]);
    if (c) { try { const n = parseTokens(tokens(k[1].replace(/\\cdot\s*$/, ''))); void n; const f = trim(k[1].replace(/\\cdot\s*$/, '')); const v = c.map(r => r.map(x => x === '0' ? '0' : f === '-' ? `-(${x})` : `${f}\\cdot(${x})`)); return valueSpecMat(v); } catch { return null; } }
    return null;
  }
  if (FUNCY.test(tex) && !/^[-+]?\s*\(/.test(tex)) return null;
  let v; try { v = readValue(tokens(tex)); } catch { return null; }
  const spec = v.t === 'x' ? { t: 'x', v: tex } : v.t === 'raw' ? { t: 'set', v: `\\{${tex}\\}`, raw: 1 } : v.t === 'tup' ? { t: 'tup', v: tex } : v.t === 'set' ? { t: 'set', v: tex } : v.t === 'ivl' ? { t: 'ivl', v: tex } : v.t === 'list' ? { t: ctx.ordered ? 'tup' : 'set', v: ctx.ordered ? `(${tex})` : `\\{${tex}\\}`, list: 1 } : null;
  if (!spec) return null;
  if (v.t === 'x') { const n = v.n; if (!vars(n).size && Number.isNaN(ev(n))) return null; if (size(n) > 60) return null; }
  // an answer must accept itself
  if (spec.raw) return null;
  if (ctx.basis && v.t === 'set' && v.v.length && v.v.every(x => x.t === 'tup' && x.v.every(y => y.t === 'x' && !vars(y.n).size))) { const inner = /^(?:\\left)?\\\{([\s\S]*?)(?:\\right)?\\\}$/.exec(tex); const it = splitTex(inner[1], [',']).map(x => trim(x.s).replace(/^(\\left)?\(|(\\right)?\)$/g, '')).filter(Boolean).map(x => splitTex(x, [',']).map(y => trim(y.s))); return span(it, ctx); }
  if (v.t === 'tup' && ctx.ivl && v.v.length === 2 && v.o === '(' && v.c === ')') return { t: 'ivl', v: tex };
  if (!checkPart(spec, spec.v).ok) return null;
  return spec;
}
function span(v, ctx) { const s = { t: 'span', v }; if (ctx.basis === 'gen') s.gen = 1; return checkPart(s, '\\{' + v.map(r => '(' + r.join(',') + ')').join(',') + '\\}').ok ? s : null; }
function valueSpecMat(v) { try { for (const r of v) for (const c of r) parseTokens(tokens(c)); return { t: 'mat', v }; } catch { return null; } }

/** "label = exact ≈ rounded" -> {l, s, warn} */
export function mathSpec(tex, ctx = {}) {
  tex = trim(unwrap(trim(clean(tex)))); if (!tex) return null; let r = ''; [tex, r] = unit(tex); tex = trim(tex);
  { const a = /^(-?[\d.]+)\s*\^\{?\\circ\}?$/.exec(tex.replace(/^[^=]*?(=|\\approx)/, '').trim()); if (a) { const l = /^([\s\S]*?)(=|\\approx)/.exec(tex); const s = { t: 'x', v: a[1], deg: 1 }; return l ? { l: tidy(l[1] + ' ' + l[2]), s, r: '°' } : { s, r: '°' }; } }
  const bits = splitTex(tex, ['=', '\\approx', '\\colon=']);
  if (/\\(le|ge|leq|geq|neq|ne|lt|gt)\b|[<>]/.test(tex) && !/\\begin/.test(tex)) return null;
  if (bits.length === 1) { const s = valueSpec(tex, ctx); return s && { s, r }; }
  let k = bits.length - 1; while (k > 0 && bits[k].op === '\\approx' && k > 1 && valueSpec(bits[k - 1].s, ctx)) k--;
  const last = valueSpec(bits[k].s, ctx); if (!last) return null;
  let warn;
  // every readable step of the chain must agree with the final value
  for (let i = 1; i < bits.length; i++) if (i !== k) { const s = valueSpec(bits[i].s, ctx); if (s && s.t === last.t) { const r = checkPart(last, s.t === 'mat' ? s.v : s.v); if (!r.ok && !r.need) warn = `${bits[i].s} vs ${bits[k].s}`; if (s.t === 'x' && last.t === 'x') { const a = size(parseTokens(tokens(s.v))), b = size(parseTokens(tokens(last.v))); if (b > a + 2 && bits[i].op !== '\\approx') return { reject: 'last is longer', warn }; } } }
  // the label must be a name, not a second value
  const lab = bits[0].s; const ls = lab === 'e' ? null : valueSpec(lab, ctx); let l = lab;
  if (ls && ls.t === 'x') { const n = parseTokens(tokens(lab)); if (!vars(n).size) { if (bits[1].op === '\\approx' || size(n) < 2 || (last.t === 'x' && !/\^\{?-1|div/.test(lab) && !/\\(gcd|det|dbinom)|mod/.test(lab))) return { s: ls, r, warn }; } }
  if (/^\s*$/.test(lab)) return null;
  return { l: tidy(l + (bits[k].op === '\\approx' ? ' \\approx' : ' =')), s: last, r, warn };
}
const tidy = l => l.replace(/^(\\[,;:! ]|\s)+/, '');

const YN = [[/^(odd|even|neither)\b/i, ['Even', 'Odd', 'Neither']], [/^(prime|composite)\b/i, ['Prime', 'Composite']], [/^the (argument|inference) is (not )?(in)?valid/i, ['Valid', 'Not valid']], [/^(yes|no)\b/i, ['Yes', 'No']], [/^(true|false)\b/i, ['True', 'False']], [/^(absolutely|conditionally)\s+conver|^(converges|convergent)\s+(absolutely|conditionally)/i, 'abs'], [/^(converge[sd]?|diverge[sd]?|convergent|divergent)\b/i, ['Converges', 'Diverges']]];
const CONNECT = /^[\s.,;:]*(and|or|with|at|,|;|\(|\)|on|in|for|is|are)?[\s.,;:()]*$/i;
const BADWORD = /\b(because|since|if|when|where|not|iff|for all|every|any|therefore|so|hence|exactly|provided|all|no|only|does|do|e\.g|example|such|same|each|both|either|but|by|then|let|up to|general|cannot|undefined|none)\b/i;

export function cardSpec(ansHtml, qHtml) {
  const A = unhtml(ansHtml).trim(), q = unhtml(strip(qHtml)); const ql = q.toLowerCase(); const segs = segments(A); const lead = (segs[0]?.x ?? (/\\text\{\s*(Yes|No|True|False)/.exec(segs[0]?.m || '')?.[1] ?? '')).trim();
  const isLim = /\\lim|limit/.test(ql), indef = /\\int(?!\s*(_|\\limits))|antiderivative|indefinite integral/.test(q);
  const fin = p => { for (const x of p) { if (x.s.list) delete x.s.list; if (x.s.t === 'x') { if (indef && /(^|[^a-zA-Z\\])[CK]\b/.test(x.s.v) && vars(parseTokens(tokens(x.s.v))).has('C')) x.s.anti = 1; } if (dne && p.length === 1) { x.u = dne; if (x.s.t === 'mat') x.free = 1; } } return p; };
  if (/\b(sketch|draw|prove|show that|explain|verify that|justify|derive|give (an )?examples?|describe|state the|interpret|in the form)\b/.test(ql) && !/^(yes|no|true|false)\b/i.test(lead)) return { why: 'open question' };
  const dne = isLim && !/\\int|tangent|derivative|continu|slope|sequence|\\{?a_n/.test(ql) ? 'Does not exist' : /if (it )?(exists|possible)/.test(ql) ? 'Undefined' : '';
  if (dne === 'Undefined' && /^undefined/i.test(lead)) return { p: [{ s: { t: 'none' }, u: dne, ...(/size/.test(ql) ? { k: 'dim' } : { free: 1 }) }] };
  // DNE
  if (/^(the limit )?(does not exist|dne)\b/i.test(lead)) return isLim ? { p: [{ s: { t: 'none' }, u: 'Does not exist' }] } : { why: 'dne' };
  for (const [re, o0] of YN) {
    if (!re.test(lead)) continue;
    let o = o0, v; const w = lead.toLowerCase();
    if (o0 === 'abs') { o = ['Converges absolutely', 'Converges conditionally', 'Diverges']; v = /absolutely/.test(w) && !/not absolutely/.test(w) ? 0 : 1; }
    else if (o[0] === 'Converges' && /absolute|conditional/.test(ql)) { o = ['Converges absolutely', 'Converges conditionally', 'Diverges']; if (/^div/.test(w)) v = 2; else return { why: 'convergence type unclear' }; }
    else v = o.findIndex(x => w.startsWith(x.toLowerCase().slice(0, 4).replace(/s$/, ''))); if (o[0] === 'Yes') v = w.startsWith('yes') ? 0 : 1; if (o[0] === 'Valid') v = /not valid|invalid/.test(w) ? 1 : 0;
    const pick = { t: 'pick', o, v };
    const asks = o[0] === 'Converges' && /\b(find (its|the) (sum|limit|value)|find the|what is its|evaluate|if so|if it converges|if (it is )?convergent|what does it|to what)/.test(ql);
    if (asks) { pick.ask = /sum/.test(ql) ? 'Sum' : /limit|sequence/.test(ql) ? 'Limit' : 'Value'; if (v === 0) { const ms = segs.filter(s => s.m).map(s => mathSpec(s.m)).filter(x => x && x.s && x.s.t === 'x'); if (!ms.length) return { why: 'no value after converges' }; pick.then = ms[0].s; } }
    return { p: [{ s: pick }] };
  }
  // drop bracketed remarks at the end: "(at x = 1/2)", "(for h ≠ 0)"
  let S = segs.slice();
  const cut = S.findIndex((s, i) => i > 0 && s.x && /^\s*[.,;]?\s*\((?![^)]*\)\s*,?\s*(and|;))/.test(s.x)); if (cut > 0 && !S.slice(cut + 1).some(s => s.x && /\)\s*(and|,|;)\s*\S/.test(s.x))) { S = S.slice(0, cut); }
  const dot = S.findIndex((s, i) => i > 0 && s.x && /^\s*\.\s+[A-Z]/.test(s.x)); if (dot > 0) S = S.slice(0, dot);
  // "for x > 0", "in Z_11", "m/s", "that is …": stop there
  const tail = S.findIndex((s, i) => i > 0 && s.x && S.slice(0, i).some(z => z.m) && /^[\s.,;]*(\(?(for|when|where|only|on|in|away|with x|equivalently|or equivalently|that is|i\.e|giving|assuming|as|is a|using|or with|or, scaled)\b|°|cm\b|mm\b|ft\b|m\b|km\b|miles|dollars|hours|liters|magnitudes|mL|units|N\b|MW)/i.test(s.x) && !/domain/i.test(s.x)); let tailUnit = '';
  if (tail > 0) { const u = /^\s*(cm|mm|ft|m|km|miles|dollars|hours|mL|units|°)\b/.exec(S[tail].x); tailUnit = u ? u[1] : ''; const sq = tailUnit && /^\^\{?(\d)\}?$/.exec((S[tail + 1]?.m || '').trim()); if (sq) tailUnit += sq[1] === '2' ? '²' : '³'; S = S.slice(0, tail); }
  // "A basis of Null(A) is {…}": a name before "is" is a label
  for (let i = 0; i < S.length - 1; i++) if (S[i].m && S[i + 1].x && /^\s*(is|are|consists of)\b/.test(S[i + 1].x) && !/=/.test(S[i].m)) { S[i] = { x: '' }; S[i + 1] = { x: '' }; if (i && S[i - 1].x) S[i - 1] = { x: S[i - 1].x.replace(/\s+(of|to|for)\s*$/, '') }; }
  S = S.filter(s => s.m || s.x.trim());
  const more = segs.length - S.length > 0 && segs.slice(segs.indexOf(S[S.length - 1]) + 1).some(s => s.m && /=|\\begin|\\\{/.test(s.m)) ? 1 : 0;
  const maths = S.filter(s => s.m); if (!maths.length) return { why: 'words only' };
  const words = S.filter(s => s.x).map(s => s.x).join(' '); if (BADWORD.test(words)) return { why: 'worded' };
  if ((words.match(/[A-Za-z]{2,}/g) || []).length > 5 + 4 * maths.length) return { why: 'too many words' };
  const parts = []; let pre = '', warn; const ordered = /\b(first|terms|sequence|list the)\b/.test(ql);
  const ctx = { ordered, basis: /spanning set/.test(ql) ? 'gen' : /\bbas[ie]s\b/.test(ql) && !/standard bas|matrix representation/.test(ql) ? 1 : 0, ivl: /domain|interval|increasing|decreasing|concave|range of/.test(ql) };
  for (const s of S) {
    if (s.x != null) { pre += s.x; continue; }
    // one math block can hold several "a = 1, b = 2"
    const chunks = splitTex(trim(clean(s.m)), [',\\ ', ',\\;', ',\\quad', ',\\qquad', '\\quad', '\\qquad']).map(c => c.s).filter(Boolean);
    const list = chunks.length > 1 && chunks.every(c => /=|\\approx/.test(c)) ? chunks : (() => { const c = splitTex(trim(clean(s.m)), [',']).map(c => c.s); return c.length > 1 && c.every(x => /=|\\approx/.test(x)) ? c : [s.m]; })();
    for (const c of list) {
      const r = mathSpec(c, /point/i.test(pre) ? { ...ctx, ivl: 0 } : ctx); if (!r || r.reject) { const lone = /^\s*[A-Za-z](_\{?\w+\}?|\(\w\))?\s*$/.test(c); return { why: 'maths not readable: ' + (r?.reject || '') + (lone ? ' (name)' : ''), warn: r?.warn }; }
      if (r.warn) warn = r.warn; parts.push({ pre: pre.trim(), l: r.l, s: r.s, r: r.r }); pre = '';
    }
  }
  // (0,1) and (2,5) after one label: one union; points: one set
  for (let i = 1; i < parts.length; i++) if (!parts[i].l && /^(,|;|and|, and)?$/i.test(parts[i].pre) && parts[i].s.t === parts[i - 1].s.t) {
    if (parts[i].s.t === 'ivl') { parts[i - 1].s = { t: 'ivl', v: parts[i - 1].s.v + '\\cup ' + parts[i].s.v }; parts.splice(i--, 1); }
    else if (parts[i].s.t === 'tup') { const a = parts[i - 1]; a.s = { t: 'set', v: `\\{${a.s.v}, ${parts[i].s.v}\\}` }; parts.splice(i--, 1); }
    else if (parts[i].s.t === 'set' && a2(parts[i - 1])) { parts.splice(i--, 1); }
  }
  // same label repeated: x = 1 or x = 3 -> a set
  if (parts.length > 1 && parts.every(p => p.s.t === 'x') && parts.slice(1).every(p => p.l === parts[0].l && /^(,|;|and|or|, and|, or)?$/i.test(p.pre))) return { p: fin([{ l: clean1(parts[0].l), s: { t: 'set', v: `\\{${parts.map(p => p.s.v).join(', ')}\\}` } }]), warn, more };
  if (parts.length > 6) return { why: 'too many parts' };
  if (parts.length > 1 && parts.some(p => p.s.list)) return { why: 'list in parts' };
  return { p: fin(parts.map(p => { const o = { s: p.s }; const t = p.pre.replace(/^[\s.,;)]+|[(]$/g, '').trim(); if (t && !/^(and|or)$/i.test(t)) o.x = t; if (p.l) o.l = p.l; if (p.r) o.r = p.r; else if (tailUnit && p === parts[parts.length - 1]) o.r = tailUnit; return o; })), warn, more };
}
const clean1 = l => l;
const a2 = () => false;
