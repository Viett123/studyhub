// Marks the basics of every topic (b: 1): the shortest, one-idea questions. Arena asks these more often.
//   node tools/ovaltine/basics.mjs [--list]        Run it last: build.mjs, topics.mjs, more.mjs, basics.mjs.
import { readFileSync, writeFileSync } from 'node:fs';
const DIR = new URL('../../content/ovaltine/', import.meta.url), text = h => h.replace(/<[^>]+>/g, ' ').replace(/&[a-z]+;/g, ' ').replace(/\s+/g, ' ').trim();
const PROOF = /\b(prove|proof|show that|explain why|disprove|justify|derive|verify that|give an example|sketch|draw|translate|describe)\b/i;
/** Lower = simpler: short question, short solution, one topic, few boxes, no proof. The lecturer's own slide examples get a small bonus. */
const score = q => Math.min(q.e.reduce((n, x) => n + text(x).length, 0), 2400) / 12 + q.e.length * 7 + text(q.q).length / 14 + 45 * (q.g.length - 1) + (q.p ? 8 * Math.max(0, q.p.length - 2) : 70) + (q.m ? 25 : 0) + (PROOF.test(text(q.q)) ? 80 : 0) - (q.s === 'Slides' ? 8 : 0);
// chosen by hand where the shortest question isn't the best start
const HAND = {
  algebra: { 'Truth Tables': 'lg-02 lg-04', 'Conditional Statements': 'lg-02 lg-04 lg-07', 'Solving Linear Congruences': 'nt-15c nt-17b nt-17a', 'The Euclidean Algorithm': 'nt-07b nt-07a nt-09b nt-10a', 'The Division Algorithm': 'nt-10a',
    'Introduction to the Inverse of a Matrix': 'la-20b mat-26b2 mat-26b3', 'Finding Determinants Using Row and Column Operations': 'mat-18b mat-18d', 'Elementary Row Operations': 'la-05d la-03c', 'The Null Space of a Matrix': 'la-70a la-41b vs-03',
    'The Rank of a Matrix': 'vs-13d1 la-60b la-45a', 'The Image and Rank of a Linear Transformation': 'la-65d la-65a lm-04b', 'The Column Space of a Matrix': 'la-44a la-44b la-73a' },
  calc: { 'Combining and composing functions': 'c2b-h1.3-42 c2b-h1.3-36a c2b-h1.3-44 c2b-h1.3-35c', 'Function values and formulas': 'c2b-h1.1-03b c2b-h1.1-04c c2b-h1.1-36 c2b-h1.1-03e', 'Related rates': 'c4-h2.8-09a c4-h2.8-07 c4-h2.8-05', 'Even and odd functions': 'c2b-h1.1-82 c2b-h1.1-83' },
};
const START = { algebra: [[/^Solving 3x3 Systems of Equations Using Gauss/, 'mat-29 la-05a la-05b'], [/^Gaussian Elimination For NxM/, 'la-04b mat-22'], [/^Finding the Inverse of an NxN/, 'mat-25a mat-25b']], calc: [] };
for (const course of ['algebra', 'calc']) {
  const f = new URL(course + '.json', DIR), raw = readFileSync(f, 'utf8'), d = JSON.parse(raw), Q = d.q.filter(q => !q.d && !d.chapters[q.c].exam), by = new Map(Q.map(q => [q.id, q])), used = new Set(); let n = 0;
  for (const q of d.q) delete q.b;
  d.tp.forEach((t, i) => {
    const own = Q.filter(q => q.g?.[0] === i), l = own.length ? own : Q.filter(q => q.g?.includes(i)), h = HAND[course][t.n] || START[course].find(([r]) => r.test(t.n))?.[1]; if (HAND[course][t.n]) used.add(t.n);
    const pick = h ? h.split(' ').map(id => { const q = by.get(id); if (!q) throw new Error('no question ' + id); return q; }) : l.sort((a, b) => score(a) - score(b)).slice(0, l.length < 4 ? 1 : l.length < 8 ? 2 : l.length < 16 ? 3 : 4);
    for (const q of pick) if (!q.b) { q.b = 1; n++; }
    if (process.argv[2] === '--list') console.log(`${t.n} (${l.length}): ${pick.map(q => q.id).join(', ')}`);
  });
  const lost = Object.keys(HAND[course]).filter(k => !used.has(k)); if (lost.length) throw new Error('unknown topic: ' + lost.join('; '));
  writeFileSync(f, JSON.stringify(d) + (raw.endsWith('\n') ? '\n' : '')); console.log(course + ':', n, 'basics of', Q.length, 'questions,', d.tp.length, 'topics');
}
