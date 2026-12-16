/* Intro CS drill generators (used by the shared drills.js engine). */
(function(){
"use strict";
/* seeded random numbers, so a missed question can be rebuilt exactly */
function rng(seed){var s=seed>>>0;return function(){s=(s+0x6D2B79F5)>>>0;var t=s;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return ((t^(t>>>14))>>>0)/4294967296;};}
function mk(r){return {R:function(a,b){return a+Math.floor(r()*(b-a+1));},pick:function(a){return a[Math.floor(r()*a.length)];}};}
function bin(v,w){var m=Math.pow(2,w);v=((v%m)+m)%m;var s=v.toString(2);while(s.length<w)s="0"+s;return s;}
function grp(s,k){var out="";for(var i=s.length;i>0;i-=k)out=s.slice(Math.max(0,i-k),i)+(out?" "+out:"");return out;}
function pad(s,k){while(s.length%k)s="0"+s;return s;}
function fix(x,d){var v=+x.toFixed(d);return String(v);}
function sci(x){if(x===0)return "0";var e=Math.floor(Math.log10(Math.abs(x)));if(e>=-2&&e<=6)return fix(x,4);return fix(x/Math.pow(10,e),4)+" × 10^{"+e+"}";}
var SUB="₀₁₂₃₄₅₆₇₈₉";function sb(n){return String(n).split("").map(function(c){return SUB[+c];}).join("");}

/* ---------- generators: each returns {q, fields:[{label,ans,type,tol,acc}], steps:[body items]} ---------- */
window.DRILL_GENS=(window.DRILL_GENS||[]).concat([
{id:"d2b",topic:"D1",name:"Decimal → binary, octal, hex",make:function(m){
  var n=m.R(40,511),b=n.toString(2),rows=[],x=n;while(x>0){rows.push([x+" ÷ 2",String(Math.floor(x/2)),String(x%2)]);x=Math.floor(x/2);}
  return {q:"Convert "+n+"₁₀ to binary, octal and hexadecimal.",fields:[{label:"binary",ans:b,type:"base"},{label:"octal",ans:n.toString(8),type:"base"},{label:"hex",ans:n.toString(16).toUpperCase(),type:"base"}],
    steps:["Divide by 2 repeatedly; read the remainders **from bottom to top**.",{table:{head:["Division","Quotient","Remainder"],rows:rows}},"Binary: **"+b+"**.","Octal: groups of 3 from the right: "+grp(pad(b,3),3)+" → **"+n.toString(8)+"₈**.","Hex: groups of 4: "+grp(pad(b,4),4)+" → **"+n.toString(16).toUpperCase()+"₁₆**."]};}},
{id:"dbase",topic:"D1",name:"Decimal → base 3 to 7",make:function(m){
  var r=m.R(3,7),n=m.R(60,700),rows=[],x=n;while(x>0){rows.push([x+" ÷ "+r,String(Math.floor(x/r)),String(x%r)]);x=Math.floor(x/r);}
  var a=n.toString(r),chk=a.split("").map(function(d,i){return d+"·"+r+"^{"+(a.length-1-i)+"}";}).join(" + ");
  return {q:"Convert "+n+"₁₀ to base "+r+".",fields:[{label:"base "+r,ans:a,type:"base"}],steps:[{table:{head:["Division","Quotient","Remainder"],rows:rows}},"Read the remainders upward: **"+a+sb(r)+"**.","Check: "+chk+" = "+n+"."]};}},
{id:"frac",topic:"D1",name:"Decimal fraction → binary",make:function(m){
  var k=m.pick([3,4,5]),den=Math.pow(2,k),num=m.R(1,den-1);if(num%2===0)num+=1;if(num>=den)num=den-1;var ip=m.R(0,40),v=ip+num/den;
  var rows=[],f=num/den,bits="";while(f>0&&bits.length<8){var p=f*2,d=Math.floor(p);rows.push([fix(f,6)+" × 2",fix(p,6),String(d)]);bits+=d;f=p-d;}
  var ans=(ip?ip.toString(2):"0")+"."+bits;
  return {q:"Convert "+String(v)+"₁₀ to binary.",fields:[{label:"binary",ans:ans,type:"base"}],steps:["Integer part "+ip+" = "+(ip?ip.toString(2):"0")+"₂ (repeated division).","Fraction: multiply by 2 repeatedly; the integer parts, read **from top to bottom**, are the bits.",{table:{head:["Step","Product","Bit"],rows:rows}},"Answer: **"+ans+"₂**."]};}},
{id:"b2h",topic:"D1",name:"Binary → hex and octal",make:function(m){
  var w=m.R(9,15),v=m.R(Math.pow(2,w-1),Math.pow(2,w)-1),b=v.toString(2);
  return {q:"Convert "+b+"₂ to hexadecimal, octal and decimal.",fields:[{label:"hex",ans:v.toString(16).toUpperCase(),type:"base"},{label:"octal",ans:v.toString(8),type:"base"},{label:"decimal",ans:String(v),type:"base"}],
    steps:["Hex: pad on the left to a multiple of 4: "+grp(pad(b,4),4)+" → **"+v.toString(16).toUpperCase()+"**.","Octal: pad to a multiple of 3: "+grp(pad(b,3),3)+" → **"+v.toString(8)+"**.","Decimal: "+v.toString(16).toUpperCase().split("").map(function(d,i,a){return parseInt(d,16)+"·16^{"+(a.length-1-i)+"}";}).join(" + ")+" = **"+v+"**."]};}},
{id:"signed",topic:"D2",name:"Negative number in 3 representations",make:function(m){
  var n=m.R(2,127),p=bin(n,8),one=p.split("").map(function(c){return c==="1"?"0":"1";}).join(""),two=bin(-n,8),sm="1"+p.slice(1);
  return {q:"Write −"+n+" in 8-bit signed magnitude, one's complement and two's complement.",fields:[{label:"signed magnitude",ans:sm,type:"bits"},{label:"one's complement",ans:one,type:"bits"},{label:"two's complement",ans:two,type:"bits"}],
    steps:["+"+n+" = "+p+".","Signed magnitude: sign bit 1, then the 7-bit magnitude: **"+sm+"**.","One's complement: flip every bit of "+p+": **"+one+"**.","Two's complement: one's complement + 1: **"+two+"**. Check: 2⁸ − "+n+" = "+(256-n)+" = "+two+"₂."]};}},
{id:"add2c",topic:"D2",name:"Two's complement addition and overflow",make:function(m){
  var a=m.R(-128,127),b=m.R(-128,127);if(m.R(0,2)===0){a=m.R(60,127);b=m.R(60,127);if(m.R(0,1)){a=-a;b=-b;}}
  var A=bin(a,8),B=bin(b,8),sum=(a+b),res=bin(sum,8),raw=((a&255)+(b&255)),cout=raw>255?1:0,cin=(((a&127)+(b&127))>127)?1:0,ov=cin!==cout;
  var val=parseInt(res,2);if(val>127)val-=256;
  return {q:"Add "+a+" and "+b+" in 8-bit two's complement. Give the 8-bit result and say whether it overflows (yes/no).",fields:[{label:"8-bit result",ans:res,type:"bits"},{label:"overflow?",ans:ov?"yes":"no",type:"text",acc:ov?["yes","y","overflow","true"]:["no","n","none","false"]}],
    steps:[a+" = "+A+", "+b+" = "+B+".","Add: "+A+" + "+B+" = "+(cout?"1 ":"")+res+(cout?" → discard the carry":"")+". The result reads as "+val+".","Carry **into** the sign bit = "+cin+", carry **out** = "+cout+": "+(ov?"they differ, so **overflow** (the true sum "+sum+" is outside −128…127).":"equal, so **no overflow**; "+val+" is correct.")]};}},
{id:"add1c",topic:"D2",name:"One's complement addition (end-around carry)",make:function(m){
  var a=m.R(20,100),b=m.R(5,a-3),A=bin(a,8),nb=bin(b,8).split("").map(function(c){return c==="1"?"0":"1";}).join("");
  var raw=a+parseInt(nb,2),carry=raw>255?1:0,mid=bin(raw,8),res=bin((raw&255)+carry,8);
  return {q:"Compute "+a+" + (−"+b+") in 8-bit one's complement. Give the 8-bit result.",fields:[{label:"result",ans:res,type:"bits"}],
    steps:[a+" = "+A+"; "+b+" = "+bin(b,8)+", so −"+b+" = "+nb+" (flip every bit).","Add: "+A+" + "+nb+" = "+(carry?"1 ":"")+mid+".",carry?"Carry the 1 around and add it: "+mid+" + 1 = **"+res+"** = "+(a-b)+".":"No end carry: **"+res+"**."]};}},
{id:"ieee",topic:"D3",name:"IEEE 754 encode",make:function(m){
  var e=m.R(-3,6),fb=m.R(1,4),frac=m.R(1,Math.pow(2,fb)-1),sig=1+frac/Math.pow(2,fb),v=sig*Math.pow(2,e),neg=m.R(0,1)===1;if(neg)v=-v;
  var buf=new DataView(new ArrayBuffer(4));buf.setFloat32(0,v);var u=buf.getUint32(0),bits=bin(u,32),hex=("00000000"+u.toString(16).toUpperCase()).slice(-8);
  var fbits=bin(frac,fb),norm="1."+fbits+" × 2^{"+e+"}";
  return {q:"Encode "+String(v)+" in IEEE 754 single precision. Give the sign bit, the 8-bit exponent field and the 32-bit word in hex.",fields:[{label:"sign",ans:neg?"1":"0",type:"bits"},{label:"exponent field",ans:bits.slice(1,9),type:"bits"},{label:"hex",ans:hex,type:"hex"}],
    steps:["|"+String(v)+"| in binary, normalised: "+norm+".","Sign: "+(neg?"1 (negative)":"0 (positive)")+".","Exponent field: "+e+" + 127 = "+(e+127)+" = **"+bits.slice(1,9)+"**.","Significand: the bits after the leading 1: "+fbits+" followed by zeros (23 bits).",{bitfield:{fields:[{name:"sign",w:1,val:bits[0]},{name:"exponent",w:8,val:bits.slice(1,9)},{name:"significand",w:23,val:bits.slice(9,9+Math.max(4,fb))+"…"}],hex:hex}},"Group into hex: "+grp(bits,4)+" = **0x"+hex+"**."]};}},
{id:"ieeed",topic:"D3",name:"IEEE 754 decode",make:function(m){
  var e=m.R(-2,5),fb=m.R(1,3),frac=m.R(0,Math.pow(2,fb)-1),v=(1+frac/Math.pow(2,fb))*Math.pow(2,e);if(m.R(0,1))v=-v;
  var buf=new DataView(new ArrayBuffer(4));buf.setFloat32(0,v);var u=buf.getUint32(0),bits=bin(u,32),hex=("00000000"+u.toString(16).toUpperCase()).slice(-8),ex=parseInt(bits.slice(1,9),2);
  return {q:"What decimal value does the IEEE 754 single-precision word 0x"+hex+" represent?",fields:[{label:"value",ans:String(v),type:"num",tol:1e-9}],
    steps:["Binary: "+grp(bits,4)+".","Sign "+bits[0]+", exponent "+bits.slice(1,9)+" = "+ex+" → e = "+ex+" − 127 = "+(ex-127)+", significand bits "+bits.slice(9,9+Math.max(3,fb))+"… → 1."+bits.slice(9,9+fb)+"₂ = "+fix(Math.abs(v)/Math.pow(2,e),6)+".","Value = "+(v<0?"−":"")+fix(Math.abs(v)/Math.pow(2,e),6)+" × 2^{"+e+"} = **"+fix(v,6)+"**."]};}},
{id:"parity",topic:"D4",name:"Parity bit",make:function(m){
  var d=bin(m.R(1,127),7),ones=d.split("1").length-1,even=m.R(0,1)===1,p=even?ones%2:1-ones%2;
  return {q:"Find the "+(even?"even":"odd")+" parity bit for the 7-bit data "+d+".",fields:[{label:"parity bit",ans:String(p),type:"bits"}],
    steps:["Count the 1s: "+ones+" ("+(ones%2?"odd":"even")+").",(even?"Even parity: the total number of 1s must be even":"Odd parity: the total number of 1s must be odd")+", so the parity bit is **"+p+"**."]};}},
{id:"bcd",topic:"D4",name:"BCD vs binary",make:function(m){
  var n=m.R(10,999),bcd=String(n).split("").map(function(c){return bin(+c,4);}).join(" ");
  return {q:"Write "+n+" in BCD and in binary.",fields:[{label:"BCD",ans:bcd.replace(/ /g,""),type:"bits"},{label:"binary",ans:n.toString(2),type:"base"}],
    steps:["BCD: one 4-bit group per decimal digit: "+String(n).split("").map(function(c){return c+" → "+bin(+c,4);}).join(", ")+" → **"+bcd+"**.","Binary: the whole number in base 2: **"+n.toString(2)+"**. BCD and binary are different codes."]};}},
{id:"cycle",topic:"S1",name:"Clock frequency and cycle time",make:function(m){
  if(m.R(0,1)){var f=m.pick([100,133,200,250,400,500,800,1000,1600,2000,2400,2500,3000,3200,3600,4000,4800]),ns=1000/f;
    return {q:"What is the cycle time of a "+(f>=1000?fix(f/1000,2)+" GHz":f+" MHz")+" clock, in nanoseconds?",fields:[{label:"cycle time (ns)",ans:String(ns),type:"num",tol:0.01}],
      steps:["T = 1 / f.","T = 1 / ("+f+" × 10⁶ Hz) = "+sci(1/(f*1e6))+" s = **"+fix(ns,4)+" ns**."]};}
  var t=m.pick([0.2,0.25,0.3125,0.4,0.5,0.625,1,1.25,2,2.5,5,7.5]),g=1/t;
  return {q:"A clock cycle lasts "+t+" ns. What is the frequency in GHz?",fields:[{label:"frequency (GHz)",ans:String(g),type:"num",tol:0.01}],steps:["f = 1 / T = 1 / ("+t+" × 10⁻⁹ s) = "+sci(1/(t*1e-9))+" Hz = **"+fix(g,4)+" GHz**."]};}},
{id:"units",topic:"S1",name:"Memory units in bytes",make:function(m){
  var p=m.pick([["KB",10],["MB",20],["GB",30]]),k=m.pick([1,2,4,8,16,32,64,128,256,512]),bytes=k*Math.pow(2,p[1]),pw=Math.log2(k)+p[1];
  return {q:"How many bytes are in "+k+" "+p[0]+" of memory? Give the number and the power of 2.",fields:[{label:"bytes",ans:String(bytes),type:"num",tol:0},{label:"power of 2 (n in 2ⁿ)",ans:String(pw),type:"num",tol:0}],
    steps:["Memory uses binary prefixes: 1 "+p[0]+" = 2^{"+p[1]+"} bytes.",k+" × 2^{"+p[1]+"} = 2^{"+Math.log2(k)+"} × 2^{"+p[1]+"} = **2^{"+pw+"} = "+bytes.toLocaleString("en-US").replace(/,/g," ")+" bytes**."]};}},
{id:"moore",topic:"F2",name:"Moore's and Rock's laws",make:function(m){
  if(m.R(0,2)){var n0=m.pick([1,2,3,5,10,20,50]),unit=m.pick(["million","billion"]),y=1.5*m.R(1,6),k=y/1.5,n=n0*Math.pow(2,k);
    return {q:"A chip has "+n0+" "+unit+" transistors. Using Moore's law (doubling every 18 months), how many "+unit+" after "+fix(y,1)+" years?",fields:[{label:unit,ans:String(n),type:"num",tol:0.001}],steps:[fix(y,1)+" years ÷ 1.5 = "+k+" doublings.",n0+" × 2^{"+k+"} = **"+n+" "+unit+"**."]};}
  var c=m.pick([5,8,10,15,20]),y2=4*m.R(1,4),k2=y2/4;
  return {q:"A chip fab costs "+c+" billion dollars. Using Rock's law, what will a fab cost after "+y2+" years (in billions)?",fields:[{label:"billion $",ans:String(c*Math.pow(2,k2)),type:"num",tol:0.001}],steps:["Rock's law: the cost doubles every 4 years. "+y2+" years = "+k2+" doublings.",c+" × 2^{"+k2+"} = **"+c*Math.pow(2,k2)+" billion dollars**."]};}},
{id:"gcd",topic:"A2",name:"Trace Euclid's GCD algorithm",make:function(m){
  var g=m.R(2,15),a=g*m.R(3,25),b=g*m.R(2,20);if(a<b){var t=a;a=b;b=t;}if(a===b)a+=g;
  var rows=[],x=a,y=b,it=0;while(y!==0){var r=x%y;rows.push([String(x),String(y),String(r)]);x=y;y=r;it++;}
  return {q:"Trace the algorithm \"while b ≠ 0: r = a mod b; a = b; b = r; then print a\" for a = "+a+", b = "+b+". What is printed, and how many times does the loop body run?",fields:[{label:"printed (GCD)",ans:String(x),type:"num",tol:0},{label:"loop runs",ans:String(it),type:"num",tol:0}],
    steps:[{table:{head:["a","b","r = a mod b"],rows:rows}},"When b becomes 0 the loop stops after **"+it+"** runs and prints a = **"+x+"**."]};}},
{id:"bool",topic:"L1",name:"Evaluate a Boolean expression",make:function(m){
  var T=[["x + y'z",function(x,y,z){return x|((1-y)&z);}],["xy + z'",function(x,y,z){return (x&y)|(1-z);}],["(x + y)'z",function(x,y,z){return (1-(x|y))&z;}],["x'y + yz'",function(x,y,z){return ((1-x)&y)|(y&(1-z));}],["(xy)' + z",function(x,y,z){return (1-(x&y))|z;}],["x ⊕ y + z'",function(x,y,z){return (x^y)|(1-z);}],["x(y' + z)",function(x,y,z){return x&((1-y)|z);}]];
  var t=m.pick(T),x=m.R(0,1),y=m.R(0,1),z=m.R(0,1),v=t[1](x,y,z);
  return {q:"Evaluate F = "+t[0]+" for x = "+x+", y = "+y+", z = "+z+".",fields:[{label:"F",ans:String(v),type:"bits"}],steps:["Order: NOT first, then AND, then OR (⊕ before OR here).","Substitute x = "+x+", y = "+y+", z = "+z+" (so x' = "+(1-x)+", y' = "+(1-y)+", z' = "+(1-z)+").","F = **"+v+"**."]};}},
{id:"decmux",topic:"L3",name:"Decoders and multiplexers",make:function(m){
  var kind=m.R(0,2);
  if(kind===0){var n=m.R(2,4),v=m.R(0,Math.pow(2,n)-1),b=bin(v,n);return {q:"A "+n+"-to-"+Math.pow(2,n)+" decoder receives the inputs "+b.split("").join(", ")+" (first is the high bit). Which output line is 1?",fields:[{label:"output number",ans:String(v),type:"num",tol:0}],steps:[b+"₂ = "+v+", so **output "+v+"** is enabled; all others are 0."]};}
  if(kind===1){var k=m.R(1,3),s=m.R(0,Math.pow(2,k+1)-1),sb2=bin(s,k+1),N=Math.pow(2,k+1);return {q:"A "+N+"-to-1 multiplexer has select lines "+sb2.split("").map(function(c,i){return "S"+sb(k-i)+" = "+c;}).join(", ")+". Which input I reaches the output? (give its number)",fields:[{label:"input number",ans:String(s),type:"num",tol:0}],steps:["Read the select lines as a binary number, high to low: "+sb2+"₂ = "+s+".","**I"+sb(s)+"** goes to the output."]};}
  var n2=m.pick([4,8,16,32,64]),l=Math.log2(n2),o=m.R(2,6);
  return {q:"How many select lines does a "+n2+"-to-1 multiplexer need? How many outputs does a decoder with "+o+" inputs have?",fields:[{label:"select lines",ans:String(l),type:"num",tol:0},{label:"decoder outputs",ans:String(Math.pow(2,o)),type:"num",tol:0}],steps:["MUX: log₂ "+n2+" = **"+l+"** select lines.","Decoder: 2^{"+o+"} = **"+Math.pow(2,o)+"** outputs."]};}},
{id:"jk",topic:"L4",name:"JK flip-flop sequence",make:function(m){
  var q=m.R(0,1),q0=q,seq=[],outs="",rows=[];for(var i=0;i<5;i++){var j=m.R(0,1),k=m.R(0,1),nq=j&&k?1-q:j?1:k?0:q,what=j&&k?"toggle":j?"set":k?"reset":"hold";rows.push([String(i+1),j+" "+k,what,String(nq)]);seq.push("("+j+", "+k+")");q=nq;outs+=nq;}
  return {q:"A JK flip-flop starts with Q = "+q0+". The clock ticks five times with (J, K) = "+seq.join(", ")+". Give Q after each tick as a 5-bit string.",fields:[{label:"Q after ticks 1–5",ans:outs,type:"bits"}],
    steps:["JK rules: 00 hold, 01 reset to 0, 10 set to 1, 11 toggle.",{table:{head:["Tick","J K","Action","Q"],rows:rows}},"Answer: **"+outs+"**."]};}},
{id:"perc",topic:"N1",name:"Perceptron output",make:function(m){
  var n=m.R(2,3),xs=[],ws=[];for(var i=0;i<n;i++){xs.push(m.R(-3,3));ws.push(m.R(-4,4)/2);}var b=m.R(-4,4)/2,z=b;for(i=0;i<n;i++)z+=xs[i]*ws[i];
  var act=m.pick(["ReLU","step","sigmoid"]),out=act==="ReLU"?Math.max(0,z):act==="step"?(z>=0?1:0):1/(1+Math.exp(-z));
  return {q:"A perceptron has inputs x = ("+xs.join(", ")+"), weights w = ("+ws.join(", ")+"), bias b = "+b+" and "+(act==="step"?"step activation (1 if z ≥ 0, else 0)":act+" activation")+". What is its output?",fields:[{label:"output",ans:String(out),type:"num",abs:act==="sigmoid"?0.005:1e-6}],
    steps:["z = Σ wᵢxᵢ + b = "+xs.map(function(x,i){return ws[i]+"·("+x+")";}).join(" + ")+" + ("+b+") = **"+fix(z,4)+"**.",act==="ReLU"?"ReLU(z) = max(0, z) = **"+fix(out,4)+"**.":act==="step"?"Step: z "+(z>=0?"≥":"<")+" 0, so the output is **"+out+"**.":"σ(z) = 1 / (1 + e^{"+fix(-z,4)+"}) ≈ **"+fix(out,3)+"**."]};}},
{id:"mlp",topic:"N1",name:"Count an MLP's parameters",make:function(m){
  var L=m.R(3,4),sz=[];for(var i=0;i<L;i++)sz.push(m.R(i===L-1?1:2,i===0?8:6));var w=0,parts=[];for(i=0;i<L-1;i++){w+=sz[i]*sz[i+1];parts.push(sz[i]+"·"+sz[i+1]);}var neu=sz.slice(1).reduce(function(a,b){return a+b;},0);
  return {q:"An MLP has layer sizes "+sz.join(" → ")+" (inputs first). Count the neurons (hidden + output), the weights, and the learnable parameters (weights + biases).",fields:[{label:"neurons",ans:String(neu),type:"num",tol:0},{label:"weights",ans:String(w),type:"num",tol:0},{label:"parameters",ans:String(w+neu),type:"num",tol:0}],
    steps:["Neurons: "+sz.slice(1).join(" + ")+" = **"+neu+"** (input nodes only pass values).","Weights: "+parts.join(" + ")+" = **"+w+"**.","Biases: one per neuron = "+neu+". Parameters: "+w+" + "+neu+" = **"+(w+neu)+"**."]};}},
{id:"gd",topic:"N2",name:"One gradient-descent step",make:function(m){
  var withB=m.R(0,2)===0,w=m.R(-4,8)/4,b=withB?m.R(-4,4)/4:0,x=m.R(1,8)/2,y=m.R(-4,16)/2,eta=m.pick([0.01,0.02,0.05,0.1]),yh=w*x+b,err=y-yh,gw=-2*x*err,gb=-2*err,nw=w-eta*gw,nb=b-eta*gb;
  var fields=[{label:"new w",ans:String(nw),type:"num",abs:0.0006}];if(withB)fields.push({label:"new b",ans:String(nb),type:"num",abs:0.0006});
  return {q:(withB?"ŷ = wx + b":"ŷ = wx")+", loss L = (y − ŷ)². With w = "+w+(withB?", b = "+b:"")+", sample (x, y) = ("+x+", "+y+") and learning rate η = "+eta+", do one gradient-descent step.",fields:fields,
    steps:["Forward: ŷ = "+w+"·"+x+(withB?" + "+b:"")+" = "+fix(yh,4)+"; error y − ŷ = "+fix(err,4)+"; loss = "+fix(err*err,4)+".","∂L/∂w = −2x(y − ŷ) = −2·"+x+"·("+fix(err,4)+") = "+fix(gw,4)+(withB?"; ∂L/∂b = −2(y − ŷ) = "+fix(gb,4):"")+".","w ← w − η·∂L/∂w = "+w+" − "+eta+"·("+fix(gw,4)+") = **"+fix(nw,4)+"**"+(withB?"; b ← "+b+" − "+eta+"·("+fix(gb,4)+") = **"+fix(nb,4)+"**":"")+"."]};}},
{id:"cnn",topic:"N3",name:"Convolution output size",make:function(m){
  var W,F,P,S,o,tries=0;do{W=m.pick([7,9,11,13,15,28,32,48,64,96,128,224]);F=m.pick([1,3,5,7]);P=m.pick([0,0,1,2,3]);S=m.pick([1,1,2,3]);o=(W-F+2*P)/S+1;tries++;}while((o!==Math.floor(o)||o<1||P>=F)&&tries<200);
  if(o!==Math.floor(o)||o<1){W=32;F=5;P=0;S=1;o=28;}
  var pool=m.R(0,1)&&o%2===0&&o>=4;
  var fields=[{label:"conv output width",ans:String(o),type:"num",tol:0}];if(pool)fields.push({label:"after 2×2 max pool, stride 2",ans:String(o/2),type:"num",tol:0});
  return {q:"Input "+W+" × "+W+", filter "+F+" × "+F+", padding "+P+", stride "+S+". What is the output size?"+(pool?" Then a 2 × 2 max pool with stride 2 follows: what size after it?":""),fields:fields,
    steps:["Output = (W − F + 2P)/S + 1 = ("+W+" − "+F+" + "+2*P+")/"+S+" + 1 = "+(W-F+2*P)/S+" + 1 = **"+o+" × "+o+"**."].concat(pool?["2 × 2 pooling with stride 2 halves each side: **"+(o/2)+" × "+(o/2)+"**."]:[])};}},
{id:"uart",topic:"T5",name:"UART timing",make:function(m){
  var baud=m.pick([2400,4800,9600,19200,38400,57600,115200]),fr=m.pick([["8N1",8,0,1],["8E1",8,1,1],["7E1",7,1,1],["8N2",8,0,2],["7O2",7,1,2],["8O1",8,1,1]]),bpc=1+fr[1]+fr[2]+fr[3],N=m.pick([100,240,500,1000,1200,2048,4096]),bt=1e6/baud,cps=baud/bpc,t=N*bpc/baud;
  return {q:"A UART runs at "+baud+" baud with "+fr[0]+" framing ("+fr[1]+" data bits, "+(fr[2]?"one parity bit":"no parity")+", "+fr[3]+" stop bit"+(fr[3]>1?"s":"")+"). Give the bits per character, the bit time in µs, and the time to send "+N+" characters in seconds.",fields:[{label:"bits per character",ans:String(bpc),type:"num",tol:0},{label:"bit time (µs)",ans:String(bt),type:"num",tol:0.01},{label:"time for "+N+" chars (s)",ans:String(t),type:"num",tol:0.01}],
    steps:["Bits per character = 1 start + "+fr[1]+" data + "+fr[2]+" parity + "+fr[3]+" stop = **"+bpc+"**.","Bit time = 1 / "+baud+" s = **"+fix(bt,3)+" µs**.","Characters per second = "+baud+" / "+bpc+" ≈ "+fix(cps,1)+". Time = "+N+" × "+bpc+" / "+baud+" = **"+fix(t,4)+" s**."]};}}
]);
})();
