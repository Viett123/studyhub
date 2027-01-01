import { sayOptions } from './play.ts';
import { COURSES, type CourseId, type Deck, type Q } from './data.ts';

const un = (s: string) => s.replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&ldquo;|&rdquo;/g, '"').replace(/&#36;/g, '$').replace(/&amp;/g, '&');
const maths = (m: string) => m.replace(/\\bbox\[[^\]]*\]\s*/g, '').replace(/\\color\{\w+\}/g, '').trim();
/** Card HTML as plain text with $…$ maths, which every AI chat understands. */
export function toText(html: string): string {
  let s = html.replace(/\\\[([\s\S]*?)\\\]/g, (_, m) => `\n$$${maths(m).replace(/\$/g, '')}$$\n`.replace(/\$\$/g, '@@')).replace(/\\\(([\s\S]*?)\\\)/g, (_, m) => '@' + maths(m) + '@').replace(/@@/g, '$$$$').replace(/@/g, '$$');
  s = s.replace(/<img[^>]*>/g, '\n[picture: see the attached screenshot]\n').replace(/<li>/g, '\n- ').replace(/<\/t[dh]>\s*<t[dh][^>]*>/g, ' | ').replace(/<\/tr>/g, '\n').replace(/<\/(p|ul|ol|table|pre)>|<br>/g, '\n').replace(/<\/?(b|strong)>/g, '**').replace(/<[^>]+>/g, '');
  return un(s).replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
}

/** Everything a tutor needs, ready to paste. The solution is only included once the learner has seen it. */
export function forAI(d: Deck, q: Q, course: CourseId, o: { given: string; solved: boolean; feedback?: string }): string {
  const skills = (q.k || []).map(i => d.skills[i]).join('; ');
  const out = ['/tutor', '', o.solved
    ? 'Help me understand this question. Start by asking which step is unclear, then explain one step at a time in simple words and check that I follow. Finish with one similar question for me to try.'
    : 'Help me solve this question myself. Do not give me the answer. Give one small hint at a time and wait for my reply.',
    '(If you have no /tutor skill, act as a patient tutor and follow the line above.)', '',
    `Course: ${COURSES[course].name}, chapter "${d.chapters[q.c].name}"${q.s && q.s !== 'Slides' ? ` (${q.s})` : ''}`];
  if (skills) out.push('Topic: ' + skills);
  out.push('', '## Question', toText(q.q), ...(q.p || []).map(p => sayOptions(p.s)).filter(Boolean), ...(q.w ? ['(written question)'] : []));
  if (q.law && d.laws) out.push('', '## The law', ...q.law.map(k => `${d.laws![k][0]}, ${d.laws![k][1]}: ${toText(d.laws![k][2])}`));
  if (o.given) out.push('', '## My answer', o.given); if (o.feedback) out.push('', 'Feedback I got: ' + o.feedback);
  if (o.solved) { out.push('', '## Correct answer', toText(q.a)); if (q.e.length) out.push('', '## Worked solution from my course', q.e.map(toText).join('\n\n')); }
  return out.join('\n');
}
export async function copy(text: string): Promise<boolean> {
  try { await navigator.clipboard.writeText(text); return true; } catch {
    const t = document.createElement('textarea'); t.value = text; t.style.cssText = 'position:fixed;opacity:0'; document.body.append(t); t.select(); let ok = false; try { ok = document.execCommand('copy'); } catch { } t.remove(); return ok;
  }
}
