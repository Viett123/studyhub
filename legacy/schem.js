/* Live logic schematics: real gate symbols, input rails, wires that light up when they carry 1.
   Press an input to toggle it; every wire and output updates. Used by Computer Architecture and Intro CS.
   Spec: {schem:{w,h,inputs:[{n:"X",neg:true}],gates:[{id,t:"AND",x,y,in:["X","Y'"],lab}],
                 boxes:[{id,label,x,y,w,h,ins:[{n,s}],outs:["S","C"],f:function(v){return {S:..}}}],
                 outs:[{n:"S",s:"g1",y}],cap}} */
(function(){
function boxFn(b){if(typeof b.f==="function")return b.f;var o=(b.outs||[]).join(",");if(o==="S,C"||/^FA/.test(b.label||""))return function(v){var x=v.X|0,y=v.Y|0,z=v.Z|0;return {S:x^y^z,C:(x&y)|(z&(x^y))};};return function(){var r={};(b.outs||[]).forEach(function(k){r[k]=0;});return r;};}
"use strict";
var REG={},seq=0;
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
var OPS={AND:function(a){return a.every(Boolean)?1:0;},OR:function(a){return a.some(Boolean)?1:0;},NOT:function(a){return a[0]?0:1;},BUF:function(a){return a[0]?1:0;},
  NAND:function(a){return a.every(Boolean)?0:1;},NOR:function(a){return a.some(Boolean)?0:1;},XOR:function(a){return a.reduce(function(s,v){return s^(v?1:0);},0);},XNOR:function(a){return 1-a.reduce(function(s,v){return s^(v?1:0);},0);}};
function norm(i){return typeof i==="string"?{s:i}:i;}
function layout(d){
  var L={rails:{},gates:{},boxes:{},railList:[]},x=d.railX||24,top=d.railTop||30;
  (d.inputs||[]).forEach(function(inp){
    L.rails[inp.n]={x:x,y0:top,n:inp.n};L.railList.push(L.rails[inp.n]);
    if(inp.neg){var nx=x+44;L.rails[inp.n+"'"]={x:nx,y0:top+16,n:inp.n+"'",from:inp.n,notY:top+10};L.railList.push(L.rails[inp.n+"'"]);x=nx+(d.railGap||26);}
    else x+=d.railGap||26;
  });
  (d.gates||[]).forEach(function(g){
    var ins=g.in.map(norm),n=ins.length,isNot=g.t==="NOT"||g.t==="BUF",w=isNot?24:(g.w||38),hh=isNot?20:Math.max(28,13*n+4);
    var bub=/NAND|NOR|XNOR|NOT/.test(g.t)?8:0,pins=ins.map(function(inp,k){var py=isNot?g.y:g.y-hh/2+(k+1)*hh/(n+1),px=g.x;
      if(/OR/.test(g.t)){var t=(py-(g.y-hh/2))/hh;px=g.x+2*t*(1-t)*0.3*w*2*0.5+ (/X/.test(g.t)?0:0);}
      return {x:px,y:py,src:inp};});
    L.gates[g.id]={g:g,w:w,hh:hh,ox:g.x+w+bub,oy:g.y,pins:pins};
  });
  (d.boxes||[]).forEach(function(b){
    var ins=b.ins.map(norm),pins=ins.map(function(inp,k){return {x:b.x,y:b.y+(k+1)*b.h/(ins.length+1),src:inp,n:inp.n};});
    var outs={};b.outs.forEach(function(o,k){outs[o]={x:b.x+b.w,y:b.y+(k+1)*b.h/(b.outs.length+1)};});
    L.boxes[b.id]={b:b,pins:pins,outs:outs};
  });
  return L;
}
function srcPoint(L,s,py){
  if(L.rails[s])return {x:L.rails[s].x,y:py,rail:true};
  if(s.indexOf(".")>0){var p=s.split("."),b=L.boxes[p[0]];return b?{x:b.outs[p[1]].x,y:b.outs[p[1]].y}:null;}
  var g=L.gates[s];return g?{x:g.ox,y:g.oy}:null;
}
function evalAll(d,L,st){
  var v={};Object.keys(st.inp).forEach(function(k){v[k]=st.inp[k];v[k+"'"]=st.inp[k]?0:1;});
  var gv=st.prev||{};
  function get(s){if(s in v)return v[s];if(s.indexOf(".")>0){var p=s.split(".");return (gv[p[0]]||{})[p[1]]||0;}return gv[s]||0;}
  for(var pass=0;pass<24;pass++){var changed=false;
    (d.gates||[]).forEach(function(g){var r=OPS[g.t](g.in.map(function(i){return get(norm(i).s);}));if(gv[g.id]!==r){gv[g.id]=r;changed=true;}});
    (d.boxes||[]).forEach(function(b){var iv={};b.ins.forEach(function(i){i=norm(i);iv[i.n]=get(i.s);});var r=boxFn(b)(iv),old=gv[b.id]||{};Object.keys(r).forEach(function(k){if(old[k]!==r[k])changed=true;});gv[b.id]=r;});
    if(!changed)break;}
  st.prev=gv;return get;
}
function gateShape(G){
  var g=G.g,x=g.x,y=g.y,w=G.w,h=G.hh,t=y-h/2,b=y+h/2,s="";
  if(g.t==="AND"||g.t==="NAND")s="<path d=\"M"+x+","+t+" H"+(x+w-h/2)+" A"+(h/2)+","+(h/2)+" 0 0 1 "+(x+w-h/2)+","+b+" H"+x+" Z\" class=\"sc-g\"/>";
  else if(g.t==="NOT"||g.t==="BUF")s="<path d=\"M"+x+","+(y-10)+" L"+(x+w)+","+y+" L"+x+","+(y+10)+" Z\" class=\"sc-g\"/>";
  else{s="<path d=\"M"+x+","+t+" Q"+(x+w*0.62)+","+t+" "+(x+w)+","+y+" Q"+(x+w*0.62)+","+b+" "+x+","+b+" Q"+(x+w*0.3)+","+y+" "+x+","+t+" Z\" class=\"sc-g\"/>";
    if(/X/.test(g.t))s+="<path d=\"M"+(x-6)+","+t+" Q"+(x+w*0.3-6)+","+y+" "+(x-6)+","+b+"\" class=\"sc-gl\"/>";}
  if(/NAND|NOR|XNOR|NOT/.test(g.t))s+="<circle cx=\""+(x+w+4)+"\" cy=\""+y+"\" r=\"4\" class=\"sc-bub\"/>";
  var tl=g.t==="BUF"?"":g.t;
  if(G.hh>=28&&g.t!=="NOT")s+="<text x=\""+(x+(/OR/.test(g.t)?w*0.42:w*0.4))+"\" y=\""+(y+3.5)+"\" text-anchor=\"middle\" class=\"sc-gt\">"+tl+"</text>";
  if(g.lab)s+="<text x=\""+(x+w/2)+"\" y=\""+(t-5)+"\" text-anchor=\"middle\" class=\"sc-lab\">"+esc(g.lab)+"</text>";
  return s;
}
function wire(pts,on){return "<polyline points=\""+pts.map(function(p){return p[0].toFixed(1)+","+p[1].toFixed(1);}).join(" ")+"\" class=\"sc-w"+(on?" on":"")+"\"/>";}
function render(d,id){
  var L=layout(d),st=REG[id].st,get=evalAll(d,L,st),W=d.w||340,H=d.h||200,s="",dots=[];
  /* rails */
  L.railList.forEach(function(r){var on=get(r.n);
    if(r.from){var px=L.rails[r.from].x,ny=r.notY,on0=get(r.from);s+=wire([[px,ny],[px+8,ny]],on0);
      s+="<path d=\"M"+(px+8)+","+(ny-7)+" L"+(px+22)+","+ny+" L"+(px+8)+","+(ny+7)+" Z\" class=\"sc-g\"/><circle cx=\""+(px+25)+"\" cy=\""+ny+"\" r=\"3\" class=\"sc-bub\"/>";
      s+=wire([[px+28,ny],[r.x,ny],[r.x,H-8]],on);dots.push([px,ny,on0]);}
    else s+=wire([[r.x,r.y0],[r.x,H-8]],on);
    s+="<text x=\""+r.x+"\" y=\""+(r.from?r.notY-10:r.y0-8)+"\" text-anchor=\"middle\" class=\"sc-in\">"+esc(r.n)+"</text>";
  });
  /* wires into gate and box pins */
  function pinWire(p,k,tx){var src=p.src,sp=srcPoint(L,src.s,p.y);if(!sp)return;var on=get(src.s);
    if(src.path){s+=wire([[sp.x,sp.y]].concat(src.path).concat([[tx,p.y]]),on);return;}
    if(sp.rail){s+=wire([[sp.x,p.y],[tx,p.y]],on);dots.push([sp.x,p.y,on]);return;}
    if(Math.abs(sp.y-p.y)<0.5){s+=wire([[sp.x,sp.y],[tx,p.y]],on);return;}
    var mx=src.via!==undefined?src.via:Math.max(sp.x+8,p.x-10-7*k);s+=wire([[sp.x,sp.y],[mx,sp.y],[mx,p.y],[tx,p.y]],on);if(src.dot)dots.push([mx,sp.y,on]);}
  Object.keys(L.gates).forEach(function(k){var G=L.gates[k];G.pins.forEach(function(p,i){pinWire(p,i,p.x+(/OR/.test(G.g.t)?2:0));});});
  Object.keys(L.boxes).forEach(function(k){L.boxes[k].pins.forEach(function(p,i){pinWire(p,i,p.x);});});
  /* outputs */
  (d.outs||[]).forEach(function(o,i){var sp=srcPoint(L,o.s,o.y),on=get(o.s);if(!sp)return;var oy=o.y!==undefined?o.y:sp.y,ex=W-40;
    if(Math.abs(oy-sp.y)<0.5)s+=wire([[sp.x,sp.y],[ex,oy]],on);else{var mx=o.via!==undefined?o.via:ex-14-8*i;s+=wire([[sp.x,sp.y],[mx,sp.y],[mx,oy],[ex,oy]],on);}
    s+="<circle cx=\""+(ex+9)+"\" cy=\""+oy+"\" r=\"8\" class=\"sc-lamp"+(on?" on":"")+"\"/><text x=\""+(ex+9)+"\" y=\""+(oy+3.5)+"\" text-anchor=\"middle\" class=\"sc-lv\">"+on+"</text>";
    s+="<text x=\""+(ex+21)+"\" y=\""+(oy+4)+"\" class=\"sc-out\">"+esc(o.n)+"</text>";});
  /* gates and boxes on top of wires */
  Object.keys(L.gates).forEach(function(k){s+=gateShape(L.gates[k]);});
  Object.keys(L.boxes).forEach(function(k){var B=L.boxes[k],b=B.b;s+="<rect x=\""+b.x+"\" y=\""+b.y+"\" width=\""+b.w+"\" height=\""+b.h+"\" rx=\"5\" class=\"sc-box\"/><text x=\""+(b.x+b.w/2)+"\" y=\""+(b.y+b.h/2+4)+"\" text-anchor=\"middle\" class=\"sc-bl\">"+esc(b.label)+"</text>";
    B.pins.forEach(function(p){if(p.n)s+="<text x=\""+(p.x+4)+"\" y=\""+(p.y+3)+"\" class=\"sc-pn\">"+esc(p.n)+"</text>";});
    Object.keys(B.outs).forEach(function(o){var q=B.outs[o];s+="<text x=\""+(q.x-4)+"\" y=\""+(q.y+3)+"\" text-anchor=\"end\" class=\"sc-pn\">"+esc(o)+"</text>";});});
  dots.forEach(function(p){s+="<circle cx=\""+p[0]+"\" cy=\""+p[1]+"\" r=\"2.8\" class=\"sc-dot"+(p[2]?" on":"")+"\"/>";});
  var btns=(d.inputs||[]).map(function(inp){var v=st.inp[inp.n];return "<button type=\"button\" class=\"sc-btn"+(v?" on":"")+"\" data-sc=\""+id+"\" data-n=\""+esc(inp.n)+"\" aria-pressed=\""+(v?"true":"false")+"\">"+esc(inp.n)+" = "+v+"</button>";}).join("");
  var outsTxt=(d.outs||[]).map(function(o){return esc(o.n)+" = "+get(o.s);}).join(", ");
  return "<div class=\"sc-bar\">"+btns+"<span class=\"sc-res\" aria-live=\"polite\">"+outsTxt+"</span><button type=\"button\" class=\"sc-zoom\" data-scz=\""+id+"\" aria-label=\"Enlarge or shrink this circuit\">⤢ Enlarge</button></div><svg viewBox=\"0 0 "+W+" "+H+"\" class=\"v sc\" role=\"img\" aria-label=\""+esc(d.cap||"logic circuit")+"\">"+s+"</svg>";
}
function make(d){
  var id="sc"+(++seq),inp={};(d.inputs||[]).forEach(function(i){inp[i.n]=(d.start&&d.start[i.n])?1:0;});
  REG[id]={d:d,st:{inp:inp}};
  return "<figure class=\"viz sc-fig\" id=\""+id+"\">"+render(d,id)+(d.cap?"<figcaption>"+d.cap+" <span class=\"sc-hint\">Press the inputs: wires carrying 1 light up.</span></figcaption>":"")+"</figure>";
}
document.addEventListener("click",function(e){var b=e.target.closest(".sc-btn");if(!b)return;var R=REG[b.dataset.sc];if(!R)return;R.st.inp[b.dataset.n]^=1;
  var fig=document.getElementById(b.dataset.sc),cap=fig.querySelector("figcaption");fig.innerHTML=render(R.d,b.dataset.sc);if(cap)fig.appendChild(cap);if(fig.classList.contains("big"))fig.querySelectorAll(".sc-zoom").forEach(function(z){z.textContent="✕ Close";});
  var nb=fig.querySelector(".sc-btn[data-n=\""+b.dataset.n+"\"]");if(nb)nb.focus();});
function closeBig(){var f=document.querySelector(".sc-fig.big"),ph=document.getElementById("scPlace"),bd=document.getElementById("scBackdrop");
  if(f){f.classList.remove("big");if(ph)ph.parentNode.replaceChild(f,ph);f.querySelectorAll(".sc-zoom").forEach(function(b){b.textContent="⤢ Enlarge";});}
  else if(ph)ph.remove();if(bd)bd.remove();}
document.addEventListener("click",function(e){var z=e.target.closest(".sc-zoom");if(!z)return;var fig=document.getElementById(z.dataset.scz);if(!fig)return;
  if(fig.classList.contains("big")){closeBig();return;}closeBig();
  var ph=document.createElement("div");ph.id="scPlace";ph.style.height=fig.offsetHeight+"px";fig.parentNode.replaceChild(ph,fig);
  var bd=document.createElement("div");bd.id="scBackdrop";bd.className="sc-backdrop";bd.addEventListener("click",closeBig);document.body.appendChild(bd);
  fig.classList.add("big");document.body.appendChild(fig);fig.querySelectorAll(".sc-zoom").forEach(function(b){b.textContent="✕ Close";b.focus();});});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&document.querySelector(".sc-fig.big"))closeBig();});
window.addEventListener("hashchange",closeBig);
window.SCHEM={render:make};
})();
