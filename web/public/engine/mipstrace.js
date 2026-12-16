/* MIPS step-through tracer: a small interpreter for the course subset, rendered as
   code + registers + memory with Step / Back / Run and a plain-words explanation of every step.
   Used by the viz key {trace:{...}} and by the "MIPS stepper" tool. */
(function(){
"use strict";
var NAMES=["zero","at","v0","v1","a0","a1","a2","a3","t0","t1","t2","t3","t4","t5","t6","t7","s0","s1","s2","s3","s4","s5","s6","s7","t8","t9","k0","k1","gp","sp","fp","ra"];
var BASE=0x00400000;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c];});}
function s32(v){return v|0;}
function u32(v){return v>>>0;}
function hx(v){return "0x"+u32(v).toString(16).toUpperCase().padStart(8,"0");}
function show(v){v=s32(v);return (Math.abs(v)>=0x100000)?hx(v):String(v);}
function regNum(t){
  t=String(t).trim().replace(/,$/,"");
  if(t[0]!=="$")throw new Error("\""+t+"\" should be a register like $t0 or $8.");
  var n=t.slice(1);if(/^\d+$/.test(n)){var k=+n;if(k>31)throw new Error(t+": registers go from $0 to $31.");return k;}
  var i=NAMES.indexOf(n);if(i<0)throw new Error("Unknown register "+t+".");return i;
}
function rname(i){return "$"+NAMES[i];}
function imm(t){t=String(t).trim();var v=/^-?0x/i.test(t)?(t[0]==="-"?-parseInt(t.slice(1),16):parseInt(t,16)):parseInt(t,10);if(isNaN(v))throw new Error("\""+t+"\" should be a number.");return v;}
function memop(t){var m=/^(-?(?:0x[0-9a-f]+|\d+))?\s*\(\s*(\$\w+)\s*\)$/i.exec(String(t).trim());if(!m)throw new Error("\""+t+"\" should look like 4($s0).");return {off:m[1]?imm(m[1]):0,rs:regNum(m[2])};}

var OPS={
  add:"rrr",addu:"rrr",sub:"rrr",subu:"rrr",and:"rrr",or:"rrr",nor:"rrr",xor:"rrr",slt:"rrr",sltu:"rrr",
  sll:"rri",srl:"rri",sra:"rri",addi:"rri",addiu:"rri",andi:"rri",ori:"rri",xori:"rri",slti:"rri",
  lui:"ri",lw:"rm",sw:"rm",lb:"rm",lbu:"rm",sb:"rm",mul:"rrr",mult:"rr",mflo:"q",mfhi:"q",sltiu:"rri",beq:"rrl",bne:"rrl",j:"l",jal:"l",jr:"r",
  move:"rr",li:"ri",blt:"rrl",bgt:"rrl",ble:"rrl",bge:"rrl",b:"l",nop:""
};
var PSEUDO={move:1,li:1,blt:1,bgt:1,ble:1,bge:1,b:1};

function parse(src){
  var lines=String(src).replace(/\r/g,"").split("\n"),prog=[],labels={},rows=[];
  lines.forEach(function(raw){
    var text=raw.replace(/#.*/,"").trim(),row={raw:raw,ins:-1};
    while(true){var m=/^([A-Za-z_][\w]*)\s*:\s*/.exec(text);if(!m)break;labels[m[1]]=prog.length;text=text.slice(m[0].length);}
    if(text){
      var sp=text.search(/\s/),op=(sp<0?text:text.slice(0,sp)).toLowerCase(),rest=sp<0?"":text.slice(sp+1);
      if(!(op in OPS))throw new Error("Line \""+raw.trim()+"\": unknown instruction "+op+".");
      var args=rest.split(",").map(function(a){return a.trim();}).filter(function(a){return a!=="";});
      var want=OPS[op].length;if(args.length!==want)throw new Error("Line \""+raw.trim()+"\": "+op+" needs "+want+" operand"+(want===1?"":"s")+".");
      row.ins=prog.length;prog.push({op:op,args:args,text:text,row:rows.length});
    }
    rows.push(row);
  });
  prog.forEach(function(p){
    var k=OPS[p.op],a=p.args;
    try{
      if(k==="rrr"){p.d=regNum(a[0]);p.s=regNum(a[1]);p.t=regNum(a[2]);}
      else if(k==="rri"){p.d=regNum(a[0]);p.s=regNum(a[1]);p.i=imm(a[2]);}
      else if(k==="ri"){p.d=regNum(a[0]);p.i=imm(a[1]);}
      else if(k==="rr"){p.d=regNum(a[0]);p.s=regNum(a[1]);}
      else if(k==="rm"){p.d=regNum(a[0]);var m=memop(a[1]);p.s=m.rs;p.i=m.off;}
      else if(k==="rrl"){p.s=regNum(a[0]);p.t=regNum(a[1]);p.L=a[2];}
      else if(k==="l"){p.L=a[0];}
      else if(k==="r"){p.s=regNum(a[0]);}
      else if(k==="q"){p.d=regNum(a[0]);}
      if(p.L!==undefined&&!(p.L in labels))throw new Error("label "+p.L+" is not defined.");
    }catch(e){throw new Error("Line \""+p.text+"\": "+e.message);}
  });
  return {prog:prog,labels:labels,rows:rows};
}

function State(P,init){
  this.r=new Array(32).fill(0);this.mem={};this.pc=0;this.steps=0;this.done=false;this.msg="Ready. Press Step to run the first instruction.";this.changed={};this.memChanged={};
  this.r[29]=0x7FFFEFFC;this.r[28]=0x10008000;
  var self=this;
  Object.keys(init.regs||{}).forEach(function(k){self.r[regNum(k)]=s32(typeof init.regs[k]==="string"?imm(init.regs[k]):init.regs[k]);});
  (init.strings||[]).forEach(function(z){var b=u32(typeof z.base==="string"?imm(z.base):z.base);for(var i=0;i<=z.text.length;i++)sb(self,b+i,i<z.text.length?z.text.charCodeAt(i):0);});
  if(init.mem){var a=u32(typeof init.mem.base==="string"?imm(init.mem.base):init.mem.base);(init.mem.words||[]).forEach(function(w,i){self.mem[u32(a+4*i)]=s32(w);});}
}
function clone(st){var c=Object.create(State.prototype);c.r=st.r.slice();c.mem=Object.assign({},st.mem);c.pc=st.pc;c.steps=st.steps;c.done=st.done;c.msg=st.msg;c.changed=st.changed;c.memChanged=st.memChanged;c.lo=st.lo;c.hi=st.hi;return c;}
function lw(st,a){if(a%4)throw new Error("lw at "+hx(a)+" is not word-aligned (the address must be a multiple of 4).");return st.mem[a]|0;}
function lb(st,a){var w=st.mem[a-(a%4)]|0,sh=(3-(a%4))*8;return ((w>>>sh)&255)<<24>>24;}
function sb(st,a,v){var b=a-(a%4),w=st.mem[b]|0,sh=(3-(a%4))*8;st.mem[b]=s32((w&~(255<<sh))|((v&255)<<sh));}

function step(P,st){
  if(st.done)return st;
  var p=P.prog[st.pc];
  if(!p){st.done=true;st.msg="Finished: no more instructions.";return st;}
  var R=st.r,n=st.pc+1,msg="",ch={},mch={};
  function set(d,v){if(d===0){msg+=" (writes to $zero are ignored: it is always 0)";return;}R[d]=s32(v);ch[d]=1;}
  var a=R[p.s],b=R[p.t],S=rname(p.s),T=rname(p.t),D=rname(p.d);
  var sym={add:"+",addu:"+",sub:"−",subu:"−",and:"AND",or:"OR",xor:"XOR"};
  switch(p.op){
    case "add":case "addu":set(p.d,a+b);msg=D+" = "+S+" + "+T+" = "+show(a)+" + "+show(b)+" = "+show(R[p.d]);break;
    case "sub":case "subu":set(p.d,a-b);msg=D+" = "+S+" − "+T+" = "+show(a)+" − "+show(b)+" = "+show(R[p.d]);break;
    case "and":case "or":case "xor":var v=p.op==="and"?a&b:p.op==="or"?a|b:a^b;set(p.d,v);msg=D+" = "+S+" "+sym[p.op]+" "+T+" (bit by bit) = "+hx(a)+" "+sym[p.op]+" "+hx(b)+" = "+hx(v);break;
    case "nor":var v2=~(a|b);set(p.d,v2);msg=D+" = NOT("+S+" OR "+T+") = "+hx(v2)+(p.t===0||p.s===0?"  ← NOR with $zero is the NOT trick":"");break;
    case "slt":set(p.d,a<b?1:0);msg=D+" = ("+S+" < "+T+") ? = ("+show(a)+" < "+show(b)+") → "+R[p.d];break;
    case "sltu":set(p.d,u32(a)<u32(b)?1:0);msg=D+" = "+R[p.d]+" (unsigned compare)";break;
    case "sll":set(p.d,a<<p.i);msg=D+" = "+S+" << "+p.i+" = "+show(a)+" × "+Math.pow(2,p.i)+" = "+show(R[p.d]);break;
    case "srl":set(p.d,a>>>p.i);msg=D+" = "+S+" >> "+p.i+" (fill with 0s) = "+show(R[p.d]);break;
    case "sra":set(p.d,a>>p.i);msg=D+" = "+S+" >> "+p.i+" (copy the sign bit) = "+show(R[p.d]);break;
    case "addi":case "addiu":set(p.d,a+p.i);msg=D+" = "+S+" + "+p.i+" = "+show(a)+" + "+p.i+" = "+show(R[p.d]);break;
    case "andi":set(p.d,a&(p.i&0xFFFF));msg=D+" = "+S+" AND "+hx(p.i&0xFFFF)+" = "+hx(R[p.d])+" = "+show(R[p.d]);break;
    case "ori":set(p.d,a|(p.i&0xFFFF));msg=D+" = "+S+" OR "+hx(p.i&0xFFFF)+" = "+hx(R[p.d]);break;
    case "xori":set(p.d,a^(p.i&0xFFFF));msg=D+" = "+S+" XOR "+hx(p.i&0xFFFF)+" = "+hx(R[p.d]);break;
    case "slti":set(p.d,a<p.i?1:0);msg=D+" = ("+show(a)+" < "+p.i+") → "+R[p.d];break;
    case "lui":set(p.d,(p.i&0xFFFF)<<16);msg=D+" = "+hx(p.i&0xFFFF)+" in the upper 16 bits, lower 16 bits = 0 → "+hx(R[p.d]);break;
    case "li":set(p.d,p.i);msg="(pseudo) "+D+" = "+show(R[p.d]);break;
    case "move":set(p.d,a);msg="(pseudo for add "+D+", "+S+", $zero) "+D+" = "+show(a);break;
    case "lw":var ad=u32(a+p.i);var w=lw(st,ad);set(p.d,w);msg="address = "+S+" + "+p.i+" = "+hx(a)+" + "+p.i+" = "+hx(ad)+" → "+D+" = Mem["+hx(ad)+"] = "+show(w);break;
    case "lbu":var au=u32(a+p.i);set(p.d,lb(st,au)&255);msg="address = "+hx(au)+" → "+D+" = byte (unsigned) = "+R[p.d]+(R[p.d]>=32&&R[p.d]<127?" ('"+String.fromCharCode(R[p.d])+"')":R[p.d]===0?" (the null byte \\0)":"");break;
    case "mul":var m=Math.imul(a,b);set(p.d,m);msg=D+" = "+S+" × "+T+" = "+show(a)+" × "+show(b)+" = "+show(m);break;
    case "mult":var pr=BigInt(R[p.d])*BigInt(R[p.s]);st.lo=Number(BigInt.asIntN(32,pr));st.hi=Number(BigInt.asIntN(32,pr>>32n));msg="HI:LO = "+rname(p.d)+" × "+S+" = "+show(R[p.d])+" × "+show(a)+" = "+pr.toString();break;
    case "mflo":set(p.d,st.lo|0);msg=D+" = LO = "+show(st.lo|0);break;
    case "mfhi":set(p.d,st.hi|0);msg=D+" = HI = "+show(st.hi|0);break;
    case "sltiu":set(p.d,u32(a)<u32(p.i)?1:0);msg=D+" = "+R[p.d]+" (unsigned compare)";break;
    case "lb":var ab=u32(a+p.i);set(p.d,lb(st,ab));msg="address = "+hx(ab)+" → "+D+" = one byte = "+R[p.d];break;
    case "sw":var as=u32(a+p.i);if(as%4)throw new Error("sw at "+hx(as)+" is not word-aligned.");st.mem[as]=s32(R[p.d]);mch[as]=1;msg="address = "+S+" + "+p.i+" = "+hx(as)+" → Mem["+hx(as)+"] = "+D+" = "+show(R[p.d]);break;
    case "sb":var bs=u32(a+p.i);sb(st,bs,R[p.d]);mch[bs-(bs%4)]=1;msg="Mem byte "+hx(bs)+" = low 8 bits of "+D;break;
    case "beq":case "bne":case "blt":case "bgt":case "ble":case "bge":
      var c={beq:a===b,bne:a!==b,blt:a<b,bgt:a>b,ble:a<=b,bge:a>=b}[p.op],sg={beq:"==",bne:"!=",blt:"<",bgt:">",ble:"≤",bge:"≥"}[p.op];
      msg=(PSEUDO[p.op]?"(pseudo) ":"")+"Is "+S+" "+sg+" "+T+"?  "+show(a)+" "+sg+" "+show(b)+" → "+(c?"YES: jump to "+p.L:"no: go on to the next line");
      if(c)n=P.labels[p.L];break;
    case "j":case "b":n=P.labels[p.L];msg="Always jump to "+p.L;break;
    case "jal":set(31,BASE+4*(st.pc+1));n=P.labels[p.L];msg="jal "+p.L+": save the address of the NEXT instruction in $ra ("+hx(R[31])+"), then jump to "+p.L;break;
    case "jr":if(a===0){st.done=true;msg="jr "+S+": return (end of this program)";}else{var ix=(u32(a)-BASE)/4;if(!(ix>=0&&ix<=P.prog.length&&ix===Math.floor(ix)))throw new Error("jr "+S+": "+hx(a)+" is not an instruction address in this program.");n=ix;msg="jr "+S+": jump back to the address in "+S+" ("+hx(a)+"), the line after the jal that called us";}break;
    case "nop":msg="Do nothing";break;
  }
  st.pc=n;st.steps++;st.changed=ch;st.memChanged=mch;st.lastRow=p.row;
  st.msg="Step "+st.steps+" — "+p.text+":  "+msg;
  if(n<0||n>=P.prog.length){if(!st.done)st.msg+="   ✔ Finished.";st.done=true;}
  if(st.steps>=5000){st.done=true;st.msg+="  (Stopped after 5000 steps: probably an endless loop.)";}
  return st;
}
function runAll(P,st){var g=0;while(!st.done&&g++<5000)step(P,st);return st;}

/* ---------- rendering ---------- */
var REG={},seq=0;
function usedRegs(P,extra){var s={};P.prog.forEach(function(p){["d","s","t"].forEach(function(k){if(p[k]!==undefined)s[p[k]]=1;});});(extra||[]).forEach(function(x){s[regNum(x)]=1;});delete s[0];return Object.keys(s).map(Number).sort(function(a,b){return a-b;});}
function view(id){
  var R=REG[id],P=R.P,st=R.hist[R.hist.length-1];
  var cur=st.done?-1:(P.prog[st.pc]?P.prog[st.pc].row:-1);
  var code=P.rows.map(function(rw,i){
    var pcs=rw.ins>=0?hx(BASE+4*rw.ins).slice(6):"";
    return "<div class=\"mt-line"+(i===cur?" cur":"")+(i===st.lastRow&&st.steps?" last":"")+"\"><span class=\"mt-ad\">"+(rw.ins>=0?"…"+pcs:"")+"</span><span class=\"mt-ar\">"+(i===cur?"▶":"")+"</span><code>"+esc(rw.raw||" ")+"</code></div>";
  }).join("");
  var regs=R.show.map(function(i){return "<tr class=\""+(st.changed[i]?"chg":"")+"\"><th>"+rname(i)+"</th><td>"+esc(show(st.r[i]))+"</td></tr>";}).join("");
  var mk=Object.keys(st.mem).map(Number).sort(function(a,b){return a-b;});
  var mem=mk.length?"<table class=\"mt-tab\"><thead><tr><th>Address</th><th>Word</th></tr></thead><tbody>"+mk.map(function(a){return "<tr class=\""+(st.memChanged[a]?"chg":"")+"\"><th>"+hx(a)+(R.lab&&R.lab[a]?" <small>"+esc(R.lab[a])+"</small>":"")+"</th><td>"+esc(show(st.mem[a]))+"</td></tr>";}).join("")+"</tbody></table>":"";
  return "<div class=\"mt-code\">"+code+"</div><div class=\"mt-side\"><table class=\"mt-tab\"><thead><tr><th>Reg</th><th>Value</th></tr></thead><tbody>"+regs+"</tbody></table>"+mem+"</div>"+
    "<p class=\"mt-msg"+(st.done?" fin":"")+"\" aria-live=\"polite\">"+esc(st.msg)+"</p><p class=\"mt-cnt\">Instructions executed: <b>"+st.steps+"</b></p>";
}
function build(d){
  var id="mt"+(++seq),P;
  try{P=parse(d.code);}catch(e){return "<div class=\"err\">"+esc(e.message)+"</div>";}
  var st0=new State(P,d);
  var lab={};if(d.mem&&d.mem.labels){var b=u32(imm(String(d.mem.base)));d.mem.labels.forEach(function(l,i){if(l)lab[u32(b+4*i)]=l;});}
  REG[id]={P:P,hist:[st0],show:usedRegs(P,d.show),lab:lab,d:d};
  return "<figure class=\"mt\" id=\""+id+"\">"+(d.title?"<figcaption class=\"mt-title\">"+esc(d.title)+"</figcaption>":"")+
    "<div class=\"mt-btns\"><button type=\"button\" class=\"btn mt-b\" data-mt=\""+id+"\" data-a=\"step\">Step ▶</button><button type=\"button\" class=\"btn ghost mt-b\" data-mt=\""+id+"\" data-a=\"back\">◀ Back</button><button type=\"button\" class=\"btn ghost mt-b\" data-mt=\""+id+"\" data-a=\"run\">Run to end</button><button type=\"button\" class=\"btn ghost mt-b\" data-mt=\""+id+"\" data-a=\"reset\">Reset</button></div>"+
    "<div class=\"mt-body\">"+view(id)+"</div>"+(d.cap?"<p class=\"cap\">"+esc(d.cap)+"</p>":"")+"</figure>";
}
document.addEventListener("click",function(e){
  var b=e.target.closest(".mt-b");if(!b)return;var R=REG[b.dataset.mt];if(!R)return;
  var cur=R.hist[R.hist.length-1],a=b.dataset.a;
  try{
    if(a==="step"&&!cur.done)R.hist.push(step(R.P,clone(cur)));
    else if(a==="back"&&R.hist.length>1)R.hist.pop();
    else if(a==="run"){var s=clone(cur);while(!s.done&&s.steps<5000){s=step(R.P,clone(s));R.hist.push(s);}}
    else if(a==="reset")R.hist=[R.hist[0]];
  }catch(err){var s2=clone(cur);s2.done=true;s2.msg="⚠ "+err.message;R.hist.push(s2);}
  var fig=document.getElementById(b.dataset.mt);fig.querySelector(".mt-body").innerHTML=view(b.dataset.mt);
  var nb=fig.querySelector(".mt-b[data-a=\""+a+"\"]");if(nb)nb.focus();
});

/* ---------- sandbox tool ---------- */
function parseInit(regTxt,memTxt,baseTxt){
  var regs={};String(regTxt).split(/[,\n]/).forEach(function(x){x=x.trim();if(!x)return;var m=/^(\$\w+)\s*=\s*(-?(?:0x[0-9a-f]+|\d+))$/i.exec(x);if(!m)throw new Error("Registers: write like $s0 = 5, $a0 = 0x10010000");regs[m[1]]=imm(m[2]);});
  var words=String(memTxt).split(/[,\s]+/).filter(Boolean).map(imm);
  return {regs:regs,mem:words.length?{base:baseTxt||"0x10010000",words:words}:null};
}
window.toolMipsTrace=function(){
  var G=window.GUIDE,c=G.el("section","card tool");c.id="tool-mtrace";
  c.innerHTML="<div class=\"card-head\"><span class=\"badge\">Tool</span><h3>MIPS stepper</h3></div><div class=\"nut\"><p><span class=\"lab\">What it does.</span> Paste any MIPS code from a slide, an exercise or your own answer. Set the starting registers and memory, then step through it line by line and watch every register and memory word change. Use it to check your own traces.</p></div>"+
  "<label for=\"mtC\">Code</label><textarea id=\"mtC\" rows=\"9\" spellcheck=\"false\" class=\"mono\">      addi $t8, $zero, 0\n      addi $t1, $t0, 0       # address of current item\n      addi $t2, $t0, 16      # address just past the end (4 words)\nloop: beq  $t1, $t2, end\n      lw   $t3, 0($t1)\n      bne  $t3, $zero, skip\n      addi $t8, $t8, 1       # result++\nskip: addi $t1, $t1, 4\n      j loop\nend:</textarea>"+
  "<label for=\"mtR\">Starting registers</label><input id=\"mtR\" type=\"text\" value=\"$t0 = 0x10010000\" spellcheck=\"false\">"+
  "<label for=\"mtM\">Memory words starting at <input id=\"mtB\" type=\"text\" value=\"0x10010000\" style=\"width:9em\" spellcheck=\"false\"></label><input id=\"mtM\" type=\"text\" value=\"0, 5, 0, 7\" spellcheck=\"false\">"+
  "<div class=\"row\"><button class=\"btn\" type=\"button\" id=\"mtGo\">Load the code</button></div><div id=\"mtOut\"></div>";
  function go(){var o=c.querySelector("#mtOut");try{var ini=parseInit(c.querySelector("#mtR").value,c.querySelector("#mtM").value,c.querySelector("#mtB").value);ini.code=c.querySelector("#mtC").value;o.innerHTML=build(ini);}catch(e){o.innerHTML="<div class=\"err\">"+esc(e.message)+"</div>";}}
  c.querySelector("#mtGo").addEventListener("click",go);setTimeout(go,0);return c;
};
/* live runner support: where a trace is, and replaying it to a given step after the code changed */
function pos(id){var R=REG[id];return R?R.hist.length-1:0;}
function goTo(id,n){var R=REG[id];if(!R)return;var s=R.hist[R.hist.length-1];try{while(R.hist.length-1<n&&!s.done){s=step(R.P,clone(s));R.hist.push(s);}}catch(err){var s2=clone(s);s2.done=true;s2.msg="⚠ "+err.message;R.hist.push(s2);}var f=document.getElementById(id);if(f)f.querySelector(".mt-body").innerHTML=view(id);}
function final(d){var P=parse(d.code),s=new State(P,d),g=0;while(!s.done&&g++<5000)step(P,s);return {r:s.r.slice(),mem:Object.assign({},s.mem),steps:s.steps,msg:s.msg,used:usedRegs(P,d.show)};}
window.MTRACE={render:build,parse:parse,State:State,step:step,runAll:runAll,regNum:regNum,pos:pos,goTo:goTo,final:final,names:NAMES};
})();
