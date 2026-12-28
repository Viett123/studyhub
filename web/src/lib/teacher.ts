import type { Exercise } from './types';
import { bodyText, plain } from './learn';

const NAMES: Record<string, string> = { ca: 'Computer Architecture', algebra: 'Algebra', ics: 'Introduction to Computer Science', calc: 'Calculus', law: 'Law and Data Protection', prog: 'Programming 1' };
const txt = (x: any): string => typeof x === 'string' ? plain(x) : bodyText([x]);
/** Everything Claude needs to teach this one question. The solution goes along only once you have opened it. */
export function forTeacher(o: { course: string; topic: string; ex: Exercise; attempt?: string; hints?: number; stuck?: number | null; seen?: boolean }): string {
  const { ex } = o, ans = (Array.isArray(ex.a) ? ex.a : [ex.a]) as any[];
  const out = ['Use my study-teacher skill.', '', o.seen
    ? 'I have seen the solution but I want to really understand it. Explain the words first, then one step at a time. Finish with one similar question for me.'
    : "Help me solve this myself. Don't give me the answer. Tell me one new, useful thing at a time and wait for my reply.",
    '', `Course: ${NAMES[o.course] || o.course}, lesson ${o.topic} in my Study Hub`, '', '## Question', plain(ex.q)];
  if (ex.pre) out.push(txt(ex.pre));
  if (o.attempt?.trim()) out.push('', '## My work so far', o.attempt.trim());
  const hl = ex.hint ? (Array.isArray(ex.hint) ? ex.hint : [ex.hint]) : [];
  if (o.hints) out.push('', '## Hints I already used (do not repeat them)', ...hl.slice(0, o.hints).map(h => '- ' + plain(h)));
  if (o.stuck != null && ans[o.stuck]) out.push('', `## Where I went wrong`, `Step ${o.stuck + 1}: ${txt(ans[o.stuck])}`);
  if (o.seen) out.push('', "## My course's solution", ...ans.map((a, i) => `${i + 1}. ${txt(a)}`));
  return out.join('\n');
}
