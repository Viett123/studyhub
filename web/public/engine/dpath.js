/* Single-cycle MIPS datapath (Lec12/Lec13 subset + addi/andi/ori/bne) with the lecturer's probe points A–K
   (Exercise_DataPath_1). Step through code; see every probe value, the control signals and the filled table.
   Probe points: A Inst[15:0] · B write-register number (RegDst mux) · C sign-extended immediate · D C<<2 ·
   E branch target (PC+4)+D · F Inst[25:21] (rs number) · G Read data 1 · H ALU 2nd operand (ALUSrc mux) ·
   I ALU result · J write data (MemToReg mux) · K next PC (PCSrc mux). */
(function(){
"use strict";
var NAMES=["zero","at","v0","v1","a0","a1","a2","a3","t0","t1","t2","t3","t4","t5","t6","t7","s0","s1","s2","s3","s4","s5","s6","s7","t8","t9","k0","k1","gp","sp","fp","ra"];
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c];});}
function reg(t){t=t.trim().replace(/,$/,"");var n=t.slice(1);if(/^\d+$/.test(n))return +n;var i=NAMES.indexOf(n);if(i<0)throw new Error("Unknown register "+t);return i;}
function num(t){t=String(t).trim();var neg=t[0]==="-";if(neg)t=t.slice(1);var v=/^0x/i.test(t)?parseInt(t,16):parseInt(t,10);if(isNaN(v))throw new Error("Bad number "+t);return neg?-v:v;}
var R3={add:32,sub:34,and:36,or:37,slt:42,nor:39},I2={addi:8,andi:12,ori:13,slti:10},MEM={lw:35,sw:43},BR={beq:4,bne:5};
var ALUC={and:"0000",or:"0001",add:"0010",sub:"0110",slt:"0111",nor:"1100"};
function parse(src){
  var prog=[],labels={};
  String(src).replace(/\r/g,"").split("\n").forEach(function(raw){
    var t=raw.replace(/#.*/,"").trim();var m;
    while((m=/^([A-Za-z_]\w*)\s*:\s*/.exec(t))){labels[m[1]]=prog.length;t=t.slice(m[0].length);}
    if(!t)return;var sp=t.search(/\s/),op=t.slice(0,sp<0?t.length:sp).toLowerCase(),a=(sp<0?"":t.slice(sp+1)).split(",").map(function(x){return x.trim();}).filter(Boolean);
    var p={op:op,text:t,line:prog.length+1};
    if(op in R3){p.d=reg(a[0]);p.s=reg(a[1]);p.t=reg(a[2]);}
    else if(op in I2){p.d=reg(a[0]);p.s=reg(a[1]);p.i=num(a[2]);}
    else if(op in MEM){p.d=reg(a[0]);var mm=/^(-?\w*)\((\$\w+)\)$/.exec(a[1].replace(/\s/g,""));if(!mm)throw new Error("Use the form 4($s0): "+t);p.i=mm[1]?num(mm[1]):0;p.s=reg(mm[2]);}
    else if(op in BR){p.s=reg(a[0]);p.t=reg(a[1]);p.L=a[2];}
    else throw new Error("The single-cycle datapath of Lec12 handles add, sub, and, or, slt, nor, addi, andi, ori, slti, lw, sw, beq, bne. Not: "+op);
    prog.push(p);
  });
  prog.forEach(function(p){if(p.L!==undefined){if(!(p.L in labels))throw new Error("Unknown label "+p.L);}});
  return {prog:prog,labels:labels};
}
function s32(v){return v|0;}
function sx16(v){return (v<<16)>>16;}
/* evaluate one instruction on state {r, mem, pc} → probes, control, next state */
function evalInst(P,st,pc0){
  var idx=(st.pc-pc0)/4,p=P.prog[idx];if(!p)return null;
  var r=st.r,pc=st.pc,rs=p.s,rt,rd=0,imm16,type,funct=0;
  if(p.op in R3){type="R";rt=p.t;rd=p.d;funct=R3[p.op];imm16=((rd<<11)|funct)&0xFFFF;}
  else if(p.op in I2){type="I";rt=p.d;imm16=p.i&0xFFFF;}
  else if(p.op in MEM){type=p.op;rt=p.d;imm16=p.i&0xFFFF;}
  else{type="B";rt=p.t;var off=(pc0+4*P.labels[p.L]-(pc+4))/4;imm16=off&0xFFFF;}
  var C=sx16(imm16),D=s32(C<<2),E=s32(pc+4+D);
  var ctl={RegDst:type==="R"?"1":(type==="I"||type==="lw")?"0":"X",ALUSrc:(type==="R"||type==="B")?"0":"1",MemToReg:type==="lw"?"1":(type==="R"||type==="I")?"0":"X",
    RegWrite:(type==="R"||type==="I"||type==="lw")?"1":"0",MemRead:type==="lw"?"1":"0",MemWrite:type==="sw"?"1":"0",Branch:type==="B"?"1":"0",
    ALUop:type==="R"?"10":type==="B"?"01":(type==="lw"||type==="sw"||p.op==="addi")?"00":"—"};
  var aluOp=type==="R"?p.op:type==="B"?"sub":(p.op==="andi"?"and":p.op==="ori"?"or":p.op==="slti"?"slt":"add");
  ctl.ALUcontrol=ALUC[aluOp]+" ("+aluOp+")";
  var G=r[rs],RD2=r[rt],H=ctl.ALUSrc==="1"?(p.op==="andi"||p.op==="ori"?imm16:C):RD2;
  var I={add:G+H,sub:G-H,and:G&H,or:G|H,slt:(G<H?1:0),nor:~(G|H)}[aluOp];I=s32(I);
  var zero=I===0,memData=null,J,B;
  if(type==="lw"){memData=st.mem[I>>>0]|0;J=memData;}else if(type==="R"||type==="I")J=I;else J=null;
  B=ctl.RegDst==="1"?rd:ctl.RegDst==="0"?rt:null;
  var taken=type==="B"&&(p.op==="beq"?zero:!zero);ctl.PCSrc=taken?"1":"0";
  var K=taken?E:s32(pc+4);
  var probes={A:imm16,B:B,Bx:[rt,(imm16>>>11)&31],C:C,D:D,E:E,F:rs,G:G,H:H,I:I,J:J,K:K,zero:zero,memData:memData,rd2:RD2,rt:rt};
  return {p:p,pc:pc,type:type,ctl:ctl,v:probes,taken:taken,aluOp:aluOp};
}
function apply(st,ev){
  var n={r:st.r.slice(),mem:Object.assign({},st.mem),pc:ev.v.K};
  if(ev.ctl.RegWrite==="1"&&ev.v.B!==0)n.r[ev.v.B]=ev.v.J;
  if(ev.type==="sw")n.mem[ev.v.I>>>0]=ev.v.rd2;
  return n;
}
function fmtv(v,dec){if(v===null||v===undefined)return "X";if(dec)return String(v);return String(v);}
function hex16(v){return "0x"+(v&0xFFFF).toString(16).toUpperCase().padStart(4,"0");}
function probeText(ev,L){
  var v=ev.v;
  switch(L){
    case "A":return hex16(v.A)+" ("+sx16(v.A)+")";
    case "B":return v.B===null?"X ("+(v.Bx[0]===v.Bx[1]?"either way "+v.Bx[0]:"rt="+v.Bx[0]+" / rd="+v.Bx[1])+")":String(v.B);
    case "C":return String(v.C);case "D":return String(v.D);case "E":return String(v.E);
    case "F":return String(v.F);case "G":return String(v.G);case "H":return String(v.H);case "I":return String(v.I);
    case "J":return v.J===null?"X":String(v.J);case "K":return String(v.K);
  }
}
var LET=["A","B","C","D","E","F","G","H","I","J","K"];
var WHAT={A:"Inst[15:0], the raw 16-bit field",B:"write-register number chosen by RegDst",C:"sign-extended immediate (32-bit)",D:"C shifted left 2 (= C × 4)",E:"branch target = (PC + 4) + D",F:"Inst[25:21] = rs number",G:"Read data 1 = value of rs",H:"2nd ALU input chosen by ALUSrc",I:"ALU result",J:"write data chosen by MemToReg",K:"next PC chosen by PCSrc"};

/* ---------- SVG drawing ---------- */
function svg(ev){
  var t=ev?ev.type:"",isR=t==="R",isI=t==="I",isL=t==="lw",isS=t==="sw",isB=t==="B",any=!!ev,taken=ev&&ev.taken;
  var s="<svg viewBox=\"0 0 830 470\" class=\"dp-svg\" role=\"img\" aria-label=\"Single-cycle datapath with probe points A to K\">";
  function L(pts,on){s+="<polyline points=\""+pts+"\" class=\"dp-w"+(on?" on":"")+"\"/>";}
  // wires (drawn first)
  L("73,90 73,130",any);                         // PC → IM
  L("86,55 150,55",any);                         // PC → +4
  L("130,75 150,75",any);                        // constant 4
  L("190,65 490,65 490,45 640,45",any&&!taken);  // PC+4 → PCSrc in0
  L("490,65 490,95 520,95",isB);                 // PC+4 → branch adder
  L("492,140 505,140 505,118 520,118",isB);      // D → branch adder
  L("570,106 640,106",isB);                      // E → PCSrc in1
  L("662,75 690,75 690,12 40,12 40,55 60,55",any); // K → PC
  L("120,180 150,180 150,440",any);              // instruction bus
  L("150,220 250,220",any);                      // rs → RR1 (F)
  L("150,255 250,255",isR||isB||isS);            // rt → RR2
  L("185,255 185,293 205,293",isI||isL);         // rt → RegDst in0
  L("150,317 205,317",isR);                      // rd → RegDst in1
  L("225,305 250,305",isR||isI||isL);            // B → WR
  L("150,410 268,410",isI||isL||isS||isB);       // imm → sign extend (A)
  L("332,410 390,410 390,330 430,330",isI||isL||isS); // C → ALUSrc in1
  L("390,330 390,140 448,140",isB);              // C → shift left 2
  L("360,230 480,230",any);                      // RD1 → ALU (G)
  L("360,300 430,300",isR||isB);                 // RD2 → ALUSrc in0
  L("405,300 405,380 585,380 585,335 600,335",isS); // RD2 → DM write data
  L("450,315 480,315",any);                      // H → ALU
  L("540,272 600,272",isL||isS);                 // I → DM address
  L("540,272 575,272 575,400 740,400 740,305 760,305",isR||isI); // I bypass → MemToReg in0
  L("710,272 740,272 740,268 760,268",isL);      // DM read → MemToReg in1
  L("782,287 805,287 805,455 235,455 235,338 250,338",isR||isI||isL); // J → WD
  L("515,205 515,180 610,180 610,95 640,95",isB);// isZero → PCSrc logic
  function box(x,y,w,h,a,b){s+="<rect x=\""+x+"\" y=\""+y+"\" width=\""+w+"\" height=\""+h+"\" rx=\"6\" class=\"dp-b\"/><text x=\""+(x+w/2)+"\" y=\""+(y+h/2+(b?-3:4))+"\" class=\"dp-t\">"+a+"</text>"+(b?"<text x=\""+(x+w/2)+"\" y=\""+(y+h/2+12)+"\" class=\"dp-ts\">"+b+"</text>":"");}
  function mux(x,y,h,label,sel,lab0,lab1){s+="<rect x=\""+x+"\" y=\""+y+"\" width=\"22\" height=\""+h+"\" rx=\"11\" class=\"dp-m\"/><text x=\""+(x+11)+"\" y=\""+(y+h/2+4)+"\" class=\"dp-ts\">M</text><text x=\""+(x+11)+"\" y=\""+(y-6)+"\" class=\"dp-sig\">"+label+(sel!==undefined?" = "+sel:"")+"</text>";
    if(lab0)s+="<text x=\""+(x+4)+"\" y=\""+(y+12)+"\" class=\"dp-io\">"+lab0+"</text><text x=\""+(x+4)+"\" y=\""+(y+h-4)+"\" class=\"dp-io\">"+lab1+"</text>";}
  box(60,30,26,60,"PC");
  box(20,130,100,100,"Instruction","memory");
  s+="<polygon points=\"150,40 190,52 190,78 150,90\" class=\"dp-b\"/><text x=\"171\" y=\"69\" class=\"dp-ts\">Add</text><text x=\"138\" y=\"79\" class=\"dp-io\">4</text>";
  s+="<polygon points=\"520,85 570,97 570,115 520,128\" class=\"dp-b\"/><text x=\"546\" y=\"110\" class=\"dp-ts\">Add</text>";
  s+="<ellipse cx=\"470\" cy=\"140\" rx=\"22\" ry=\"16\" class=\"dp-b\"/><text x=\"470\" y=\"144\" class=\"dp-ts\">≪ 2</text>";
  box(250,200,110,160,"Registers","");
  [["RR1",222],["RR2",257],["WR",307],["WD",340]].forEach(function(q){s+="<text x=\"255\" y=\""+q[1]+"\" class=\"dp-io\" text-anchor=\"start\">"+q[0]+"</text>";});
  [["RD1",233],["RD2",303]].forEach(function(q){s+="<text x=\"355\" y=\""+q[1]+"\" class=\"dp-io\" text-anchor=\"end\">"+q[0]+"</text>";});
  s+="<ellipse cx=\"300\" cy=\"410\" rx=\"32\" ry=\"17\" class=\"dp-b\"/><text x=\"300\" y=\"414\" class=\"dp-ts\">Sign extend</text>";
  s+="<polygon points=\"480,200 540,232 540,312 480,345 480,290 494,272 480,255\" class=\"dp-b\"/><text x=\"518\" y=\"276\" class=\"dp-t\">ALU</text><text x=\"532\" y=\"222\" class=\"dp-io\">isZero</text>";
  if(ev)s+="<text x=\"510\" y=\"360\" class=\"dp-sig\">"+esc(ev.ctl.ALUcontrol)+"</text>";
  box(600,230,110,130,"Data","memory");
  s+="<text x=\"605\" y=\"276\" class=\"dp-io\" text-anchor=\"start\">Address</text><text x=\"605\" y=\"339\" class=\"dp-io\" text-anchor=\"start\">Write data</text><text x=\"705\" y=\"276\" class=\"dp-io\" text-anchor=\"end\">Read</text>";
  var c=ev?ev.ctl:{};
  mux(205,285,40,"RegDst",c.RegDst,"0","1");mux(430,290,50,"ALUSrc",c.ALUSrc,"0","1");mux(760,255,60,"MemToReg",c.MemToReg,"1","0");mux(640,35,80,"PCSrc",c.PCSrc,"0","1");
  if(ev)s+="<text x=\"420\" y=\"466\" class=\"dp-sig\">RegWrite = "+c.RegWrite+" · MemRead = "+c.MemRead+" · MemWrite = "+c.MemWrite+" · Branch = "+c.Branch+"</text>";
  var P={A:[205,410],B:[238,290],C:[358,410],D:[495,128],E:[595,106],F:[195,220],G:[410,230],H:[466,328],I:[560,272],J:[805,272],K:[678,62]};
  LET.forEach(function(k){var q=P[k];s+="<g class=\"dp-p\"><circle cx=\""+q[0]+"\" cy=\""+q[1]+"\" r=\"9\"/><text x=\""+q[0]+"\" y=\""+(q[1]+4)+"\">"+k+"</text></g>";});
  return s+"</svg>";
}
var REG={},seq=0;
function view(id){
  var S=REG[id],cur=S.hist[S.hist.length-1],ev=evalInst(S.P,cur,S.pc0);
  var h="<div class=\"dp-top\">"+svg(ev)+"<div class=\"dp-side\">";
  if(ev){
    h+="<p class=\"dp-now\">Line "+ev.p.line+" · PC = "+ev.pc+" · <code>"+esc(ev.p.text)+"</code></p>";
    h+="<table class=\"mt-tab dp-probe\"><tbody>"+LET.map(function(L){return "<tr><th>"+L+"</th><td>"+esc(probeText(ev,L))+"</td><td class=\"dp-w8\">"+WHAT[L]+"</td></tr>";}).join("")+"</tbody></table>";
    h+="<table class=\"mt-tab dp-ctl\"><tbody>"+Object.keys(ev.ctl).map(function(k){return "<tr><th>"+k+"</th><td>"+esc(ev.ctl[k])+"</td></tr>";}).join("")+"</tbody></table>";
    h+="<p class=\"mt-msg\">"+esc(explain(ev))+"</p>";
  }else h+="<p class=\"mt-msg fin\">Finished: PC = "+cur.pc+" is past the last line.</p>";
  h+="</div></div>";
  // filled table
  var cols=S.log;
  if(cols.length){h+="<div class=\"dp-tab\"><table class=\"mt-tab\"><thead><tr><th>Step</th>"+cols.map(function(e,i){return "<th>"+(i+1)+"<br><small>line "+e.p.line+"</small></th>";}).join("")+"</tr></thead><tbody>"+
    LET.map(function(L){return "<tr><th>"+L+"</th>"+cols.map(function(e){return "<td>"+esc(probeText(e,L).replace(/ \(.*\)$/,function(m){return L==="B"?m:"";}))+"</td>";}).join("")+"</tr>";}).join("")+"</tbody></table></div>";}
  var regs=S.show.map(function(i){return "$"+i+" ($"+NAMES[i]+") = "+cur.r[i];}).join(" · ");
  h+="<p class=\"mt-cnt\">Registers now: "+esc(regs)+"</p>";
  return h;
}
function explain(ev){
  var v=ev.v,p=ev.p,t=ev.type,s="";
  if(t==="R")s=p.op+": RegDst=1 so B = rd = "+v.B+"; ALUSrc=0 so H = value of rt = "+v.H+"; I = "+v.G+" "+ev.aluOp+" "+v.H+" = "+v.I+"; MemToReg=0 so J = I. No branch: K = PC + 4. (A, C, D, E are still computed by the hardware, just not used.)";
  else if(t==="I")s=p.op+": RegDst=0 so B = rt = "+v.B+"; ALUSrc=1 so H = C = "+v.H+"; I = "+v.G+" "+ev.aluOp+" "+v.H+" = "+v.I+"; J = I is written to $"+NAMES[v.B]+". K = PC + 4.";
  else if(t==="lw")s="lw: address I = G + C = "+v.G+" + "+v.C+" = "+v.I+"; memory gives "+v.memData+" and MemToReg=1 so J = "+v.J+" → $"+NAMES[v.B]+". K = PC + 4.";
  else if(t==="sw")s="sw: address I = "+v.G+" + "+v.C+" = "+v.I+"; Read data 2 (= "+v.rd2+") is written to memory. RegWrite=0, so B and J are X.";
  else s=p.op+": ALU subtracts G − H = "+v.G+" − "+v.H+" = "+v.I+" (isZero = "+(v.zero?1:0)+"). E = (PC+4) + D = "+(ev.pc+4)+" + "+v.D+" = "+v.E+". "+(ev.taken?"Taken":"Not taken")+" → K = "+v.K+". RegWrite=0, so B and J are X.";
  return s;
}
function build(d){
  var id="dp"+(++seq),P;
  try{P=parse(d.code);}catch(e){return "<div class=\"err\">"+esc(e.message)+"</div>";}
  var r=new Array(32).fill(0);Object.keys(d.regs||{}).forEach(function(k){r[reg(k)]=num(String(d.regs[k]));});
  var mem={};if(d.mem){var b=num(String(d.mem.base));d.mem.words.forEach(function(w,i){mem[(b+4*i)>>>0]=w|0;});}
  var pc0=d.pc!==undefined?num(String(d.pc)):1000;
  var shw={};P.prog.forEach(function(p){["d","s","t"].forEach(function(k){if(p[k])shw[p[k]]=1;});});
  REG[id]={P:P,pc0:pc0,hist:[{r:r,mem:mem,pc:pc0}],log:[],show:Object.keys(shw).map(Number).sort(function(a,b){return a-b;}),max:d.max||40};
  return "<figure class=\"dp\" id=\""+id+"\">"+(d.title?"<figcaption class=\"mt-title\">"+esc(d.title)+"</figcaption>":"")+
    "<div class=\"mt-btns\"><button type=\"button\" class=\"btn dp-b2\" data-dp=\""+id+"\" data-a=\"step\">Execute this line ▶</button><button type=\"button\" class=\"btn ghost dp-b2\" data-dp=\""+id+"\" data-a=\"back\">◀ Back</button><button type=\"button\" class=\"btn ghost dp-b2\" data-dp=\""+id+"\" data-a=\"reset\">Reset</button><label class=\"dp-hide\"><input type=\"checkbox\" data-dp=\""+id+"\" class=\"dp-q\"> Quiz mode: hide the values</label></div>"+
    "<div class=\"dp-body\">"+view(id)+"</div>"+(d.cap?"<p class=\"cap\">"+esc(d.cap)+"</p>":"")+"</figure>";
}
document.addEventListener("click",function(e){
  var b=e.target.closest(".dp-b2");if(!b)return;var S=REG[b.dataset.dp];if(!S)return;var a=b.dataset.a;
  var cur=S.hist[S.hist.length-1];
  if(a==="step"){var ev=evalInst(S.P,cur,S.pc0);if(ev&&S.log.length<S.max){S.log.push(ev);S.hist.push(apply(cur,ev));}}
  else if(a==="back"&&S.hist.length>1){S.hist.pop();S.log.pop();}
  else if(a==="reset"){S.hist=[S.hist[0]];S.log=[];}
  var f=document.getElementById(b.dataset.dp);f.querySelector(".dp-body").innerHTML=view(b.dataset.dp);
});
document.addEventListener("change",function(e){var c=e.target.closest(".dp-q");if(!c)return;document.getElementById(c.dataset.dp).classList.toggle("quiz",c.checked);});
document.addEventListener("click",function(e){var td=e.target.closest(".dp.quiz td");if(td)td.classList.toggle("show");});
window.toolDpath=function(){
  var G=window.GUIDE,c=G.el("section","card tool");c.id="tool-dpath";
  c.innerHTML="<div class=\"card-head\"><span class=\"badge\">Tool</span><h3>Datapath tracer (A–K)</h3></div><div class=\"nut\"><p><span class=\"lab\">What it does.</span> Paste a short program (add, sub, and, or, slt, nor, addi, andi, ori, slti, lw, sw, beq, bne), set the starting PC, registers and memory, and step it through the single-cycle datapath. Every probe A–K and every control signal is shown, and the sheet-style table fills column by column. Use Quiz mode to test yourself.</p></div>"+
  "<label for=\"dpC\">Code</label><textarea id=\"dpC\" rows=\"6\" spellcheck=\"false\" class=\"mono\">Loop: bne  $9, $0, End\n      add  $8, $8, $10\n      addi $9, $9, -1\n      beq  $0, $0, Loop\nEnd:</textarea>"+
  "<div class=\"row\"><label>Start PC <input id=\"dpP\" type=\"text\" value=\"1000\" style=\"width:7em\"></label></div>"+
  "<label for=\"dpR\">Starting registers (others are 0)</label><input id=\"dpR\" type=\"text\" value=\"\" placeholder=\"$9 = 100, $10 = 5\" spellcheck=\"false\">"+
  "<label for=\"dpM\">Memory words starting at <input id=\"dpB\" type=\"text\" value=\"0\" style=\"width:7em\"></label><input id=\"dpM\" type=\"text\" value=\"\" placeholder=\"7, 3, 12\" spellcheck=\"false\">"+
  "<div class=\"row\"><button class=\"btn\" type=\"button\" id=\"dpGo\">Load into the datapath</button></div><div id=\"dpOut\"></div>";
  function go(){var o=c.querySelector("#dpOut");try{var regs={};c.querySelector("#dpR").value.split(",").forEach(function(x){x=x.trim();if(!x)return;var m=/^(\$\w+)\s*=\s*(-?\w+)$/.exec(x);if(!m)throw new Error("Registers: write like $9 = 100, $10 = 5");regs[m[1]]=m[2];});
    var w=c.querySelector("#dpM").value.split(/[,\s]+/).filter(Boolean).map(function(x){return num(x);});
    o.innerHTML=build({code:c.querySelector("#dpC").value,pc:c.querySelector("#dpP").value,regs:regs,mem:w.length?{base:c.querySelector("#dpB").value,words:w}:null});}catch(e){o.innerHTML="<div class=\"err\">"+esc(e.message)+"</div>";}}
  c.querySelector("#dpGo").addEventListener("click",go);setTimeout(go,0);return c;
};
window.DPATH={render:build,parse:parse,evalInst:evalInst,apply:apply,probeText:probeText};
})();
