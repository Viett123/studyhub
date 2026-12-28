/** Small logic circuits you can switch on and off. Used by the circuit questions and by the circuit board under "See it move". */
export type Kind = 'and' | 'or' | 'not' | 'xor' | 'nand' | 'nor';
export interface Circ { name: string; w: number; h: number; i: [string, number][]; g: [string, Kind, number, number, ...string[]][]; o: [string, string, number][] } // inputs: name, y. gates: id, kind, x, y, inputs. outputs: name, source, y
export const CIRC: Record<string, Circ> = {
  half: { name: 'Half adder', w: 330, h: 150, i: [['X', 30], ['Y', 60]], g: [['s', 'xor', 170, 44, 'X', 'Y'], ['c', 'and', 170, 110, 'X', 'Y']], o: [['Sum', 's', 44], ['Carry', 'c', 110]] },
  full: { name: 'Full adder', w: 540, h: 230, i: [['X', 30], ['Y', 60], ['Cin', 200]], g: [['a', 'xor', 130, 44, 'X', 'Y'], ['s', 'xor', 280, 53, 'a', 'Cin'], ['p', 'and', 130, 122, 'X', 'Y'], ['q', 'and', 280, 170, 'a', 'Cin'], ['c', 'or', 390, 146, 'p', 'q']], o: [['Sum', 's', 53], ['Cout', 'c', 146]] },
  f1: { name: "F = X + Y'Z", w: 460, h: 170, i: [['X', 32], ['Y', 90], ['Z', 126]], g: [['n', 'not', 100, 90, 'Y'], ['a', 'and', 200, 108, 'n', 'Z'], ['f', 'or', 310, 60, 'X', 'a']], o: [['F', 'f', 60]] },
  f2: { name: "F = xz' + y", w: 460, h: 170, i: [['x', 32], ['z', 74], ['y', 136]], g: [['n', 'not', 100, 74, 'z'], ['a', 'and', 200, 53, 'x', 'n'], ['f', 'or', 310, 100, 'a', 'y']], o: [['F', 'f', 100]] },
  f3: { name: "F = (x + y)z'", w: 460, h: 160, i: [['x', 30], ['y', 62], ['z', 118]], g: [['o', 'or', 110, 46, 'x', 'y'], ['n', 'not', 200, 118, 'z'], ['f', 'and', 310, 80, 'o', 'n']], o: [['F', 'f', 80]] },
  mystery: { name: 'NAND circuit', w: 470, h: 190, i: [['x', 40], ['y', 146]], g: [['a', 'nand', 110, 40, 'x', 'x'], ['b', 'nand', 110, 146, 'y', 'y'], ['f', 'nand', 280, 93, 'a', 'b']], o: [['F', 'f', 93]] },
  nand2: { name: 'Two NAND gates', w: 430, h: 110, i: [['x', 39], ['y', 69]], g: [['a', 'nand', 110, 54, 'x', 'y'], ['f', 'nand', 250, 54, 'a', 'a']], o: [['F', 'f', 54]] },
  par: { name: 'x ⊕ y ⊕ z', w: 430, h: 130, i: [['x', 28], ['y', 60], ['z', 104]], g: [['a', 'xor', 110, 44, 'x', 'y'], ['f', 'xor', 250, 62, 'a', 'z']], o: [['F', 'f', 62]] },
  dec: { name: '2-to-4 decoder', w: 480, h: 270, i: [['x', 30], ['y', 90]], g: [['nx', 'not', 90, 56, 'x'], ['ny', 'not', 90, 118, 'y'], ['a', 'and', 290, 40, 'x', 'y'], ['b', 'and', 290, 104, 'x', 'ny'], ['c', 'and', 290, 168, 'nx', 'y'], ['d', 'and', 290, 232, 'nx', 'ny']], o: [['xy', 'a', 40], ["xy'", 'b', 104], ["x'y", 'c', 168], ["x'y'", 'd', 232]] },
  mux: { name: '4-to-1 multiplexer', w: 580, h: 330, i: [['S1', 24], ['S0', 64], ['I3', 115], ['I2', 175], ['I1', 235], ['I0', 295]], g: [['n1', 'not', 80, 44, 'S1'], ['n0', 'not', 80, 84, 'S0'], ['a3', 'and', 300, 104, 'S1', 'S0', 'I3'], ['a2', 'and', 300, 164, 'S1', 'n0', 'I2'], ['a1', 'and', 300, 224, 'n1', 'S0', 'I1'], ['a0', 'and', 300, 284, 'n1', 'n0', 'I0'], ['f', 'or', 430, 194, 'a3', 'a2', 'a1', 'a0']], o: [['Output', 'f', 194]] }
};
export type Val = 0 | 1;
const RUN: Record<Kind, (a: Val[]) => boolean> = { and: a => a.every(Boolean), or: a => a.some(Boolean), not: a => !a[0], xor: a => a.reduce((n: number, x) => n + x, 0) % 2 === 1, nand: a => !a.every(Boolean), nor: a => !a.some(Boolean) };
/** The value on every wire, by name of its source. */
export function run(c: Circ, inp: string): Record<string, Val> { const v: Record<string, Val> = {}; c.i.forEach(([n], k) => { v[n] = inp[k] === '1' ? 1 : 0; }); for (const [id, k, , , ...from] of c.g) v[id] = RUN[k](from.map(f => v[f])) ? 1 : 0; return v; }
export const outs = (c: Circ, inp: string) => { const v = run(c, inp); return c.o.map(([, s]) => v[s]).join(''); };
