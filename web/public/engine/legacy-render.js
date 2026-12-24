(function(){
"use strict";
var S={};var KEY="lr";

/* ---------- small helpers ---------- */
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
// Typed maths becomes real formulas before the rest is formatted: web/src/lib/mathtext.ts
function fmt1(s){return window.__mathText?window.__mathText(s,fmt2):fmt2(s);}
function fmt(s){
  s=String(s==null?"":s);
  if(s.indexOf("`")>=0&&/`[^`]+`/.test(s))return s.split(/(`[^`]+`)/).map(function(seg){return /^`[^`]+`$/.test(seg)?'<code class="ic">'+esc(seg.slice(1,-1))+'</code>':fmt1(seg);}).join("");
  return fmt1(s);
}
function fmt2(s){
  var h=esc(s);
  h=h.replace(/\{\{([\s\S]*?)\}\}/g,function(_,x){return '<span class="m">'+x+'</span>';});
  h=h.replace(/\*\*([\s\S]*?)\*\*/g,"<b>$1</b>");
  h=h.replace(/_\{([^}]*)\}/g,"<sub>$1</sub>");
  h=h.replace(/\^\{([^}]*)\}/g,"<sup>$1</sup>");
  h=h.replace(/([A-Za-z]*)([A-Za-z\)])_([A-Za-z0-9]{1,4})(?![A-Za-z0-9_])/g,function(m,w,c,x){return (w&&/^\d/.test(x))?m:w+c+"<sub>"+x+"</sub>";});
  return h;
}
function plain(s){return String(s).replace(/\\[()]/g,"").replace(/\{\{|\}\}|\*\*|`/g,"").replace(/_\{([^}]*)\}/g,"_$1").replace(/\^\{([^}]*)\}/g,"^$1");}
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
window.LR={fmt:fmt,plain:plain,esc:esc,bodyHTML:bodyHTML,bodyText:bodyText,tableHTML:tableHTML};
})();
