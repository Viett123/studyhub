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
  { date: '2026-12-24', course: 'algebra', main: 'Linear systems, matrices, determinants', side: 'law: 10 article cards · ics: 15 MCQs', check: 'Sheets: Linear Systems, Matrices' },
  { date: '2026-12-25', course: 'algebra', main: 'Vector spaces, linear maps; logic L1–L8', side: 'law + ics cards', check: 'Sheets: Vector Spaces, Linear Maps, Logic' },
  { date: '2026-12-26', course: 'algebra', main: 'Proofs, quantifiers, relations', side: 'law + ics cards', check: 'Relations sheet' },
  { date: '2026-12-27', course: 'algebra', main: 'Number theory, groups; 2022 paper as mock; A4 sheet', side: 'law + ics cards', check: 'Mock ≥ 27/30' },
  { date: '2026-12-28', course: 'ics', exam: 'algebra', main: 'Afternoon: ICS foundations, algorithms, systems', side: 'law cards', check: 'ICS MCQ set 1' },
  { date: '2026-12-29', course: 'ics', main: 'Data representation, logic, AI, deep learning, IoT', side: 'law cards', check: 'Full 208-question bank pass' },
  { date: '2026-12-30', course: 'calc', exam: 'ics', main: 'Afternoon: sequences and series + past paper', side: 'law cards', check: 'Past paper 61CSE10202' },
  { date: '2026-12-31', course: 'calc', main: 'Functions, limits, continuity, derivatives D1–D4', side: 'law cards', check: 'Sheet chapters 2–3' },
  { date: '2027-01-01', course: 'calc', main: 'Taylor, approximation, applications A1–A6', side: 'law cards', check: 'Sheet chapter 4' },
  { date: '2027-01-02', course: 'calc', main: 'Integration I1–I6', side: 'law cards', check: 'Sheet chapter 5' },
  { date: '2027-01-03', course: 'calc', main: 'Applications of integrals, 90-min mock, formula sheet', side: 'law: chapters 1–2', check: 'Mock ≥ 90%' },
  { date: '2027-01-04', course: 'law', exam: 'calc', main: 'Afternoon: Law chapters 3–6, scenarios, assignment questions', check: '124-question Law bank' },
  { date: '2027-01-05', course: 'prog', exam: 'law', main: 'Morning: weak Law articles. Evening: Programming C1–C10' },
  { date: '2027-01-06', course: 'prog', main: 'Pointers, memory, structs, lists, preprocessor; 50-question timed mock', check: 'Mock ≥ 47/50' },
  { date: '2027-01-07', course: 'prog', exam: 'prog', main: 'Morning: Programming misses' },
];
export function isoToday() { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; }
export function todayPlan() { const t = isoToday(); return ROADMAP.find(d => d.date === t) || ROADMAP.find(d => d.date > t) || null; }
