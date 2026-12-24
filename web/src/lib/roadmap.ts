// Master roadmap from the approved curriculum (16 Dec 2026 – 7 Jan 2027)
export interface Day { date: string; main: string; course: string; side?: string; check?: string; exam?: string }
export const ROADMAP: Day[] = [
  { date: '2026-12-16', course: 'ca', main: 'MIPS registers, arithmetic, memory, branches (U1–U4)', check: 'MIPS1 sheet; MIPS_3 Q2–Q4' },
  { date: '2026-12-17', course: 'ca', main: 'Loops, arrays, procedures (U5–U6)', side: 'prog: 15 MCQs', check: 'MIPS_3 Q1, Q5, Q7' },
  { date: '2026-12-18', course: 'ca', main: 'Stack, recursion, encoding (U7–U9b)', side: 'prog: 15 MCQs', check: 'MIPS_3 Q6, Q8; advances Q1–Q4' },
  { date: '2026-12-19', course: 'ca', main: 'ISA and the single-cycle datapath (Lec 11–12)', side: 'prog: 15 MCQs', check: 'DataPath_1 table A–K' },
  { date: '2026-12-20', course: 'ca', main: 'Control unit, ALU control, performance (Lec 13, Topic 9)', side: 'prog: 15 MCQs', check: 'Performance1 Q1–5' },
  { date: '2026-12-21', course: 'ca', main: 'Pipelining; Part 1 review (Lec 2–7)', side: 'prog: 15 MCQs', check: 'Pipeline set; K-map set' },
  { date: '2026-12-22', course: 'ca', main: '120-min mock on paper, cheat sheet, redo misses', check: 'Mock ≥ 90%' },
  { date: '2026-12-23', course: 'algebra', exam: 'ca', main: 'Afternoon: Algebra cold diagnostic (2012 paper, 90 min)', check: 'Diagnostic decides the order' },
  { date: '2026-12-24', course: 'algebra', main: "Vectors, linear systems, matrices", side: "Intro CS F1, A1, A2 · Programming C1–C4, C17", check: 'Redo everything marked Wrong today' },
  { date: '2026-12-25', course: 'algebra', main: "Vector spaces, linear maps, logic, number theory Q1–Q11", side: "Intro CS S1–S3 · Law class exercises, activities 1–3", check: 'Redo everything marked Wrong today' },
  { date: '2026-12-26', course: 'algebra', main: "Relations, rest of number theory, practice test WS19/20 on the clock", side: "Intro CS D1–D2 · Programming C5–C6", check: 'Redo everything marked Wrong today' },
  { date: '2026-12-27', course: 'algebra', main: "Past papers WS20/21 and WS22/23 on the clock, cheat sheet", side: "Light: Intro CS M1–M2 · Law terms (activity 7)", check: 'Redo everything marked Wrong today' },
  { date: '2026-12-28', course: 'ics', exam: 'algebra', main: "After the exam: D3–D4, L1–L4", side: "Calculus L'Hôpital (A5) · Programming C7", check: 'Redo everything marked Wrong today' },
  { date: '2026-12-29', course: 'ics', main: "N1–N3, T1–T5, two final-format mocks, printed notes with an index", check: 'Redo everything marked Wrong today' },
  { date: '2026-12-30', course: 'calc', exam: 'ics', main: "After the exam: related rates, critical numbers, absolute extrema", side: "Law activities 4–6 and chapter 1 part III, A–F · Programming C8–C9", check: 'Redo everything marked Wrong today' },
  { date: '2026-12-31', course: 'calc', main: "Optimisation, Mean Value Theorem, Taylor and Maclaurin", side: "Law part III, G–I · Programming C10–C11", check: 'Redo everything marked Wrong today' },
  { date: '2027-01-01', course: 'calc', main: "Newton's method, Fundamental Theorem, integration techniques", side: "Law chapter 2 · Programming C12", check: 'Redo everything marked Wrong today' },
  { date: '2027-01-02', course: 'calc', main: "Areas, volumes, midpoint and trapezoid, improper integrals", side: "Law purpose limitation and right to be informed · Programming C13", check: 'Redo everything marked Wrong today' },
  { date: '2027-01-03', course: 'calc', main: "Two 90-min mocks, handwritten A4 sheet", side: "Law data subject rights and 40 class-quiz MCQs · Programming C14", check: 'Redo everything marked Wrong today' },
  { date: '2027-01-04', course: 'law', exam: 'calc', main: "After the exam: Article 9, privacy policies, two mocks, two written scenarios", side: "Programming C15", check: 'Redo everything marked Wrong today' },
  { date: '2027-01-05', course: 'prog', exam: 'law', main: "Morning: Law questions marked Wrong. Evening: C16 and 94 MCQs", check: 'Redo everything marked Wrong today' },
  { date: '2027-01-06', course: 'prog', main: "50-question mock on the clock, weak spots, printed notes with an index", check: 'Redo everything marked Wrong today' },
  { date: '2027-01-07', course: 'prog', exam: 'prog', main: "Morning: Programming questions marked Wrong" },
];
export function isoToday() { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; }
export function todayPlan() { const t = isoToday(); return ROADMAP.find(d => d.date === t) || ROADMAP.find(d => d.date > t) || null; }
