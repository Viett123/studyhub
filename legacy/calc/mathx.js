/* Math expressions for the Calculus guide: a small safe parser (no eval), numeric helpers,
   and an SVG function-graph renderer used by topic pictures, the grapher tool and the drills. */
(function(){
"use strict";
var FN={sin:Math.sin,cos:Math.cos,tan:Math.tan,sec:function(x){return 1/Math.cos(x);},csc:function(x){return 1/Math.sin(x);},cot:function(x){return 1/Math.tan(x);},
  asin:Math.asin,acos:Math.acos,atan:Math.atan,arcsin:Math.asin,arccos:Math.acos,arctan:Math.atan,sinh:Math.sinh,cosh:Math.cosh,tanh:Math.tanh,
  exp:Math.exp,ln:Math.log,log:Math.log,sqrt:Math.sqrt,abs:Math.abs,cbrt:Math.cbrt,sign:Math.sign};
var NAMES=Object.keys(FN).sort(function(a,b){return b.length-a.length;});
function prep(s){
  return String(s).replace(/\{/g,"(").replace(/\}/g,")").replace(/−|–/g,"-").replace(/[×·∙]/g,"*").replace(/÷/g,"/").replace(/π/g,"pi").replace(/√/g,"sqrt")
    .replace(/²/g,"^2").replace(/³/g,"^3").replace(/\*\*/g,"^").replace(/\s+/g,"").toLowerCase()
    .replace(/^(y|f\(x\)|f'\(x\)|g\(x\)|f)=/,"").replace(/\+c$/,"");
}
/* tokens: num, id (x / pi / e / function), op, ( ) */
function lex(s){
  var t=[],i=0;
  while(i<s.length){
    var c=s[i];
    if(/[0-9.]/.test(c)){var j=i;while(j<s.length&&/[0-9.]/.test(s[j]))j++;if(s[j]==="e"&&/[0-9+\-]/.test(s[j+1]||"")&&!/[a-z]/.test(s[j+1]||"")){j++;if(/[+\-]/.test(s[j]))j++;while(j<s.length&&/[0-9]/.test(s[j]))j++;}
      var v=parseFloat(s.slice(i,j));if(isNaN(v))throw new Error("I can't read the number \""+s.slice(i,j)+"\".");t.push({k:"n",v:v});i=j;continue;}
    if(/[a-z]/.test(c)){
      var m=null;for(var q=0;q<NAMES.length;q++){if(s.substr(i,NAMES[q].length)===NAMES[q]){m=NAMES[q];break;}}
      if(m){t.push({k:"f",v:m});i+=m.length;continue;}
      if(s.substr(i,2)==="pi"){t.push({k:"n",v:Math.PI});i+=2;continue;}
      if(c==="e"){t.push({k:"n",v:Math.E});i++;continue;}
      if(c==="x"||c==="t"){t.push({k:"x"});i++;continue;}
      throw new Error("Unknown name starting at \""+s.slice(i,i+6)+"\". Use x, pi, e and sin, cos, tan, ln, exp, sqrt, abs, arctan…");
    }
    if("+-*/^(),".indexOf(c)>=0){t.push({k:c});i++;continue;}
    throw new Error("Unexpected symbol \""+c+"\".");
  }
  /* implicit multiplication: 2x, 2(x), )(, x(, )x, 2sin, x sin, )2 */
  var o=[];
  for(var k=0;k<t.length;k++){
    var a=o[o.length-1],b=t[k];
    if(a&&(a.k==="n"||a.k==="x"||a.k===")")&&(b.k==="n"||b.k==="x"||b.k==="("||b.k==="f"))o.push({k:"*"});
    o.push(b);
  }
  return o;
}
function parse(src){
  var s=prep(src);if(!s)throw new Error("Type an expression first.");
  var t=lex(s),p=0;
  function peek(){return t[p];}
  function eat(k){if(!t[p]||t[p].k!==k)throw new Error("Expected \""+k+"\"."+(k===")"?" A bracket is not closed.":""));p++;}
  function expr(){var l=term();while(peek()&&(peek().k==="+"||peek().k==="-")){var op=t[p++].k,r=term();l=(function(l,r,op){return op==="+"?function(x){return l(x)+r(x);}:function(x){return l(x)-r(x);};})(l,r,op);}return l;}
  function term(){var l=unary();while(peek()&&(peek().k==="*"||peek().k==="/")){var op=t[p++].k,r=unary();l=(function(l,r,op){return op==="*"?function(x){return l(x)*r(x);}:function(x){return l(x)/r(x);};})(l,r,op);}return l;}
  function unary(){if(peek()&&peek().k==="-"){p++;var u=unary();return function(x){return -u(x);};}if(peek()&&peek().k==="+"){p++;return unary();}return power();}
  function power(){var b=atom();if(peek()&&peek().k==="^"){p++;var e=unary();return function(x){var B=b(x),E=e(x);if(B<0&&Math.abs(E-Math.round(E))>1e-12){var q=1/E;if(Math.abs(q-Math.round(q))<1e-9&&Math.round(q)%2!==0)return -Math.pow(-B,E);}return Math.pow(B,E);};}return b;}
  function atom(){
    var c=peek();if(!c)throw new Error("The expression ends too early.");
    if(c.k==="n"){p++;return function(){return c.v;};}
    if(c.k==="x"){p++;return function(x){return x;};}
    if(c.k==="("){p++;var e=expr();eat(")");return e;}
    if(c.k==="f"){p++;var f=FN[c.v],arg;
      if(peek()&&peek().k==="^"){p++;var ex=atom();if(peek()&&peek().k==="*"&&t[p+1]&&t[p+1].k==="(")p++;arg=atomArg();return function(x){return Math.pow(f(arg(x)),ex(x));};}
      arg=atomArg();return function(x){return f(arg(x));};}
    throw new Error("Unexpected \""+c.k+"\".");
  }
  function atomArg(){if(peek()&&peek().k==="("){p++;var e=expr();eat(")");return e;}return power();}
  var f=expr();if(p<t.length)throw new Error("Unexpected \""+(t[p].k==="n"?t[p].v:t[p].k)+"\" near the end.");
  return f;
}
function compile(src){var f=parse(src);return function(x){var v=f(x);return v;};}
function num(src){var v=parse(src)(0);if(!isFinite(v))throw new Error("That does not give a finite number.");return v;}
function deriv(f,x){var h=1e-5*Math.max(1,Math.abs(x));return (f(x+h)-f(x-h))/(2*h);}
function deriv2(f,x){var h=1e-4*Math.max(1,Math.abs(x));return (f(x+h)-2*f(x)+f(x-h))/(h*h);}
function simpson(f,a,b,n){n=n||2000;if(n%2)n++;var h=(b-a)/n,s=f(a)+f(b);for(var i=1;i<n;i++)s+=(i%2?4:2)*f(a+i*h);return s*h/3;}
function integrate(f,a,b){/* adaptive Simpson */
  function S(a,b,fa,fm,fb){return (b-a)/6*(fa+4*fm+fb);}
  function rec(a,b,fa,fm,fb,whole,eps,d){var m=(a+b)/2,lm=(a+m)/2,rm=(m+b)/2,flm=f(lm),frm=f(rm),l=S(a,m,fa,flm,fm),r=S(m,b,fm,frm,fb);if(d>40||Math.abs(l+r-whole)<=15*eps)return l+r+(l+r-whole)/15;return rec(a,m,fa,flm,fm,l,eps/2,d+1)+rec(m,b,fm,frm,fb,r,eps/2,d+1);}
  var fa=f(a),fb=f(b),fm=f((a+b)/2);return rec(a,b,fa,fm,fb,S(a,b,fa,fm,fb),1e-10,0);
}
/* is user expression g the same function as reference f? (compare on sample points) ; mode "anti": g' = f */
function same(gsrc,ref,mode,dom){
  var g;try{g=compile(gsrc);}catch(e){return {ok:false,err:e.message};}
  dom=dom||[-2,2];var pts=[],bad=0,good=0;
  for(var i=0;i<14;i++){pts.push(dom[0]+(dom[1]-dom[0])*(i+0.37)/14);}
  for(i=0;i<pts.length;i++){var x=pts[i],a=mode==="anti"?deriv(g,x):g(x),b=ref(x);if(!isFinite(b))continue;if(!isFinite(a)){bad++;continue;}
    var tol=mode==="anti"?1e-4:1e-7;if(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)))good++;else bad++;}
  return {ok:good>=6&&bad===0};
}
/* ---------- SVG graph ---------- */
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");}
var uid=0;
function niceStep(r){var raw=r/6,p=Math.pow(10,Math.floor(Math.log10(raw))),m=raw/p;return (m<1.5?1:m<3.5?2:m<7.5?5:10)*p;}
function graph(d){
  uid++;var W=d.w||320,H=d.h||220,pad=24,xr=d.x||[-3,3],yr=d.y||[-2,4];
  function X(x){return pad+(x-xr[0])/(xr[1]-xr[0])*(W-2*pad);}function Y(y){return H-pad-(y-yr[0])/(yr[1]-yr[0])*(H-2*pad);}
  var s="<svg viewBox=\"0 0 "+W+" "+H+"\" class=\"v fg\" role=\"img\" aria-label=\""+esc(d.cap||"graph")+"\"><defs><clipPath id=\"fgc"+uid+"\"><rect x=\""+pad+"\" y=\""+pad+"\" width=\""+(W-2*pad)+"\" height=\""+(H-2*pad)+"\"/></clipPath></defs>";
  var sx=niceStep(xr[1]-xr[0]),sy=niceStep(yr[1]-yr[0]);
  for(var gx=Math.ceil(xr[0]/sx)*sx;gx<=xr[1]+1e-9;gx+=sx){s+="<line x1=\""+X(gx)+"\" y1=\""+pad+"\" x2=\""+X(gx)+"\" y2=\""+(H-pad)+"\" class=\"pl-grid\"/>";if(Math.abs(gx)>1e-9)s+="<text x=\""+X(gx)+"\" y=\""+(H-pad+14)+"\" text-anchor=\"middle\" class=\"fg-t\">"+(+gx.toFixed(4))+"</text>";}
  for(var gy=Math.ceil(yr[0]/sy)*sy;gy<=yr[1]+1e-9;gy+=sy){s+="<line x1=\""+pad+"\" y1=\""+Y(gy)+"\" x2=\""+(W-pad)+"\" y2=\""+Y(gy)+"\" class=\"pl-grid\"/>";if(Math.abs(gy)>1e-9)s+="<text x=\""+(pad-4)+"\" y=\""+(Y(gy)+4)+"\" text-anchor=\"end\" class=\"fg-t\">"+(+gy.toFixed(4))+"</text>";}
  if(yr[0]<0&&yr[1]>0)s+="<line x1=\""+pad+"\" y1=\""+Y(0)+"\" x2=\""+(W-pad)+"\" y2=\""+Y(0)+"\" class=\"pl-axis\"/>";
  if(xr[0]<0&&xr[1]>0)s+="<line x1=\""+X(0)+"\" y1=\""+pad+"\" x2=\""+X(0)+"\" y2=\""+(H-pad)+"\" class=\"pl-axis\"/>";
  s+="<g clip-path=\"url(#fgc"+uid+")\">";
  var fs=(d.f||[]).map(function(c){var o=typeof c==="string"?{e:c}:c;if(typeof o.fn==="function")return o;try{o.fn=compile(o.e);}catch(e){o.fn=function(){return NaN;};}return o;});
  /* shaded region */
  (d.shade||[]).forEach(function(r){var f=fs[r.i||0].fn,g=r.j!==undefined?fs[r.j].fn:function(){return 0;},pts=[],n=120;
    for(var k=0;k<=n;k++){var x=r.a+(r.b-r.a)*k/n;pts.push(X(x)+","+Y(f(x)));}for(k=n;k>=0;k--){x=r.a+(r.b-r.a)*k/n;pts.push(X(x)+","+Y(g(x)));}
    s+="<polygon points=\""+pts.join(" ")+"\" class=\"fg-shade\"/>";});
  /* Riemann rectangles */
  if(d.riemann){var R=d.riemann,f0=fs[R.i||0].fn,dx=(R.b-R.a)/R.n;for(var k=0;k<R.n;k++){var x0=R.a+k*dx,x1=x0+dx,xs=R.rule==="left"?x0:R.rule==="right"?x1:(x0+x1)/2,hgt=f0(xs);
      if(R.rule==="trap"){s+="<polygon points=\""+X(x0)+","+Y(0)+" "+X(x0)+","+Y(f0(x0))+" "+X(x1)+","+Y(f0(x1))+" "+X(x1)+","+Y(0)+"\" class=\"fg-rect\"/>";}
      else s+="<rect x=\""+X(x0)+"\" y=\""+Math.min(Y(hgt),Y(0))+"\" width=\""+(X(x1)-X(x0))+"\" height=\""+Math.abs(Y(hgt)-Y(0))+"\" class=\"fg-rect\"/>";}}
  fs.forEach(function(o,ci){var path="",pen=false,n=Math.max(200,W);for(var k=0;k<=n;k++){var x=xr[0]+(xr[1]-xr[0])*k/n,y=o.fn(x);
      if(!isFinite(y)||y>yr[1]+(yr[1]-yr[0])*3||y<yr[0]-(yr[1]-yr[0])*3){pen=false;continue;}
      if(pen&&k>0){var yp=o.fn(xr[0]+(xr[1]-xr[0])*(k-1)/n);if(isFinite(yp)&&Math.abs(y-yp)>(yr[1]-yr[0])*1.5){pen=false;}}
      path+=(pen?"L":"M")+X(x).toFixed(1)+","+Y(y).toFixed(1);pen=true;}
    s+="<path d=\""+path+"\" class=\"fg-c fg-c"+(o.c!==undefined?o.c:ci)%4+(o.dash?" fg-dash":"")+"\"/>";});
  (d.tangent||[]).forEach(function(tg){var f=fs[tg.i||0].fn,m=deriv(f,tg.x),y0=f(tg.x),w=(xr[1]-xr[0])*0.35;s+="<line x1=\""+X(tg.x-w)+"\" y1=\""+Y(y0-m*w)+"\" x2=\""+X(tg.x+w)+"\" y2=\""+Y(y0+m*w)+"\" class=\"fg-tan\"/>";});
  (d.vlines||[]).forEach(function(v){s+="<line x1=\""+X(v)+"\" y1=\""+pad+"\" x2=\""+X(v)+"\" y2=\""+(H-pad)+"\" class=\"fg-asym\"/>";});
  (d.hlines||[]).forEach(function(v){s+="<line x1=\""+pad+"\" y1=\""+Y(v)+"\" x2=\""+(W-pad)+"\" y2=\""+Y(v)+"\" class=\"fg-asym\"/>";});
  s+="</g>";
  (d.pts||[]).forEach(function(p){s+="<circle cx=\""+X(p[0])+"\" cy=\""+Y(p[1])+"\" r=\"4\" class=\""+(p[3]==="open"?"fg-open":"v-dot")+"\"/>"+(p[2]?"<text x=\""+(X(p[0])+7)+"\" y=\""+(Y(p[1])-7)+"\" class=\"v-lab v-sm\">"+esc(p[2])+"</text>":"");});
  (d.labels||[]).forEach(function(l){s+="<text x=\""+X(l[0])+"\" y=\""+Y(l[1])+"\" class=\"v-lab v-sm fg-l"+(l[3]||0)+"\">"+esc(l[2])+"</text>";});
  s+="</svg>";
  return "<figure class=\"viz\">"+s+(d.cap?"<figcaption>"+d.cap+"</figcaption>":"")+"</figure>";
}
window.MATHX={compile:compile,num:num,deriv:deriv,deriv2:deriv2,simpson:simpson,integrate:integrate,same:same,graph:graph};
})();
