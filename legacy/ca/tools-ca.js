/* Calculators for Computer Architecture. Built lazily by app.js through SUBJECT.tools. */
(function(){
"use strict";
function G(){return window.GUIDE;}
function card(id,title,what){var c=G().el("section","card tool");c.id=id;c.innerHTML="<div class=\"card-head\"><span class=\"badge\">Tool</span><h3>"+title+"</h3></div><div class=\"nut\"><p><span class=\"lab\">What it does.</span> "+what+"</p></div>";return c;}
function esc(s){return G().esc(s);}
function onEnter(c,fn){c.querySelectorAll("input").forEach(function(i){i.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();fn();}});});}

/* ---------- base converter ---------- */
var DIG="0123456789ABCDEF";
function parseBase(s,b){
  s=String(s).trim().toUpperCase();var neg=false;if(s[0]==="-"){neg=true;s=s.slice(1);}
  if(!/^[0-9A-F]*(\.[0-9A-F]*)?$/.test(s)||s===""||s===".")throw new Error("Type digits only, with at most one point, for example 101.11 or 2A.8.");
  var p=s.split("."),ip=p[0]||"0",fp=p[1]||"",num=0n,den=1n,B=BigInt(b);
  for(var i=0;i<ip.length;i++){var d=DIG.indexOf(ip[i]);if(d<0||d>=b)throw new Error("The digit "+ip[i]+" is not allowed in base "+b+".");num=num*B+BigInt(d);}
  for(var j=0;j<fp.length;j++){var e=DIG.indexOf(fp[j]);if(e<0||e>=b)throw new Error("The digit "+fp[j]+" is not allowed in base "+b+".");num=num*B+BigInt(e);den*=B;}
  return {num:num,den:den,neg:neg};
}
function toBase(v,b,maxFrac){
  var B=BigInt(b),ip=v.num/v.den,rem=v.num%v.den,s=ip===0n?"0":"",x=ip;
  while(x>0n){s=DIG[Number(x%B)]+s;x/=B;}
  var f="",steps=0,exact=true;
  while(rem>0n&&steps<maxFrac){rem*=B;f+=DIG[Number(rem/v.den)];rem%=v.den;steps++;}
  if(rem>0n)exact=false;
  return (v.neg?"−":"")+s+(f?"."+f:"")+(exact?"":" …");
}
function toDecimal(v){var ip=v.num/v.den,rem=v.num%v.den,f="",k=0;while(rem>0n&&k<12){rem*=10n;f+=String(rem/v.den);rem%=v.den;k++;}return (v.neg?"−":"")+ip.toString()+(f?"."+f:"")+(rem>0n?" …":"");}
function divSteps(n,b){var B=BigInt(b),rows=[],x=n;if(x===0n)return rows;while(x>0n){rows.push([x.toString(),(x/B).toString(),DIG[Number(x%B)]]);x/=B;}return rows;}
function mulSteps(v,b,max){var B=BigInt(b),rem=v.num%v.den,rows=[],k=0;while(rem>0n&&k<max){var p=rem*B;rows.push([frac(rem,v.den),frac(p,v.den),DIG[Number(p/v.den)]]);rem=p%v.den;k++;}return rows;}
function frac(n,d){var ip=n/d,r=n%d,f="",k=0;while(r>0n&&k<6){r*=10n;f+=String(r/d);r%=d;k++;}return ip.toString()+(f?"."+f:"")+(r>0n?"…":"");}
window.toolBase=function(){
  var c=card("tool-base","Base converter","Type a number in any base from 2 to 16 (fractions allowed). You get it in binary, octal, decimal and hexadecimal, plus the repeated-division and repeated-multiplication steps from the lecture.");
  c.insertAdjacentHTML("beforeend","<div class=\"row\"><label for=\"bcN\" class=\"sr\">Number</label><input type=\"text\" id=\"bcN\" value=\"43.3125\" autocomplete=\"off\" spellcheck=\"false\" style=\"flex:2\"><label for=\"bcB\">base</label><input type=\"text\" id=\"bcB\" value=\"10\" inputmode=\"numeric\" style=\"width:70px\"><label for=\"bcT\">steps into base</label><input type=\"text\" id=\"bcT\" value=\"2\" inputmode=\"numeric\" style=\"width:70px\"><button class=\"btn\" type=\"button\" id=\"bcGo\">Convert</button></div><div class=\"out\" id=\"bcOut\"></div>");
  function run(){
    var out=c.querySelector("#bcOut");
    try{
      var b=parseInt(c.querySelector("#bcB").value,10),t=parseInt(c.querySelector("#bcT").value,10);
      if(!(b>=2&&b<=16)||!(t>=2&&t<=16))throw new Error("Bases must be whole numbers from 2 to 16.");
      var v=parseBase(c.querySelector("#bcN").value,b);
      var h="<div class=\"tablewrap\"><table><tbody>"+[[2,"Binary"],[8,"Octal"],[10,"Decimal"],[16,"Hexadecimal"]].map(function(r){return "<tr><th>"+r[1]+" (base "+r[0]+")</th><td class=\"m\">"+esc(r[0]===10?toDecimal(v):toBase(v,r[0],16))+"</td></tr>";}).join("")+(t!==2&&t!==8&&t!==10&&t!==16?"<tr><th>Base "+t+"</th><td class=\"m\">"+esc(toBase(v,t,16))+"</td></tr>":"")+"</tbody></table></div>";
      var ds=divSteps(v.num/v.den,t);
      if(ds.length){h+="<h4>Whole part: repeated division by "+t+"</h4><div class=\"tablewrap\"><table class=\"mat\"><thead><tr><th>number</th><th>÷ "+t+" =</th><th>remainder</th></tr></thead><tbody>"+ds.map(function(r,i){return "<tr><td>"+r[0]+"</td><td>"+r[1]+"</td><td>"+r[2]+(i===0?" ← LSB":i===ds.length-1?" ← MSB":"")+"</td></tr>";}).join("")+"</tbody></table></div><p>Read the remainders from the bottom up.</p>";}
      var ms=mulSteps(v,t,8);
      if(ms.length){h+="<h4>Fraction: repeated multiplication by "+t+"</h4><div class=\"tablewrap\"><table class=\"mat\"><thead><tr><th>fraction</th><th>× "+t+" =</th><th>carry</th></tr></thead><tbody>"+ms.map(function(r,i){return "<tr><td>"+r[0]+"</td><td>"+r[1]+"</td><td>"+r[2]+(i===0?" ← first digit after the point":"")+"</td></tr>";}).join("")+"</tbody></table></div><p>Read the carries from the top down."+((v.num%v.den)&&ms.length>=8?" Stopped after 8 digits: this fraction does not end in base "+t+".":"")+"</p>";}
      out.innerHTML=h;
    }catch(e){out.innerHTML="<div class=\"err\">"+esc(e.message)+"</div>";}
  }
  c.querySelector("#bcGo").addEventListener("click",run);onEnter(c,run);setTimeout(run,0);return c;
};

/* ---------- signed numbers ---------- */
function rep(x,n){
  var max=Math.pow(2,n-1),M=Math.pow(2,n),r={};
  var pad=function(v){var s=v.toString(2);while(s.length<n)s="0"+s;return s;};
  r.sm=(Math.abs(x)<=max-1)?(x<0?"1"+pad(-x).slice(1):pad(x)):"out of range";
  r.one=(Math.abs(x)<=max-1)?(x<0?pad(M-1+x):pad(x)):"out of range";
  r.two=(x>=-max&&x<=max-1)?pad(((x%M)+M)%M):"out of range";
  return r;
}
window.toolSigned=function(){
  var c=card("tool-signed","Signed numbers and 2s-complement addition","Pick a bit width. Write a decimal number to see it in sign-and-magnitude, 1s complement and 2s complement, and add two numbers in 2s complement with the carries and the overflow check.");
  c.insertAdjacentHTML("beforeend","<div class=\"row\"><label for=\"sgN\">bits</label><input type=\"text\" id=\"sgN\" value=\"8\" style=\"width:70px\" inputmode=\"numeric\"><label for=\"sgA\">A</label><input type=\"text\" id=\"sgA\" value=\"-80\" style=\"width:110px\"><label for=\"sgB\">B</label><input type=\"text\" id=\"sgB\" value=\"-60\" style=\"width:110px\"><button class=\"btn\" type=\"button\" id=\"sgGo\">Show</button></div><div class=\"out\" id=\"sgOut\"></div>");
  function run(){
    var out=c.querySelector("#sgOut");
    try{
      var n=parseInt(c.querySelector("#sgN").value,10),a=parseInt(c.querySelector("#sgA").value,10),b=parseInt(c.querySelector("#sgB").value,10);
      if(!(n>=2&&n<=16))throw new Error("Use a bit width from 2 to 16.");
      if(isNaN(a)||isNaN(b))throw new Error("A and B must be whole decimal numbers, for example -80.");
      var lo=-Math.pow(2,n-1),hi=Math.pow(2,n-1)-1;
      var h="<p>Range in "+n+"-bit 2s complement: <b>"+lo+" … "+hi+"</b>. Sign-and-magnitude and 1s complement: <b>"+(lo+1)+" … "+hi+"</b>.</p>";
      h+="<div class=\"tablewrap\"><table><thead><tr><th>value</th><th>sign-and-magnitude</th><th>1s complement</th><th>2s complement</th></tr></thead><tbody>"+[a,b].map(function(x){var r=rep(x,n);return "<tr><td>"+x+"</td><td class=\"m\">"+r.sm+"</td><td class=\"m\">"+r.one+"</td><td class=\"m\">"+r.two+"</td></tr>";}).join("")+"</tbody></table></div>";
      if(a<lo||a>hi||b<lo||b>hi){h+="<div class=\"err\">A and B must both fit in "+n+" bits to add them.</div>";out.innerHTML=h;return;}
      var M=Math.pow(2,n),A=(a+M)%M,B=(b+M)%M,carry=0,cin=[],sum=0;
      for(var i=0;i<n;i++){var x=(A>>i)&1,y=(B>>i)&1,s=x^y^carry;cin[i]=carry;carry=(x&y)|(x&carry)|(y&carry);sum|=s<<i;}
      var cMSBin=cin[n-1],cout=carry,ov=cMSBin!==cout,val=sum>=M/2?sum-M:sum;
      var pad=function(v){var s=v.toString(2);while(s.length<n)s="0"+s;return s;};
      h+="<h4>A + B in 2s complement</h4><pre class=\"code\"><code>  "+pad(A)+"   ("+a+")\n+ "+pad(B)+"   ("+b+")\n  "+"-".repeat(n)+"\n"+cout+" "+pad(sum)+"   carry out "+cout+" is discarded → "+val+"</code></pre>";
      h+="<p>Carry into the MSB = <b>"+cMSBin+"</b>, carry out of the MSB = <b>"+cout+"</b>. "+(ov?"<span class=\"pill bad\">Overflow</span> The true sum "+(a+b)+" does not fit in "+n+" bits.":"<span class=\"pill good\">No overflow</span> The result "+val+" is correct.")+"</p>";
      out.innerHTML=h;
    }catch(e){out.innerHTML="<div class=\"err\">"+esc(e.message)+"</div>";}
  }
  c.querySelector("#sgGo").addEventListener("click",run);onEnter(c,run);setTimeout(run,0);return c;
};

/* ---------- K-map solver (exact Quine–McCluskey + cover) ---------- */
function qm(ms,dc,n){
  var terms={};ms.concat(dc).forEach(function(m){terms[m+",0"]=[m,0];});
  var primes=[];
  while(Object.keys(terms).length){
    var list=Object.keys(terms).map(function(k){return terms[k];}),used={},next={};
    for(var i=0;i<list.length;i++)for(var j=0;j<list.length;j++){
      var a=list[i],b=list[j];if(a[1]!==b[1]||a[0]>=b[0])continue;var d=a[0]^b[0];
      if(d&&(d&(d-1))===0&&(a[0]&d)===0){next[(a[0])+","+(a[1]|d)]=[a[0],a[1]|d];used[a[0]+","+a[1]]=1;used[b[0]+","+b[1]]=1;}
    }
    list.forEach(function(t){if(!used[t[0]+","+t[1]])primes.push(t);});
    terms=next;
  }
  var cov=function(p,m){return (m&~p[1])===p[0];};
  var lits=function(p){var c=0;for(var k=0;k<n;k++)if(!((p[1]>>k)&1))c++;return c;};
  var best=null;
  function rec(start,chosen,k){
    if(chosen.length===k){if(ms.every(function(m){return chosen.some(function(p){return cov(p,m);});})){var L=chosen.reduce(function(s,p){return s+lits(p);},0);if(!best||L<best.L)best={L:L,c:chosen.slice()};}return;}
    for(var i=start;i<primes.length;i++){chosen.push(primes[i]);rec(i+1,chosen,k);chosen.pop();}
  }
  for(var k=1;k<=primes.length&&!best;k++)rec(0,[],k);
  var ess=primes.filter(function(p){return ms.some(function(m){return cov(p,m)&&primes.filter(function(q){return cov(q,m);}).length===1;});});
  return {cover:best?best.c:[],primes:primes,ess:ess,cells:function(p){var out=[];for(var m=0;m<(1<<n);m++)if(cov(p,m))out.push(m);return out;}};
}
function termStr(p,names,pos){
  var n=names.length,out=[];
  for(var i=0;i<n;i++){var bit=1<<(n-1-i);if(p[1]&bit)continue;var one=(p[0]&bit)!==0;out.push(pos?(one?names[i]+"'":names[i]):(one?names[i]:names[i]+"'"));}
  if(!out.length)return pos?"0":"1";
  return pos?"("+out.join(" + ")+")":out.join("·");
}
function nums(s){return String(s).split(/[^0-9]+/).filter(Boolean).map(Number);}
window.toolKmap=function(){
  var c=card("tool-kmap","K-map solver","Enter the minterms (and don't-cares) of a function of 2, 3 or 4 variables. You get the K-map with the minimal groups, the prime implicants, which ones are essential, and the minimal SOP and POS. Use it to check your own grouping, not to skip it.");
  c.insertAdjacentHTML("beforeend","<label for=\"kmV\">Variables (2 to 4 letters)</label><input type=\"text\" id=\"kmV\" value=\"ABCD\" autocomplete=\"off\"><label for=\"kmM\">Minterms Σm(…)</label><input type=\"text\" id=\"kmM\" value=\"2,3,4,5,7,8,10,13,15\"><label for=\"kmD\">Don't-cares d(…) (optional)</label><input type=\"text\" id=\"kmD\" value=\"\"><div class=\"row\"><button class=\"btn\" type=\"button\" id=\"kmGo\">Solve</button></div><div class=\"out\" id=\"kmOut\"></div>");
  function run(){
    var out=c.querySelector("#kmOut");
    try{
      var names=c.querySelector("#kmV").value.replace(/[^A-Za-z]/g,"").split("");
      if(names.length<2||names.length>4)throw new Error("Use 2, 3 or 4 variable letters, for example ABC.");
      var n=names.length,N=1<<n,ms=nums(c.querySelector("#kmM").value),dc=nums(c.querySelector("#kmD").value);
      var bad=ms.concat(dc).filter(function(m){return m>=N;});if(bad.length)throw new Error("Minterm "+bad[0]+" is too big: "+n+" variables allow 0 to "+(N-1)+".");
      ms=ms.filter(function(m,i){return ms.indexOf(m)===i;});dc=dc.filter(function(m,i){return dc.indexOf(m)===i&&ms.indexOf(m)<0;});
      var h="";
      if(!ms.length)h="<p>F = 0 (no minterms).</p>";
      else if(ms.length+dc.length===N&&ms.length)h="<p>Every cell is 1 or X, so F = 1.</p>";
      if(h){out.innerHTML=h;return;}
      var r=qm(ms,dc,n),zeros=[];for(var m=0;m<N;m++)if(ms.indexOf(m)<0&&dc.indexOf(m)<0)zeros.push(m);
      var rp=zeros.length?qm(zeros,dc,n):null;
      var groups=r.cover.map(function(p){return {cells:r.cells(p),label:termStr(p,names)};});
      h+=VIZ.render({kmap:{vars:names,ones:ms,dc:dc,groups:groups}});
      h+="<h4>Minimal SOP</h4><p class=\"m pairs\">F = "+esc(r.cover.map(function(p){return termStr(p,names);}).join(" + "))+"</p>";
      if(rp)h+="<h4>Minimal POS (from the 0s)</h4><p class=\"m pairs\">F = "+esc(rp.cover.map(function(p){return termStr(p,names,true);}).join(""))+"</p>";
      h+="<h4>Prime implicants</h4><p class=\"pairs\">"+r.primes.map(function(p){var e=r.ess.some(function(q){return q[0]===p[0]&&q[1]===p[1];});return "<span class=\"m\">"+esc(termStr(p,names))+"</span>"+(e?" <span class=\"pill good\">essential</span>":"");}).join(" &nbsp; ")+"</p>";
      out.innerHTML=h;
    }catch(e){out.innerHTML="<div class=\"err\">"+esc(e.message)+"</div>";}
  }
  c.querySelector("#kmGo").addEventListener("click",run);onEnter(c,run);setTimeout(run,0);return c;
};

/* ---------- MIPS encoder ---------- */
var REGN={zero:0,at:1,v0:2,v1:3,a0:4,a1:5,a2:6,a3:7,t0:8,t1:9,t2:10,t3:11,t4:12,t5:13,t6:14,t7:15,s0:16,s1:17,s2:18,s3:19,s4:20,s5:21,s6:22,s7:23,t8:24,t9:25,k0:26,k1:27,gp:28,sp:29,fp:30,ra:31};
var RF={add:32,addu:33,sub:34,subu:35,and:36,or:37,xor:38,nor:39,slt:42,sltu:43,sll:0,srl:2,sra:3,jr:8};
var IOP={addi:8,addiu:9,slti:10,andi:12,ori:13,xori:14,lui:15,lw:35,lb:32,lh:33,sw:43,sb:40,sh:41,beq:4,bne:5};
function reg(s){s=String(s).trim().replace(/^\$/,"");if(/^\d+$/.test(s)){var k=+s;if(k<32)return k;}if(s in REGN)return REGN[s];throw new Error("I don't know the register $"+s+".");}
function imm(s){s=String(s).trim();var v=/^-?0x/i.test(s)?parseInt(s,16):parseInt(s,10);if(isNaN(v))throw new Error("The constant "+s+" is not a number.");return v;}
function bin(v,w){var m=Math.pow(2,w);v=((v%m)+m)%m;var s=v.toString(2);while(s.length<w)s="0"+s;return s;}
function hex32(b){var h=parseInt(b,2).toString(16).toUpperCase();while(h.length<8)h="0"+h;return "0x"+h;}
function encode(line){
  var t=line.replace(/#.*/,"").trim();if(!t)throw new Error("Type one MIPS instruction, for example add $t0, $s1, $s2.");
  var m=/^([a-z]+)\s*(.*)$/i.exec(t),op=m[1].toLowerCase(),args=m[2].split(",").map(function(x){return x.trim();}).filter(Boolean);
  var f;
  if(op==="sll"||op==="srl"||op==="sra"){if(args.length!==3)throw new Error(op+" needs rd, rt, shamt.");var sh=imm(args[2]);if(sh<0||sh>31)throw new Error("The shift amount must be 0 to 31.");
    f={fmt:"R",fields:[["opcode",6,0],["rs",5,0],["rt",5,reg(args[1])],["rd",5,reg(args[0])],["shamt",5,sh],["funct",6,RF[op]]],note:"For shifts rs is 0, the source goes in rt and the amount in shamt."};}
  else if(op==="jr"){f={fmt:"R",fields:[["opcode",6,0],["rs",5,reg(args[0])],["rt",5,0],["rd",5,0],["shamt",5,0],["funct",6,8]]};}
  else if(op in RF){if(args.length!==3)throw new Error(op+" needs three registers: rd, rs, rt.");
    f={fmt:"R",fields:[["opcode",6,0],["rs",5,reg(args[1])],["rt",5,reg(args[2])],["rd",5,reg(args[0])],["shamt",5,0],["funct",6,RF[op]]],note:"Assembly order is rd, rs, rt; the fields are in the order rs, rt, rd."};}
  else if(/^(lw|sw|lb|sb|lh|sh)$/.test(op)){var mm=/^(-?\w+)\s*\(\s*(\$?\w+)\s*\)$/.exec(args[1]||"");if(!mm)throw new Error(op+" is written like "+op+" $t0, 8($s0).");var off=imm(mm[1]);if(off<-32768||off>32767)throw new Error("The offset must fit in 16 bits (−32768 … 32767).");
    f={fmt:"I",fields:[["opcode",6,IOP[op]],["rs",5,reg(mm[2])],["rt",5,reg(args[0])],["immediate",16,off]],note:"Base addressing: address = rs + immediate. rt is the "+(op[0]==="l"?"destination":"value to store")+"."};}
  else if(op==="beq"||op==="bne"){var k=imm(args[2]);f={fmt:"I",fields:[["opcode",6,IOP[op]],["rs",5,reg(args[0])],["rt",5,reg(args[1])],["immediate",16,k]],note:"Type the immediate as the number of instructions to skip, counted from the instruction after the branch (negative goes back). Target = PC + 4 + immediate × 4."};}
  else if(op==="lui"){var u=imm(args[1]);f={fmt:"I",fields:[["opcode",6,15],["rs",5,0],["rt",5,reg(args[0])],["immediate",16,u]],note:"lui puts the constant in the upper 16 bits and clears the lower 16."};}
  else if(op in IOP){if(args.length!==3)throw new Error(op+" needs rt, rs, immediate.");var c=imm(args[2]);
    if(/^(andi|ori|xori)$/.test(op)){if(c<0||c>65535)throw new Error(op+" takes an unsigned 16-bit constant (0 … 65535).");}else if(c<-32768||c>32767)throw new Error("The constant must fit in 16-bit 2s complement (−32768 … 32767).");
    f={fmt:"I",fields:[["opcode",6,IOP[op]],["rs",5,reg(args[1])],["rt",5,reg(args[0])],["immediate",16,c]],note:/^(andi|ori|xori)$/.test(op)?"The constant is zero-extended.":"The constant is sign-extended (2s complement)."};}
  else if(op==="j"||op==="jal"){var a=imm(args[0]);if(a%4)throw new Error("Jump targets are word addresses: the address must be a multiple of 4.");f={fmt:"J",fields:[["opcode",6,op==="j"?2:3],["target",26,(a>>>2)&0x3FFFFFF]],note:"Type the target as a byte address. The field stores address ÷ 4; the top 4 bits come from the PC."};}
  else throw new Error("This tool knows add, sub, and, or, xor, nor, slt, sll, srl, jr, addi, andi, ori, slti, lui, lw, sw, lb, sb, beq, bne and j. Pseudo-instructions like move, blt or li are not real instructions.");
  var b=f.fields.map(function(x){return bin(x[2],x[1]);}).join("");
  return {f:f,bin:b,hex:hex32(b)};
}
window.toolMips=function(){
  var c=card("tool-mips","MIPS instruction encoder","Type one MIPS instruction. You get its format (R, I or J), every field in decimal and binary, and the 32-bit machine code in hex, the same steps as the lecture's Try It Yourself slides.");
  c.insertAdjacentHTML("beforeend","<label for=\"mpI\">Instruction</label><input type=\"text\" id=\"mpI\" value=\"add $10, $7, $5\" autocomplete=\"off\" spellcheck=\"false\"><div class=\"row\" id=\"mpPre\"></div><div class=\"row\"><button class=\"btn\" type=\"button\" id=\"mpGo\">Encode</button></div><div class=\"out\" id=\"mpOut\"></div>");
  ["add $10, $7, $5","lw $9, 12($8)","addi $21, $22, -50","sll $8, $9, 4","beq $9, $0, 3","sw $t0, 28($s3)","j 8"].forEach(function(x){var b=G().el("button","chipbtn",esc(x));b.type="button";b.addEventListener("click",function(){c.querySelector("#mpI").value=x;run();});c.querySelector("#mpPre").appendChild(b);});
  function run(){
    var out=c.querySelector("#mpOut");
    try{
      var r=encode(c.querySelector("#mpI").value);
      var h="<p><span class=\"pill info\">"+r.f.fmt+"-format</span></p>"+VIZ.render({bitfield:{fields:r.f.fields.map(function(x){return {name:x[0]+" = "+x[2],w:x[1],val:bin(x[2],x[1])};}),hex:r.hex}});
      h+="<p class=\"m pairs\">"+r.bin.replace(/(.{4})/g,"$1 ").trim()+"</p>"+(r.f.note?"<p class=\"note\">"+esc(r.f.note)+"</p>":"");
      out.innerHTML=h;
    }catch(e){out.innerHTML="<div class=\"err\">"+esc(e.message)+"</div>";}
  }
  c.querySelector("#mpGo").addEventListener("click",run);onEnter(c,run);setTimeout(run,0);return c;
};
window.CA_ENCODE=encode; window.CA_QM=qm; window.CA_TERM=termStr;
})();
