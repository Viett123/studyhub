export type Item = any; // legacy body block (string | {h}|{table}|viz ...)
/** A tutor-style walkthrough: words first, one operation per step, then a check and the usual trap. */
export interface Walk { terms?: [string, string][]; steps: { t: string; b: string | Item | (string | Item)[] }[]; check?: string; trap?: string; }
export interface Exercise { q: string; pre?: Item; hint?: string | string[]; a: string[] | string; key?: (string | Item)[]; walk?: Walk; src?: string; board?: boolean; p?: import('../answer/kinds').Part[]; /** p: answer boxes, pn: what to compare by hand. Written by tools/answers/build.mjs */ pn?: string; }
/** A micro-lecture (about 2 minutes, one idea) and what to keep from it. */
export interface Micro { id: string; src: string; title: string; part?: string; sec?: number; understand?: string; remember?: string[]; trap?: string; check?: [string, string];
  ch?: [number, string][]; /** where each part starts (seconds, title) */ ask?: { t: number; q: string; o: string[]; why: string }[]; /** the video stops at t and asks; o[0] is right */ }
export interface Topic {
  id: string; part: string; title: string; nutshell?: string;
  explain?: Item[]; example?: Item[]; exercises?: Exercise[]; tools?: string[]; real?: string | Item[]; visual?: Item[];
  // authored extras (content/extra/<course>.json)
  tutorial?: boolean;
  written?: { q: any; points: number; model: any[]; marks: string[] }[];
  reel?: string; // short narrated video (content/media/reels/<course>-<id>.mp4)
  videos?: Micro[]; // several short videos, one idea each; written by tools/reels/register.py
  after?: string; beforePart?: string;
  objectives?: string[]; mistakes?: string[]; cards?: ([string, string] | [string, string, string])[]; pairs?: [string, string][]; summary?: string[];
}
/** options[0] is the correct answer. whyNot[i] says why options[i] is wrong (whyNot[0] is null). */
export interface Mcq { id: string; topic: string; q: string; options: string[]; why?: string; code?: string; key?: (string | Item)[]; whyNot?: (string | null)[]; src?: string; verified?: boolean; hint?: string[]; walk?: Walk; }
export interface Mock { id: string; title: string; minutes: number; source?: string; final?: boolean; format?: string; questions: { topic: string; points: number; q: string | Item[]; a: string[] | string; key?: (string | Item)[]; part?: string; options?: string[]; correct?: number }[] }
export interface Course {
  id: string; name: string; short: string; mono: string; hue: string; exam: string; time: string; len: number; sub?: string; method?: string;
  intro?: string; examNote?: string; review?: { src: string; title: string; note?: string; chapters: [number, string][] }; examInfo?: string; examTopics?: Record<string, string>; parts: string[]; prereq: Record<string, string[]>; mocks: Mock[]; tools: { id: string; name: string }[];
  toolLinks: Record<string, [string, string]>; topics: Topic[]; mcq: Mcq[]; formats?: Format[];
}
/** The answer format for one exercise type (content/extra/<course>.json, "formats"). s: [step name, what to write with ___ for gaps, the same step filled in]. */
export interface Format { id: string; n: string; p: string; t: string[]; x?: string; see: string; rec: (string | Item)[]; q: string; s: [string, string, string | (string | Item)[]][]; chk?: string; note?: string }
export interface CourseMeta { id: string; name: string; short: string; mono: string; hue: string; exam: string; time: string; len: number; topics: number; mcq: number; }

export interface CardState { box: number; due: number; reps: number; lapses: number; last: number; o?: 'clean' | 'helped' | 'missed'; w?: 1; r?: number }
export interface TopicState { opened?: number; seen?: Record<string, 1>; ex?: Record<string, number>; exAt?: number; matchBest?: number; helped?: Record<string, 1>; /** solved, but with hints or the walkthrough open */ classAt?: number; /** class finished */ }
/** c: 0 guess, 1 think so, 2 sure */
export interface Conf { at: number; course: string; topic: string; id: string; q: string; a: string; c: 0 | 1 | 2; ok: 0 | 1 }
export interface AppState {
  v: 1;
  topics: Record<string, TopicState>;      // key course:topic
  cards: Record<string, CardState>;        // key card id
  mcq: Record<string, { n: number; ok: number; last: number; wrong?: number }>; // key course:mcqid
  mocks: { course: string; id: string; score: number; max: number; at: number }[];
  log: { at: number; course: string; kind: string; topic?: string; ok?: number }[];
  last?: { course: string; topic: string };
  mistakes: { at: number; course: string; topic: string; text: string }[];
  focus?: { at: number; min: number; course?: string; label?: string }[];
  notes?: Record<string, { text: string; done?: boolean }[]>;
  ov?: Record<string, CardState>;          // Ovaltine: key question id
  arena?: Record<string, import('../ovaltine/arena').ArenaSave>; // Ovaltine Arena: where the run stands, key course
  climb?: Record<string, Record<string, import('../ovaltine/climb').ClimbSave>>; // Ovaltine Climb: how far, key course, then topic
  ovBest?: Record<string, number>;         // Ovaltine: best sprint, key course
  ovFlags?: { id: string; course: string; given: string; at: number }[]; // Ovaltine: "My answer is right"
  watched?: Record<string, number>; // videos watched to the end: key course:video id
  conf?: Conf[]; // how sure you said you were, and whether you were right
  past?: Record<string, boolean>; // set by hand: true = in Past subjects, false = kept with the current courses
}
