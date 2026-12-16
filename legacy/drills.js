/* Calculation drills engine (shared). Question generators come from window.DRILL_GENS (per subject).
   Every question is generated with new numbers and solved by code, so the key is always right.
   You type the answer (recall, not recognition), get a worked solution, and missed questions are kept
   (by seed) so you can redo exactly the same question later.
   Research basis: generating an answer beats choosing one; varied practice of one method improves transfer
   (Paas & van Merriënboer, 1994); feedback that shows the steps beats right/wrong (Shute, 2008). */
(function(){
"use strict";
var S=window.SUBJECT||{},KEY=(S.key||"sub")+"-drill-v1";
function G(){return window.GUIDE;}
function esc(s){return G().esc(s);}
/* seeded random numbers, so a missed question can be rebuilt exactly */
function rng(seed){var s=seed>>>0;return function(){s=(s+0x6D2B79F5)>>>0;var t=s;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return ((t^(t>>>14))>>>0)/4294967296;};}
function mk(r){return {R:function(a,b){return a+Math.floor(r()*(b-a+1));},pick:function(a){return a[Math.floor(r()*a.length)];}};}
function bin(v,w){var m=Math.pow(2,w);v=((v%m)+m)%m;var s=v.toString(2);while(s.length<w)s="0"+s;return s;}
function grp(s,k){var out="";for(var i=s.length;i>0;i-=k)out=s.slice(Math.max(0,i-k),i)+(out?" "+out:"");return out;}
function pad(s,k){while(s.length%k)s="0"+s;return s;}
function fix(x,d){var v=+x.toFixed(d);return String(v);}
function sci(x){if(x===0)return "0";var e=Math.floor(Math.log10(Math.abs(x)));if(e>=-2&&e<=6)return fix(x,4);return fix(x/Math.pow(10,e),4)+" × 10^{"+e+"}";}
var SUB="₀₁₂₃₄₅₆₇₈₉";function sb(n){return String(n).split("").map(function(c){return SUB[+c];}).join("");}

var GENS=window.DRILL_GENS||[];
/* ---------- answer checking ---------- */
function norm(s){return String(s||"").replace(/[₀-₉]/g,"").replace(/\(\d+\)$/,"").trim();}
function check(f,raw){
  var s=norm(raw);if(!s)return false;
  if(f.type==="bits")return s.replace(/[\s_]/g,"")===f.ans;
  if(f.type==="hex")return s.replace(/^0x/i,"").replace(/[\s_]/g,"").toUpperCase().replace(/^0+(?=.)/,"")===f.ans.toUpperCase().replace(/^0+(?=.)/,"");
  if(f.type==="base"){var c=function(x){x=x.replace(/[\s_]/g,"").toUpperCase().replace(/^0X/,"");var p=x.split(".");var ip=p[0].replace(/^0+(?=.)/,"");var fp=(p[1]||"").replace(/0+$/,"");return ip+(fp?"."+fp:"");};return c(s)===c(f.ans);}
  if(f.type==="text"){var t=s.toLowerCase().replace(/[\s.!]/g,"");return (f.acc||[f.ans]).some(function(a){return a.toLowerCase().replace(/\s/g,"")===t;});}
  if(f.type==="expr"){if(!window.MATHX)return false;return window.MATHX.same(s,f.ref,f.mode,f.dom).ok;}
  var plain=s.replace(/\s/g,"").replace(/^−/,"-").replace(/,(?=\d+$)/,".");var v=/^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(plain)?parseFloat(plain):NaN;
  if(isNaN(v)&&window.MATHX&&!/x/i.test(plain)){try{v=window.MATHX.num(plain);}catch(e){v=NaN;}}
  if(isNaN(v))return false;
  var a=+f.ans;if(f.abs!==undefined)return Math.abs(v-a)<=f.abs;
  var tol=f.tol===undefined?0.01:f.tol;return Math.abs(v-a)<=Math.max(tol*Math.abs(a),1e-9);
}

/* ---------- storage ---------- */
var data=null;
function load(){if(!data){data=G().store(KEY)||{};data.st=data.st||{};data.missed=data.missed||[];}return data;}
function save(){G().store(KEY,data);}
function genById(id){return GENS.filter(function(g){return g.id===id;})[0];}
function build(g,seed){var r=rng(seed);var x=g.make(mk(r));x.gen=g;x.seed=seed;return x;}
function weakPick(pool){load();var sc=pool.map(function(g){var s=data.st[g.id]||[0,0];return {g:g,w:s[1]?1.2-s[0]/s[1]+(s[1]<3?0.5:0):1.5};});var tot=sc.reduce(function(a,b){return a+b.w;},0),r=Math.random()*tot;for(var i=0;i<sc.length;i++){r-=sc[i].w;if(r<=0)return sc[i].g;}return sc[0].g;}

var cur=null,pending=null;
function statsHTML(){load();var tot=0,right=0;Object.keys(data.st).forEach(function(k){tot+=data.st[k][1];right+=data.st[k][0];});return "<div><b>"+tot+"</b><span>answered</span></div><div><b>"+(tot?Math.round(100*right/tot)+"%":"–")+"</b><span>right</span></div><div><b>"+data.missed.length+"</b><span>to redo</span></div>";}
function render(v){
  load();
  var byT={};GENS.forEach(function(g){(byT[g.topic]=byT[g.topic]||[]).push(g);});
  var tot=0,right=0;Object.keys(data.st).forEach(function(k){tot+=data.st[k][1];right+=data.st[k][0];});
  var opts="<option value=\"mix\">Mixed: weakest types more often</option>"+Object.keys(byT).map(function(t){var tp=G().topicById(t);return "<optgroup label=\""+t+" · "+esc(tp?G().plain(tp.title).replace(/:.*$/,""):"")+"\">"+byT[t].map(function(g){var s=data.st[g.id];return "<option value=\""+g.id+"\">"+esc(g.name)+(s?" ("+s[0]+"/"+s[1]+")":"")+"</option>";}).join("")+"</optgroup>";}).join("");
  v.innerHTML="<p class=\"crumb\">Calculation drills</p><section class=\"card\"><div class=\"card-head\"><h3>Calculation drills: "+GENS.length+" question types, endless numbers</h3></div>"+
    "<div class=\"mq-stats dr-stats\">"+statsHTML()+"</div>"+
    "<p>"+esc(S.drillIntro||"Every question has new numbers and is solved by code, so the key is always right. Type your answer (spaces are fine, 0x is optional), check it, then read the worked solution.")+"</p>"+
    "<div class=\"row dr-row\"><label for=\"drT\" class=\"sr\">Question type</label><select id=\"drT\">"+opts+"</select><button type=\"button\" class=\"btn\" id=\"drGo\">New question</button>"+(data.missed.length?"<button type=\"button\" class=\"btn ghost\" id=\"drRedo\">Redo a missed one ("+data.missed.length+")</button>":"")+"</div></section><div class=\"dr-area\"></div>";
  var sel=v.querySelector("#drT");if(pending){sel.value=pending;pending=null;}
  v.querySelector("#drGo").addEventListener("click",function(){var id=sel.value,g=id==="mix"?weakPick(GENS):genById(id);show(v,build(g,(Math.random()*4294967296)>>>0),false);});
  var rd=v.querySelector("#drRedo");if(rd)rd.addEventListener("click",function(){var m=data.missed[0],g=genById(m.g);if(!g){data.missed.shift();save();render(v);return;}show(v,build(g,m.s),true);});
  if(cur&&v.querySelector(".dr-area"))show(v,cur.x,cur.redo,true);
}
function show(v,x,redo,keep){
  cur={x:x,redo:redo};var area=v.querySelector(".dr-area");
  area.innerHTML="<section class=\"card dr\"><div class=\"mq-top\"><span class=\"badge\">"+x.gen.topic+"</span><span class=\"mq-tt\">"+esc(x.gen.name)+(redo?" · redo":"")+"</span></div><p class=\"mq-q\">"+G().fmt(x.q)+"</p>"+
    "<form class=\"dr-form\" autocomplete=\"off\">"+x.fields.map(function(f,i){return "<label class=\"dr-f\"><span>"+esc(f.label)+"</span><input type=\"text\" inputmode=\""+(f.type==="num"&&!window.MATHX?"decimal":"text")+"\" placeholder=\""+(f.type==="expr"?"e.g. 3x^2*sin(x) + e^(2x)":f.type==="num"&&window.MATHX?"a number, or e.g. 32pi/5, sqrt(2)":"")+"\" spellcheck=\"false\" data-i=\""+i+"\"><i class=\"dr-mark\" aria-hidden=\"true\"></i></label>";}).join("")+
    "<div class=\"row\"><button type=\"submit\" class=\"btn\">Check</button><button type=\"button\" class=\"btn ghost\" id=\"drShow\">Show the solution</button></div></form><div class=\"dr-fb\" aria-live=\"polite\"></div></section>";
  var form=area.querySelector("form"),done=false;
  function finish(gave){
    if(done)return;done=true;var allOk=true;
    form.querySelectorAll("input").forEach(function(inp){var f=x.fields[+inp.dataset.i],ok=!gave&&check(f,inp.value);if(!ok)allOk=false;var lab=inp.parentNode;lab.classList.add(ok?"ok":"no");lab.querySelector(".dr-mark").textContent=ok?"✓":"✗";inp.readOnly=true;if(!ok){var a=document.createElement("span");a.className="dr-ans";a.innerHTML="Answer: <b class=\"dr-ansv\">"+G().fmt(f.show||(f.type==="num"?fix(+f.ans,6):f.ans))+"</b>";lab.appendChild(a);}});
    load();var s=data.st[x.gen.id]||[0,0];s[1]++;if(allOk)s[0]++;data.st[x.gen.id]=s;
    var key={g:x.gen.id,s:x.seed};data.missed=data.missed.filter(function(m){return !(m.g===key.g&&m.s===key.s);});if(!allOk){data.missed.push(key);if(data.missed.length>40)data.missed.shift();}
    save();var stb=v.querySelector(".dr-stats");if(stb)stb.innerHTML=statsHTML();
    if(!allOk&&window.STUDY&&STUDY.isStudied(x.gen.topic))STUDY.grade(x.gen.topic,1);
    var fb=area.querySelector(".dr-fb");
    fb.innerHTML="<div class=\"mq-why "+(allOk?"ok":"no")+"\"><b>"+(allOk?"All correct.":(gave?"Here is the worked solution.":"Not quite — compare with the steps."))+"</b>"+(allOk?"":" This question is saved under “Redo a missed one”.")+"</div><div class=\"sec exp\"><h4 class=\"label\">Worked solution</h4><div class=\"inner\">"+G().bodyHTML(x.steps)+"</div></div><div class=\"row\"><button type=\"button\" class=\"btn\" id=\"drNext\">Next question</button></div>";
    G().initViz(fb);
    fb.querySelector("#drNext").addEventListener("click",function(){cur=null;var sel=document.getElementById("drT");var id=sel?sel.value:"mix";render(v);var s2=document.getElementById("drT");if(s2)s2.value=id;var g=id==="mix"?weakPick(GENS):genById(id);show(v,build(g,(Math.random()*4294967296)>>>0),false);});
    fb.querySelector("#drNext").focus();
  }
  form.addEventListener("submit",function(e){e.preventDefault();var empty=[].some.call(form.querySelectorAll("input"),function(i){return !i.value.trim();});if(empty&&!form.dataset.warned){form.dataset.warned="1";area.querySelector(".dr-fb").innerHTML="<p class=\"note\">Fill in every box, or press Check again to mark the empty ones wrong.</p>";return;}finish(false);});
  area.querySelector("#drShow").addEventListener("click",function(){finish(true);});
  if(!keep){var first=form.querySelector("input");if(first)first.focus({preventScroll:true});area.scrollIntoView({block:"start",behavior:"smooth"});}
}

window.DRILLS={gens:GENS,build:build,check:check};window.ICS_DRILLS=window.DRILLS;
window.TOPIC_LINKS=(window.TOPIC_LINKS||[]).concat([function(t){var gs=GENS.filter(function(g){return g.topic===t.id;});if(!gs.length)return null;
  var p=G().el("p","gen-link","<a href=\"#drill\">Drill this topic's calculations: "+gs.map(function(g){return esc(g.name.toLowerCase());}).join(", ")+"</a>");p.querySelector("a").addEventListener("click",function(){pending=gs[0].id;cur=null;});return p;}]);
S.views=(S.views||[]).concat([{id:"drill",icon:"∑",name:"Calculation drills",render:render}]);
})();
