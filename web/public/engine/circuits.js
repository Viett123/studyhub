/* Ready-made logic schematics shared by Computer Architecture and Intro CS.
   Each function returns a {schem:…} visual item. Variable names are parameters so each course keeps its notation. */
(function(){
"use strict";
function FA(v){var s=(v.X^v.Y^v.Z),c=(v.X&v.Y)|(v.Z&(v.X^v.Y));return {S:s,C:c};}
window.CIRC={
  halfAdder:function(x,y,cap){x=x||"X";y=y||"Y";return {schem:{w:340,h:150,inputs:[{n:x},{n:y}],
    gates:[{id:"s",t:"XOR",x:130,y:50,in:[x,y],lab:x+" ⊕ "+y},{id:"c",t:"AND",x:130,y:115,in:[x,y],lab:x+"·"+y}],
    outs:[{n:"S",s:"s"},{n:"C",s:"c"}],cap:cap||"Half adder: one XOR gives the sum S, one AND gives the carry C."}};},
  fullAdder:function(x,y,z,cap){x=x||"X";y=y||"Y";z=z||"Z";return {schem:{w:440,h:200,inputs:[{n:x},{n:y},{n:z}],
    gates:[{id:"x1",t:"XOR",x:120,y:46,in:[x,y],lab:x+" ⊕ "+y},{id:"x2",t:"XOR",x:215,y:70,in:[{s:"x1",via:205,dot:true},z],lab:"S"},
      {id:"a1",t:"AND",x:120,y:122,in:[x,y],lab:x+y},{id:"a2",t:"AND",x:215,y:160,in:[{s:"x1",via:205},z],lab:"("+x+" ⊕ "+y+")"+z},
      {id:"o",t:"OR",x:310,y:140,in:[{s:"a1",via:296},{s:"a2",via:290}],lab:"C"}],
    outs:[{n:"S",s:"x2"},{n:"C",s:"o"}],cap:cap||"Full adder at gate level: S = "+x+" ⊕ "+y+" ⊕ "+z+", C = "+x+y+" + ("+x+" ⊕ "+y+")"+z+". It is two half adders plus an OR gate."}};},
  decoder2:function(x,y,cap){x=x||"X";y=y||"Y";var F=["F₀","F₁","F₂","F₃"];return {schem:{w:400,h:215,inputs:[{n:x,neg:true},{n:y,neg:true}],
    gates:[{id:"f0",t:"AND",x:220,y:48,in:[x+"'",y+"'"],lab:x+"'"+y+"'"},{id:"f1",t:"AND",x:220,y:95,in:[x+"'",y],lab:x+"'"+y},{id:"f2",t:"AND",x:220,y:142,in:[x,y+"'"],lab:x+y+"'"},{id:"f3",t:"AND",x:220,y:189,in:[x,y],lab:x+y}],
    outs:F.map(function(n,i){return {n:n,s:"f"+i};}),cap:cap||"2×4 decoder: two inverters make the complemented lines, and each AND gate produces one minterm. Exactly one output is 1."}};},
  encoder4:function(cap){return {schem:{w:360,h:170,inputs:[{n:"D₀"},{n:"D₁"},{n:"D₂"},{n:"D₃"}],
    gates:[{id:"a1",t:"OR",x:190,y:55,in:["D₂","D₃"],lab:"D₂ + D₃"},{id:"a0",t:"OR",x:190,y:125,in:["D₁","D₃"],lab:"D₁ + D₃"}],
    outs:[{n:"A₁",s:"a1"},{n:"A₀",s:"a0"}],cap:cap||"4-to-2 encoder: turn on exactly one Dᵢ and read its number in binary on A₁A₀. (D₀ needs no gate: code 00.)"}};},
  mux4:function(cap){return {schem:{w:520,h:240,inputs:[{n:"S₁",neg:true},{n:"S₀",neg:true},{n:"I₀"},{n:"I₁"},{n:"I₂"},{n:"I₃"}],
    gates:[{id:"g0",t:"AND",x:320,y:52,in:["I₀","S₁'","S₀'"]},{id:"g1",t:"AND",x:320,y:104,in:["I₁","S₁'","S₀"]},{id:"g2",t:"AND",x:320,y:156,in:["I₂","S₁","S₀'"]},{id:"g3",t:"AND",x:320,y:208,in:["I₃","S₁","S₀"]},
      {id:"y",t:"OR",x:410,y:130,in:[{s:"g0",via:398},{s:"g1",via:391},{s:"g2",via:384},{s:"g3",via:377}]}],
    outs:[{n:"Y",s:"y"}],cap:cap||"4:1 multiplexer: Y = I₀S₁'S₀' + I₁S₁'S₀ + I₂S₁S₀' + I₃S₁S₀. The select lines enable exactly one AND gate, which lets its data line through."}};},
  ripple4:function(cap){var ins=[];for(var i=1;i<=4;i++){ins.push({n:"X"+i});ins.push({n:"Y"+i});}ins.push({n:"C₁"});
    var boxes=[],outs=[];for(i=1;i<=4;i++){var y=12+(i-1)*62,cy,cy=12+(i-2)*62+100/3,cin=i===1?"C₁":{s:"fa"+(i-1)+".C",path:[[350,cy],[350,y-5],[276,y-5],[276,y+37.5]]};
      boxes.push({id:"fa"+i,label:"FA "+i,x:286,y:y,w:56,h:50,ins:[{n:"X",s:"X"+i},{n:"Y",s:"Y"+i},(typeof cin==="string"?{n:"Z",s:cin}:{n:"Z",s:cin.s,path:cin.path})],outs:["S","C"],f:FA});outs.push({n:"S"+i,s:"fa"+i+".S"});}
    outs.push({n:"C₅",s:"fa4.C",y:258});
    return {schem:{w:470,h:270,railGap:25,inputs:ins,boxes:boxes,outs:outs,cap:cap||"4-bit ripple-carry adder: the carry out of each full adder feeds the next one. Set X = 1010 and Y = 1111 (X4…X1) to see 10 + 15 = 25."}};},
  cla:function(cap){return {schem:{w:440,h:240,inputs:[{n:"C₁"},{n:"G₁"},{n:"P₁"},{n:"G₂"},{n:"P₂"}],
    gates:[{id:"a",t:"AND",x:200,y:40,in:["P₁","C₁"],lab:"P₁C₁"},{id:"c2",t:"OR",x:290,y:52,in:[{s:"a"},"G₁"].reverse(),lab:"C₂"},
      {id:"b",t:"AND",x:200,y:125,in:["P₂","G₁"],lab:"P₂G₁"},{id:"d",t:"AND",x:200,y:190,in:["P₂","P₁","C₁"],lab:"P₂P₁C₁"},{id:"c3",t:"OR",x:290,y:160,in:["G₂",{s:"b",via:278},{s:"d",via:270}],lab:"C₃"}],
    outs:[{n:"C₂",s:"c2"},{n:"C₃",s:"c3"}],cap:cap||"Carry look-ahead: C₂ = G₁ + P₁C₁ and C₃ = G₂ + P₂G₁ + P₂P₁C₁ are each two gate levels deep, so C₃ does not wait for C₂."}};},
  sop:function(spec){return {schem:spec};},
  trafficLight:function(cap){return {schem:{w:360,h:170,inputs:[{n:"A",neg:true},{n:"B"},{n:"C"}],
    gates:[{id:"a",t:"AND",x:190,y:60,in:["A'","B"],lab:"A'B"},{id:"f",t:"OR",x:270,y:100,in:[{s:"a"},"C"],lab:"F"}],
    outs:[{n:"F",s:"f"}],cap:cap||"F = A'B + C as a circuit: one inverter, one AND, one OR. Draw from the expression: NOT first, then AND, then OR."}};},
  majority:function(cap){return {schem:{w:380,h:200,inputs:[{n:"A"},{n:"B"},{n:"C"}],
    gates:[{id:"ab",t:"AND",x:150,y:45,in:["A","B"],lab:"AB"},{id:"ac",t:"AND",x:150,y:105,in:["A","C"],lab:"AC"},{id:"bc",t:"AND",x:150,y:165,in:["B","C"],lab:"BC"},
      {id:"f",t:"OR",x:260,y:105,in:[{s:"ab",via:240},{s:"ac"},{s:"bc",via:240}],lab:"F"}],
    outs:[{n:"F",s:"f"}],cap:cap||"Majority circuit F = AB + AC + BC: a two-level AND–OR circuit, straight from the minimal SOP."}};},
  nandXor:function(x,y,cap){x=x||"X";y=y||"Y";return {schem:{w:420,h:180,inputs:[{n:x},{n:y}],
    gates:[{id:"n1",t:"NAND",x:110,y:90,in:[x,y],lab:"("+x+y+")'"},{id:"n2",t:"NAND",x:220,y:50,in:[x,{s:"n1",dot:true}]},{id:"n3",t:"NAND",x:220,y:135,in:[{s:"n1",via:180},y]},{id:"n4",t:"NAND",x:310,y:92,in:[{s:"n2"},{s:"n3",via:298}]}],
    outs:[{n:x+" ⊕ "+y,s:"n4"}],cap:cap||"XOR from four NAND gates: NAND is universal, so any circuit can be built from it alone."}};},
  nandUniversal:function(x,y,cap){x=x||"x";y=y||"y";return {schem:{w:400,h:250,inputs:[{n:x},{n:y}],
    gates:[{id:"n1",t:"NAND",x:110,y:40,in:[x,x]},{id:"n2",t:"NAND",x:110,y:110,in:[x,y]},{id:"n3",t:"NAND",x:210,y:110,in:[{s:"n2"},{s:"n2",via:190,dot:true}]},
      {id:"n4",t:"NAND",x:110,y:180,in:[x,x]},{id:"n5",t:"NAND",x:110,y:225,in:[y,y]},{id:"n6",t:"NAND",x:210,y:200,in:[{s:"n4"},{s:"n5",via:195}]}],
    outs:[{n:"NOT "+x,s:"n1"},{n:x+" AND "+y,s:"n3"},{n:x+" OR "+y,s:"n6"}],cap:cap||"NAND is universal: NOT x = NAND(x, x); AND = NAND followed by NOT; OR = NAND of the two inverted inputs."}};},
  exprXYZ:function(cap){return {schem:{w:360,h:170,inputs:[{n:"x"},{n:"y",neg:true},{n:"z"}],
    gates:[{id:"a",t:"AND",x:200,y:110,in:["y'","z"],lab:"y'z"},{id:"f",t:"OR",x:285,y:80,in:["x",{s:"a"}],lab:"F"}],
    outs:[{n:"F",s:"f"}],cap:cap||"F = x + y'z: NOT first, then AND, then OR — the circuit follows the operator precedence."}};},
  srLatch:function(cap){return {schem:{w:360,h:200,inputs:[{n:"R"},{n:"S"}],
    gates:[{id:"q",t:"NOR",x:150,y:60,in:["R",{s:"qb",path:[[212,150],[212,104],[132,104],[132,70]]}]},{id:"qb",t:"NOR",x:150,y:150,in:[{s:"q",path:[[220,60],[220,116],[138,116],[138,140]]},"S"]}],
    outs:[{n:"Q",s:"q"},{n:"Q'",s:"qb"}],cap:cap||"SR latch from two cross-coupled NOR gates: the feedback wires store one bit. S = 1 sets Q to 1, R = 1 resets it, S = R = 0 holds it. Try S = 1, then S = 0: Q stays 1."}};}
};
})();
