/* Diagram renderers for the "See it" panels. Every value is escaped; colours come from CSS tokens. */
(function(){
"use strict";
var uid=0;
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
function nid(p){uid++;return p+uid;}
function arrowDefs(id,cls){
  return "<defs><marker id=\""+id+"\" viewBox=\"0 0 10 10\" refX=\"9\" refY=\"5\" markerWidth=\"7\" markerHeight=\"7\" orient=\"auto-start-reverse\"><path d=\"M0,0 L10,5 L0,10 z\" class=\""+(cls||"v-head")+"\"/></marker>"+
         "<marker id=\""+id+"a\" viewBox=\"0 0 10 10\" refX=\"9\" refY=\"5\" markerWidth=\"7\" markerHeight=\"7\" orient=\"auto-start-reverse\"><path d=\"M0,0 L10,5 L0,10 z\" class=\"v-head-add\"/></marker></defs>";
}
function cap(c){return c?"<figcaption>"+c+"</figcaption>":"";}
function fig(svg,c,cls){return "<figure class=\"viz"+(cls?" "+cls:"")+"\">"+svg+cap(c)+"</figure>";}

/* ---- Venn diagrams ---- */
function venn(d){
  var W=260,H=170,id=nid("vn"),ax=100,bx=160,cy=88,r=58,op=d.op;
  var s="<svg viewBox=\"0 0 "+W+" "+H+"\" class=\"v\" role=\"img\" aria-label=\""+esc(d.cap||op)+"\"><defs>"+
    "<mask id=\""+id+"nB\"><rect width=\""+W+"\" height=\""+H+"\" fill=\"#fff\"/><circle cx=\""+bx+"\" cy=\""+cy+"\" r=\""+r+"\" fill=\"#000\"/></mask>"+
    "<mask id=\""+id+"nA\"><rect width=\""+W+"\" height=\""+H+"\" fill=\"#fff\"/><circle cx=\""+ax+"\" cy=\""+cy+"\" r=\""+r+"\" fill=\"#000\"/></mask>"+
    "<mask id=\""+id+"nAB\"><rect width=\""+W+"\" height=\""+H+"\" fill=\"#fff\"/><circle cx=\""+ax+"\" cy=\""+cy+"\" r=\""+r+"\" fill=\"#000\"/><circle cx=\""+bx+"\" cy=\""+cy+"\" r=\""+r+"\" fill=\"#000\"/></mask>"+
    "<clipPath id=\""+id+"cB\"><circle cx=\""+bx+"\" cy=\""+cy+"\" r=\""+r+"\"/></clipPath></defs>";
  s+="<rect x=\"6\" y=\"6\" width=\""+(W-12)+"\" height=\""+(H-12)+"\" rx=\"6\" class=\"v-u\"/>";
  var A="<circle cx=\""+ax+"\" cy=\""+cy+"\" r=\""+r+"\" class=\"v-shade\"",B="<circle cx=\""+bx+"\" cy=\""+cy+"\" r=\""+r+"\" class=\"v-shade\"";
  if(op==="union")s+=A+"/>"+B+"/>";
  else if(op==="inter")s+=A+" clip-path=\"url(#"+id+"cB)\"/>";
  else if(op==="diff")s+=A+" mask=\"url(#"+id+"nB)\"/>";
  else if(op==="sym")s+=A+" mask=\"url(#"+id+"nB)\"/>"+B+" mask=\"url(#"+id+"nA)\"/>";
  else if(op==="compU")s+="<rect x=\"7\" y=\"7\" width=\""+(W-14)+"\" height=\""+(H-14)+"\" rx=\"5\" class=\"v-shade\" mask=\"url(#"+id+"nAB)\"/>";
  if(op==="comp"||op==="subset"){
    s="<svg viewBox=\"0 0 "+W+" "+H+"\" class=\"v\" role=\"img\" aria-label=\""+esc(d.cap||op)+"\"><defs><mask id=\""+id+"m\"><rect width=\""+W+"\" height=\""+H+"\" fill=\"#fff\"/><circle cx=\"130\" cy=\""+cy+"\" r=\"62\" fill=\"#000\"/></mask></defs>"+
      "<rect x=\"6\" y=\"6\" width=\""+(W-12)+"\" height=\""+(H-12)+"\" rx=\"6\" class=\"v-u\"/>";
    if(op==="comp")s+="<rect x=\"7\" y=\"7\" width=\""+(W-14)+"\" height=\""+(H-14)+"\" rx=\"5\" class=\"v-shade\" mask=\"url(#"+id+"m)\"/><circle cx=\"130\" cy=\""+cy+"\" r=\"62\" class=\"v-ring\"/><text x=\"130\" y=\""+(cy+6)+"\" text-anchor=\"middle\" class=\"v-lab\">"+esc(d.a||"X")+"</text>";
    else s+="<circle cx=\"130\" cy=\""+cy+"\" r=\"68\" class=\"v-ring\"/><circle cx=\"150\" cy=\""+(cy+8)+"\" r=\"32\" class=\"v-shade v-ring\"/><text x=\"92\" y=\""+(cy-22)+"\" class=\"v-lab\">"+esc(d.a||"X")+"</text><text x=\"150\" y=\""+(cy+14)+"\" text-anchor=\"middle\" class=\"v-lab\">"+esc(d.b||"Y")+"</text>";
    s+="<text x=\"18\" y=\"28\" class=\"v-lab v-muted\">U</text></svg>";
    return fig(s,d.cap);
  }
  s+="<circle cx=\""+ax+"\" cy=\""+cy+"\" r=\""+r+"\" class=\"v-ring\"/><circle cx=\""+bx+"\" cy=\""+cy+"\" r=\""+r+"\" class=\"v-ring\"/>";
  s+="<text x=\""+(ax-30)+"\" y=\""+(cy+6)+"\" text-anchor=\"middle\" class=\"v-lab\">"+esc(d.a||"X")+"</text><text x=\""+(bx+30)+"\" y=\""+(cy+6)+"\" text-anchor=\"middle\" class=\"v-lab\">"+esc(d.b||"Y")+"</text>";
  s+="<text x=\"18\" y=\"28\" class=\"v-lab v-muted\">U</text></svg>";
  return fig(s,d.cap);
}

/* ---- arrow diagrams between sets (teacher style: ovals, dots, arrows) ---- */
function arrows(d){
  var cols=d.cols,gap=d.gap||150,n=cols.length,maxN=0;
  cols.forEach(function(c){if(c.items.length>maxN)maxN=c.items.length;});
  var rowH=40,top=44,H=top+maxN*rowH+26,W=60+gap*(n-1)+60,id=nid("ar");
  var pos={};
  cols.forEach(function(c,ci){
    var x=60+ci*gap,off=(maxN-c.items.length)*rowH/2;
    c.items.forEach(function(it,ii){pos[ci+":"+it]=[x,top+off+ii*rowH+rowH/2];});
  });
  var s="<svg viewBox=\"0 0 "+W+" "+H+"\" class=\"v\" role=\"img\" aria-label=\""+esc(d.cap||"Arrow diagram")+"\">"+arrowDefs(id);
  cols.forEach(function(c,ci){
    var x=60+ci*gap,h=maxN*rowH+12;
    s+="<ellipse cx=\""+x+"\" cy=\""+(top+h/2-6)+"\" rx=\"34\" ry=\""+(h/2+4)+"\" class=\"v-set\"/>";
    s+="<text x=\""+x+"\" y=\"24\" text-anchor=\"middle\" class=\"v-lab v-head-lab\">"+esc(c.name)+"</text>";
  });
  if(d.names){d.names.forEach(function(nm,gi){var x=60+gi*gap+gap/2;s+="<text x=\""+x+"\" y=\"24\" text-anchor=\"middle\" class=\"v-lab v-rel\">"+esc(nm)+"</text>";});}
  (d.rels||[]).forEach(function(list,gi){
    list.forEach(function(p){
      var a=pos[gi+":"+p[0]],b=pos[(gi+1)+":"+p[1]];if(!a||!b)return;
      s+="<line x1=\""+(a[0]+7)+"\" y1=\""+a[1]+"\" x2=\""+(b[0]-9)+"\" y2=\""+b[1]+"\" class=\"v-edge"+(p[2]?" v-hi":"")+"\" marker-end=\"url(#"+id+")\"/>";
    });
  });
  if(d.result){
    d.result.forEach(function(p,k){
      var a=pos["0:"+p[0]],b=pos[(n-1)+":"+p[1]];if(!a||!b)return;
      var cx=(a[0]+b[0])/2, cy=H+6+k*10;
      s+="<path d=\"M"+(a[0])+","+(a[1]+7)+" Q"+cx+","+cy+" "+(b[0])+","+(b[1]+8)+"\" class=\"v-edge v-add\" marker-end=\"url(#"+id+"a)\"/>";
    });
  }
  Object.keys(pos).forEach(function(k){
    var ci=+k.split(":")[0],name=k.slice(k.indexOf(":")+1),p=pos[k];
    s+="<circle cx=\""+p[0]+"\" cy=\""+p[1]+"\" r=\"5\" class=\"v-dot\"/>";
    var mid=ci>0&&ci<n-1,lx=ci===0?p[0]-12:(ci===n-1?p[0]+12:p[0]),anc=mid?"middle":(ci===n-1?"start":"end"),ly=mid?p[1]-10:p[1]+5;
    s+="<text x=\""+lx+"\" y=\""+ly+"\" text-anchor=\""+anc+"\" class=\"v-lab v-sm"+(mid?" v-mid":"")+"\">"+esc(name)+"</text>";
  });
  s+="</svg>";
  if(d.result){s=s.replace("viewBox=\"0 0 "+W+" "+H+"\"","viewBox=\"0 0 "+W+" "+(H+40)+"\"");}
  return fig(s,d.cap);
}

/* ---- directed graph of a relation on one set ---- */
function digraph(d){
  var nodes=d.nodes,n=nodes.length,W=d.w||260,H=d.h||200,cx=W/2,cy=H/2+4,R=Math.min(W,H)/2-42,id=nid("dg");
  var P={};
  if(d.layout){nodes.forEach(function(k){var q=d.layout[k];P[k]=[q[0],q[1]];});}
  else if(n===2){P[nodes[0]]=[cx-70,cy];P[nodes[1]]=[cx+70,cy];}
  else nodes.forEach(function(k,i){var t=-Math.PI/2+2*Math.PI*i/n;P[k]=[cx+R*Math.cos(t),cy+R*Math.sin(t)];});
  var all=(d.edges||[]).map(function(e){return [e[0],e[1],false];}).concat((d.added||[]).map(function(e){return [e[0],e[1],true];}));
  var has={};all.forEach(function(e){has[e[0]+">"+e[1]]=1;});
  var s="<svg viewBox=\"0 0 "+W+" "+H+"\" class=\"v\" role=\"img\" aria-label=\""+esc(d.cap||"Relation graph")+"\">"+arrowDefs(id);
  all.forEach(function(e){
    var a=P[e[0]],b=P[e[1]],cls="v-edge"+(e[2]?" v-add":"")+(d.hi&&d.hi.indexOf(e[0]+">"+e[1])>=0?" v-hi":"");
    var mk="url(#"+id+(e[2]?"a":"")+")";
    if(e[0]===e[1]){
      var dx=a[0]-cx,dy=a[1]-cy,L=Math.sqrt(dx*dx+dy*dy)||1,ux=dx/L,uy=dy/L;if(n===2&&!d.layout){ux=0;uy=-1;}
      var rot=function(t,r){var c=Math.cos(t),sn=Math.sin(t);return [a[0]+(ux*c-uy*sn)*r,a[1]+(ux*sn+uy*c)*r];};
      var p1=rot(0.5,12),p2=rot(-0.5,13),c1=rot(0.75,40),c2=rot(-0.75,40);
      s+="<path d=\"M"+p1[0]+","+p1[1]+" C"+c1[0]+","+c1[1]+" "+c2[0]+","+c2[1]+" "+p2[0]+","+p2[1]+"\" class=\""+cls+"\" fill=\"none\" marker-end=\""+mk+"\"/>";return;
    }
    var dx=b[0]-a[0],dy=b[1]-a[1],L=Math.sqrt(dx*dx+dy*dy),ux=dx/L,uy=dy/L;
    var x1=a[0]+ux*12,y1=a[1]+uy*12,x2=b[0]-ux*14,y2=b[1]-uy*14;
    if(has[e[1]+">"+e[0]]){
      var nx=-uy*16,ny=ux*16,mx=(x1+x2)/2+nx,my=(y1+y2)/2+ny;
      s+="<path d=\"M"+x1+","+y1+" Q"+mx+","+my+" "+x2+","+y2+"\" class=\""+cls+"\" fill=\"none\" marker-end=\""+mk+"\"/>";
    }else s+="<line x1=\""+x1+"\" y1=\""+y1+"\" x2=\""+x2+"\" y2=\""+y2+"\" class=\""+cls+"\" marker-end=\""+mk+"\"/>";
  });
  nodes.forEach(function(k){var p=P[k];var hl=d.mark&&d.mark.indexOf(k)>=0;
    s+="<circle cx=\""+p[0]+"\" cy=\""+p[1]+"\" r=\"11\" class=\"v-node"+(hl?" v-node-hi":"")+"\"/><text x=\""+p[0]+"\" y=\""+(p[1]+5)+"\" text-anchor=\"middle\" class=\"v-lab v-sm v-in\">"+esc(k)+"</text>";});
  s+="</svg>";
  return fig(s,d.cap);
}

/* ---- expression tree from a formula (needs window.LOGIC) ---- */
function exprtree(d){
  var L=window.LOGIC;if(!L)return "";
  var tree;try{tree=L.parseFormula(d.f);}catch(e){return "";}
  var SYM={not:"¬",and:"∧",or:"∨",xor:"⊕",imp:"→",iff:"↔"};
  var leaves=0,depth=0;
  (function lay(n,dep){n._d=dep;if(dep>depth)depth=dep;
    if(n.t==="var"||n.t==="const"){n._x=leaves++;return;}
    lay(n.a,dep+1);if(n.b){lay(n.b,dep+1);n._x=(n.a._x+n.b._x)/2;}else n._x=n.a._x;})(tree,0);
  var gx=Math.max(38,Math.min(52,300/Math.max(1,leaves-1))),gy=50,W=Math.max(200,(leaves-1)*gx+60),H=depth*gy+60;
  var s="<svg viewBox=\"0 0 "+W+" "+H+"\" class=\"v\" role=\"img\" aria-label=\"Expression tree of "+esc(d.f)+"\">";
  function X(n){return 30+n._x*gx;}function Y(n){return 28+n._d*gy;}
  (function edges(n){[n.a,n.b].forEach(function(c){if(!c)return;s+="<line x1=\""+X(n)+"\" y1=\""+Y(n)+"\" x2=\""+X(c)+"\" y2=\""+Y(c)+"\" class=\"v-edge\"/>";edges(c);});})(tree);
  (function nodes(n){
    var leaf=n.t==="var"||n.t==="const";
    s+="<circle cx=\""+X(n)+"\" cy=\""+Y(n)+"\" r=\"15\" class=\""+(leaf?"v-node":"v-op")+"\"/><text x=\""+X(n)+"\" y=\""+(Y(n)+6)+"\" text-anchor=\"middle\" class=\"v-lab "+(leaf?"v-in":"v-opt")+"\">"+esc(leaf?(n.n||(n.v?"T":"F")):SYM[n.t])+"</text>";
    if(n.a)nodes(n.a);if(n.b)nodes(n.b);})(tree);
  s+="</svg>";
  return fig(s,d.cap||"Read it from the bottom up: each operator works on the results below it. The top operator is done last.");
}

/* ---- the 16 Boolean functions of two variables ---- */
function fn16(){
  var names={0:"F",8:"p∧q",4:"p∧¬q",12:"p",2:"¬p∧q",10:"q",6:"p⊕q",14:"p∨q",1:"¬(p∨q)",9:"p↔q",5:"¬q",13:"q→p",3:"¬p",11:"p→q",7:"¬(p∧q)",15:"T"};
  var h="<figure class=\"viz\"><div class=\"fn16\" role=\"img\" aria-label=\"All 16 Boolean functions of p and q\"><div class=\"fn-col fn-key\"><span>p q</span><b>T T</b><b>T F</b><b>F T</b><b>F F</b></div>";
  for(var m=0;m<16;m++){
    h+="<div class=\"fn-col\"><span>"+esc(names[m])+"</span>";
    for(var r=3;r>=0;r--){var v=(m>>r)&1;h+="<b class=\""+(v?"T":"F")+"\">"+(v?"T":"F")+"</b>";}
    h+="</div>";
  }
  return h+"</div><figcaption>4 rows, each T or F: 2⁴ = 16 columns, so 16 different functions.</figcaption></figure>";
}

/* ---- interactive switches and lamps ---- */
function switches(d){
  var id=nid("sw");
  var h="<figure class=\"viz sw-box\" data-sw=\""+id+"\" data-outs=\""+esc(JSON.stringify(d.outs))+"\" data-vars=\""+esc(JSON.stringify(d.vars))+"\">";
  h+="<div class=\"sw-row\">";
  d.vars.forEach(function(v){h+="<button type=\"button\" class=\"sw\" data-var=\""+esc(v)+"\" aria-pressed=\"true\"><span class=\"sw-k\"></span><span class=\"sw-l\">"+esc(v)+" = <b>T</b></span></button>";});
  h+="</div>";
  if(d.circuit){
    h+="<div class=\"circ\">"+circuit("and")+circuit("or")+"</div>";
  }
  h+="<div class=\"lamps\">";
  d.outs.forEach(function(o,i){h+="<div class=\"lamp\" data-i=\""+i+"\"><span class=\"bulb\"></span><span class=\"m\">"+esc(o)+"</span><b class=\"lv\"></b></div>";});
  h+="</div>"+cap(d.cap||"Press the switches. Each lamp shows the value of its statement.")+"</figure>";
  return h;
}
function circuit(kind){
  var s="<svg viewBox=\"0 0 200 112\" class=\"v circ-"+kind+"\" role=\"img\" aria-label=\""+(kind==="and"?"Switches in series":"Switches in parallel")+"\">";
  if(kind==="and"){
    s+="<path d=\"M10,48 H40 M80,48 H100 M140,48 H160\" class=\"wire\"/>"+
       "<line x1=\"40\" y1=\"48\" x2=\"78\" y2=\"48\" class=\"knife k-p\"/><line x1=\"100\" y1=\"48\" x2=\"138\" y2=\"48\" class=\"knife k-q\"/>"+
       "<circle cx=\"40\" cy=\"48\" r=\"3\" class=\"pin\"/><circle cx=\"80\" cy=\"48\" r=\"3\" class=\"pin\"/><circle cx=\"100\" cy=\"48\" r=\"3\" class=\"pin\"/><circle cx=\"140\" cy=\"48\" r=\"3\" class=\"pin\"/>"+
       "<circle cx=\"176\" cy=\"48\" r=\"14\" class=\"glow g-and\"/><circle cx=\"176\" cy=\"48\" r=\"9\" class=\"bulb-s\"/>"+
       "<text x=\"59\" y=\"30\" text-anchor=\"middle\" class=\"v-lab v-sm\">p</text><text x=\"119\" y=\"30\" text-anchor=\"middle\" class=\"v-lab v-sm\">q</text><text x=\"100\" y=\"106\" text-anchor=\"middle\" class=\"v-lab v-sm v-muted\">series: p ∧ q</text>";
  }else{
    s+="<path d=\"M10,48 H40 M40,24 V72 M150,24 V72 M150,48 H162 M40,24 H60 M100,24 H150 M40,72 H60 M100,72 H150\" class=\"wire\"/>"+
       "<line x1=\"60\" y1=\"24\" x2=\"98\" y2=\"24\" class=\"knife k-p\"/><line x1=\"60\" y1=\"72\" x2=\"98\" y2=\"72\" class=\"knife k-q\"/>"+
       "<circle cx=\"60\" cy=\"24\" r=\"3\" class=\"pin\"/><circle cx=\"100\" cy=\"24\" r=\"3\" class=\"pin\"/><circle cx=\"60\" cy=\"72\" r=\"3\" class=\"pin\"/><circle cx=\"100\" cy=\"72\" r=\"3\" class=\"pin\"/>"+
       "<circle cx=\"176\" cy=\"48\" r=\"14\" class=\"glow g-or\"/><circle cx=\"176\" cy=\"48\" r=\"9\" class=\"bulb-s\"/>"+
       "<text x=\"79\" y=\"16\" text-anchor=\"middle\" class=\"v-lab v-sm\">p</text><text x=\"79\" y=\"88\" text-anchor=\"middle\" class=\"v-lab v-sm\">q</text><text x=\"100\" y=\"106\" text-anchor=\"middle\" class=\"v-lab v-sm v-muted\">parallel: p ∨ q</text>";
  }
  return s+"</svg>";
}
function updateSwitch(box){
  var L=window.LOGIC;if(!L)return;var BIN=!!(window.SUBJECT&&window.SUBJECT.binary),ON=BIN?"1":"T",OFF=BIN?"0":"F";
  var vars=JSON.parse(box.dataset.vars),outs=JSON.parse(box.dataset.outs),env={};
  box.querySelectorAll(".sw").forEach(function(b){var on=b.getAttribute("aria-pressed")==="true";env[b.dataset.var]=on;b.querySelector(".sw-l b").textContent=on?ON:OFF;b.classList.toggle("off",!on);});
  outs.forEach(function(o,i){var v;try{v=L.evalF(L.parseFormula(o),env);}catch(e){v=false;}
    var lamp=box.querySelector(".lamp[data-i=\""+i+"\"]");lamp.classList.toggle("on",!!v);lamp.querySelector(".lv").textContent=v?ON:OFF;});
  box.querySelectorAll(".k-p").forEach(function(k){k.classList.toggle("open",!env.p);});
  box.querySelectorAll(".k-q").forEach(function(k){k.classList.toggle("open",!env.q);});
  var ga=box.querySelector(".g-and"),go=box.querySelector(".g-or");
  if(ga)ga.classList.toggle("lit",!!(env.p&&env.q));if(go)go.classList.toggle("lit",!!(env.p||env.q));
}
document.addEventListener("click",function(e){var b=e.target.closest(".sw");if(!b)return;var box=b.closest(".sw-box");b.setAttribute("aria-pressed",b.getAttribute("aria-pressed")==="true"?"false":"true");updateSwitch(box);});

/* ---- small HTML visuals ---- */
function chain(d){
  var h="<figure class=\"viz\"><div class=\"chain\">";
  d.steps.forEach(function(s,i){if(i)h+="<span class=\"ch-arrow\" aria-hidden=\"true\">→</span>";h+="<span class=\"ch-box"+(d.hi&&d.hi.indexOf(i)>=0?" hi":"")+"\"><b class=\"m\">"+esc(s[0])+"</b><span>"+esc(s[1])+"</span></span>";});
  return h+"</div>"+cap(d.cap)+"</figure>";
}
function dots(d){
  var h="<figure class=\"viz\"><div class=\"dots\" role=\"img\" aria-label=\""+esc(d.cap||"")+"\">";
  for(var x=d.from;x<=d.to;x++){var cls=d.yes.indexOf(x)>=0?"yes":(d.no&&d.no.indexOf(x)>=0?"no":"");h+="<span class=\"dt "+cls+"\"><i></i><b>"+x+"</b>"+(cls==="yes"?"<em>✓</em>":cls==="no"?"<em>✗</em>":"")+"</span>";}
  return h+"</div>"+cap(d.cap)+"</figure>";
}
function bits(d){
  var h="<figure class=\"viz\"><div class=\"tablewrap\"><table class=\"bits\"><thead><tr><th></th>"+d.U.map(function(u){return "<th>"+esc(u)+"</th>";}).join("")+"</tr></thead><tbody>";
  d.rows.forEach(function(r){h+="<tr><th>"+esc(r[0])+"</th>"+d.U.map(function(u){var on=r[1].indexOf(u)>=0;return "<td class=\""+(on?"on":"")+"\">"+(on?"1":"0")+"</td>";}).join("")+"</tr>";});
  return h+"</tbody></table></div>"+cap(d.cap)+"</figure>";
}
function grid(d){
  var h="<figure class=\"viz\"><div class=\"tablewrap\"><table class=\"pgrid\"><thead><tr><th>"+esc(d.xl||"X")+" \\ "+esc(d.yl||"Y")+"</th>"+d.Y.map(function(y){return "<th>"+esc(y)+"</th>";}).join("")+"</tr></thead><tbody>";
  d.X.forEach(function(x){h+="<tr><th>"+esc(x)+"</th>"+d.Y.map(function(y){var on=!d.R||d.R.some(function(p){return p[0]===x&&p[1]===y;});return "<td class=\""+(on?"on":"")+"\">("+esc(x)+", "+esc(y)+")</td>";}).join("")+"</tr>";});
  return h+"</tbody></table></div>"+cap(d.cap)+"</figure>";
}
function groups(d){
  var h="<figure class=\"viz\"><div class=\"groups\"><span class=\"g-whole m\">"+esc(d.whole||"")+"</span>";
  d.sets.forEach(function(g,i){h+="<div class=\"grp g"+(i%5)+"\"><b class=\"m\">"+esc(g[0])+"</b><span class=\"m\">"+esc(g[1])+"</span></div>";});
  return h+"</div>"+cap(d.cap)+"</figure>";
}
function satmap(){
  var s="<svg viewBox=\"0 0 280 170\" class=\"v\" role=\"img\" aria-label=\"Tautologies inside satisfiable statements, contradictions outside\">"+
    "<rect x=\"6\" y=\"6\" width=\"268\" height=\"158\" rx=\"8\" class=\"v-u\"/>"+
    "<ellipse cx=\"112\" cy=\"88\" rx=\"92\" ry=\"62\" class=\"v-shade v-ring\"/>"+
    "<ellipse cx=\"92\" cy=\"96\" rx=\"44\" ry=\"30\" class=\"v-shade2 v-ring\"/>"+
    "<text x=\"92\" y=\"94\" text-anchor=\"middle\" class=\"v-lab v-sm\">tautology</text><text x=\"92\" y=\"112\" text-anchor=\"middle\" class=\"v-lab v-sm v-muted\">p ∨ ¬p</text>"+
    "<text x=\"150\" y=\"56\" text-anchor=\"middle\" class=\"v-lab v-sm\">satisfiable</text><text x=\"160\" y=\"92\" text-anchor=\"middle\" class=\"v-lab v-sm v-muted\">p → q</text>"+
    "<text x=\"238\" y=\"40\" text-anchor=\"middle\" class=\"v-lab v-sm\">contra-</text><text x=\"238\" y=\"58\" text-anchor=\"middle\" class=\"v-lab v-sm\">diction</text><text x=\"238\" y=\"132\" text-anchor=\"middle\" class=\"v-lab v-sm v-muted\">p ∧ ¬p</text></svg>";
  return fig(s,"Every statement lands in one place: always true, sometimes true, or never true.");
}
function code(d){return "<figure class=\"viz\"><pre class=\"code\"><code>"+esc(d.text)+"</code></pre>"+cap(d.cap)+"</figure>";}
function pair(d){return "<div class=\"viz-pair\">"+d.items.map(function(x){return render(x);}).join("")+"</div>";}


/* ---- Karnaugh map with highlighted groups ---- */
var GRAY2=["0","1"],GRAY4=["00","01","11","10"];
function kmap(d){
  var n=d.vars.length,rv,cv,rows,cols;
  if(n===2){rv=d.vars[0];cv=d.vars[1];rows=GRAY2;cols=GRAY2;}
  else if(n===3){rv=d.vars[0];cv=d.vars[1]+d.vars[2];rows=GRAY2;cols=GRAY4;}
  else{rv=d.vars[0]+d.vars[1];cv=d.vars[2]+d.vars[3];rows=GRAY4;cols=GRAY4;}
  var ones=d.ones||[],dc=d.dc||[],groups=d.groups||[];
  var h="<figure class=\"viz\"><div class=\"tablewrap\"><table class=\"kmap\" role=\"img\" aria-label=\"K-map\"><thead><tr><th class=\"kcorner\"><span class=\"kr\">"+esc(rv)+"</span><span class=\"kc\">"+esc(cv)+"</span></th>"+cols.map(function(c){return "<th>"+c+"</th>";}).join("")+"</tr></thead><tbody>";
  rows.forEach(function(r){
    h+="<tr><th>"+r+"</th>";
    cols.forEach(function(c){
      var m=parseInt(r+c,2),val=ones.indexOf(m)>=0?"1":(dc.indexOf(m)>=0?"X":(d.showZeros?"0":"")),gs=[];
      groups.forEach(function(g,gi){if(g.cells.indexOf(m)>=0)gs.push(gi);});
      var sh=gs.map(function(gi,k){return "inset 0 0 0 "+(3+k*3)+"px var(--g"+(gi%5)+")";}).join(",");
      h+="<td class=\"k"+(val==="1"?" one":val==="X"?" dc":"")+(gs.length?" ing":"")+"\""+(sh?" style=\"box-shadow:"+sh+"\"":"")+"><b>"+val+"</b><i>m"+m+"</i></td>";
    });
    h+="</tr>";
  });
  h+="</tbody></table></div>";
  if(groups.length)h+="<div class=\"klegend\">"+groups.map(function(g,gi){return "<span><i style=\"background:var(--g"+(gi%5)+")\"></i><span class=\"m\">"+esc(g.label)+"</span></span>";}).join("")+"</div>";
  return h+cap(d.cap)+"</figure>";
}

/* ---- bit fields (instruction formats, floating point layouts) ---- */
function bitfield(d){
  var total=d.fields.reduce(function(s,f){return s+f.w;},0);
  var h="<figure class=\"viz\"><div class=\"bf\" role=\"img\" aria-label=\""+esc(d.cap||"bit fields")+"\">";
  d.fields.forEach(function(f,i){
    h+="<div class=\"bf-f bf"+(i%5)+"\" style=\"flex:"+f.w+" 1 0\"><span class=\"bf-n\">"+esc(f.name)+"</span><span class=\"bf-v m\">"+esc(f.val!==undefined?f.val:"")+"</span><span class=\"bf-w\">"+f.w+" bit"+(f.w>1?"s":"")+"</span></div>";
  });
  h+="</div>"+(d.hex?"<p class=\"bf-hex\">= <span class=\"m\">"+esc(d.hex)+"</span></p>":"");
  return h+cap(d.cap)+"</figure>";
}

/* ---- logic gate symbols ---- */
function gateSVG(kind){
  var body,bubble=/NAND|NOR|XNOR|NOT/.test(kind),x0=20;
  if(kind==="AND"||kind==="NAND")body="<path d=\"M20,10 H44 A22,22 0 0 1 44,54 H20 Z\" class=\"g-body\"/>";
  else if(kind==="NOT")body="<path d=\"M22,10 L58,32 L22,54 Z\" class=\"g-body\"/>";
  else body="<path d=\"M18,10 Q34,10 48,18 Q60,26 66,32 Q60,38 48,46 Q34,54 18,54 Q30,32 18,10 Z\" class=\"g-body\"/>"+(/X/.test(kind)?"<path d=\"M10,10 Q22,32 10,54\" class=\"g-line\"/>":"");
  var outX=kind==="NOT"?58:(kind==="AND"||kind==="NAND"?66:66);
  var s="<svg viewBox=\"0 0 96 64\" class=\"v gate\" role=\"img\" aria-label=\""+kind+" gate\">";
  s+=kind==="NOT"?"<line x1=\"0\" y1=\"32\" x2=\"22\" y2=\"32\" class=\"g-line\"/>":"<line x1=\"0\" y1=\"22\" x2=\""+(/OR/.test(kind)?24:20)+"\" y2=\"22\" class=\"g-line\"/><line x1=\"0\" y1=\"42\" x2=\""+(/OR/.test(kind)?24:20)+"\" y2=\"42\" class=\"g-line\"/>";
  s+=body;
  if(bubble)s+="<circle cx=\""+(outX+5)+"\" cy=\"32\" r=\"5\" class=\"g-bub\"/>";
  s+="<line x1=\""+(outX+(bubble?10:0))+"\" y1=\"32\" x2=\"96\" y2=\"32\" class=\"g-line\"/></svg>";
  return s;
}
function gates(d){
  var EX={AND:"x·y",OR:"x + y",NOT:"x'",NAND:"(x·y)'",NOR:"(x + y)'",XOR:"x ⊕ y",XNOR:"(x ⊕ y)'"};
  var F={AND:function(a,b){return a&b;},OR:function(a,b){return a|b;},NOT:function(a){return 1-a;},NAND:function(a,b){return 1-(a&b);},NOR:function(a,b){return 1-(a|b);},XOR:function(a,b){return a^b;},XNOR:function(a,b){return 1-(a^b);}};
  var h="<figure class=\"viz\"><div class=\"gates\">";
  d.list.forEach(function(k){
    var rows=k==="NOT"?[[0],[1]]:[[0,0],[0,1],[1,0],[1,1]];
    h+="<div class=\"gate-c\"><b>"+k+"</b>"+gateSVG(k)+"<span class=\"m\">"+esc(EX[k])+"</span><span class=\"gtt\">"+rows.map(function(r){return "<i>"+r.join("")+"→"+F[k].apply(null,r)+"</i>";}).join("")+"</span></div>";
  });
  return h+"</div>"+cap(d.cap)+"</figure>";
}

/* ---- block diagrams: boxes and arrows on a grid ---- */
function blocks(d){
  var W=d.w||320,H=d.h||200,id=nid("bl"),B={};
  d.nodes.forEach(function(n){B[n.id]=n;});
  var top=(d.wires||[]).some(function(w){return w[2];})?18:0;
  var s="<svg viewBox=\"0 "+(-top)+" "+W+" "+(H+top)+"\" class=\"v\" style=\"max-width:"+Math.max(340,W)+"px\" role=\"img\" aria-label=\""+esc(d.cap||"block diagram")+"\">"+arrowDefs(id),labs="";
  function edge(a,b){ // from center of a to border of b
    var ax=a.x+a.w/2,ay=a.y+a.h/2,bx=b.x+b.w/2,by=b.y+b.h/2,dx=bx-ax,dy=by-ay;
    function clip(n,cx,cy,dx,dy){var tx=dx?(n.w/2)/Math.abs(dx):1e9,ty=dy?(n.h/2)/Math.abs(dy):1e9,t=Math.min(tx,ty);return [cx+dx*t,cy+dy*t];}
    var p=clip(a,ax,ay,dx,dy),q=clip(b,bx,by,-dx,-dy);return [p[0],p[1],q[0],q[1]];
  }
  (d.wires||[]).forEach(function(w){
    var a=B[w[0]],b=B[w[1]];if(!a||!b)return;var e=edge(a,b);
    s+="<line x1=\""+e[0]+"\" y1=\""+e[1]+"\" x2=\""+e[2]+"\" y2=\""+e[3]+"\" class=\"v-edge"+(w[3]?" v-add":"")+"\" marker-end=\"url(#"+id+(w[3]?"a":"")+")\"/>";
    if(w[2]){var hor=Math.abs(e[3]-e[1])<Math.abs(e[2]-e[0]);
      if(hor)labs+="<text x=\""+((e[0]+e[2])/2)+"\" y=\""+(Math.min(a.y,b.y)-5)+"\" text-anchor=\"middle\" class=\"v-lab v-sm v-wl\">"+esc(w[2])+"</text>";
      else labs+="<text x=\""+((e[0]+e[2])/2+7)+"\" y=\""+((e[1]+e[3])/2+4)+"\" class=\"v-lab v-sm v-wl\">"+esc(w[2])+"</text>";}
  });
  d.nodes.forEach(function(n){
    var cl="blk"+(n.hi?" blk-hi":""),x=n.x,y=n.y,w=n.w,h=n.h;
    if(n.shape==="diamond")s+="<polygon points=\""+(x+w/2)+","+y+" "+(x+w)+","+(y+h/2)+" "+(x+w/2)+","+(y+h)+" "+x+","+(y+h/2)+"\" class=\""+cl+"\"/>";
    else if(n.shape==="para"){var k=Math.min(14,w/6);s+="<polygon points=\""+(x+k)+","+y+" "+(x+w)+","+y+" "+(x+w-k)+","+(y+h)+" "+x+","+(y+h)+"\" class=\""+cl+"\"/>";}
    else if(n.shape==="circle")s+="<ellipse cx=\""+(x+w/2)+"\" cy=\""+(y+h/2)+"\" rx=\""+(w/2)+"\" ry=\""+(h/2)+"\" class=\""+cl+"\"/>";
    else s+="<rect x=\""+x+"\" y=\""+y+"\" width=\""+w+"\" height=\""+h+"\" rx=\""+(n.shape==="term"?h/2:7)+"\" class=\""+cl+"\"/>";
    var lines=String(n.label).split("\n");
    lines.forEach(function(l,i){s+="<text x=\""+(n.x+n.w/2)+"\" y=\""+(n.y+n.h/2+5+(i-(lines.length-1)/2)*17)+"\" text-anchor=\"middle\" class=\"v-lab v-sm\">"+esc(l)+"</text>";});
  });
  return fig(s+labs+"</svg>",d.cap);
}

/* ---- vectors on the coordinate plane ---- */
function plane(d){
  var R=d.range||4,S=d.size||260,u=S/(2*R),id=nid("pl");
  function X(x){return S/2+x*u;}function Y(y){return S/2-y*u;}
  var s="<svg viewBox=\"0 0 "+S+" "+S+"\" class=\"v\" role=\"img\" aria-label=\""+esc(d.cap||"vectors in the plane")+"\">"+arrowDefs(id);
  for(var k=-R;k<=R;k++){s+="<line x1=\""+X(k)+"\" y1=\"0\" x2=\""+X(k)+"\" y2=\""+S+"\" class=\"pl-grid\"/><line x1=\"0\" y1=\""+Y(k)+"\" x2=\""+S+"\" y2=\""+Y(k)+"\" class=\"pl-grid\"/>";}
  s+="<line x1=\"0\" y1=\""+Y(0)+"\" x2=\""+S+"\" y2=\""+Y(0)+"\" class=\"pl-axis\"/><line x1=\""+X(0)+"\" y1=\"0\" x2=\""+X(0)+"\" y2=\""+S+"\" class=\"pl-axis\"/>";
  (d.polys||[]).forEach(function(p){s+="<polygon points=\""+p.pts.map(function(q){return X(q[0])+","+Y(q[1]);}).join(" ")+"\" class=\""+(p.alt?"pl-poly2":"pl-poly")+"\"/>";});
  (d.lines||[]).forEach(function(l){s+="<line x1=\""+X(l.p[0])+"\" y1=\""+Y(l.p[1])+"\" x2=\""+X(l.q[0])+"\" y2=\""+Y(l.q[1])+"\" class=\""+(l.alt?"pl-line2":"pl-line")+"\"/>";if(l.label){var at=l.at||l.q;s+="<text x=\""+(X(at[0])+(l.at?0:(l.dx||-4)))+"\" y=\""+(Y(at[1])+(l.at?0:(l.dy||12)))+"\" class=\"v-lab v-sm\" text-anchor=\""+(l.anchor||"end")+"\">"+esc(l.label)+"</text>";}});
  (d.vectors||[]).forEach(function(v){
    var fx=v.from?v.from[0]:0,fy=v.from?v.from[1]:0;
    s+="<line x1=\""+X(fx)+"\" y1=\""+Y(fy)+"\" x2=\""+X(v.x)+"\" y2=\""+Y(v.y)+"\" class=\"v-edge"+(v.alt?" v-add":"")+"\" stroke-width=\"2.4\" marker-end=\"url(#"+id+(v.alt?"a":"")+")\"/>";
    if(v.label)s+="<text x=\""+(X(v.x)+(v.dx||6))+"\" y=\""+(Y(v.y)+(v.dy||-6))+"\" class=\"v-lab v-sm v-mid\">"+esc(v.label)+"</text>";
  });
  (d.points||[]).forEach(function(p){s+="<circle cx=\""+X(p[0])+"\" cy=\""+Y(p[1])+"\" r=\"4\" class=\"v-dot\"/>"+(p[2]?"<text x=\""+(X(p[0])+6)+"\" y=\""+(Y(p[1])-6)+"\" class=\"v-lab v-sm v-mid\">"+esc(p[2])+"</text>":"");});
  return fig(s+"</svg>",d.cap);
}

function render(v){
  if(v.venn)return venn(v.venn);
  if(v.arrows)return arrows(v.arrows);
  if(v.digraph)return digraph(v.digraph);
  if(v.exprtree)return exprtree(v.exprtree);
  if(v.fn16)return fn16();
  if(v.switches)return switches(v.switches);
  if(v.chain)return chain(v.chain);
  if(v.dots)return dots(v.dots);
  if(v.bits)return bits(v.bits);
  if(v.grid)return grid(v.grid);
  if(v.groups)return groups(v.groups);
  if(v.satmap)return satmap();
  if(v.code)return code(v.code);
  if(v.pair)return pair(v.pair);
  if(v.kmap)return kmap(v.kmap);
  if(v.bitfield)return bitfield(v.bitfield);
  if(v.gates)return gates(v.gates);
  if(v.blocks)return blocks(v.blocks);
  if(v.plane)return plane(v.plane);
  if(v.fn&&window.MATHX)return MATHX.graph(v.fn);
  if(v.schem&&window.SCHEM)return SCHEM.render(v.schem);
  if(v.trace&&window.MTRACE)return MTRACE.render(v.trace);
  if(v.dpath&&window.DPATH)return DPATH.render(v.dpath);
  return "";
}
function initAll(root){(root||document).querySelectorAll(".sw-box").forEach(updateSwitch);}
var KEYS=["venn","arrows","digraph","exprtree","fn16","switches","chain","dots","bits","grid","groups","satmap","code","pair","kmap","bitfield","gates","blocks","plane","fn","schem","trace","dpath"];
window.VIZ={render:render,initAll:initAll,has:function(it){return KEYS.some(function(k){return it&&it[k]!==undefined;});}};
})();
