import { useEffect, useState } from 'react';
import type { Micro, Topic } from '../lib/types';
import { loadCourse } from '../lib/store';
import type { CourseId, Deck, Q } from './data.ts';

/** Which 2-minute video explains which topic. Topics without a fitting video are left out on purpose. */
const VIDEO: Record<string, string> = {
  'The Addition Property of Modular Arithmetic': 'T1', 'Modular Residues': 'T1', 'The Multiplication Properties of Modular Arithmetic': 'T3c', 'Multiplicative Inverses Modulo N': 'T3a', 'Solving Linear Congruences': 'T3a', 'The Euclidean Algorithm': 'T2a', 'The Division Algorithm': 'T1', 'The Extended Euclidean Algorithm': 'T2b', 'Modular Congruence': 'T1',
  'Converse, Inverse, and Contrapositive': 'L3', 'Truth Tables': 'L4', 'Logical Equivalence with Conditional Statements': 'L6', 'The "Not" Connective': 'L2', "De Morgan's Laws for Logic": 'L6', 'Conditional Statements': 'L3', 'The "And" and "Or" Connectives': 'L2', 'Biconditional Statements': 'L3', 'Tautologies and Contradictions': 'L8', 'Formal and Informal Language': 'L1', 'Negating Quantified Statements': 'L11',
  'Subsets': 'R1', 'Special Sets': 'R1', 'The Cartesian Product': 'R5', 'Visualizing Cartesian Products': 'R5', 'The Union of Sets': 'R3', 'The Intersection of Sets': 'R3', 'Set Complements': 'R2',
  'Introduction to the Inverse of a Matrix': 'X2', 'Calculating the Inverse of a 3x3 Matrix Using the Cofactor Method': 'X2', 'Solving Systems of Equations Using Inverse Matrices': 'X2', 'Inverses of 2x2 Matrices': 'X2', 'Finding the Inverse of an NxN Square Matrix Using Row Operations': 'X2', 'Finding the Inverse of a 3x3 Matrix Using Row Operations': 'X2',
  'Conformability for Matrix Multiplication': 'X1', 'Multiplying Matrices': 'X1', 'Multiplying a Matrix by a Column Vector': 'X1', 'Properties of Matrix Multiplication': 'X1',
  'Basic Properties of Determinants': 'D1b', 'Further Properties of Determinants': 'D1b', 'Finding Determinants Using Row and Column Operations': 'D1b', 'Row and Column Operations on Determinants': 'D1b', 'Conditions When a Determinant Equals Zero': 'D1b', 'The Determinant of a 2x2 Matrix': 'D1a', 'The Geometric Interpretation of the 2x2 Determinant': 'D1a', 'The Determinant of a 3x3 Matrix': 'D1a', 'Finding Determinants Using Laplace Expansions': 'D1a', "Cramer's Rule for 2x2 Systems of Linear Equations": 'D2', 'Cramer’s Rule for 3x3 Systems': 'D2',
  'Systems of Equations as Augmented Matrices': 'S2a', 'Solving 3x3 Systems of Equations Using Gaussian Elimination': 'S2a', 'Solving 2x2 Systems of Equations Using Gaussian Elimination': 'S2a', 'Reduced Row Echelon Form': 'S2a', 'Row Echelon Form': 'S2a', 'Elementary Row Operations': 'S2a', 'Solving Systems of Equations Using Back Substitution': 'S2a', 'Gaussian Elimination For NxM Systems of Equations': 'S2b', 'Solving 3x3 Singular Systems of Equations Using Gaussian Elimination': 'S2b', 'Solving 2x2 Singular Systems of Equations Using Gaussian Elimination': 'S1',
  'The Null Space of a Matrix': 'S3', 'Finding a Basis of the Null Space of a Matrix': 'S3', 'The Dimension of the Null Space of a Matrix': 'S3',
  'Subspaces of N-Dimensional Space': 'W1', 'Subspaces of N-Dimensional Space: Geometric Interpretation': 'W1', 'Introduction to Abstract Vector Spaces': 'W1', 'Defining Abstract Vector Spaces': 'W1', 'Subspaces of Abstract Vector Spaces': 'W1', 'Linear Combinations of Vectors in N-Dimensional Euclidean Space': 'W2a', 'Linear Span of Vectors in N-Dimensional Euclidean Space': 'W2a', 'Linear Dependence and Independence': 'W2b', 'Linear Independence in Abstract Vector Spaces': 'W2b', 'The Dimension of a Span': 'W3', 'Bases in Abstract Vector Spaces': 'W3', 'Dimension in Abstract Vector Spaces': 'W3', 'Finding a Basis of a Span': 'W3', 'Finding a Basis of the Column Space of a Matrix': 'W3',
  'Introduction to Linear Transformations': 'F1a', 'The Standard Matrix of a Linear Transformation in Terms of the Standard Basis': 'F1a', 'Linear Maps Between Two Different Vector Spaces': 'F1a', 'The Kernel of a Linear Transformation': 'F1b', 'The Image and Rank of a Linear Transformation': 'F1b', 'The Rank-Nullity Theorem': 'F1b', 'The Rank-Nullity Theorem in Terms of Linear Transformations': 'F1b', 'Rotations as Linear Transformations': 'F2', 'Combining Linear Transformations Using 2x2 Matrices': 'F2',
  'Calculating the Dot Product Using Components': 'V1a', 'Calculating the Magnitude of Cartesian Vectors in 3D': 'V1a', 'The Angle Between Two Vectors': 'V1a', 'Calculating the Cross Product Using Determinants': 'V1b', 'Finding Areas Using the Cross Product': 'V1b'
};
export function useVideo(course: CourseId, d: Deck, q: Q, on: boolean): { v: Micro; t: Topic } | null {
  const [r, set] = useState<{ v: Micro; t: Topic } | null>(null);
  useEffect(() => {
    let live = true; set(null); const id = course === 'ics' || course === 'law' ? q.v || d.tp?.[q.g?.[0] ?? -1]?.v : course === 'algebra' ? (q.k || []).map(k => VIDEO[d.skills[k]]).find(Boolean) : undefined; if (!on || !id) return;
    loadCourse(course).then(c => { if (!live) return; for (const t of c.topics) for (const v of t.videos || []) if (v.id === id) return set({ v, t }); }).catch(() => { });
    return () => { live = false; };
  }, [course, d, q, on]);
  return r;
}

export type MoveId = 'board' | 'bits' | 'conv' | 'clock' | 'star' | 'euclid' | 'rows' | 'map' | 'tangent' | 'area' | 'seq';
export const MOVES: Record<MoveId, { c: CourseId; tab: string; name: string; line: string }> = {
  board: { c: 'ics', tab: 'Circuits', name: 'Circuit board', line: 'Flip the switches of an adder, a decoder or a multiplexer and follow the signal' },
  bits: { c: 'ics', tab: 'Bits', name: 'One byte, four meanings', line: 'Click the bits and read them as unsigned, signed magnitude, one\'s and two\'s complement' },
  conv: { c: 'ics', tab: 'Convolution', name: 'A filter slides over a picture', line: 'Change size, filter, padding and stride, and count the positions' },
  clock: { c: 'algebra', tab: 'Remainders', name: 'Remainders on a clock', line: 'Walk a steps round n hours, forwards or backwards' },
  star: { c: 'algebra', tab: 'Inverses mod n', name: 'Which numbers have an inverse', line: 'Jump by k round Zₙ and see which numbers you reach' },
  euclid: { c: 'algebra', tab: 'Euclid', name: "Euclid's algorithm in squares", line: 'Cut a rectangle into squares until the gcd is left' },
  rows: { c: 'algebra', tab: 'Row reduction', name: 'Row reduction, step by step', line: 'Type your own matrix and watch each row operation' },
  map: { c: 'algebra', tab: '2 × 2 matrices', name: 'What a 2 × 2 matrix does', line: 'Drag two arrows and watch the plane and the determinant' },
  tangent: { c: 'calc', tab: 'Tangents', name: 'From secant to tangent', line: 'Let h go to 0 and watch the slope settle' },
  area: { c: 'calc', tab: 'Integrals', name: 'Riemann sums', line: 'More rectangles, closer to the integral' },
  seq: { c: 'calc', tab: 'Sequences', name: 'Sequences and the ε band', line: 'Find the N after which every term stays inside' }
};
const BY_SKILL: [MoveId, RegExp][] = [['euclid', /Euclidean Algorithm/], ['star', /Inverses Modulo|Linear Congruences/], ['clock', /Modular Residues|Modular Arithmetic|Division Algorithm|Modular Congruence/],
  ['map', /2x2 Determinant|Determinant of a 2x2|Determinant Equals Zero|Rotations as|Using 2x2 Matrices|Introduction to Linear Trans|Standard Matrix|Area Scale/], ['rows', /Gaussian|Echelon|Row Operations$|Augmented|Null Space|Back Substitution|Pivot Columns|Rank of a Matrix|Linear Dependence|Basis of (a Span|the Column)|Column Space/]];
export function moveFor(course: CourseId, d: Deck, q: Q): MoveId | undefined {
  if (course === 'ics') { const l = d.tp?.[q.g?.[0] ?? -1]?.l; return l === 'D2' ? 'bits' : l === 'L2' || l === 'L3' ? 'board' : l === 'N3' && /stride|padding|output|filter/i.test(q.q) ? 'conv' : undefined; }
  if (course === 'algebra') { for (const k of q.k || []) { const n = d.skills[k]; if (/on Determinants|Determinants Using/.test(n)) continue; const m = BY_SKILL.find(([, r]) => r.test(n)); if (m) return m[0]; } return /generator|cyclic/i.test(q.q) ? 'star' : undefined; }
  if (q.c === 0) return /power series|Maclaurin|Taylor|radius/i.test(q.q) ? undefined : 'seq';
  if (/Differentiation|derivatives/.test(d.chapters[q.c].name)) return /tangent|slope|definition of|rate of change|velocity/i.test(q.q) ? 'tangent' : undefined;
  if (/^Integration/.test(d.chapters[q.c].name)) return /\\int_|Riemann|area/.test(q.q) && !/\\infty/.test(q.q) ? 'area' : undefined;
}
