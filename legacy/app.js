(function(){
"use strict";
var S=window.SUBJECT||{};var KEY=S.key||"lrg";

/* ---------- small helpers ---------- */
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
function fmt(s){
  s=String(s==null?"":s);
  if(s.indexOf("`")>=0&&/`[^`]+`/.test(s))return s.split(/(`[^`]+`)/).map(function(seg){return /^`[^`]+`$/.test(seg)?'<code class="ic">'+esc(seg.slice(1,-1))+'</code>':fmt1(seg);}).join("");
  return fmt1(s);
}
function fmt1(s){
  var h=esc(s);
  h=h.replace(/\{\{([\s\S]*?)\}\}/g,function(_,x){return '<span class="m">'+x+'</span>';});
  h=h.replace(/\*\*([\s\S]*?)\*\*/g,"<b>$1</b>");
  h=h.replace(/_\{([^}]*)\}/g,"<sub>$1</sub>");
  h=h.replace(/\^\{([^}]*)\}/g,"<sup>$1</sup>");
  h=h.replace(/([A-Za-z]*)([A-Za-z\)])_([A-Za-z0-9]{1,4})(?![A-Za-z0-9_])/g,function(m,w,c,x){return (w&&/^\d/.test(x))?m:w+c+"<sub>"+x+"</sub>";});
  return h;
}
function plain(s){return String(s).replace(/\{\{|\}\}|\*\*|`/g,"").replace(/_\{([^}]*)\}/g,"_$1").replace(/\^\{([^}]*)\}/g,"^$1");}
function el(tag,cls,html){var e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e;}
function $(id){return document.getElementById(id);}
function store(key,val){try{if(val===undefined){var v=localStorage.getItem(key);return v?JSON.parse(v):null;}localStorage.setItem(key,JSON.stringify(val));}catch(e){return null;}}

/* ---------- propositional parser (priority: not, and, or, implies, iff) ---------- */
function normalize(s){
  return s.replace(/<->|<=>|↔|⟺|⇔/g,"↔").replace(/->|=>|→|⟹|⇒/g,"→")
    .replace(/~|!|¬|\bnot\b/gi,"¬").replace(/\/\\|&&|&|∧|\band\b/gi,"∧")
    .replace(/\\\/|\|\||\||∨|\bor\b/gi,"∨").replace(/⊕|\bxor\b/gi,"⊕").replace(/\s+/g,"");
}
function parseFormula(src){
  var s=normalize(src), i=0;
  if(!s) throw new Error("Type a statement first, for example p → q.");
  function peek(){return s[i];}
  function iff(){var l=imp();while(peek()==="↔"){i++;l={t:"iff",a:l,b:imp()};}return l;}
  function imp(){var l=or();if(peek()==="→"){i++;return {t:"imp",a:l,b:imp()};}return l;}
  function or(){var l=and();while(peek()==="∨"||peek()==="⊕"){var x=peek()==="⊕";i++;l={t:x?"xor":"or",a:l,b:and()};}return l;}
  function and(){var l=not();while(peek()==="∧"){i++;l={t:"and",a:l,b:not()};}return l;}
  function not(){
    if(peek()==="¬"){i++;return {t:"not",a:not()};}
    var c=peek();
    if(c==="("){i++;var n=iff();if(peek()!==")")throw new Error("A bracket is not closed.");i++;return n;}
    if(c&&/[a-z]/.test(c)){i++;return {t:"var",n:c};}
    if(c==="T"||c==="F"){i++;return {t:"const",v:c==="T"};}
    if(c===undefined)throw new Error("The statement ends too early. Something is missing after the last symbol.");
    throw new Error("Unexpected symbol \""+c+"\". Use letters p, q, r for variables and ¬ ∧ ∨ → ↔ for connectives.");
  }
  var tree=iff();
  if(i<s.length)throw new Error("Unexpected \""+s[i]+"\" near the end of the statement.");
  return tree;
}
window.LOGIC={parseFormula:function(s){return parseFormula(s);},evalF:function(n,e){return evalF(n,e);}};
var PREC={iff:1,imp:2,or:3,xor:3,and:4,not:5,var:6,const:6};
var SYM={iff:"↔",imp:"→",or:"∨",xor:"⊕",and:"∧"};
function show(n,pp){
  pp=pp||0;var out;
  if(n.t==="var")return n.n;
  if(n.t==="const")return n.v?"T":"F";
  if(n.t==="not"){var c=show(n.a,PREC.not);return "¬"+c;}
  var p=PREC[n.t];
  var strict=(n.t==="imp"||n.t==="iff");
  var l=show(n.a,strict?p+1:p), r=show(n.b,strict?p+1:p+1);
  out=l+" "+SYM[n.t]+" "+r;
  return (p<pp||(strict&&p<=pp&&pp>0&&false))?"("+out+")":out;
}
function showWrap(n,pp){ // brackets whenever a child has lower or equal priority than its parent operator, except same and/or
  if(n.t==="var")return n.n;
  if(n.t==="const")return n.v?"T":"F";
  if(n.t==="not"){var a=n.a;var s=showWrap(a,5);return "¬"+((a.t==="var"||a.t==="const"||a.t==="not")?s:"("+s+")");}
  var p=PREC[n.t];
  function child(c){
    if(c.t==="var"||c.t==="const"||c.t==="not")return showWrap(c);
    var cp=PREC[c.t];
    var need=cp<p||(cp===p&&!(n.t===c.t&&(n.t==="and"||n.t==="or")));
    var s=showWrap(c);
    return need?"("+s+")":s;
  }
  return child(n.a)+" "+SYM[n.t]+" "+child(n.b);
}
function evalF(n,env){
  switch(n.t){
    case "var":return env[n.n];
    case "const":return n.v;
    case "not":return !evalF(n.a,env);
    case "and":return evalF(n.a,env)&&evalF(n.b,env);
    case "or":return evalF(n.a,env)||evalF(n.b,env);
    case "xor":return evalF(n.a,env)!==evalF(n.b,env);
    case "imp":return !evalF(n.a,env)||evalF(n.b,env);
    case "iff":return evalF(n.a,env)===evalF(n.b,env);
  }
}
function varsOf(n,set){set=set||{};if(n.t==="var")set[n.n]=1;else if(n.a){varsOf(n.a,set);if(n.b)varsOf(n.b,set);}return set;}
function subs(n,list,seen){
  list=list||[];seen=seen||{};
  if(n.a)subs(n.a,list,seen);if(n.b)subs(n.b,list,seen);
  if(n.t!=="var"&&n.t!=="const"){var k=showWrap(n);if(!seen[k]){seen[k]=1;list.push(n);}}
  return list;
}
function rowsFor(vars){
  var rows=[],n=vars.length,total=1<<n;
  for(var m=0;m<total;m++){var env={};for(var j=0;j<n;j++){env[vars[j]]=!((m>>(n-1-j))&1);}rows.push(env);}
  return rows; // first row = all T
}
var TF=function(b){return b?"T":"F";};

function truthTableHTML(exprA,exprB,wantVerdict){
  var A=parseFormula(exprA), B=exprB?parseFormula(exprB):null;
  var vs=Object.keys(Object.assign({},varsOf(A),B?varsOf(B):{})).sort();
  if(vs.length>5)throw new Error("Use at most 5 variables (that is already 32 rows).");
  var rows=rowsFor(vs), cols=[], head="", body="";
  var kind="";
  vs.forEach(function(v){head+="<th>"+v+"</th>";});
  var sa=subs(A);
  if(B){
    head+="<th class=\"final\">"+esc(showWrap(A))+"</th><th class=\"final\">"+esc(showWrap(B))+"</th><th>equal?</th>";
    var eq=true;
    rows.forEach(function(env){
      var a=evalF(A,env),b=evalF(B,env);if(a!==b)eq=false;
      body+="<tr>"+vs.map(function(v){return "<td class=\""+TF(env[v])+"\">"+TF(env[v])+"</td>";}).join("")+
        "<td class=\"final "+TF(a)+"\">"+TF(a)+"</td><td class=\"final "+TF(b)+"\">"+TF(b)+"</td><td>"+(a===b?"✓":"✗")+"</td></tr>";
    });
    var v="<div class=\"verdict\">"+(eq?"<span class=\"pill good\">Equivalent</span> The two columns match in every row.":"<span class=\"pill bad\">Not equivalent</span> The columns differ in at least one row.")+"</div>";
    return "<div class=\"tablewrap\"><table class=\"tt\"><thead><tr>"+head+"</tr></thead><tbody>"+body+"</tbody></table></div>"+v;
  }
  var showSubs=sa.length>1&&sa.length<=6;
  var colNodes=showSubs?sa:[A];
  colNodes.forEach(function(n,idx){head+="<th"+(idx===colNodes.length-1?" class=\"final\"":"")+">"+esc(showWrap(n))+"</th>";});
  var allT=true,allF=true;
  rows.forEach(function(env){
    var r="<tr>"+vs.map(function(v){return "<td class=\""+TF(env[v])+"\">"+TF(env[v])+"</td>";}).join("");
    colNodes.forEach(function(n,idx){var val=evalF(n,env);r+="<td class=\""+TF(val)+(idx===colNodes.length-1?" final":"")+"\">"+TF(val)+"</td>";});
    var fin=evalF(A,env);if(fin)allF=false;else allT=false;
    body+=r+"</tr>";
  });
  kind=allT?"<span class=\"pill good\">Tautology</span> true for every row.":allF?"<span class=\"pill bad\">Contradiction</span> false for every row.":"<span class=\"pill info\">Satisfiable, not a tautology</span> true in some rows and false in others.";
  return "<div class=\"tablewrap\"><table class=\"tt\"><thead><tr>"+head+"</tr></thead><tbody>"+body+"</tbody></table></div>"+(wantVerdict?"<div class=\"verdict\">"+kind+"</div>":"");
}
function normalForms(exprA){
  var A=parseFormula(exprA);
  var vs=Object.keys(varsOf(A)).sort();
  var rows=rowsFor(vs), cl=[], dj=[];
  rows.forEach(function(env){
    if(evalF(A,env)){dj.push("("+vs.map(function(v){return env[v]?v:"¬"+v;}).join(" ∧ ")+")");}
    else{cl.push("("+vs.map(function(v){return env[v]?"¬"+v:v;}).join(" ∨ ")+")");}
  });
  return {cnf:cl.length?cl.join(" ∧ "):"T (no false rows, so f is a tautology)",dnf:dj.length?dj.join(" ∨ "):"F (no true rows, so f is a contradiction)",vars:vs};
}

/* ---------- body renderer ---------- */
function tableHTML(t){
  var cls=t.cls||"";
  var h="<div class=\"tablewrap\"><table"+(cls?" class=\""+cls+"\"":"")+">";
  if(t.head)h+="<thead><tr>"+t.head.map(function(c){return "<th>"+fmt(c)+"</th>";}).join("")+"</tr></thead>";
  h+="<tbody>"+t.rows.map(function(r){return "<tr>"+r.map(function(c){var k=(c==="T"||c==="F")?c:"";return "<td"+(k?" class=\""+k+"\"":"")+">"+fmt(c)+"</td>";}).join("")+"</tr>";}).join("")+"</tbody></table></div>";
  return h;
}
function hasseSVG(d){
  var names=Object.keys(d.nodes), W=300, H=190, px=60, py=36, maxX=2, maxY=0;
  names.forEach(function(k){if(d.nodes[k][1]>maxY)maxY=d.nodes[k][1];if(d.nodes[k][0]>maxX)maxX=d.nodes[k][0];});
  var gx=(W-2*px)/maxX;
  var gy=maxY?(H-2*py)/maxY:0;
  function pos(k){var p=d.nodes[k];return [px+p[0]*gx,H-py-p[1]*gy];}
  var s="<svg class=\"hasse\" viewBox=\"0 0 "+W+" "+H+"\" width=\""+W+"\" role=\"img\" aria-label=\"Hasse diagram\">";
  d.edges.forEach(function(e){var a=pos(e[0]),b=pos(e[1]);s+="<line x1=\""+a[0]+"\" y1=\""+a[1]+"\" x2=\""+b[0]+"\" y2=\""+b[1]+"\"/>";});
  names.forEach(function(k){var p=pos(k);var anchor=p[0]<W/2-5?"end":(p[0]>W/2+5?"start":"middle");var tx=anchor==="end"?p[0]-14:anchor==="start"?p[0]+14:p[0];var ty=anchor==="middle"?(d.nodes[k][1]===maxY?p[1]-14:p[1]+26):p[1]+5;
    s+="<circle cx=\""+p[0]+"\" cy=\""+p[1]+"\" r=\"6\"/><text x=\""+tx+"\" y=\""+ty+"\" text-anchor=\""+anchor+"\">"+esc(k)+"</text>";});
  return s+"</svg>";
}
function infHTML(d){
  var p=d.prem.map(function(x){return "<span class=\"m\">"+fmt(x)+"</span>";}).join("<span class=\"semi\">;</span>");
  return "<div class=\"inf\"><div class=\"inf-box\"><div class=\"inf-prem\">"+p+"</div><div class=\"inf-concl\"><span class=\"m\">"+fmt(d.concl)+"</span></div></div>"+(d.rule?"<span class=\"inf-rule\">"+fmt(d.rule)+"</span>":"")+"</div>";
}
function flowHTML(f){
  var s="<div class=\"flow\" role=\"group\" aria-label=\""+esc(plain(f.title||"Decision path"))+"\">";
  if(f.title)s+="<div class=\"flow-t\">"+fmt(f.title)+"</div>";
  s+="<ol>";
  (f.steps||[]).forEach(function(st){
    var stop=st.yes!=null?["Yes",st.yes,"No"]:["No",st.no,"Yes"];
    s+="<li><div class=\"flow-q\">"+fmt(st.q)+"</div><div class=\"flow-stop\"><b>"+stop[0]+" →</b> "+fmt(stop[1])+"</div><div class=\"flow-go\">"+stop[2]+" ↓</div></li>";
  });
  s+="</ol>";
  if(f.end)s+="<div class=\"flow-end\">"+fmt(f.end)+"</div>";
  return s+"</div>";
}
function bodyHTML(items){
  var out="";
  (items||[]).forEach(function(it){
    if(typeof it==="string"){out+="<p>"+fmt(it)+"</p>";return;}
    if(it.h){out+="<h4>"+fmt(it.h)+"</h4>";}
    else if(it.ul){out+="<ul>"+it.ul.map(function(x){return "<li>"+fmt(x)+"</li>";}).join("")+"</ul>";}
    else if(it.ol){out+="<ol>"+it.ol.map(function(x){return "<li>"+fmt(x)+"</li>";}).join("")+"</ol>";}
    else if(it.note){out+="<div class=\"note\">"+fmt(it.note)+"</div>";}
    else if(it.table){out+=tableHTML(it.table);}
    else if(it.hasse){out+=hasseSVG(it.hasse);}
    else if(it.inf){out+=infHTML(it.inf);}
    else if(it.flow){out+=flowHTML(it.flow);}
    else if(window.VIZ&&VIZ.has(it)){out+=VIZ.render(it);}
    else if(it.board){out+="<div class=\"board\"><span class=\"board-tag\">From the board</span>"+bodyHTML(it.board)+"</div>";}
    else if(it.tt){
      try{out+="<div class=\"ttwrap\"><div class=\"cap\">Truth table"+(it.vs?" comparison":"")+": <span class=\"m\">"+esc(it.tt)+"</span>"+(it.vs?" and <span class=\"m\">"+esc(it.vs)+"</span>":"")+"</div>"+truthTableHTML(it.tt,it.vs,!!it.verdict)+"</div>";}
      catch(e){out+="<div class=\"err\">"+esc(e.message)+"</div>";}
    }
  });
  return out;
}
function bodyText(items){
  var t=[];
  (items||[]).forEach(function(it){
    if(typeof it==="string")t.push(plain(it));
    else if(it.h)t.push(plain(it.h));
    else if(it.ul||it.ol)(it.ul||it.ol).forEach(function(x){t.push("- "+plain(x));});
    else if(it.note)t.push(plain(it.note));
    else if(it.table){if(it.table.head)t.push(it.table.head.map(plain).join(" | "));it.table.rows.forEach(function(r){t.push(r.map(plain).join(" | "));});}
    else if(it.tt)t.push("(truth table of "+it.tt+(it.vs?" and "+it.vs:"")+")");
    else if(it.board)t.push("(from the board)\n"+bodyText(it.board));
    else if(it.flow){if(it.flow.title)t.push(plain(it.flow.title));it.flow.steps.forEach(function(x){t.push("- "+plain(x.q)+" "+(x.yes!=null?"Yes: "+plain(x.yes):"No: "+plain(x.no)));});if(it.flow.end)t.push(plain(it.flow.end));}
    else if(it.inf)t.push(it.inf.prem.join(" ; ")+"  ⊢  "+it.inf.concl+(it.inf.rule?"   ["+it.inf.rule+"]":""));
    else if(it.hasse)t.push("(Hasse diagram with edges "+it.hasse.edges.map(function(e){return e[0]+"-"+e[1];}).join(", ")+")");
  });
  return t.join("\n");
}

/* ---------- build page ---------- */
var TOPICS=window.TOPICS||[];
(function(){var add=window.CLASS_ADD||{},vis=window.VISUALS||{};TOPICS.forEach(function(t){if(vis[t.id]){t.visual=vis[t.id].items;t.real=vis[t.id].real;}});TOPICS.forEach(function(t){var x=add[t.id];if(!x)return;["explain","example","exercises"].forEach(function(k){if(x[k]){t[k]=(t[k]||[]).concat(x[k]);}});});
 var order={};(S.parts||[]).forEach(function(p,i){order[p.name]=i;});var orig=TOPICS.slice();TOPICS.sort(function(p,q){if(p.part!==q.part)return (order[p.part]||0)-(order[q.part]||0);return orig.indexOf(p)-orig.indexOf(q);});})();
var done=store(KEY+"-done-v1")||{};
var main=$("main"), side=$("side");

function exId(t,i){return "ex-"+t.id+"-"+(i+1);}
function totalEx(){var n=0;TOPICS.forEach(function(t){n+=t.exercises.length;});return n;}
function doneCount(t){var n=0;t.exercises.forEach(function(e,i){if(done[exId(t,i)])n++;});return n;}
function updateProgress(){
  var tot=totalEx(),d=0;TOPICS.forEach(function(t){d+=doneCount(t);});
  $("progFill").style.width=(tot?100*d/tot:0)+"%";
  $("progText").textContent=d+" of "+tot+" exercises done";
  TOPICS.forEach(function(t){
    var a=document.querySelector("#side a[data-id=\""+t.id+"\"]");if(!a)return;
    var all=doneCount(t)===t.exercises.length;
    a.classList.toggle("done",all);
    var tick=a.querySelector(".tick");if(tick)tick.textContent=all?"✓":"";
  });
}

var TOOLLINK=S.toolLinks||{};

function buildTopic(t){
  var card=el("section","card");card.id="t-"+t.id;card.setAttribute("aria-labelledby","h-"+t.id);
  var head=el("div","card-head");
  head.appendChild(el("span","badge","§ "+t.id));
  var h=el("h3",null,fmt(t.title));h.id="h-"+t.id;head.appendChild(h);
  var ab=el("button","btn ghost small ask-topic","Ask Claude");ab.type="button";ab.hidden=!askAvailable;ab.dataset.askTopic=t.id;head.appendChild(ab);
  card.appendChild(head);
  var split=el("div","split");
  var th=el("div","def");th.appendChild(el("p","col-h","Theory <span lang=\"vi\">· Lý thuyết</span>"));
  var nut=el("div","nut");nut.appendChild(el("p",null,"<span class=\"lab\">Definition, in a nutshell.</span> "+fmt(t.nutshell)));th.appendChild(nut);
  split.appendChild(th);
  var ex=el("div","sec exp");ex.appendChild(el("h4","label","Explanation"));ex.appendChild(el("div","inner",bodyHTML(t.explain)));
  if(t.visual||t.real){
    var see=el("aside","seeit");see.setAttribute("aria-label","Picture and real-life example");
    see.appendChild(el("p","col-h","See it <span lang=\"vi\">· Thực tế</span>"));
    if(t.real)see.appendChild(el("p","real",fmt(t.real)));
    if(t.visual)see.appendChild(el("div","inner",bodyHTML(t.visual)));
    split.appendChild(see);
  }else split.classList.add("solo");
  split.appendChild(ex);
  if(window.STUDY){var wu=STUDY.topicTop(t);if(wu)card.appendChild(wu);}
  card.appendChild(split);
  if(t.example&&t.example.length){
    var eg=el("div","sec example");eg.appendChild(el("h4","label","Example"));eg.appendChild(el("div","inner",bodyHTML(t.example)));card.appendChild(eg);
  }
  var xs=el("div","sec");xs.appendChild(el("h4","label","Exercises"));
  var ol=el("ol","exs");
  t.exercises.forEach(function(e,i){
    var id=exId(t,i);
    var li=el("li","ex"+(done[id]?" done":""));li.id=id;
    var q=el("div","ex-q");if(e.board)q.appendChild(el("span","board-tag","From class"));if(e.src)q.appendChild(el("span","book-tag",esc(e.src)));q.appendChild(el("span","ex-n","Exercise "+(i+1)+"."));q.appendChild(el("p",null,fmt(e.q)));li.appendChild(q);if(e.pre)li.appendChild(el("div","inner",bodyHTML([e.pre])));
    if(e.hint){(Array.isArray(e.hint)?e.hint:[e.hint]).forEach(function(h,k,arr){var hd=el("details","ans hint");hd.appendChild(el("summary",null,arr.length>1?"Hint "+(k+1):"Hint"));hd.appendChild(el("div","inner",bodyHTML([h])));li.appendChild(hd);});}
    var det=el("details","ans");det.appendChild(el("summary",null,"Show solution"));det.appendChild(el("div","inner",bodyHTML(e.a)));li.appendChild(det);
    var bar=el("div","ex-bar");
    var eb=el("button","btn ghost small","Walk me through it");eb.type="button";eb.hidden=!askAvailable;eb.dataset.askEx=t.id+":"+i;bar.appendChild(eb);
    var lab=el("label","chk");var cb=document.createElement("input");cb.type="checkbox";cb.checked=!!done[id];cb.dataset.ex=id;cb.id="cb-"+id;
    lab.appendChild(cb);lab.appendChild(document.createTextNode("I can do this"));bar.appendChild(lab);
    li.appendChild(bar);ol.appendChild(li);
  });
  xs.appendChild(ol);card.appendChild(xs);
  if(t.books){var bk=el("div","sec books");bk.appendChild(el("h4","label","From your textbooks <span lang=\"vi\">· Sách giáo khoa</span>"));
    var bh="";if(t.books.read)bh+="<p><span class=\"lab\">Read.</span> "+t.books.read.map(fmt).join("; ")+".</p>";
    if(t.books.more&&t.books.more.length)bh+="<p><span class=\"lab\">Then do.</span></p><ul class=\"book-list\">"+t.books.more.map(function(m){return "<li><b>"+fmt(m[0])+"</b>: "+fmt(m[1])+"</li>";}).join("")+"</ul>";
    if(t.books.note)bh+="<p class=\"note\">"+fmt(t.books.note)+"</p>";
    bk.appendChild(el("div","inner",bh));card.appendChild(bk);}
  if(window.STUDY){var sb=STUDY.topicBottom(t);if(sb)card.appendChild(sb);}
  if(t.tools){t.tools.forEach(function(k){var l=TOOLLINK[k];if(l){var p=el("p","toollink","<a href=\"#"+l[0]+"\">"+l[1]+"</a>");card.appendChild(p);}});}
  return card;
}

var askAvailable=false;
function navFor(i){
  var nav=el("nav","pager");nav.setAttribute("aria-label","Topic navigation");
  var prev=TOPICS[i-1],next=TOPICS[i+1];
  nav.innerHTML=(prev?"<a class=\"pg prev\" href=\"#"+prev.id+"\"><span class=\"pg-k\">Previous</span><span class=\"pg-t\">"+prev.id+" · "+fmt(prev.title)+"</span></a>":"<span></span>")+
    (next?"<a class=\"pg next\" href=\"#"+next.id+"\"><span class=\"pg-k\">Next</span><span class=\"pg-t\">"+next.id+" · "+fmt(next.title)+"</span></a>":"<a class=\"pg next\" href=\"#plan\"><span class=\"pg-k\">Next</span><span class=\"pg-t\">Back to your study plan</span></a>");
  return nav;
}
function buildHome(){
  var h=el("section","home view");h.id="v-home";
  var html="<h2 class=\"home-title\">"+esc(S.homeTitle||"")+"</h2><p class=\"home-sub\">"+(S.homeSub||"")+"</p>"+(window.STUDY?STUDY.homeTop():"");
  html+="<div class=\"home-cols\">";
  (S.parts||[]).map(function(x){return x.name;}).forEach(function(p){
    html+="<div class=\"home-col\"><h3>"+p+"</h3><ol class=\"map\">";
    TOPICS.filter(function(t){return t.part===p;}).forEach(function(t){
      var d=doneCount(t),n=t.exercises.length,cls=d===n?" all":(d?" some":"");
      var hasBoard=JSON.stringify(t).indexOf("\"board\"")>=0||t.id==="R17";
      html+="<li><a href=\"#"+t.id+"\" class=\"maprow"+cls+"\" data-map=\""+t.id+"\"><span class=\"mcode\">"+t.id+"</span><span class=\"mtitle\">"+fmt(t.title)+(hasBoard?" <span class=\"dot\" title=\"Has material from the board\">●</span>":"")+"</span><span class=\"mcount\">"+d+"/"+n+"</span></a></li>";
    });
    html+="</ol></div>";
  });
  html+="</div><p class=\"home-key\"><span class=\"dot\">●</span> includes material from your board photos</p>";
  h.innerHTML=html;return h;
}
function buildAll(){
  main.innerHTML="";side.innerHTML="";
  var homeLink=el("a","homelink","<span class=\"code\">⌂</span><span>Overview</span><span class=\"tick\"></span>");homeLink.href="#home";homeLink.dataset.id="home";side.appendChild(homeLink);
  main.appendChild(buildHome());
  if(window.STUDY)STUDY.sideTop(side,main);
  (S.parts||[]).map(function(x){return x.name;}).forEach(function(p){
    side.appendChild(el("h2",null,p));
    TOPICS.forEach(function(t,i){
      if(t.part!==p)return;
      var a=el("a",null,"<span class=\"code\">"+t.id+"</span><span>"+fmt(t.title.replace(/:.*$/,""))+"</span><span class=\"tick\"></span>");
      a.href="#"+t.id;a.dataset.id=t.id;side.appendChild(a);
      var v=el("div","view");v.id="v-"+t.id;
      var crumb=el("p","crumb",p+" · topic "+(TOPICS.filter(function(x){return x.part===p;}).indexOf(t)+1)+" of "+TOPICS.filter(function(x){return x.part===p;}).length);
      v.appendChild(crumb);v.appendChild(buildTopic(t));v.appendChild(navFor(i));
      main.appendChild(v);
    });
    if(window.STUDY&&STUDY.partEnd)STUDY.partEnd(p,side,main);
  });
  if((S.tools||[]).length)side.appendChild(el("h2",null,"Tools"));
  var BUILTIN={tt:toolTT,rel:toolRel,set:toolSet};
  (S.tools||[]).map(function(t){return [t.id,t.name,typeof t.build==="function"?t.build:BUILTIN[t.build]];}).forEach(function(x){
    var a=el("a",null,"<span class=\"code\">◇</span><span>"+x[1]+"</span><span class=\"tick\"></span>");a.href="#"+x[0];a.dataset.id=x[0];side.appendChild(a);
    var v=el("div","view");v.id="v-"+x[0];v.appendChild(el("p","crumb","Tools"));v.appendChild(x[2]());main.appendChild(v);
  });
  updateProgress();
}
var VIEW_IDS=null;
function route(){
  var h=(location.hash||"").slice(1);
  if(h.indexOf("t-")===0)h=h.slice(2);
  if(!document.getElementById("v-"+h))h="home";
  document.querySelectorAll(".view").forEach(function(v){v.hidden=(v.id!=="v-"+h);});
  document.querySelectorAll("#side a").forEach(function(a){var on=a.dataset.id===h;a.classList.toggle("on",on);if(on)a.setAttribute("aria-current","page");else a.removeAttribute("aria-current");});
  if(window.STUDY)STUDY.onRoute(h);
  if(h==="home"){var nh=buildHome();var old=document.getElementById("v-home");old.innerHTML=nh.innerHTML;}
  window.scrollTo(0,0);
  var t=topicById(h);if(t)setCtx(topicCtx(t));
  var cur=document.querySelector("#v-"+CSS.escape(h)+" h3, #v-"+CSS.escape(h)+" h2");
  if(cur&&route.started){cur.setAttribute("tabindex","-1");cur.focus({preventScroll:true});}
  route.started=true;
}
window.addEventListener("hashchange",route);
document.addEventListener("keydown",function(e){
  if(e.target.closest("input,textarea,[contenteditable]")||e.altKey||e.ctrlKey||e.metaKey)return;
  var v=document.querySelector(".view:not([hidden])");if(!v)return;
  if(e.key==="ArrowRight"){var n=v.querySelector(".pg.next");if(n){location.hash=n.getAttribute("href");}}
  if(e.key==="ArrowLeft"){var p=v.querySelector(".pg.prev");if(p){location.hash=p.getAttribute("href");}}
});

/* ---------- tools ---------- */
function insertAt(inp,txt){var s=inp.selectionStart||0,e=inp.selectionEnd||0;inp.value=inp.value.slice(0,s)+txt+inp.value.slice(e);inp.focus();var p=s+txt.length;inp.setSelectionRange(p,p);}

function toolTT(){
  var c=el("section","card tool");c.id="tool-tt";
  c.innerHTML="<div class=\"card-head\"><span class=\"badge\">Tool</span><h3>Truth table tool</h3></div>"+
   "<div class=\"nut\"><p><span class=\"lab\">What it does.</span> Type a statement. You get its truth table, whether it is a tautology, a contradiction or just satisfiable, and its CNF and DNF built from the table the way the lecture does it. Add a second statement to test equivalence.</p></div>"+
   "<label for=\"ttA\">Statement</label><input type=\"text\" id=\"ttA\" value=\"p → q\" autocomplete=\"off\" spellcheck=\"false\">"+
   "<label for=\"ttB\">Compare with (optional)</label><input type=\"text\" id=\"ttB\" value=\"\" placeholder=\"¬q → ¬p\" autocomplete=\"off\" spellcheck=\"false\">"+
   "<div class=\"row\" id=\"ttSyms\" role=\"group\" aria-label=\"Insert a symbol\"></div>"+
   "<div class=\"row\"><button class=\"btn\" id=\"ttGo\" type=\"button\">Build table</button><span class=\"pill info\" style=\"font-weight:500\">Also accepted: ~ & | -&gt; &lt;-&gt;. Priority: ¬, ∧, ∨, →, ↔</span></div>"+
   "<div class=\"row\" id=\"ttPre\" role=\"group\" aria-label=\"Examples\"></div>"+
   "<div class=\"out\" id=\"ttOut\"></div>";
  var syms=["¬","∧","∨","→","↔","(",")"];
  var symRow=c.querySelector("#ttSyms");
  syms.forEach(function(s){var b=el("button","chipbtn",s);b.type="button";b.setAttribute("aria-label","Insert "+s);b.addEventListener("click",function(){var f=document.activeElement&&(document.activeElement.id==="ttB")?c.querySelector("#ttB"):c.querySelector("#ttA");insertAt(f,s);});symRow.appendChild(b);});
  var pre=[["p → q",""],["¬(p ∧ q)","¬p ∨ ¬q"],["p → q","¬q → ¬p"],["p ↔ q","(p → q) ∧ (q → p)"],["(p → q) → (q → p)",""],["p ∧ ¬p",""],["p → ¬q ∨ r ↔ p ∧ ¬r",""]];
  var preRow=c.querySelector("#ttPre");
  pre.forEach(function(x){var b=el("button","chipbtn",esc(x[0])+(x[1]?"  vs  "+esc(x[1]):""));b.type="button";b.addEventListener("click",function(){c.querySelector("#ttA").value=x[0];c.querySelector("#ttB").value=x[1];run();});preRow.appendChild(b);});
  function run(){
    var out=c.querySelector("#ttOut"),a=c.querySelector("#ttA").value,b=c.querySelector("#ttB").value.trim();
    try{
      var h=truthTableHTML(a,b||null,true);
      if(!b){var nf=normalForms(a);h+="<h4>CNF (from the false rows)</h4><p class=\"m pairs\">"+esc(nf.cnf)+"</p><h4>DNF (from the true rows)</h4><p class=\"m pairs\">"+esc(nf.dnf)+"</p>";}
      out.innerHTML=h;
    }catch(e){out.innerHTML="<div class=\"err\">"+esc(e.message)+"</div>";}
  }
  c.querySelector("#ttGo").addEventListener("click",run);
  [c.querySelector("#ttA"),c.querySelector("#ttB")].forEach(function(i){i.addEventListener("keydown",function(ev){if(ev.key==="Enter"){ev.preventDefault();run();}});});
  setTimeout(run,0);
  return c;
}

function parseList(s){
  var seen={},out=[];
  s.split(/[,;\s]+/).map(function(x){return x.replace(/[{}]/g,"").trim();}).filter(Boolean).forEach(function(x){if(!seen[x]){seen[x]=1;out.push(x);}});
  return out;
}
function setStr(arr){return arr.length?"{"+arr.join(", ")+"}":"∅";}

function toolSet(){
  var c=el("section","card tool");c.id="tool-set";
  c.innerHTML="<div class=\"card-head\"><span class=\"badge\">Tool</span><h3>Set calculator</h3></div>"+
   "<div class=\"nut\"><p><span class=\"lab\">What it does.</span> Give a universal set U and two subsets X and Y. You get every set operation, with the binary string of each result.</p></div>"+
   "<label for=\"setU\">Universal set U (comma-separated, order sets the bit positions)</label><input type=\"text\" id=\"setU\" value=\"1, 3, 5, 7, 9\" autocomplete=\"off\">"+
   "<label for=\"setX\">X</label><input type=\"text\" id=\"setX\" value=\"1, 5, 9\" autocomplete=\"off\">"+
   "<label for=\"setY\">Y</label><input type=\"text\" id=\"setY\" value=\"1, 3, 9\" autocomplete=\"off\">"+
   "<div class=\"row\"><button class=\"btn\" id=\"setGo\" type=\"button\">Calculate</button></div><div class=\"out\" id=\"setOut\"></div>";
  function run(){
    var U=parseList(c.querySelector("#setU").value),X=parseList(c.querySelector("#setX").value),Y=parseList(c.querySelector("#setY").value),out=c.querySelector("#setOut");
    if(!U.length){out.innerHTML="<div class=\"err\">Add at least one element to U.</div>";return;}
    var inU=function(a){return a.filter(function(x){return U.indexOf(x)>=0;});};
    var warn="";var bx=X.filter(function(x){return U.indexOf(x)<0;}),by=Y.filter(function(x){return U.indexOf(x)<0;});
    if(bx.length||by.length)warn="<div class=\"err\">Ignored elements that are not in U: "+esc(bx.concat(by).join(", "))+". X and Y must be subsets of U.</div>";
    X=inU(X);Y=inU(Y);
    var bit=function(S){return U.map(function(u){return S.indexOf(u)>=0?"1":"0";}).join("");};
    var fromBits=function(b){return U.filter(function(u,i){return b[i]==="1";});};
    var op=function(f){var a=bit(X),b=bit(Y),r="";for(var i=0;i<U.length;i++)r+=f(a[i]==="1",b[i]==="1")?"1":"0";return r;};
    var rows=[["X",bit(X)],["Y",bit(Y)],["X̄ (complement)",op(function(a){return !a;})],["Ȳ (complement)",op(function(a,b){return !b;})],["X ∪ Y  (OR)",op(function(a,b){return a||b;})],["X ∩ Y  (AND)",op(function(a,b){return a&&b;})],["X \\ Y",op(function(a,b){return a&&!b;})],["Y \\ X",op(function(a,b){return b&&!a;})],["X ⊕ Y  (XOR)",op(function(a,b){return a!==b;})]];
    var h=warn+"<div class=\"tablewrap\"><table><thead><tr><th>Set</th><th>Binary string</th><th>Elements</th><th>Size</th></tr></thead><tbody>"+
      rows.map(function(r){var s=fromBits(r[1]);return "<tr><td>"+esc(r[0])+"</td><td class=\"m\">"+r[1]+"</td><td class=\"m\">"+esc(setStr(s))+"</td><td>"+s.length+"</td></tr>";}).join("")+"</tbody></table></div>";
    var sub=function(A,B){return A.every(function(x){return B.indexOf(x)>=0;});};
    h+="<p>X ⊆ Y: <b>"+(sub(X,Y)?"yes":"no")+"</b> &nbsp; Y ⊆ X: <b>"+(sub(Y,X)?"yes":"no")+"</b> &nbsp; |X × Y| = "+X.length+" · "+Y.length+" = <b>"+(X.length*Y.length)+"</b> &nbsp; |P(X)| = 2<sup>"+X.length+"</sup> = <b>"+Math.pow(2,X.length)+"</b></p>";
    out.innerHTML=h;
  }
  c.querySelector("#setGo").addEventListener("click",run);
  c.querySelectorAll("input").forEach(function(i){i.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();run();}});});
  setTimeout(run,0);
  return c;
}

/* relation checker */
function genRel(E,f){var p=[];E.forEach(function(a){E.forEach(function(b){if(f(a,b))p.push("("+a+","+b+")");});});return p.join(" ");}
var REL_PRESETS=[
  {n:"Divides on {1,2,3,4,6,12}",X:"1,2,3,4,6,12",R:function(E){return genRel(E,function(a,b){return +b%+a===0;});}},
  {n:"≤ on {1,2,3}",X:"1,2,3",R:function(E){return genRel(E,function(a,b){return +a<=+b;});}},
  {n:"≡ mod 3 on {0,…,5}",X:"0,1,2,3,4,5",R:function(E){return genRel(E,function(a,b){return (+a-+b)%3===0;});}},
  {n:"Lecture: a→b, a→c, b→a",X:"a,b,c",R:function(){return "(a,b) (a,c) (b,a)";}},
  {n:"Friends of 3 people",X:"A,B,C",R:function(){return "(A,B) (B,A) (B,C) (C,B)";}},
  {n:"x < y on {1,2,3}",X:"1,2,3",R:function(E){return genRel(E,function(a,b){return +a<+b;});}}
];
function analyzeRel(Xs,Rs){
  var E=parseList(Xs);
  if(!E.length)throw new Error("Add the elements of X first, for example 1, 2, 3.");
  if(E.length>10)throw new Error("Use at most 10 elements so the matrix stays readable.");
  var idx={};E.forEach(function(e,i){idx[e]=i;});
  var n=E.length,M=[];for(var i=0;i<n;i++){M.push([]);for(var j=0;j<n;j++)M[i].push(0);}
  var re=/\(\s*([^,()]+?)\s*,\s*([^()]+?)\s*\)/g,m,count=0;
  while((m=re.exec(Rs))){
    if(!(m[1] in idx)||!(m[2] in idx))throw new Error("The pair ("+m[1]+", "+m[2]+") uses an element that is not in X.");
    M[idx[m[1]]][idx[m[2]]]=1;count++;
  }
  if(!count&&/\S/.test(Rs))throw new Error("I could not read any pair. Write pairs like (1,2) (2,3).");
  var has=function(a,b){return M[a][b]===1;};
  var pairs=function(MM){var p=[];for(var i=0;i<n;i++)for(var j=0;j<n;j++)if(MM[i][j])p.push("("+E[i]+", "+E[j]+")");return p;};
  var P=function(a,b){return "("+E[a]+", "+E[b]+")";};
  var res={E:E,M:M,size:pairs(M).length};
  var miss=[];for(var a=0;a<n;a++)if(!has(a,a))miss.push(P(a,a));
  res.ref=miss.length===0;res.refWhy=res.ref?"every element is related to itself":"missing "+miss.join(", ");
  var symBad=null;for(var a=0;a<n&&!symBad;a++)for(var b=0;b<n;b++)if(has(a,b)&&!has(b,a)){symBad=[a,b];break;}
  res.sym=!symBad;res.symWhy=symBad?P(symBad[0],symBad[1])+" is in R but "+P(symBad[1],symBad[0])+" is not":"every pair has its reverse";
  var antBad=null;for(var a=0;a<n&&!antBad;a++)for(var b=0;b<n;b++)if(a!==b&&has(a,b)&&has(b,a)){antBad=[a,b];break;}
  res.ant=!antBad;res.antWhy=antBad?"both "+P(antBad[0],antBad[1])+" and "+P(antBad[1],antBad[0])+" are in R, but "+E[antBad[0]]+" ≠ "+E[antBad[1]]:"no two different elements are related both ways";
  var trBad=null;for(var a=0;a<n&&!trBad;a++)for(var b=0;b<n&&!trBad;b++)if(has(a,b))for(var c2=0;c2<n;c2++)if(has(b,c2)&&!has(a,c2)){trBad=[a,b,c2];break;}
  res.tra=!trBad;res.traWhy=trBad?P(trBad[0],trBad[1])+" and "+P(trBad[1],trBad[2])+" are in R but "+P(trBad[0],trBad[2])+" is not":"every two-step path has its shortcut";
  // closures
  var rc=M.map(function(r){return r.slice();});for(var a=0;a<n;a++)rc[a][a]=1;
  var sc=M.map(function(r,i){return r.map(function(v,j){return v||M[j][i]?1:0;});});
  var W=M.map(function(r){return r.slice();}),steps=[];
  for(var k=0;k<n;k++){
    var col=W.map(function(r){return r[k];}),row=W[k].slice(),added=[];
    for(var i=0;i<n;i++)for(var j=0;j<n;j++)if(!W[i][j]&&col[i]&&row[j]){W[i][j]=1;added.push(P(i,j));}
    steps.push({k:k,W:W.map(function(r){return r.slice();}),added:added});
  }
  res.rc=rc;res.sc=sc;res.tc=W;res.steps=steps;res.pairs=pairs;
  var base=pairs(M);
  res.diff=function(MM){var b=base;return pairs(MM).filter(function(p){return b.indexOf(p)<0;});};
  // classes and covers
  if(res.ref&&res.sym&&res.tra){
    var seen={},cls=[];for(var a=0;a<n;a++){if(seen[a])continue;var c3=[];for(var b=0;b<n;b++)if(has(a,b)){c3.push(E[b]);seen[b]=1;}cls.push(c3);}
    res.classes=cls;
  }
  if(res.ref&&res.ant&&res.tra){
    var cov=[];for(var a=0;a<n;a++)for(var b=0;b<n;b++)if(a!==b&&has(a,b)){var ok=true;for(var c4=0;c4<n;c4++)if(c4!==a&&c4!==b&&has(a,c4)&&has(c4,b)){ok=false;break;}if(ok)cov.push("("+E[a]+" → "+E[b]+")");}
    res.covers=cov;
  }
  return res;
}
function matrixHTML(E,M,label){
  return "<div class=\"tablewrap\"><table class=\"mat\"><thead><tr><th>"+esc(label||"")+"</th>"+E.map(function(e){return "<th>"+esc(e)+"</th>";}).join("")+"</tr></thead><tbody>"+
   M.map(function(r,i){return "<tr><th>"+esc(E[i])+"</th>"+r.map(function(v){return "<td>"+v+"</td>";}).join("")+"</tr>";}).join("")+"</tbody></table></div>";
}
function toolRel(){
  var c=el("section","card tool");c.id="tool-rel";
  c.innerHTML="<div class=\"card-head\"><span class=\"badge\">Tool</span><h3>Relation checker</h3></div>"+
   "<div class=\"nut\"><p><span class=\"lab\">What it does.</span> Enter a relation on a set. You get its matrix, the four properties with a counterexample when one fails, whether it is an equivalence relation or a partial order, its three closures, and the Warshall steps.</p></div>"+
   "<label for=\"relX\">Set X (comma-separated)</label><input type=\"text\" id=\"relX\" autocomplete=\"off\">"+
   "<label for=\"relR\">Pairs of R, written like (1,2) (2,3)</label><textarea id=\"relR\" rows=\"3\" spellcheck=\"false\"></textarea>"+
   "<div class=\"row\"><button class=\"btn\" id=\"relGo\" type=\"button\">Analyze</button></div>"+
   "<div class=\"row\" id=\"relPre\" role=\"group\" aria-label=\"Presets\"></div><div class=\"out\" id=\"relOut\"></div>";
  var X=c.querySelector("#relX"),R=c.querySelector("#relR"),pre=c.querySelector("#relPre");
  function load(p){X.value=p.X;R.value=p.R(parseList(p.X));run();}
  REL_PRESETS.forEach(function(p){var b=el("button","chipbtn",esc(p.n));b.type="button";b.addEventListener("click",function(){load(p);});pre.appendChild(b);});
  function prop(name,ok,why){return "<li><span class=\"pill "+(ok?"good":"bad")+"\">"+(ok?"Yes":"No")+"</span><b>"+name+"</b><span class=\"why\">"+esc(why)+"</span></li>";}
  function run(){
    var out=c.querySelector("#relOut");
    try{
      var r=analyzeRel(X.value,R.value),E=r.E;
      var kind=(r.ref&&r.sym&&r.tra)?"<span class=\"pill good\">Equivalence relation</span>":(r.ref&&r.ant&&r.tra)?"<span class=\"pill good\">Partial order</span>":"<span class=\"pill info\">Neither an equivalence relation nor a partial order</span>";
      var h="<h4>Matrix M_R  ("+r.size+" pairs)</h4>"+matrixHTML(E,r.M,"M_R");
      h+="<h4>Properties</h4><ul class=\"props\">"+prop("Reflexive",r.ref,r.refWhy)+prop("Symmetric",r.sym,r.symWhy)+prop("Antisymmetric",r.ant,r.antWhy)+prop("Transitive",r.tra,r.traWhy)+"</ul><p>"+kind+"</p>";
      if(r.classes)h+="<h4>Equivalence classes</h4><p class=\"pairs\">"+r.classes.map(function(k){return "["+k[0]+"] = "+setStr(k);}).join("<br>")+"</p>";
      if(r.covers)h+="<h4>Hasse diagram edges (smaller → larger, covers only)</h4><p class=\"pairs\">"+(r.covers.length?esc(r.covers.join("  ")):"none")+"</p>";
      var clo=function(name,MM){var d=r.diff(MM);return "<li><b>"+name+"</b><span class=\"why\">"+(d.length?"adds "+esc(d.join(" ")):"nothing to add, R already has this property")+"</span></li>";};
      h+="<h4>Closures</h4><ul class=\"props\">"+clo("Reflexive closure",r.rc)+clo("Symmetric closure",r.sc)+clo("Transitive closure",r.tc)+"</ul>";
      h+="<details class=\"ans\"><summary>Show Warshall steps</summary><div class=\"inner\"><p>W₀ = M_R. For each k, add (i, j) when i reaches k and k reaches j.</p>"+
        r.steps.map(function(s){return "<h4>W"+(s.k+1)+" (point "+esc(E[s.k])+"): "+(s.added.length?"adds "+esc(s.added.join(" ")):"adds nothing")+"</h4>"+matrixHTML(E,s.W,"W"+(s.k+1));}).join("")+"</div></details>";
      out.innerHTML=h;
    }catch(e){out.innerHTML="<div class=\"err\">"+esc(e.message)+"</div>";}
  }
  c.querySelector("#relGo").addEventListener("click",run);
  load(REL_PRESETS[3]);
  return c;
}

/* ---------- navigation behaviour ---------- */
(function(){
  var box=$("themeBox");if(!box)return;
  var saved=store("guide-theme");if(saved==="sage"||saved==="paper")saved="light";
  function apply(t){if(t)document.documentElement.setAttribute("data-reading",t);else document.documentElement.removeAttribute("data-reading");
    box.querySelectorAll("button").forEach(function(b){b.setAttribute("aria-pressed",b.dataset.t===(t||"auto")?"true":"false");});}
  apply(saved);
  box.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var t=b.dataset.t==="auto"?null:b.dataset.t;store("guide-theme",t);apply(t);});
})();
$("menuBtn").addEventListener("click",function(){var o=side.classList.toggle("open");$("menuBtn").setAttribute("aria-expanded",o?"true":"false");});
side.addEventListener("click",function(e){if(e.target.closest("a")){side.classList.remove("open");$("menuBtn").setAttribute("aria-expanded","false");}});
document.addEventListener("keydown",function(e){if(e.key==="Escape"){side.classList.remove("open");}});

main.addEventListener("change",function(e){
  var cb=e.target;if(!cb.dataset||!cb.dataset.ex)return;
  if(cb.checked)done[cb.dataset.ex]=true;else delete done[cb.dataset.ex];
  store(KEY+"-done-v1",done);
  var li=document.getElementById(cb.dataset.ex);if(li)li.classList.toggle("done",cb.checked);
  updateProgress();
});

/* ---------- Ask Claude ---------- */
var sampleFn=null, ctx=null, history=[], busy=false, controller=null;
var INSTR=S.instr||"You are a sharp, direct tutor for a first-year computer science student in a General Algebra course (propositional logic, quantifiers, sets, relations). Use the lecturer's notation: ¬ ∧ ∨ → ↔ ≡, ∀ ∃, ∈ ⊆ ∪ ∩ \\ ⊕, R⁻¹, S∘R, M_R, Warshall's algorithm. Answer in plain text only: no markdown symbols (no #, *, backticks) and no LaTeX. Use short paragraphs and number steps as 1) 2) 3). Be concise, under 170 words, unless the student asks for more. Give a small concrete example when it helps. If you pose a practice question, do not include its answer in the same message. If the student shares their own work and it has a mistake, say exactly where it goes wrong and why. For logic proofs use the lecturer's format: write every inference step on its own line exactly as  INF: premise 1 ; premise 2 => conclusion | rule name  (the page draws these as premises above a line and the conclusion below). For proof by contradiction, first write a line 'Assume ¬goal.', then the INF steps, and end with an INF step whose conclusion is contradiction and whose rule shows the formula that equals F.";
var DIRECT="ANSWER STYLE (overrides any length rule above): Answer the student's newest question directly in the first sentence: the result, the yes/no, the definition, or the method. Then give only the steps needed to support it. Do not restate the question, do not add background they did not ask for, do not answer other questions, do not end with an offer or a new question unless they asked for practice. Maths, code, article numbers and formulas stay exact.";
var CAVE="CAVEMAN MODE (overrides any length or style rule above). Talk like caveman: short words, short sentences, no filler (no 'essentially', 'basically', 'great question'), no praise, no hedging. First line = the answer itself (result, yes/no, definition, or which method). Then at most 3 short steps or bullets, about five words each. Drop 'the' and 'a' when it still reads smooth. Answer ONLY the newest question; never explain other questions, never add background, never end with an offer or a question unless the student asked for practice. Keep maths, formulas, code, numbers, article numbers and case names exact and correct: caveman words, not caveman facts. If a short answer would be wrong, add one more short line, not a paragraph. Example. Student: derivative of x^2 sin x? Tutor: 2x sin x + x^2 cos x. Product rule: (uv)' = u'v + uv'. u = x^2, v = sin x.";
function caveOn(){try{var v=localStorage.getItem("hub-cave");return v===null?true:v==="1";}catch(e){return true;}}
var CHIPS=S.chips||["Explain it more simply","Give me another example","Quiz me with one question","Where do students go wrong?"];

function topicById(id){return TOPICS.filter(function(t){return t.id===id;})[0];}
function topicCtx(t){return {label:t.id+" "+plain(t.title),text:"Topic "+t.id+": "+plain(t.title)+"\nIn a nutshell: "+plain(t.nutshell)+"\n"+bodyText(t.explain)+"\n"+bodyText(t.example)};}
function exCtx(t,i){var c=topicCtx(t);var e=t.exercises[i];c.label=t.id+" exercise "+(i+1);c.text+="\n\nExercise "+(i+1)+": "+plain(e.q)+(e.pre?"\n"+bodyText([e.pre]):"")+"\nOfficial answer (for you, the tutor): "+bodyText(e.a);return c;}

function setCtx(c){ctx=c;$("askCtxLabel").textContent="About: "+(c?c.label:"the whole guide");$("askCtxClear").hidden=!c;}
function openPanel(){$("askPanel").hidden=false;$("askFab").hidden=true;setTimeout(function(){$("askInput").focus();},0);}
function closePanel(){$("askPanel").hidden=true;$("askFab").hidden=!askAvailable;}
function addMsg(cls,text){var m=el("div","msg "+cls);m.textContent=text;$("askLog").appendChild(m);$("askLog").scrollTop=$("askLog").scrollHeight;return m;}

function renderAnswer(node,text){
  node.textContent="";
  String(text).split("\n").forEach(function(line){
    var m=/^\s*INF:\s*(.+?)\s*(?:=>|⊢)\s*([^|]+?)\s*(?:\|\s*(.+))?\s*$/.exec(line);
    if(m){
      var w=el("div","inf"),box=el("div","inf-box"),pr=el("div","inf-prem"),co=el("div","inf-concl");
      m[1].split(";").map(function(s){return s.trim();}).filter(Boolean).forEach(function(s,i){if(i){var sc=el("span","semi");sc.textContent=";";pr.appendChild(sc);}var sp=el("span","m");sp.textContent=s;pr.appendChild(sp);});
      var cs=el("span","m");cs.textContent=m[2];co.appendChild(cs);box.appendChild(pr);box.appendChild(co);w.appendChild(box);
      if(m[3]){var r=el("span","inf-rule");r.textContent=m[3];w.appendChild(r);}
      node.appendChild(w);
    }else{var d=el("div","ln");d.textContent=line;if(!line.trim())d.className="ln gap";node.appendChild(d);}
  });
}
async function ask(q){
  if(busy||!sampleFn||!q.trim())return;
  busy=true;$("askSend").disabled=true;$("askStop").hidden=false;
  addMsg("u",q);var out=addMsg("a","Thinking…");
  var cave=caveOn();
  var sys=INSTR+"\n\n"+(cave?CAVE:DIRECT)+"\n\n"+(ctx?"What the student is looking at in the study guide:\n"+ctx.text:"The student has no topic selected.");
  /* real chat turns, so the model answers the newest question, not old ones */
  var msgs=[{role:"user",content:sys+"\n\nReply \"ok\" and then answer my questions under these rules."},{role:"assistant",content:"ok"}];
  history.slice(-4).forEach(function(h){msgs.push({role:"user",content:h.q.slice(0,800)});msgs.push({role:"assistant",content:h.a.slice(0,1200)});});
  msgs.push({role:"user",content:q+(cave?"\n\n(Caveman mode. Answer only this. Short.)":"\n\n(Answer only this question, directly.)")});
  var prompt=msgs;
  controller=new AbortController();
  var final="";
  try{
    var r=await sampleFn(prompt,{signal:controller.signal,cache:false,modelTier:"complex",onText:function(o){final=o.text;renderAnswer(out,o.text);$("askLog").scrollTop=$("askLog").scrollHeight;}});
    final=(r&&r.text)||final;if(final)renderAnswer(out,final);else out.textContent="I did not get an answer back. Try asking again.";
    history.push({q:q,a:final});
  }catch(err){
    if(err&&(err.name==="AbortError"||err.code==="aborted")){out.textContent=final?final+"\n\n(stopped)":"(stopped)";}
    else if(err&&err.code==="rate_limited"){out.textContent="You are asking quickly. Wait a few seconds and try again.";}
    else if(err&&err.code==="not_granted"){out.textContent="Asking Claude is not allowed in this view. Open the guide from your own claude.ai page and approve the request.";}
    else{out.textContent=final||"Something went wrong while asking. Try again in a moment.";}
  }finally{busy=false;controller=null;$("askSend").disabled=false;$("askStop").hidden=true;}
}

function startAsk(){
  $("askFab").addEventListener("click",function(){openPanel();});
  $("askClose").addEventListener("click",closePanel);
  $("askCtxClear").addEventListener("click",function(){setCtx(null);});
  var cv=$("askCave");if(cv){cv.checked=caveOn();cv.addEventListener("change",function(){try{localStorage.setItem("hub-cave",cv.checked?"1":"0");}catch(e){}});}
  $("askStop").addEventListener("click",function(){if(controller)controller.abort();});
  $("askForm").addEventListener("submit",function(e){e.preventDefault();var v=$("askInput").value;$("askInput").value="";ask(v);});
  $("askInput").addEventListener("keydown",function(e){if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();$("askForm").requestSubmit();}});
  CHIPS.forEach(function(t){var b=el("button","chipbtn",esc(t));b.type="button";b.addEventListener("click",function(){ask(t);});$("askChips").appendChild(b);});
  document.addEventListener("keydown",function(e){if(e.key==="Escape"&&!$("askPanel").hidden)closePanel();});
  main.addEventListener("click",function(e){
    var t=e.target.closest("[data-ask-topic]");
    if(t){var tp=topicById(t.dataset.askTopic);setCtx(topicCtx(tp));openPanel();return;}
    var x=e.target.closest("[data-ask-ex]");
    if(x){var p=x.dataset.askEx.split(":");var tp2=topicById(p[0]);setCtx(exCtx(tp2,+p[1]));openPanel();ask("Walk me through this exercise step by step, without skipping steps. Do not just state the final answer.");}
  });
  addMsg("sys","Ask about any definition or example, or paste your own working and ask me to check it. Open a topic's Ask Claude button to focus on it.");
  setCtx(null);
}

function revealAskUI(){
  askAvailable=true;$("askFab").hidden=false;
  document.querySelectorAll("[data-ask-topic],[data-ask-ex]").forEach(function(b){b.hidden=false;});
}

window.GUIDE={el:el,esc:esc,fmt:fmt,plain:plain,bodyHTML:bodyHTML,bodyText:bodyText,store:store,topics:TOPICS,topicById:function(id){return topicById(id);},doneMap:function(){return done;},key:KEY,refreshProgress:function(){updateProgress();},askAbout:function(label,text,q){setCtx({label:label,text:text});openPanel();if(q)ask(q);},initViz:function(r){if(window.VIZ)VIZ.initAll(r);}};
if(window.STUDY)STUDY.init(window.GUIDE);
buildAll();
startAsk();
route();
if(window.VIZ)VIZ.initAll(main);

if(window.claude&&typeof window.claude.use==="function"){
  window.claude.use("sample").then(function(s){if(s){sampleFn=s;revealAskUI();}}).catch(function(){});
}
})();
