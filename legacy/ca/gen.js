/* Question generator for Computer Architecture.
   Two sources:
   1. Exact generators: new numbers for the lecture's problem types, solved by code (Quine–McCluskey,
      2s-complement adder, MIPS encoder), so the answer key is always right.
   2. Claude: for topics without an exact generator, Claude writes a new question in the lecture's style,
      with a worked answer and a visual.
   Every generated question is saved in a question bank (localStorage) with its own review schedule,
   and due questions appear in the Review session.
   Research basis: varied practice of the same method improves transfer (Paas & van Merriënboer, 1994);
   feedback that explains the steps beats right/wrong feedback (Shute, 2008). */
(function(){
"use strict";
var S=window.SUBJECT||{},KEY=(S.key||"cag")+"-bank-v1";
var DAY=86400000,BASE=[1,3,7,14,30,60];
function G(){return window.GUIDE;}
function today(){var d=new Date();d.setHours(0,0,0,0);return d.getTime();}
function iso(t){var d=new Date(t);return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");}
function R(a,b){return a+Math.floor(Math.random()*(b-a+1));}
function pick(a){return a[Math.floor(Math.random()*a.length)];}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
function bin(v,w){var m=Math.pow(2,w);v=((v%m)+m)%m;var s=v.toString(2);while(s.length<w)s="0"+s;return s;}
function grp(s,k){return s.replace(new RegExp("(.{"+k+"})(?=.)","g"),"$1 ");}
function sub(n){return String(n).split("").map(function(c){return "₀₁₂₃₄₅₆₇₈₉"[+c];}).join("");}
var HEX="0123456789ABCDEF";

/* ================= exact generators ================= */
var FR=[[0,1],[1,2],[1,4],[3,4],[1,8],[3,8],[5,8],[7,8],[5,16],[11,16],[13,16]];
function fracBits(num,den){var s="";while(num){num*=2;s+=num>=den?"1":"0";if(num>=den)num-=den;}return s;}
function fracDec(num,den){return (num/den).toString().replace(/^0/,"");}
var GEN={};

GEN.N2=function(){
  if(Math.random()<0.6){
    var n=R(19,250),f=pick(FR),fb=fracBits(f[0],f[1]),ib=n.toString(2),dec=n+(f[0]?fracDec(f[0],f[1]):"");
    var rows=[],x=n;while(x>0){rows.push([String(x),String(Math.floor(x/2)),String(x%2)]);x=Math.floor(x/2);}
    var mrows=[],num=f[0],den=f[1];while(num){var p=num*2;mrows.push([fracDec(num,den)||"0",(p/den).toString(),p>=den?"1":"0"]);num=p>=den?p-den:p;}
    var full=ib+(fb?"."+fb:""),ipad=ib;while(ipad.length%4)ipad="0"+ipad;var fpad=fb;while(fpad.length%4)fpad+="0";
    var hx=ipad.match(/.{4}/g).map(function(g){return HEX[parseInt(g,2)];}).join("").replace(/^0+(?=.)/,"")+(fb?"."+fpad.match(/.{4}/g).map(function(g){return HEX[parseInt(g,2)];}).join(""):"");
    var a=[{h:"Whole part: divide by 2, keep the remainders"},{table:{head:["number","÷ 2","remainder"],rows:rows}},"Read the remainders from the bottom up: "+n+" = **"+ib+"₂**."];
    if(mrows.length)a=a.concat([{h:"Fraction: multiply by 2, keep the carries"},{table:{head:["fraction","× 2","carry"],rows:mrows}},"Read the carries from the top down: "+fracDec(f[0],f[1])+" = **0."+fb+"₂**."]);
    a=a.concat([{h:"Hexadecimal by grouping"},"Group in 4s away from the point, padding with 0s: "+grp(ipad,4)+(fb?" . "+grp(fpad,4):"")+".",
      {bitfield:{fields:ipad.match(/.{4}/g).concat(fb?fpad.match(/.{4}/g):[]).map(function(g,i){return {name:HEX[parseInt(g,2)]+(i===ipad.length/4-1&&fb?" ·":""),w:4,val:g};}),cap:"Each group of 4 bits is one hex digit; the dot marks the binary point."}},
      "**"+dec+" = "+full+"₂ = "+hx+"₁₆**"]);
    return {q:["Convert **"+dec+"** to binary and to hexadecimal. Show the repeated-division and repeated-multiplication steps."],a:a};
  }
  var b=pick([8,16,5,3]),w=b<8?R(3,4):R(2,3),digs=[],val=0,fd=(b===8||b===16)?1:0;
  for(var i=0;i<w;i++){var d=i===0?R(1,b-1):R(0,b-1);digs.push(d);}
  var fdig=fd?R(1,b-1):null;
  var terms=[],L=digs.length;digs.forEach(function(d,i){var p=L-1-i;terms.push(HEX[d]+"·"+b+"^{"+p+"}");val+=d*Math.pow(b,p);});
  var fv=0;if(fd){terms.push(HEX[fdig]+"·"+b+"^{−1}");fv=fdig/b;}
  var txt=digs.map(function(d){return HEX[d];}).join("")+(fd?"."+HEX[fdig]:"");
  return {q:["Convert **"+txt+sub(b)+"** to decimal."],a:["Multiply each digit by its weight (a power of "+b+") and add:",{code:{text:terms.join(" + ").replace(/\^\{([^}]*)\}/g,"^$1"),cap:"Digit × weight, from the left."}},
    digs.map(function(d,i){return d*Math.pow(b,L-1-i);}).concat(fd?[fv]:[]).join(" + ")+" = **"+(val+fv)+"**."]};
};

GEN.N3=function(){
  var ib="1";for(var i=R(7,12);i>0;i--)ib+=R(0,1);var fb="";for(var j=R(2,5);j>0;j--)fb+=R(0,1);if(fb.slice(-1)==="0")fb=fb.slice(0,-1)+"1";
  function groups(k){var a=ib;while(a.length%k)a="0"+a;var f=fb;while(f.length%k)f+="0";return {i:a.match(new RegExp(".{"+k+"}","g")),f:f.match(new RegExp(".{"+k+"}","g"))};}
  var g8=groups(3),g16=groups(4);
  function val(g){return g.i.map(function(x){return HEX[parseInt(x,2)];}).join("").replace(/^0+(?=.)/,"")+"."+g.f.map(function(x){return HEX[parseInt(x,2)];}).join("");}
  function bf(g,k,cap){return {bitfield:{fields:g.i.concat(g.f).map(function(x,n){return {name:HEX[parseInt(x,2)]+(n===g.i.length-1?" ·":""),w:k,val:x};}),cap:cap}};}
  return {q:["Convert **"+ib+"."+fb+"₂** to octal and to hexadecimal without going through decimal."],a:[
    "Group the bits **starting at the binary point**: to the left for the whole part, to the right for the fraction. Pad with 0s on the outside only.",
    {h:"Octal: groups of 3"},bf(g8,3,"Each 3-bit group is one octal digit."),"**"+ib+"."+fb+"₂ = "+val(g8)+"₈**",
    {h:"Hexadecimal: groups of 4"},bf(g16,4,"Each 4-bit group is one hex digit."),"**"+ib+"."+fb+"₂ = "+val(g16)+"₁₆**",
    {note:"A common slip is padding the fraction on the left (.11 → .011). Fraction groups are padded on the right: .11 → .110."}]};
};

function sm(x,n){return x<0?"1"+bin(-x,n-1):bin(x,n);}
function one(x,n){return x<0?bin(Math.pow(2,n)-1+x,n):bin(x,n);}
function two(x,n){return bin(x,n);}
GEN.N4=function(){
  var n=8,x=-R(5,120);
  if(Math.random()<0.5){
    return {q:["Write **"+x+"** in 8-bit sign-and-magnitude and in 8-bit 1s complement."],a:[
      "+"+(-x)+" = **"+bin(-x,8)+"**.",
      "Sign-and-magnitude: set the sign bit to 1 and keep the magnitude: **"+sm(x,8)+"**.",
      "1s complement: invert every bit of +"+(-x)+": **"+one(x,8)+"**.",
      {table:{head:["representation","bits","range in 8 bits"],rows:[["sign-and-magnitude",sm(x,8),"−127 … +127 (two zeros)"],["1s complement",one(x,8),"−127 … +127 (two zeros)"]]}}]};
  }
  var pat="1"+bin(R(0,127),7),u=parseInt(pat,2),vs=-(u-128),vo=-(255-u),vt=u-256;
  return {q:["The 8-bit pattern **"+pat+"** is a signed number. What is its value in sign-and-magnitude, in 1s complement and in 2s complement?"],a:[
    "The sign bit is 1, so it is negative in all three.",
    {table:{head:["representation","how to read it","value"],rows:[["sign-and-magnitude","magnitude = the other 7 bits "+pat.slice(1)+" = "+(-vs),String(vs)],["1s complement","invert all bits: "+bin(255-u,8)+" = "+(-vo),String(vo)],["2s complement","invert and add 1: "+bin(256-u,8)+" = "+(-vt)+" (or −128 + "+(u-128)+")",String(vt)]]}},
    "**"+vs+", "+vo+", "+vt+"**."]};
};
GEN.N5=function(){
  var n=pick([6,8,8,10]),lo=-Math.pow(2,n-1),x=-R(3,-lo);
  var p=bin(-x,n),inv=p.replace(/./g,function(c){return c==="1"?"0":"1";});
  var q=Math.random()<0.5?["Write **"+x+"** in "+n+"-bit 2s complement, and give the range of "+n+"-bit 2s-complement numbers."]:["Write **"+x+"** in "+n+"-bit 2s complement using the shortcut \"copy up to the first 1 from the right, then invert\". Check by reading it back."];
  var k=p.lastIndexOf("1");
  return {q:q,a:[
    "+"+(-x)+" = **"+p+"**.","Invert every bit: "+inv+". Add 1: **"+two(x,n)+"**.",
    {code:{text:"  "+p+"   (+"+(-x)+")\n  "+inv+"   invert\n+ "+"0".repeat(n-1)+"1\n  "+"-".repeat(n)+"\n  "+two(x,n)+"   ("+x+")",cap:"Invert and add 1."}},
    "Shortcut: keep the bits from the right up to and including the first 1 ("+p.slice(k)+"), invert the rest ("+inv.slice(0,k)+"): same result.",
    "Check: −2^{"+(n-1)+"} + "+(parseInt(two(x,n),2)-Math.pow(2,n-1))+" = "+x+" ✓.",
    "Range in "+n+" bits: **"+lo+" … "+(-lo-1)+"**, with only one zero."]};
};
GEN.N6=function(){
  var n=8,want=Math.random()<0.45,a,b,op=pick(["+","+","−"]);
  for(var t=0;t<200;t++){a=R(-128,127);b=R(-120,120);var r=op==="+"?a+b:a-b;var ov=r<-128||r>127;if(ov===want&&Math.abs(a)>8&&Math.abs(b)>8)break;}
  var B=op==="+"?b:-b;if(B===128){B=127;b=op==="+"?127:-127;}
  var A=(a+256)%256,BB=(B+256)%256,c=0,cin=[],s=0;
  for(var i=0;i<n;i++){var x=(A>>i)&1,y=(BB>>i)&1;cin[i]=c;s|=(x^y^c)<<i;c=(x&y)|(x&c)|(y&c);}
  var carries="";for(var j=n-1;j>=0;j--)carries+=cin[j];
  var cOut=c,ov=cin[n-1]!==cOut,val=s>=128?s-256:s,truth=a+B;
  var a2=[];
  if(op==="−")a2.push("Subtraction is addition of the 2s complement: "+a+" − ("+b+") = "+a+" + ("+B+").");
  a2=a2.concat([
    a+" = **"+bin(A,8)+"**, "+B+" = **"+bin(BB,8)+"**.",
    {code:{text:"carries "+carries+"\n        "+bin(A,8)+"   ("+a+")\n      + "+bin(BB,8)+"   ("+B+")\n        --------\n      "+cOut+" "+bin(s,8)+"   carry out "+cOut+" is discarded",cap:"Column addition from the right; the top row shows the carry into each column."}},
    "Carry **into** the sign bit = "+cin[n-1]+", carry **out of** it = "+cOut+". They are "+(ov?"different":"equal")+".",
    ov?"**Overflow**: the true result "+truth+" is outside −128 … 127, and the 8-bit result "+bin(s,8)+" reads as "+val+".":"**No overflow**: the result "+bin(s,8)+" = **"+val+"** is correct.",
    {note:"Overflow can only happen when both operands have the same sign and the result's sign is different."}]);
  return {q:["In 8-bit 2s complement, compute **"+a+" "+op+" "+(op==="−"&&b<0?"("+b+")":b)+"**. Show the carries and say whether overflow occurs."],a:a2};
};
GEN.N7=function(){
  var m="1";for(var i=0;i<4;i++)m+=R(0,1);if(Math.random()<0.4)m=m.slice(0,3)+"00";
  var e=R(-3,4),neg=Math.random()<0.5,mv=parseInt(m,2)/32,val=mv*Math.pow(2,e);
  var bstr;if(e>=0){var all=m;var ip=all.slice(0,e)||"0",fp=all.slice(e).replace(/0+$/,"");bstr=ip.replace(/^0+(?=.)/,"")+(fp?"."+fp:"");}
  else{bstr="0."+"0".repeat(-e)+m.replace(/0+$/,"");}
  var es=bin(e,4),signb=neg?"1":"0",dec=(neg?"−":"")+val;
  var fields={bitfield:{fields:[{name:"sign",w:1,val:signb},{name:"mantissa 0.1…",w:5,val:m},{name:"exponent "+e,w:4,val:es}],cap:"1-bit sign, 5-bit normalised mantissa, 4-bit 2s-complement exponent."}};
  if(Math.random()<0.6){
    return {q:["Store **"+dec+"** in the format: 1-bit sign, 5-bit normalised mantissa (0.1xxxx), 4-bit exponent in 2s complement."],a:[
      "Convert the magnitude: "+val+" = **"+bstr+"₂**.","Normalise so that it reads 0.1…: "+bstr+" = **0."+m.replace(/0+$/,"")+" × 2^{"+e+"}**.",
      "Sign "+signb+(neg?" (negative)":" (positive)")+"; mantissa "+m+" (pad with 0s on the right); exponent "+e+" in 4-bit 2s complement = "+es+".",fields,"**"+signb+" "+m+" "+es+"**"]};
  }
  return {q:["A number is stored as **"+signb+" "+m+" "+es+"** (1-bit sign, 5-bit normalised mantissa, 4-bit 2s-complement exponent). What is it in decimal?"],a:[
    fields,"Exponent "+es+" = **"+e+"**. Mantissa 0."+m+"₂ = "+mv+".","Value = "+(neg?"−":"")+mv+" × 2^{"+e+"} = **"+dec+"**."]};
};
GEN.N8=function(){
  if(Math.random()<0.5){
    var n=R(105,987),ds=String(n).split(""),bcd=ds.map(function(d){return bin(+d,4);});
    return {q:["Write **"+n+"** in BCD and in binary. Which one needs more bits?"],a:[
      {bitfield:{fields:ds.map(function(d,i){return {name:d,w:4,val:bcd[i]};}),cap:"BCD: each decimal digit gets its own 4 bits."}},
      "BCD: **"+bcd.join(" ")+"** ("+bcd.length*4+" bits).","Binary: "+n+" = **"+n.toString(2)+"** ("+n.toString(2).length+" bits).",
      "BCD needs "+(bcd.length*4-n.toString(2).length)+" more bits here, because 6 of the 16 codes per digit (1010–1111) are never used."]};
  }
  var ch=pick("ABCDEFGHKMPRSTWZabdeghkmrt0123456789".split("")),code=ch.charCodeAt(0),b=bin(code,7),ones=b.split("").filter(function(c){return c==="1";}).length;
  var ev=ones%2?"1":"0",od=ones%2?"0":"1";
  return {q:["The ASCII code of '"+ch+"' is "+code+" (decimal). Write the 7-bit code, then the 8-bit code with an **even** parity bit and with an **odd** parity bit in front."],a:[
    code+" = **"+b+"** (0x"+code.toString(16).toUpperCase()+"). It contains "+ones+" ones.",
    {table:{head:["parity","parity bit","8-bit code"],rows:[["even (total number of 1s even)",ev,ev+b],["odd (total number of 1s odd)",od,od+b]]}},
    {note:"Parity detects any odd number of flipped bits, but two flips cancel out and go unnoticed."}]};
};

/* ---- Boolean functions ---- */
var V3=["A","B","C"],V4=["A","B","C","D"];
function randomFn(n,minOnes,maxOnes,dcCount){
  var N=1<<n,ms,dc;
  for(var t=0;t<500;t++){
    var all=shuffle(Array.apply(null,{length:N}).map(function(_,i){return i;}));
    var k=R(minOnes,maxOnes);ms=all.slice(0,k).sort(function(a,b){return a-b;});dc=(dcCount?all.slice(k,k+dcCount):[]).sort(function(a,b){return a-b;});
    var r=window.CA_QM(ms,dc,n);if(r.cover.length>=2&&r.cover.length<=4&&r.primes.length>=r.cover.length)return {ms:ms,dc:dc,r:r};
  }
  return {ms:ms,dc:dc,r:window.CA_QM(ms,dc,n)};
}
function T(p,names,pos){return window.CA_TERM(p,names,pos);}
function sop(r,names){return r.cover.map(function(p){return T(p,names);}).join(" + ");}
function isEss(r,p){return r.ess.some(function(q){return q[0]===p[0]&&q[1]===p[1];});}
GEN.B3=function(){
  var n=3,f=randomFn(n,3,5,0),N=8,names=V3;
  var terms=f.r.primes.slice(0,Math.min(3,f.r.primes.length));
  // build the question from a non-minimal but correct SOP: the cover plus possibly a redundant prime
  var expr=f.r.cover.map(function(p){return T(p,names);});
  var zeros=[];for(var m=0;m<N;m++)if(f.ms.indexOf(m)<0)zeros.push(m);
  var rows=[];for(m=0;m<N;m++)rows.push([bin(m,3)[0],bin(m,3)[1],bin(m,3)[2],f.ms.indexOf(m)>=0?"1":"0","m"+sub(m)]);
  return {q:["F(A, B, C) = **"+expr.join(" + ")+"**. Write F as a sum of minterms Σm(…) and as a product of maxterms ΠM(…)."],a:[
    "Each product term covers the rows where its literals are true. A missing variable means both values: "+f.r.cover.map(function(p){return T(p,names)+" covers m"+f.r.cells(p).map(sub).join(", m");}).join("; ")+".",
    {table:{head:["A","B","C","F","minterm"],rows:rows}},
    "**F = Σm("+f.ms.join(", ")+") = ΠM("+zeros.join(", ")+")**",
    {note:"The maxterm list is exactly the minterm numbers that are missing: together they make 0 … 7."}]};
};
function kmapQ(n,withDc,pos){
  var names=n===3?V3:V4,N=1<<n,f=randomFn(n,n===3?3:5,n===3?5:9,withDc?R(1,3):0),r=f.r;
  var groups=r.cover.map(function(p){return {cells:r.cells(p),label:T(p,names)+(isEss(r,p)?" (essential)":"")};});
  var a=[{kmap:{vars:names,ones:f.ms,dc:f.dc,groups:groups,cap:"One minimal grouping. Groups may wrap around the edges."}},
    "Prime implicants: "+r.primes.map(function(p){return T(p,names)+(isEss(r,p)?" (essential)":"");}).join(", ")+".",
    r.ess.length?"Take the essential ones first: each covers a 1 that no other prime implicant covers.":"No prime implicant is essential here, so choose the cheapest set that covers every 1.",
    "**F = "+sop(r,names)+"**"+(r.cover.length>r.ess.length?" (if your cover is different but has the same number of terms and literals, it is also correct)":"")+"."];
  if(f.dc.length)a.splice(1,0,"The X cells (don't-cares) are used only where they make a group bigger.");
  var q="Use a K-map to find the minimal SOP of **F("+names.join(", ")+") = Σm("+f.ms.join(", ")+")"+(f.dc.length?" + d("+f.dc.join(", ")+")":"")+"**. List the prime implicants and say which are essential.";
  if(pos){
    var zeros=[];for(var m=0;m<N;m++)if(f.ms.indexOf(m)<0&&f.dc.indexOf(m)<0)zeros.push(m);
    if(zeros.length){var rp=window.CA_QM(zeros,f.dc,n);
      a.push({h:"Minimal POS: group the 0s"});
      a.push({kmap:{vars:names,ones:f.ms,dc:f.dc,showZeros:true,groups:rp.cover.map(function(p){return {cells:rp.cells(p),label:T(p,names,true)};}),cap:"Group the 0s, then complement each group's literals."}});
      a.push("Grouping the 0s gives F' = "+sop(rp,names)+". By De Morgan, **F = "+rp.cover.map(function(p){return T(p,names,true);}).join("")+"**.");
      q+=" Then find the minimal POS.";}
  }
  return {q:[q],a:a};
}
GEN.K2=function(){return kmapQ(pick([3,3,4]),false,false);};
GEN.K3=function(){return kmapQ(4,false,false);};
GEN.K4=function(){return kmapQ(pick([3,4,4]),true,true);};
GEN.G2=function(){
  var f=randomFn(3,3,5,0),r=f.r,names=V3,terms=r.cover.map(function(p){return T(p,names);});
  var nodes=[],wires=[],multi=terms.filter(function(t){return t.indexOf("·")>=0;});
  terms.forEach(function(t,i){nodes.push({id:"t"+i,label:t.indexOf("·")>=0?"NAND\n"+t.replace(/·/g,", "):"input\n"+(t.slice(-1)==="'"?t.slice(0,-1):t+"'"),x:10,y:10+i*58,w:110,h:46});wires.push(["t"+i,"o"]);});
  nodes.push({id:"o",label:"NAND\nF",x:200,y:10+(terms.length-1)*29,w:90,h:46,hi:1});
  return {q:["Implement **F = "+terms.join(" + ")+"** using only NAND gates. Assume each input and its complement are available. How many gates?"],a:[
    "Start from the SOP and double-complement: F = (F')' = ((T₁)'·(T₂)'·…)' by De Morgan. So a two-level AND–OR circuit becomes **NAND–NAND** with the same wiring.",
    "Each product term with 2 or more literals becomes a first-level NAND. A single-literal term x goes into the output NAND as x' (because NAND inverts it back).",
    {blocks:{w:300,h:Math.max(80,terms.length*58+14),nodes:nodes,wires:wires,cap:"First level: one NAND per product term. Second level: one NAND replaces the OR."}},
    "F = ("+terms.map(function(t){return t.indexOf("·")>=0?"("+t+")'":(t.slice(-1)==="'"?t.slice(0,-1):t+"'");}).join(" · ")+")'",
    "**"+(multi.length+1)+" NAND gate"+(multi.length?"s":"")+"**: "+multi.length+" in the first level and 1 output gate."]};
};
function D(a){return a.map(function(m){return "D"+sub(m);});}
GEN.M1=function(){
  var ms=shuffle([0,1,2,3,4,5,6,7]).slice(0,R(2,6)).sort(function(a,b){return a-b;}),zeros=[0,1,2,3,4,5,6,7].filter(function(m){return ms.indexOf(m)<0;});
  var useNor=ms.length>4;
  return {q:["Implement **F(A, B, C) = Σm("+ms.join(", ")+")** with one 3-to-8 decoder and one extra gate. A is the most significant input."],a:[
    "A 3-to-8 decoder makes every minterm: output Dᵢ is 1 exactly when ABC = i. So F is the OR of the outputs listed in Σm.",
    {blocks:{w:320,h:150,nodes:[{id:"in",label:"A B C",x:6,y:52,w:60,h:40},{id:"d",label:"3-to-8\ndecoder",x:96,y:44,w:90,h:56},{id:"g",label:useNor?"NOR of\n"+D(zeros).join(", "):"OR of\n"+D(ms).join(", "),x:212,y:44,w:100,h:56,hi:1}],wires:[["in","d"],["d","g",useNor?zeros.length+" outputs":ms.length+" outputs"]],cap:"Decoder outputs feed one gate."}},
    useNor?"F has "+ms.length+" ones but only "+zeros.length+" zeros, so it is cheaper to NOR the outputs that are 0: F' = "+D(zeros).join(" + ")+", so **F = ("+D(zeros).join(" + ")+")'**.":"**F = "+D(ms).join(" + ")+"** (an OR gate with "+ms.length+" inputs)."]};
};
GEN.M2=function(){
  var ms=shuffle([0,1,2,3,4,5,6,7]).slice(0,R(3,5)).sort(function(a,b){return a-b;});
  var rows=[],ins=[];
  for(var s=0;s<4;s++){var f0=ms.indexOf(2*s)>=0?1:0,f1=ms.indexOf(2*s+1)>=0?1:0,I=f0===f1?String(f0):(f1?"C":"C'");ins.push(I);rows.push([bin(s,2),"m"+sub(2*s)+" , m"+sub(2*s+1),String(f0),String(f1),"I"+sub(s)+" = "+I]);}
  return {q:["Implement **F(A, B, C) = Σm("+ms.join(", ")+")** with a 4-to-1 multiplexer. Use A and B as the select lines, and give each data input as 0, 1, C or C'."],a:[
    "With AB fixed, F depends only on C. Look at each pair of rows (C = 0 and C = 1):",
    {table:{head:["AB","rows","F at C = 0","F at C = 1","data input"],rows:rows}},
    "Rule: 0 0 → 0, 1 1 → 1, 0 1 → C, 1 0 → C'.",
    {blocks:{w:320,h:150,nodes:[{id:"i",label:"I₀ = "+ins[0]+"\nI₁ = "+ins[1]+"\nI₂ = "+ins[2]+"\nI₃ = "+ins[3],x:6,y:20,w:110,h:96},{id:"m",label:"4-to-1\nMUX",x:150,y:40,w:80,h:56,hi:1},{id:"f",label:"F",x:262,y:50,w:50,h:36}],wires:[["i","m"],["m","f"]],cap:"Select lines S₁S₀ = AB."}},
    "**I₀ = "+ins[0]+", I₁ = "+ins[1]+", I₂ = "+ins[2]+", I₃ = "+ins[3]+"**."]};
};
GEN.A1=function(){
  var x=R(3,15),y=R(3,15),X=bin(x,4),Y=bin(y,4),i;
  var bitsRows=[];
  var cs=[0,0,0,0,0];for(i=0;i<4;i++){var a=(x>>i)&1,b=(y>>i)&1,s=a^b^cs[i];cs[i+1]=(a&b)|(cs[i]&(a^b));bitsRows.push(["FA"+i,String(a),String(b),String(cs[i]),String(s),String(cs[i+1])]);}
  var S=(x+y)&15,C4=cs[4];
  return {q:["A 4-bit ripple-carry adder adds X = **"+X+"** and Y = **"+Y+"** with C₀ = 0. Give S, C₄ and every internal carry. Then write S and C of a full adder as Boolean expressions."],a:[
    "Each full adder computes **S = x ⊕ y ⊕ cᵢₙ** and **C = xy + (x ⊕ y)cᵢₙ**. Start at bit 0 and pass the carry left.",
    {table:{head:["stage","x","y","cᵢₙ","S","cₒᵤₜ"],rows:bitsRows}},
    "**S = "+bin(S,4)+", C₄ = "+C4+"**. Check: "+x+" + "+y+" = "+(x+y)+" = "+C4+bin(S,4)+"₂ ✓."]};
};
/* ---- MIPS ---- */
var RN=["$zero","$at","$v0","$v1","$a0","$a1","$a2","$a3","$t0","$t1","$t2","$t3","$t4","$t5","$t6","$t7","$s0","$s1","$s2","$s3","$s4","$s5","$s6","$s7","$t8","$t9","$k0","$k1","$gp","$sp","$fp","$ra"];
function reg(){return pick(RN.slice(8,24));}
function randInstr(){
  var k=R(0,5),a=reg(),b=reg(),c=reg();
  if(k===0)return pick(["add","sub","and","or","slt"])+" "+a+", "+b+", "+c;
  if(k===1)return pick(["sll","srl"])+" "+a+", "+b+", "+R(1,8);
  if(k===2)return pick(["addi","slti"])+" "+a+", "+b+", "+R(-60,200);
  if(k===3)return pick(["andi","ori"])+" "+a+", "+b+", "+R(1,255);
  return pick(["lw","sw"])+" "+a+", "+4*R(0,30)+"("+b+")";
}
function fieldsViz(r){return {bitfield:{fields:r.f.fields.map(function(x){return {name:x[0]+" = "+x[2],w:x[1],val:bin(x[2],x[1])};}),hex:r.hex}};}
function regName(n){return RN[n]+" ($"+n+")";}
GEN.P6=function(){
  var ins=randInstr(),r=window.CA_ENCODE(ins);
  if(Math.random()<0.5){
    return {q:["Encode **"+ins+"** as 32-bit MIPS machine code. Give the format, every field, and the result in hex."],a:[
      "Format: **"+r.f.fmt+"-format**."+(r.f.note?" "+r.f.note:""),fieldsViz(r),
      "Binary: "+grp(r.bin,4)+".","**"+r.hex+"**"]};
  }
  var F=r.f.fields;
  var a=["Hex → binary: "+grp(r.bin,4)+".","The opcode (first 6 bits) is "+bin(F[0][2],6)+" = "+F[0][2]+(F[0][2]===0?", so it is an **R-format** instruction and the funct field names the operation.":", so it is an **I-format** instruction."),fieldsViz(r)];
  if(r.f.fmt==="R")a.push("funct "+F[5][2]+" with rs = "+F[1][2]+", rt = "+F[2][2]+", rd = "+F[3][2]+", shamt = "+F[4][2]+".");
  else a.push("rs = "+F[1][2]+", rt = "+F[2][2]+", immediate = "+F[3][2]+".");
  a.push("**"+ins+"**");
  return {q:["Decode the MIPS machine code **"+r.hex+"** into an assembly instruction."],a:a};
};
GEN.P7=function(){
  var pc=0x00400000+4*R(4,60),k=R(-12,20);if(k===0)k=3;var target=pc+4+4*k,ins=pick(["beq","bne"])+" "+reg()+", "+reg()+", LOOP";
  if(Math.random()<0.6){
    var h=function(v){return "0x"+v.toString(16).toUpperCase().padStart(8,"0");};
    return {q:["The instruction **"+ins+"** is at address **"+h(pc)+"** and LOOP is at **"+h(target)+"**. What goes in the 16-bit immediate field?"],a:[
      "Branches are **PC-relative**, counted in words from the **next** instruction: immediate = (target − (PC + 4)) ÷ 4.",
      "("+h(target)+" − "+h(pc+4)+") ÷ 4 = "+(4*k)+" ÷ 4 = **"+k+"**.",
      {bitfield:{fields:[{name:"opcode",w:6,val:ins.indexOf("beq")===0?"000100":"000101"},{name:"rs",w:5,val:"…"},{name:"rt",w:5,val:"…"},{name:"immediate = "+k,w:16,val:bin(k,16)}],cap:"A negative offset is stored in 16-bit 2s complement."}},
      "Immediate = **"+k+"** = "+bin(k,16)+"."+(k<0?" (negative: the branch goes back)":"")]};
  }
  var addr=4*R(16,4000);
  return {q:["Encode **j "+addr+"** (decimal byte address). What is the 26-bit target field, and the machine code in hex?"],a:[
    "J-format keeps the word address: target field = "+addr+" ÷ 4 = **"+(addr/4)+"**. The top 4 bits of the jump address come from PC + 4, and the low 2 bits are always 00.",
    fieldsViz(window.CA_ENCODE("j "+addr)),"**"+window.CA_ENCODE("j "+addr).hex+"**"]};
};
GEN.P2=function(){
  var base=0x10010000+16*R(0,200),i=R(2,40),H=function(v){return "0x"+v.toString(16).toUpperCase().padStart(8,"0");};
  var arr=pick(["A","B","save","data"]),r=pick(["$s3","$s4","$s6","$a0"]),d=pick(["$t0","$t1","$t2"]);
  return {q:["int "+arr+"[100] starts at "+H(base)+", and its base address is in "+r+". What is the byte address of **"+arr+"["+i+"]**, and which single instruction loads it into "+d+"?"],a:[
    "An int is one word = 4 bytes, so element i is at base + 4i.",
    "Address = "+H(base)+" + 4·"+i+" = "+H(base)+" + "+(4*i)+" = **"+H(base+4*i)+"**.",
    {code:{text:"lw "+d+", "+(4*i)+"("+r+")    # "+d+" = "+arr+"["+i+"]",cap:"The offset is a byte offset: 4 × index."}},
    {note:"Writing lw "+d+", "+i+"("+r+") is the classic mistake: MIPS addresses bytes, not words."}]};
};
var CT=[
  function(v){return {c:v.f+" = ("+v.g+" + "+v.h+") − ("+v.i+" + "+v.j+");",m:["add $t0, "+v.G+", "+v.H+"     # t0 = "+v.g+" + "+v.h,"add $t1, "+v.I+", "+v.J+"     # t1 = "+v.i+" + "+v.j,"sub "+v.F+", $t0, $t1     # "+v.f+" = t0 − t1"]};},
  function(v){var k=R(2,30);return {c:v.f+" = "+v.g+" − ("+v.h+" + "+k+");",m:["addi $t0, "+v.H+", "+k+"     # t0 = "+v.h+" + "+k,"sub "+v.F+", "+v.G+", $t0     # "+v.f+" = "+v.g+" − t0"]};},
  function(v){var s=pick([1,2,3,4]);return {c:v.f+" = ("+v.g+" << "+s+") + "+v.h+";",m:["sll $t0, "+v.G+", "+s+"     # t0 = "+v.g+" · "+Math.pow(2,s),"add "+v.F+", $t0, "+v.H+"     # "+v.f+" = t0 + "+v.h]};},
  function(v){var a=R(1,30),b=R(1,30);return {c:"A["+a+"] = "+v.h+" + A["+b+"];   // A's base is in $s3",m:["lw $t0, "+(4*b)+"($s3)     # t0 = A["+b+"]","add $t0, "+v.H+", $t0     # t0 = "+v.h+" + A["+b+"]","sw $t0, "+(4*a)+"($s3)     # A["+a+"] = t0"]};},
  function(v){var op=pick(["==","!="]);return {c:"if ("+v.i+" "+op+" "+v.j+") "+v.f+" = "+v.g+" + "+v.h+"; else "+v.f+" = "+v.g+" − "+v.h+";",m:[(op==="=="?"bne ":"beq ")+v.I+", "+v.J+", Else   # skip the then-part when the condition is false","add "+v.F+", "+v.G+", "+v.H,"j Exit","Else: sub "+v.F+", "+v.G+", "+v.H,"Exit:"]};},
  function(v){return {c:"if ("+v.g+" < "+v.h+") "+v.f+" = "+v.i+"; else "+v.f+" = "+v.j+";",m:["slt $t0, "+v.G+", "+v.H+"     # t0 = 1 if "+v.g+" < "+v.h,"beq $t0, $zero, Else","add "+v.F+", "+v.I+", $zero","j Exit","Else: add "+v.F+", "+v.J+", $zero","Exit:"]};},
  function(v){var k=R(1,9);return {c:"while (save["+v.i+"] == "+v.j+") "+v.i+" += "+k+";   // save's base is in $s6",m:["Loop: sll $t1, "+v.I+", 2     # t1 = 4·"+v.i,"add $t1, $t1, $s6     # address of save["+v.i+"]","lw $t0, 0($t1)","bne $t0, "+v.J+", Exit","addi "+v.I+", "+v.I+", "+k,"j Loop","Exit:"]};}
];
function ctask(which){
  var regs=shuffle(["$s0","$s1","$s2","$s3","$s4","$s5"]).slice(0,5),names=["f","g","h","i","j"],v={};
  if(which>=3){regs=["$s0","$s1","$s2","$s3","$s4"];}
  names.forEach(function(n,k){v[n]=n;v[n.toUpperCase()]=regs[k];});
  var t=CT[which](v);
  return {q:["Translate to MIPS. "+names.map(function(n,k){return n+" → "+regs[k];}).join(", ")+".",{code:{text:t.c}}],a:[
    which>=4?"Test the **opposite** condition and branch past the code you skip; MIPS has beq and bne, and slt for less-than.":"Break the expression into steps of one operation each and keep partial results in temporaries ($t0, $t1).",
    {code:{text:t.m.join("\n"),cap:"One possible answer; other register choices are fine if the result is the same."}}]};
}
GEN.P3=function(){return ctask(R(0,2));};
GEN.P4=function(){return ctask(3);};
GEN.P5=function(){return ctask(R(4,6));};


/* ---- ISA and datapath (Lec 11–12) ---- */
GEN.D1=function(){
  var ops=[["+","Add"],["−","Sub"]],o1=pick(ops),o2=pick(ops),v=shuffle(["A","B","C","E","F"]).slice(0,3),dst=pick(["D","X","Y"]);
  var expr=dst+" = ("+v[0]+" "+o1[0]+" "+v[1]+") "+o2[0]+" "+v[2];
  var st=["Push "+v[0],"Push "+v[1],o1[1],"Push "+v[2],o2[1],"Pop "+dst],ac=["Load "+v[0],o1[1]+" "+v[1],o2[1]+" "+v[2],"Store "+dst];
  var ls=["Load R1, "+v[0],"Load R2, "+v[1],o1[1]+" R3, R1, R2","Load R4, "+v[2],o2[1]+" R5, R3, R4","Store R5, "+dst],mm=[o1[1]+" "+dst+", "+v[0]+", "+v[1],o2[1]+" "+dst+", "+dst+", "+v[2]];
  var n=Math.max(st.length,ac.length,ls.length,mm.length),rows=[];for(var i=0;i<n;i++)rows.push([st[i]||"",ac[i]||"",ls[i]||"",mm[i]||""]);
  return {q:["Write **"+expr+"** for a stack, an accumulator, a load-store and a memory-memory architecture, in the style of the lecture's C = A + B example. Which needs the fewest instructions?"],a:[
    {table:{head:["Stack","Accumulator","Load-store","Memory-memory"],rows:rows}},
    "Stack: operations take the top two values (first pushed − second pushed). Accumulator: one operand is always the accumulator. Load-store: only Load and Store touch memory. Memory-memory: all operands in memory.",
    "**Memory-memory needs the fewest (2)**, load-store the most (6): load-store trades more instructions for simple, fast hardware."]};
};
GEN.D2=function(){
  var k=R(0,2);
  if(k===0){var bits=pick([16,20,24,30,32]),pw=bits;return {q:["A byte-addressable machine has a **"+bits+"-bit** address bus. How many locations can it address, and how much memory is that?"],a:["k-bit address → **2^{"+bits+"}** locations.","2^{"+bits+"} = "+Math.pow(2,bits).toLocaleString("en-US")+" bytes = **"+(bits>=30?Math.pow(2,bits-30)+" GiB":bits>=20?Math.pow(2,bits-20)+" MiB":Math.pow(2,bits-10)+" KiB")+"**."]};}
  var w=[];for(var i=0;i<4;i++)w.push(HEX[R(0,15)]+HEX[R(0,15)]);var base=4*R(10,250),little=Math.random()<0.5,ask=R(0,3);
  var rows=w.map(function(b,i){return [String(base+i),b,w[3-i]];});
  return {q:["The word **0x"+w.join("")+"** is stored at address "+base+" on a **"+(little?"little":"big")+"-endian** machine. Which byte is at address "+(base+ask)+"? Show all four addresses."],a:[
    (little?"Little-endian: the **least** significant byte (0x"+w[3]+") goes to the lowest address.":"Big-endian: the **most** significant byte (0x"+w[0]+") goes to the lowest address."),
    {table:{head:["Address","Big-endian","Little-endian"],rows:rows}},
    "Address "+(base+ask)+" holds **0x"+(little?w[3-ask]:w[ask])+"**."]};
};
GEN.D3=function(){
  var W=pick([16,16,20,24]),f=pick([4,5,6]),ab=W-2*f;
  if(ab<3)return GEN.D3();
  var tot=Math.pow(2,ab),a=R(Math.floor(tot*0.6),tot-2),free=tot-a,b=free*Math.pow(2,f);
  var three=Math.random()<0.4;
  var q="Fixed-length **"+W+"-bit** instructions, operands of **"+f+" bits**. Type A has 2 operands, type B has 1 operand"+(three?", type C has none":"")+". There are **"+a+"** type-A instructions."+(three?" If type B uses "+(b-1)+" opcodes, how many type-C instructions are possible?":" With an expanding opcode, what is the largest number of type-B instructions?");
  var ans=["Type A: opcode = "+W+" − 2·"+f+" = **"+ab+" bits** → 2^{"+ab+"} = "+tot+" values; "+a+" used, so **"+free+"** are free prefixes.","Type B drops one operand, freeing "+f+" bits: (2^{"+ab+"} − "+a+") · 2^{"+f+"} = "+free+" · "+Math.pow(2,f)+" = **"+b+"** type-B instructions at most.",
    {bitfield:{fields:[{name:"opcode",w:ab,val:ab+" bits"},{name:"operand",w:f,val:f},{name:"operand",w:f,val:f}],cap:"Type A"}},{bitfield:{fields:[{name:"opcode (expanded)",w:ab+f,val:(ab+f)+" bits"},{name:"operand",w:f,val:f}],cap:"Type B"}}];
  if(three){ans.push("Type B uses "+(b-1)+" of its "+b+" codes, leaving **1** prefix. Type C drops the last operand: 1 · 2^{"+f+"} = **"+Math.pow(2,f)+"** type-C instructions.");}
  return {q:[q],a:ans};
};
var DT={add:["R","add","0010","rs + rt"],sub:["R","subtract","0110","rs − rt"],and:["R","AND","0000","rs AND rt"],or:["R","OR","0001","rs OR rt"],slt:["R","slt","0111","1 if rs < rt"],addi:["I","add","0010",""],andi:["I","AND","0000",""],ori:["I","OR","0001",""],lw:["L","add","0010",""],sw:["S","add","0010",""],beq:["B","subtract","0110",""],bne:["B","subtract","0110",""]};
function sigRow(op){var t=DT[op][0];
  if(t==="R")return ["1","0","0","1","0","0",DT[op][1]+" ("+DT[op][2]+")","0"];
  if(t==="I")return ["0","1","0","1","0","0",DT[op][1]+" ("+DT[op][2]+")","0"];
  if(t==="L")return ["0","1","1","1","1","0","add (0010)","0"];
  if(t==="S")return ["X","1","X","0","0","1","add (0010)","0"];
  return ["X","0","X","0","0","0","subtract (0110)",op==="beq"?"isZero":"NOT isZero"];}
var SIGH=["RegDst","ALUSrc","MemToReg","RegWrite","MemRead","MemWrite","ALU op","PCSrc"];
GEN.D5=function(){
  var ops=shuffle(Object.keys(DT)).slice(0,3),ins=ops.map(function(op){var a=reg(),b=reg(),c=reg();var t=DT[op][0];return t==="R"?op+" "+a+", "+b+", "+c:t==="I"?op+" "+a+", "+b+", "+R(1,100):t==="L"||t==="S"?op+" "+a+", "+4*R(0,20)+"("+b+")":op+" "+a+", "+b+", "+R(-8,12);});
  return {q:["Play the controller. Give RegDst, ALUSrc, MemToReg, RegWrite, MemRead, MemWrite, the ALU operation and PCSrc for:",{ul:ins.map(function(x){return "**"+x+"**";})},"(RegDst 1 = rd, ALUSrc 1 = immediate, MemToReg 1 = memory, PCSrc 1 = branch target.)"],a:[
    {table:{head:["Instruction"].concat(SIGH),rows:ins.map(function(x,i){return [x].concat(sigRow(ops[i]));})}},
    "Ask three questions per instruction: does it **write a register** (RegWrite; then which field, RegDst; from where, MemToReg)? Is ALU input 2 a **register or the immediate** (ALUSrc)? Does it **touch memory** (MemRead / MemWrite)?",
    {note:"X means don't care: with RegWrite = 0 nothing is written, so RegDst and MemToReg cannot matter."}]};
};
GEN.D4=function(){
  var k=pick(["add","sub","lw","sw","beq","addi"]),rs=reg(),rt=reg(),rd=reg();while(rt===rs)rt=reg();while(rd===rs||rd===rt)rd=reg();
  var vs=R(-20,120),vt=R(-20,120),pc=0x00400000+4*R(8,200),H=function(v){return "0x"+v.toString(16).toUpperCase().padStart(8,"0");};
  var imm=k==="lw"||k==="sw"?4*R(0,12):k==="beq"?R(-6,9):R(-30,60),ins,rows,fin,mem=R(1,999);
  if(k==="beq"&&Math.random()<0.5)vt=vs;
  if(k==="add"||k==="sub"){var r=k==="add"?vs+vt:vs-vt;ins=k+" "+rd+", "+rs+", "+rt;rows=[["Fetch","read the instruction at PC = "+H(pc)+"; PC + 4 = "+H(pc+4)],["Decode","read "+rs+" = "+vs+" and "+rt+" = "+vt],["ALU",vs+" "+(k==="add"?"+":"−")+" "+vt+" = "+r],["Memory","idle (result passes through)"],["Result write",rd+" ← "+r]];fin=rd+" = "+r+", next PC = "+H(pc+4);}
  else if(k==="addi"){ins="addi "+rt+", "+rs+", "+imm;rows=[["Fetch","PC = "+H(pc)+"; PC + 4 = "+H(pc+4)],["Decode","read "+rs+" = "+vs+"; sign-extend "+imm],["ALU",vs+" + ("+imm+") = "+(vs+imm)],["Memory","idle"],["Result write",rt+" ← "+(vs+imm)+" (RegDst picks rt)"]];fin=rt+" = "+(vs+imm);}
  else if(k==="lw"){var ad=1000+vs*4;vs=ad;ins="lw "+rt+", "+imm+"("+rs+")";rows=[["Fetch","PC = "+H(pc)+"; PC + 4 = "+H(pc+4)],["Decode","read "+rs+" = "+ad+"; sign-extend "+imm],["ALU","address = "+ad+" + "+imm+" = "+(ad+imm)],["Memory","read Mem["+(ad+imm)+"] = "+mem],["Result write",rt+" ← "+mem+" (MemToReg picks memory)"]];fin=rt+" = "+mem;}
  else if(k==="sw"){var ad2=1000+Math.abs(vs)*4;ins="sw "+rt+", "+imm+"("+rs+")";rows=[["Fetch","PC = "+H(pc)+"; PC + 4 = "+H(pc+4)],["Decode","read "+rs+" = "+ad2+" and "+rt+" = "+vt+"; sign-extend "+imm],["ALU","address = "+ad2+" + "+imm+" = "+(ad2+imm)],["Memory","write "+vt+" into Mem["+(ad2+imm)+"]"],["Result write","idle (RegWrite = 0)"]];vs=ad2;fin="Mem["+(ad2+imm)+"] = "+vt;}
  else{var tk=vs===vt,tg=pc+4+imm*4;ins="beq "+rs+", "+rt+", "+imm;rows=[["Fetch","PC = "+H(pc)+"; PC + 4 = "+H(pc+4)],["Decode","read "+rs+" = "+vs+" and "+rt+" = "+vt+"; sign-extend "+imm],["ALU",vs+" − "+vt+" = "+(vs-vt)+" → isZero = "+(tk?1:0)+"; target adder: "+H(pc+4)+" + "+imm+"×4 = "+H(tg)],["Memory","idle"],["Result write","idle; PC ← "+(tk?"target "+H(tg):"PC + 4 = "+H(pc+4))]];fin="next PC = "+(tk?H(tg)+" (taken)":H(pc+4)+" (not taken)");}
  var given=k==="lw"?rs+" = "+vs+", Mem["+(vs+imm)+"] = "+mem:k==="sw"?rs+" = "+vs+", "+rt+" = "+vt:k==="addi"?rs+" = "+vs:rs+" = "+vs+", "+rt+" = "+vt;
  return {q:["The single-cycle datapath executes **"+ins+"** at PC = "+H(pc)+". Given "+given+", say what happens in each of the five stages and give the final result."],a:[
    {table:{head:["Stage","What happens"],rows:rows}},
    "**"+fin+"**",
    {note:k==="beq"?"The target uses PC + 4, not PC, and the offset counts words (× 4).":k==="sw"?"A store writes memory, never a register.":"The memory stage is used only by lw and sw."}]};
};

/* ================= Claude-written questions ================= */
var sampleFn=null;
var ALLOWED="Allowed step objects (use exactly these shapes):\n"+
 '{"table":{"head":["col",...],"rows":[["cell",...],...]}}\n'+
 '{"code":{"text":"multi-line text, for column additions, MIPS code, derivations","cap":"short caption"}}\n'+
 '{"kmap":{"vars":["A","B","C","D"],"ones":[minterm numbers],"dc":[don\'t-care numbers],"groups":[{"cells":[minterm numbers in the group],"label":"term"}],"showZeros":false,"cap":"caption"}}\n'+
 '{"bitfield":{"fields":[{"name":"field name","w":width in bits,"val":"bits as text"}],"hex":"0x...","cap":"caption"}}\n'+
 '{"blocks":{"w":320,"h":160,"nodes":[{"id":"a","label":"text, \\\\n for a new line","x":10,"y":10,"w":100,"h":44,"hi":0}],"wires":[["fromId","toId","optional label"]],"cap":"caption"}} (block diagrams: keep every node inside w×h, nodes at most 110 wide)\n'+
 '{"note":"a common mistake or exam tip"}\n{"h":"a short sub-heading"}';
function topicText(t){var g=G();var ex=(t.exercises||[]).map(function(e,i){return "Exercise "+(i+1)+": "+g.plain(e.q)+"\nAnswer: "+g.bodyText(e.a);}).join("\n\n");
  return "TOPIC "+t.id+": "+g.plain(t.title)+"\nNutshell: "+g.plain(t.nutshell)+"\nExplanation: "+g.bodyText(t.explain||[])+"\nWorked example: "+g.bodyText(t.example||[])+"\n\nExisting exercises (do not copy them):\n"+ex;}
function askClaude(t,level,avoid){
  var prompt="You are writing practice questions for a first-year Computer Architecture course (VGU, Vietnam). Stay inside the lecture material below: same notation, same methods, same level as the exam. Do not introduce methods the lecture does not use.\n\n"+topicText(t)+
   (avoid.length?"\n\nQuestions the student already has for this topic (write something different):\n- "+avoid.join("\n- "):"")+
   "\n\nWrite ONE new question that tests the same method as the exercises with different numbers or a different situation. Difficulty: "+(level==="hard"?"the hardest exam level: combine two steps or add a twist the lecture prepares for":"a typical exam question")+".\n"+
   "Then write the full worked answer key, step by step, the way a teacher would mark it, including the final answer in bold and one common mistake to avoid. Work out every number yourself and check it twice before writing.\n"+
   "Include at least one visual step object that illustrates the solution (a table, K-map, bit field, code block or block diagram).\n\n"+ALLOWED+
   "\n\nText may use **bold**, Unicode subscripts (₂ ₁₆), primes for complements (A'), · for AND, ⊕ for XOR, ^{n} for exponents. No HTML, no LaTeX.\n"+
   'Reply with JSON only: {"q":"the question","steps":[ string or step object, ... ]}';
  return sampleFn.json?sampleFn.json(prompt,{modelTier:"complex",cache:false}):sampleFn(prompt,{modelTier:"complex",cache:false}).then(function(r){var m=/\{[\s\S]*\}/.exec(r.text||"");return JSON.parse(m?m[0]:"null");});
}
function str(x,max){return String(x==null?"":x).slice(0,max||600);}
function cleanStep(s){
  if(typeof s==="string"||typeof s==="number")return str(s,1200);
  if(!s||typeof s!=="object")return null;
  if(s.table&&Array.isArray(s.table.rows))return {table:{head:Array.isArray(s.table.head)?s.table.head.slice(0,10).map(function(c){return str(c,80);}):undefined,rows:s.table.rows.slice(0,40).filter(Array.isArray).map(function(r){return r.slice(0,10).map(function(c){return str(c,120);});})}};
  if(s.code&&s.code.text!=null)return {code:{text:str(s.code.text,2000),cap:s.code.cap?str(s.code.cap,200):undefined}};
  if(s.kmap&&Array.isArray(s.kmap.vars)){var n=Math.min(4,Math.max(2,s.kmap.vars.length)),N=1<<n,ok=function(a){return (Array.isArray(a)?a:[]).map(Number).filter(function(m){return m>=0&&m<N&&Math.floor(m)===m;});};
    return {kmap:{vars:s.kmap.vars.slice(0,n).map(function(v){return str(v,3);}),ones:ok(s.kmap.ones),dc:ok(s.kmap.dc),showZeros:!!s.kmap.showZeros,groups:(Array.isArray(s.kmap.groups)?s.kmap.groups:[]).slice(0,8).map(function(g){return {cells:ok(g&&g.cells),label:str(g&&g.label,40)};}),cap:s.kmap.cap?str(s.kmap.cap,200):undefined}};}
  if(s.bitfield&&Array.isArray(s.bitfield.fields))return {bitfield:{fields:s.bitfield.fields.slice(0,12).map(function(f){return {name:str(f&&f.name,40),w:Math.max(1,Math.min(32,parseInt(f&&f.w,10)||1)),val:str(f&&f.val,40)};}),hex:s.bitfield.hex?str(s.bitfield.hex,20):undefined,cap:s.bitfield.cap?str(s.bitfield.cap,200):undefined}};
  if(s.blocks&&Array.isArray(s.blocks.nodes)){var W=Math.max(120,Math.min(360,+s.blocks.w||320)),H=Math.max(60,Math.min(400,+s.blocks.h||160));
    var nodes=s.blocks.nodes.slice(0,10).map(function(d){var w=Math.max(30,Math.min(150,+d.w||90)),h=Math.max(24,Math.min(120,+d.h||40));return {id:str(d.id,20),label:str(d.label,80),x:Math.max(0,Math.min(W-w,+d.x||0)),y:Math.max(0,Math.min(H-h,+d.y||0)),w:w,h:h,hi:d.hi?1:0};});
    var ids=nodes.map(function(n){return n.id;});
    return {blocks:{w:W,h:H,nodes:nodes,wires:(Array.isArray(s.blocks.wires)?s.blocks.wires:[]).filter(function(w){return Array.isArray(w)&&ids.indexOf(String(w[0]))>=0&&ids.indexOf(String(w[1]))>=0;}).slice(0,16).map(function(w){return [String(w[0]),String(w[1]),w[2]?str(w[2],30):undefined];}),cap:s.blocks.cap?str(s.blocks.cap,200):undefined}};}
  if(s.note)return {note:str(s.note,600)};
  if(s.h)return {h:str(s.h,120)};
  return null;
}

/* ================= bank ================= */
var bank=null;
function load(){if(!bank){var b=G().store(KEY);bank=(b&&Array.isArray(b.items))?b:{items:[]};}return bank;}
function save(){G().store(KEY,bank);}
function add(item){load();bank.items.unshift(item);if(bank.items.length>400)bank.items.length=400;save();}
function gapFor(stage){return BASE[Math.min(stage,BASE.length-1)];}
function gradeItem(id,g){load();var it=bank.items.find(function(x){return x.id===id;});if(!it)return;var r=it.rv||{stage:0};
  if(g===2)r.stage=Math.min((r.stage||0)+1,BASE.length-1);else if(g===0)r.stage=0;
  var gap=g===1?Math.max(1,Math.ceil(gapFor(r.stage)/2)):(g===0?1:gapFor(r.stage));r.due=today()+gap*DAY;r.last=g;r.hist=(r.hist||[]).concat([[iso(today()),g]]).slice(-12);it.rv=r;save();
  if(window.STUDY&&STUDY.grade&&g===0&&(!STUDY.isStudied||STUDY.isStudied(it.topic)))STUDY.grade(it.topic,0);}
function dueItems(){load();var now=today();return bank.items.filter(function(it){return it.rv&&it.rv.due<=now;});}
function toCard(it){var t=G().topicById(it.topic);return {t:t,kind:"bank",bank:it.id,q:G().bodyHTML(it.q)+(it.src==="claude"?"<p class=\"gen-src\">Written by Claude from the lecture material</p>":""),a:G().bodyHTML(it.a)};}

/* ================= view ================= */
var current=null,pending=null;
function genTopics(){return G().topics.filter(function(t){return GEN[t.id]||sampleFn;});}
function render(v){
  var g=G(),parts={};
  g.topics.forEach(function(t){(parts[t.part]=parts[t.part]||[]).push(t);});
  var opts=Object.keys(parts).map(function(p){return "<optgroup label=\""+g.esc(p)+"\">"+parts[p].map(function(t){var ok=GEN[t.id]||sampleFn;return "<option value=\""+t.id+"\""+(ok?"":" disabled")+">"+t.id+" · "+g.esc(g.plain(t.title))+(GEN[t.id]?"":" (Claude)")+"</option>";}).join("")+"</optgroup>";}).join("");
  var h="<p class=\"crumb\">Question generator</p><section class=\"card\"><div class=\"card-head\"><h3>New practice questions</h3></div>"+
   "<p>Pick a topic and get a fresh question of the same type as the lecture's, with a worked answer key. Solve it on paper first, then reveal and grade yourself. Every question is saved in your question bank and comes back in <a href=\"#review\">Review</a> on a spaced schedule.</p>"+
   "<details class=\"how\"><summary>How the questions are made</summary><div class=\"inner\"><p><b>Exact questions</b> (most number-system, K-map, circuit and MIPS topics) are built by code with new numbers and solved by the same algorithms as the tools, so the answer key is always right.</p><p><b>Claude-written questions</b> (topics marked \"Claude\") are written from this topic's lecture notes and exercises. They are usually right, but check anything that looks odd with the tools or the Ask Claude panel.</p><p><b>Why new numbers help:</b> practising one method on varied problems makes it transfer better to unseen exam questions than repeating the same problem (Paas &amp; van Merriënboer, 1994), and a worked answer key teaches more than a bare right/wrong (Shute, 2008).</p></div></details>"+
   "<div class=\"row gen-row\"><label for=\"gnT\">Topic</label><select id=\"gnT\">"+opts+"</select><label for=\"gnL\">Level</label><select id=\"gnL\"><option value=\"exam\">Exam level</option><option value=\"hard\">Harder</option></select>"+
   "<button type=\"button\" class=\"btn\" id=\"gnGo\">New question</button><button type=\"button\" class=\"btn ghost\" id=\"gnMix\">Surprise me (mixed)</button></div>"+
   "<div class=\"gen-area\"></div></section><section class=\"card\"><div class=\"card-head\"><h3>Your question bank</h3></div><div class=\"gen-bank\"></div></section>";
  v.innerHTML=h;
  var sel=v.querySelector("#gnT");
  if(pending){sel.value=pending;pending=null;}else{var first=g.topics.find(function(t){return GEN[t.id];});if(first&&!sel.value)sel.value=first.id;}
  v.querySelector("#gnGo").addEventListener("click",function(){make(v,sel.value,v.querySelector("#gnL").value);});
  v.querySelector("#gnMix").addEventListener("click",function(){
    var studied=g.topics.filter(function(t){return GEN[t.id]&&(g.store(S.key+"-study-v1")||{rv:{}}).rv[t.id];});
    var pool=studied.length>=3?studied:g.topics.filter(function(t){return GEN[t.id];});
    var t=pick(pool.filter(function(x){return !current||x.id!==current.topic;}));sel.value=t.id;make(v,t.id,v.querySelector("#gnL").value);});
  paintBank(v);
}
function make(v,id,level){
  var g=G(),t=g.topicById(id),area=v.querySelector(".gen-area");if(!t)return;
  if(GEN[id]&&!(level==="hard"&&sampleFn&&Math.random()<0.5)){
    try{var r=GEN[id]();finishMake(v,t,r,"exact");}catch(e){area.innerHTML="<div class=\"err\">Could not make a question: "+g.esc(e.message)+"</div>";}
    return;
  }
  if(!sampleFn){area.innerHTML="<div class=\"err\">This topic needs Claude to write the question, and Claude is not available in this view. Open the guide on claude.ai to use it.</div>";return;}
  area.innerHTML="<p class=\"gen-wait\">Claude is writing a new "+g.esc(id)+" question from the lecture material…</p>";
  var avoid=load().items.filter(function(x){return x.topic===id;}).slice(0,6).map(function(x){return g.plain(g.bodyText(x.q)).slice(0,160);});
  askClaude(t,level,avoid).then(function(o){
    if(!o||typeof o.q!=="string"||!Array.isArray(o.steps))throw new Error("the answer was not in the expected format");
    var steps=o.steps.slice(0,24).map(cleanStep).filter(function(s){return s!==null&&s!=="";});
    if(steps.length<2)throw new Error("the answer key was too short");
    finishMake(v,t,{q:[str(o.q,1500)],a:steps},"claude");
  }).catch(function(e){var c=e&&e.code;area.innerHTML="<div class=\"err\">"+(c==="rate_limited"?"Claude is busy right now. Wait a minute and try again.":c==="not_granted"?"Claude access was not allowed for this page.":"Claude could not write a usable question this time ("+g.esc((e&&e.message)||"unknown error")+"). Try again.")+"</div>";});
}
function tidy(items){return items.map(function(it){
  var f=function(x){return typeof x==="string"?x.replace(/(^|[\s(=,:\[])-(?=\d)/g,"$1−").replace(/\^\{-/g,"^{−"):x;};
  if(typeof it==="string")return f(it);
  if(it&&it.table)return {table:{head:it.table.head,rows:it.table.rows.map(function(r){return r.map(f);})}};
  if(it&&it.ul)return {ul:it.ul.map(f)};
  return it;});}
function finishMake(v,t,r,src){
  r={q:tidy(r.q),a:tidy(r.a)};
  var g=G(),item={id:"q"+Date.now().toString(36)+Math.random().toString(36).slice(2,6),topic:t.id,src:src,created:iso(today()),q:r.q,a:r.a,rv:null};
  add(item);current=item;
  var area=v.querySelector(".gen-area");
  area.innerHTML="<div class=\"fc\"><div class=\"fc-top\"><span class=\"badge\">"+t.id+"</span><span class=\"fc-tt\">"+g.fmt(t.title)+"</span><span class=\"pill "+(src==="exact"?"good":"info")+"\">"+(src==="exact"?"exact answer key":"written by Claude")+"</span></div>"+
    "<div class=\"fc-q\">"+g.bodyHTML(r.q)+"</div><p class=\"gen-tip\">Write your full solution on paper, then reveal. Mark yourself the way the exam would: every step, not just the final answer.</p><button type=\"button\" class=\"btn fc-reveal\">Show the answer key</button>"+
    "<div class=\"fc-a\" hidden><div class=\"inner\">"+g.bodyHTML(r.a)+"</div><p class=\"fc-ask\">How did you do?</p><div class=\"fc-grade\"><button type=\"button\" class=\"btn g0\" data-g=\"0\">Missed it</button><button type=\"button\" class=\"btn g1\" data-g=\"1\">Shaky</button><button type=\"button\" class=\"btn g2\" data-g=\"2\">Got it</button></div></div></div>";
  g.initViz(area);
  area.querySelector(".fc-reveal").addEventListener("click",function(e){e.target.hidden=true;area.querySelector(".fc-a").hidden=false;});
  area.querySelectorAll(".fc-grade button").forEach(function(b){b.addEventListener("click",function(){
    var gr=+b.dataset.g;gradeItem(item.id,gr);
    area.querySelector(".fc-grade").outerHTML="<p class=\"gen-saved\">Saved. "+(gr===2?"It comes back in "+gapFor(1)+" days.":gr===1?"It comes back in 2 days.":"It comes back tomorrow, and "+t.id+" goes back into review.")+" <button type=\"button\" class=\"btn ghost\" id=\"gnAgain\">Another "+t.id+" question</button></p>";
    area.querySelector("#gnAgain").addEventListener("click",function(){make(v,t.id,v.querySelector("#gnL").value);});
    paintBank(v);var bd=document.querySelector("[data-badge=\"review\"]");if(bd){var n=dueItems().length;if(n){bd.textContent=String(Math.max(n,+bd.textContent||0));bd.className="tick due";}}
  });});
  area.scrollIntoView({block:"start"});
  paintBank(v);
}
function paintBank(v){
  var g=G(),box=v.querySelector(".gen-bank");if(!box)return;load();
  if(!bank.items.length){box.innerHTML="<p>No saved questions yet. Every question you generate lands here.</p>";return;}
  var by={};bank.items.forEach(function(it){(by[it.topic]=by[it.topic]||[]).push(it);});
  var due=dueItems().length;
  var h="<p>"+bank.items.length+" question"+(bank.items.length>1?"s":"")+" saved"+(due?", <a href=\"#review\">"+due+" due for review</a>":"")+".</p>";
  Object.keys(by).forEach(function(k){var t=g.topicById(k);
    h+="<details class=\"bank-t\"><summary><span class=\"badge\">"+k+"</span> "+(t?g.fmt(t.title):"")+" <span class=\"bank-n\">"+by[k].length+"</span></summary><ul class=\"bank-l\">"+
      by[k].map(function(it){var last=it.rv?["missed","shaky","got it"][it.rv.last]:"not graded";return "<li><span class=\"bank-q\">"+g.esc(g.plain(g.bodyText(it.q)).slice(0,110))+"…</span><span class=\"bank-m\">"+it.created+" · "+last+(it.rv?" · next "+iso(it.rv.due):"")+"</span><span class=\"bank-b\"><button type=\"button\" class=\"btn ghost\" data-open=\""+it.id+"\">Practise</button><button type=\"button\" class=\"btn ghost\" data-del=\""+it.id+"\" aria-label=\"Delete this question\">Delete</button></span></li>";}).join("")+"</ul></details>";});
  box.innerHTML=h;
  box.querySelectorAll("[data-open]").forEach(function(b){b.addEventListener("click",function(){var it=bank.items.find(function(x){return x.id===b.dataset.open;});if(!it)return;
    var area=v.querySelector(".gen-area");var t=g.topicById(it.topic);
    current=it;area.innerHTML="";var c=toCard(it);
    area.innerHTML="<div class=\"fc\"><div class=\"fc-top\"><span class=\"badge\">"+it.topic+"</span><span class=\"fc-tt\">"+(t?g.fmt(t.title):"")+"</span></div><div class=\"fc-q\">"+c.q+"</div><button type=\"button\" class=\"btn fc-reveal\">Show the answer key</button><div class=\"fc-a\" hidden><div class=\"inner\">"+c.a+"</div><div class=\"fc-grade\"><button type=\"button\" class=\"btn g0\" data-g=\"0\">Missed it</button><button type=\"button\" class=\"btn g1\" data-g=\"1\">Shaky</button><button type=\"button\" class=\"btn g2\" data-g=\"2\">Got it</button></div></div></div>";
    g.initViz(area);area.querySelector(".fc-reveal").addEventListener("click",function(e){e.target.hidden=true;area.querySelector(".fc-a").hidden=false;});
    area.querySelectorAll(".fc-grade button").forEach(function(bb){bb.addEventListener("click",function(){gradeItem(it.id,+bb.dataset.g);area.querySelector(".fc-grade").outerHTML="<p class=\"gen-saved\">Saved.</p>";paintBank(v);});});
    area.scrollIntoView({block:"start"});});});
  box.querySelectorAll("[data-del]").forEach(function(b){b.addEventListener("click",function(){
    if(b.dataset.armed!=="1"){b.dataset.armed="1";b.textContent="Delete for good?";setTimeout(function(){if(b.isConnected){b.dataset.armed="";b.textContent="Delete";}},4000);return;}
    bank.items=bank.items.filter(function(x){return x.id!==b.dataset.del;});save();paintBank(v);});});
}
function topicLink(t){
  if(!GEN[t.id]&&!sampleFn&&!window.claude)return null;
  var p=G().el("p","gen-link","<a href=\"#gen\">Make a new "+t.id+" question like these</a>");
  p.querySelector("a").addEventListener("click",function(){pending=t.id;});
  return p;
}
window.GEN={dueItems:dueItems,cards:function(items){return items.map(toCard).filter(function(c){return c.t;});},grade:gradeItem,topicLink:topicLink,generators:GEN,cleanStep:cleanStep};
if(window.claude&&typeof window.claude.use==="function"){window.claude.use("sample").then(function(s){if(s)sampleFn=s;var v=document.getElementById("v-gen");if(v&&!v.hidden)render(v);}).catch(function(){});}
S.views=(S.views||[]).concat([{id:"gen",icon:"✦",name:"Question generator",render:render}]);
})();
