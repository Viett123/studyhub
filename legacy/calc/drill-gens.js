/* Calculus drill generators for the shared drills.js engine.
   Every answer is computed in code; derivative and antiderivative answers are checked by comparing
   your expression with the true function at many points (any equivalent form, any + C, is accepted). */
(function(){
"use strict";
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){var t=a%b;a=b;b=t;}return a||1;}
function frac(n,d){if(d<0){n=-n;d=-d;}var g=gcd(n,d);n/=g;d/=g;return d===1?String(n).replace("-","−"):(n<0?"−":"")+Math.abs(n)+"/"+d;}
function fx(x,d){return String(+x.toFixed(d===undefined?4:d)).replace("-","−");}
function sup(n){return n===1?"":"^{"+n+"}";}
/* pretty polynomial from coefficients [c0,c1,c2,...] */
function poly(c,v){v=v||"x";var out="";for(var k=c.length-1;k>=0;k--){var a=c[k];if(!a)continue;var s=a<0?"−":"+",m=Math.abs(a),body=k===0?String(m):(m===1?"":m)+v+sup(k);out+=(out?" "+s+" ":(a<0?"−":""))+body;}return out||"0";}
function pval(c,x){var s=0;for(var k=c.length-1;k>=0;k--)s=s*x+c[k];return s;}
function pder(c){var d=[];for(var k=1;k<c.length;k++)d.push(k*c[k]);return d.length?d:[0];}
function pint(c){/* antiderivative coefficients as fractions [num,den] */var r=[[0,1]];for(var k=0;k<c.length;k++)r.push([c[k],k+1]);return r;}
function pintStr(c){var r=pint(c),out="";for(var k=r.length-1;k>=1;k--){var n=r[k][0],d=r[k][1];if(!n)continue;var g=gcd(n,d);n/=g;d/=g;var m=Math.abs(n),coef=d===1?(m===1?"":String(m)):(m+"/"+d)+" ";out+=(out?(n<0?" − ":" + "):(n<0?"−":""))+coef+"x"+sup(k);}return out||"0";}
function pintVal(c,x){var s=0;for(var k=0;k<c.length;k++)s+=c[k]*Math.pow(x,k+1)/(k+1);return s;}
function nz(m,a,b){var v=0;while(v===0)v=m.R(a,b);return v;}
function lin(a,b){/* a x + b */return (a===1?"":a===-1?"−":a)+"x"+(b?(b<0?" − "+(-b):" + "+b):"");}
function M(){return window.MATHX;}

var G=[
{id:"lim00",topic:"L2",name:"0/0 limit by factoring",make:function(m){
  var a=nz(m,-5,5),b=m.R(-6,6),c=m.R(-6,6);while(b===a)b++;while(c===a||c===b)c++;
  /* (x-a)(x-b) / ((x-a)(x-c)) */
  var top=[a*b,-(a+b),1],bot=[a*c,-(a+c),1],L=(a-b)/(a-c);
  return {q:"Find lim_{x→"+a+"} ("+poly(top)+")/("+poly(bot)+").",fields:[{label:"limit",ans:String(L),show:frac(a-b,a-c),type:"num",tol:1e-6}],
    steps:["Substituting x = "+a+" gives 0/0, so factor.","Top = (x "+(a<0?"+ "+(-a):"− "+a)+")(x "+(b<0?"+ "+(-b):"− "+b)+"), bottom = (x "+(a<0?"+ "+(-a):"− "+a)+")(x "+(c<0?"+ "+(-c):"− "+c)+"). Cancel the common factor.","Limit = ("+a+" − ("+b+"))/("+a+" − ("+c+")) = **"+frac(a-b,a-c)+"**."]};}},
{id:"liminf",topic:"L3",name:"Limit at infinity of a rational function",make:function(m){
  var dt=m.R(1,3),db=m.R(1,3),top=[],bot=[];for(var i=0;i<=dt;i++)top.push(m.R(-5,5));for(i=0;i<=db;i++)bot.push(m.R(-5,5));top[dt]=nz(m,-6,6);bot[db]=nz(m,-6,6);
  var ans,show,st;
  if(dt<db){ans="0";show="0";st="The bottom has the higher degree, so the fraction → **0**.";}
  else if(dt===db){ans=String(top[dt]/bot[db]);show=frac(top[dt],bot[db]);st="Equal degrees: the limit is the ratio of the leading coefficients "+top[dt]+"/"+bot[db]+" = **"+show+"**.";}
  else {var sgn=(top[dt]/bot[db])>0;ans=sgn?"inf":"-inf";show=sgn?"∞":"−∞";st="The top has the higher degree, so the fraction grows without bound; the sign of the leading ratio "+top[dt]+"/"+bot[db]+" gives **"+show+"**.";}
  var f={label:"limit (type inf or −inf if infinite)",show:show};
  if(ans==="inf"||ans==="-inf"){f.type="text";f.ans=show;f.acc=ans==="inf"?["inf","∞","+inf","infinity","+∞"]:["-inf","−inf","−∞","-∞","-infinity","−infinity"];}else{f.type="num";f.ans=ans;f.tol=1e-6;}
  return {q:"Find lim_{x→∞} ("+poly(top)+")/("+poly(bot)+").",fields:[f],steps:["Divide top and bottom by the highest power of x in the bottom (x"+sup(db)+").",st]};}},
{id:"limtrig",topic:"L2",name:"Trig limits with sin u / u",make:function(m){
  var a=m.R(2,9),b=m.R(2,9),k=m.R(0,2);
  if(k===0)return {q:"Find lim_{x→0} sin("+a+"x)/("+b+"x).",fields:[{label:"limit",ans:String(a/b),show:frac(a,b),type:"num",tol:1e-6}],steps:["Write sin("+a+"x)/("+b+"x) = ("+a+"/"+b+") · sin("+a+"x)/("+a+"x).","sin u/u → 1 as u → 0, so the limit is **"+frac(a,b)+"**."]};
  if(k===1)return {q:"Find lim_{x→0} sin("+a+"x)/sin("+b+"x).",fields:[{label:"limit",ans:String(a/b),show:frac(a,b),type:"num",tol:1e-6}],steps:["= [sin("+a+"x)/("+a+"x)] · [("+b+"x)/sin("+b+"x)] · ("+a+"/"+b+").","Both brackets → 1: **"+frac(a,b)+"**."]};
  return {q:"Find lim_{x→0} (1 − cos("+a+"x))/x².",fields:[{label:"limit",ans:String(a*a/2),show:frac(a*a,2),type:"num",tol:1e-6}],steps:["1 − cos u ≈ u²/2 for small u (or L'Hospital twice).","(1 − cos("+a+"x))/x² ≈ ("+a+"x)²/(2x²) → **"+frac(a*a,2)+"**."]};}},
{id:"lhop",topic:"A5",name:"L'Hospital's rule",make:function(m){
  var a=nz(m,-6,6),b=m.R(2,7),k=m.R(0,2);
  if(k===0)return {q:"Find lim_{x→0} (e^{"+a+"x} − 1)/("+b+"x).",fields:[{label:"limit",ans:String(a/b),show:frac(a,b),type:"num",tol:1e-6}],steps:["0/0, so differentiate top and bottom separately: ("+a+"e^{"+a+"x})/"+b+".","At x = 0: **"+frac(a,b)+"**."]};
  if(k===1){var A=Math.abs(a);return {q:"Find lim_{x→0} ln(1 + "+A+"x)/("+b+"x).",fields:[{label:"limit",ans:String(A/b),show:frac(A,b),type:"num",tol:1e-6}],steps:["0/0: derivative ratio = ("+A+"/(1 + "+A+"x))/"+b+".","At x = 0: **"+frac(A,b)+"**."]};}
  var n=m.R(2,9);return {q:"Find lim_{x→1} (x^{"+n+"} − 1)/(x − 1).",fields:[{label:"limit",ans:String(n),type:"num",tol:1e-9}],steps:["0/0: derivative ratio = "+n+"x^{"+(n-1)+"}/1.","At x = 1: **"+n+"**."]};}},
{id:"cont",topic:"L4",name:"Make a piecewise function continuous",make:function(m){
  var c=m.pick([2,3,-2,-3,4]),mm=nz(m,-5,5);/* k c^2 = m c + k → k = mc/(c^2-1) */
  return {q:"Find k so that f(x) = kx² for x ≤ "+c+" and f(x) = "+mm+"x + k for x > "+c+" is continuous everywhere.",fields:[{label:"k",ans:String(mm*c/(c*c-1)),show:frac(mm*c,c*c-1),type:"num",tol:1e-6}],
    steps:["Both pieces are polynomials, so only x = "+c+" matters: the left value must equal the right limit.","k·"+(c*c)+" = "+mm+"·("+c+") + k → k("+(c*c)+" − 1) = "+(mm*c)+".","k = **"+frac(mm*c,c*c-1)+"**."]};}},
{id:"dexpr",topic:"D3",name:"Differentiate (type f′(x))",make:function(m){
  var a=nz(m,-4,4),b=m.R(1,5),n=m.R(2,5),k=m.R(0,6),f,d,o,show,steps;
  if(k===0){f="x^{"+n+"}e^{"+a+"x}";show="x^"+(n-1)+"·e^("+a+"x)·("+n+" + "+a+"x)";d=function(x){return Math.pow(x,n-1)*Math.exp(a*x)*(n+a*x);};o=function(x){return Math.pow(x,n)*Math.exp(a*x);};steps=["Product rule with u = x^{"+n+"}, v = e^{"+a+"x}: u′ = "+n+"x^{"+(n-1)+"}, v′ = "+a+"e^{"+a+"x}.","f′(x) = "+n+"x^{"+(n-1)+"}e^{"+a+"x} + "+a+"x^{"+n+"}e^{"+a+"x} = **x^{"+(n-1)+"}e^{"+a+"x}("+n+" + "+a+"x)**."];}
  else if(k===1){f="("+lin(a,b)+")^{"+n+"}";show=n*a+"("+lin(a,b)+")^"+(n-1);d=function(x){return n*a*Math.pow(a*x+b,n-1);};o=function(x){return Math.pow(a*x+b,n);};steps=["Chain rule: outside u^{"+n+"}, inside u = "+lin(a,b)+", u′ = "+a+".","f′(x) = "+n+"("+lin(a,b)+")^{"+(n-1)+"} · "+a+" = **"+(n*a)+"("+lin(a,b)+")^{"+(n-1)+"}**."];}
  else if(k===2){var A=Math.abs(a);f="ln("+A+"x² + "+b+")";show="2·"+A+"x/("+A+"x² + "+b+")";d=function(x){return 2*A*x/(A*x*x+b);};o=function(x){return Math.log(A*x*x+b);};steps=["(ln u)′ = u′/u with u = "+A+"x² + "+b+", u′ = "+(2*A)+"x.","f′(x) = **"+(2*A)+"x/("+A+"x² + "+b+")**."];}
  else if(k===3){f="sin("+a+"x)·x^{"+n+"}";show=a+"x^"+n+"cos("+a+"x) + "+n+"x^"+(n-1)+"sin("+a+"x)";d=function(x){return a*Math.pow(x,n)*Math.cos(a*x)+n*Math.pow(x,n-1)*Math.sin(a*x);};o=function(x){return Math.sin(a*x)*Math.pow(x,n);};steps=["Product rule; (sin("+a+"x))′ = "+a+"cos("+a+"x) by the chain rule.","f′(x) = **"+a+"x^{"+n+"}cos("+a+"x) + "+n+"x^{"+(n-1)+"}sin("+a+"x)**."];}
  else if(k===4){var c=m.R(1,4),dd=m.R(1,5);while(a*dd-b*c===0)dd++;f="("+lin(a,b)+")/("+lin(c,dd)+")";show="("+(a*dd-b*c)+")/("+lin(c,dd)+")^2";d=function(x){return (a*dd-b*c)/Math.pow(c*x+dd,2);};o=function(x){return (a*x+b)/(c*x+dd);};steps=["Quotient rule: ((top)′·bottom − top·(bottom)′)/bottom².","= ("+a+"("+lin(c,dd)+") − "+c+"("+lin(a,b)+"))/("+lin(c,dd)+")² = **"+(a*dd-b*c)+"/("+lin(c,dd)+")²**."];}
  else if(k===5){var A2=Math.abs(a);f="√("+A2+"x² + "+b+")";show=A2+"x/sqrt("+A2+"x^2 + "+b+")";d=function(x){return A2*x/Math.sqrt(A2*x*x+b);};o=function(x){return Math.sqrt(A2*x*x+b);};steps=["(√u)′ = u′/(2√u) with u = "+A2+"x² + "+b+", u′ = "+(2*A2)+"x.","f′(x) = **"+A2+"x/√("+A2+"x² + "+b+")**."];}
  else {f="e^{"+a+"x}cos("+b+"x)";show="e^("+a+"x)("+a+"cos("+b+"x) − "+b+"sin("+b+"x))";d=function(x){return Math.exp(a*x)*(a*Math.cos(b*x)-b*Math.sin(b*x));};o=function(x){return Math.exp(a*x)*Math.cos(b*x);};steps=["Product rule: (e^{"+a+"x})′ = "+a+"e^{"+a+"x}, (cos("+b+"x))′ = −"+b+"sin("+b+"x).","f′(x) = **e^{"+a+"x}("+a+"cos("+b+"x) − "+b+"sin("+b+"x))**."];}
  return {q:"Differentiate f(x) = "+f+". Type f′(x).",fields:[{label:"f′(x) =",ans:show,show:show,type:"expr",ref:d,dom:[0.2,1.8],_f:o}],steps:steps};}},
{id:"dval",topic:"D3",name:"Chain rule from a table",make:function(m){
  var g1=m.R(2,4),gp1=nz(m,-5,6),fp=nz(m,-6,6),f1=m.R(1,5),fp1=nz(m,-4,4),gpf=nz(m,-5,5);
  if(m.R(0,1))return {q:"g(1) = "+g1+", g′(1) = "+gp1+", f′("+g1+") = "+fp+". Let h(x) = f(g(x)). Find h′(1).",fields:[{label:"h′(1)",ans:String(fp*gp1),type:"num",tol:0}],steps:["h′(x) = f′(g(x))·g′(x).","h′(1) = f′(g(1))·g′(1) = f′("+g1+")·("+gp1+") = "+fp+"·("+gp1+") = **"+(fp*gp1)+"**."]};
  return {q:"f(1) = "+f1+", f′(1) = "+fp1+", g′("+f1+") = "+gpf+". Let H(x) = g(f(x)). Find H′(1).",fields:[{label:"H′(1)",ans:String(gpf*fp1),type:"num",tol:0}],steps:["H′(1) = g′(f(1))·f′(1) = g′("+f1+")·("+fp1+") = **"+(gpf*fp1)+"**."]};}},
{id:"tangent",topic:"D1",name:"Tangent line to a polynomial",make:function(m){
  var c=[m.R(-5,5),m.R(-4,4),nz(m,-3,3)];if(m.R(0,1))c.push(nz(m,-2,2));var x0=m.R(-2,2),y0=pval(c,x0),mm=pval(pder(c),x0),b=y0-mm*x0;
  return {q:"Find the tangent line to y = "+poly(c)+" at x = "+x0+". Type it as y = mx + b.",fields:[{label:"y =",ans:poly([b,mm]),show:poly([b,mm]),type:"expr",ref:function(x){return mm*x+b;},dom:[-2,2]}],
    steps:["y′ = "+poly(pder(c))+", so the slope is y′("+x0+") = **"+mm+"**.","The point: y("+x0+") = "+y0+".","y = "+y0+" + "+mm+"(x − ("+x0+")) → **y = "+poly([b,mm])+"**."]};}},
{id:"anti",topic:"I2",name:"Antiderivative (type F(x))",make:function(m){
  var a=nz(m,-4,4),b=m.R(1,5),k=m.R(0,6),f,ref,show,steps;
  if(k===0){var c=[m.R(-6,6),m.R(-5,5),nz(m,-4,4)];if(m.R(0,1))c.push(nz(m,-3,3));f=poly(c);ref=function(x){return pval(c,x);};show=pintStr(c)+" + C";steps=["Power rule term by term: ∫xⁿ dx = x^{n+1}/(n + 1).","F(x) = **"+pintStr(c)+" + C**."];}
  else if(k===1){f="e^{"+a+"x}";ref=function(x){return Math.exp(a*x);};show="e^("+a+"x)/"+a+" + C";steps=["∫e^{kx} dx = e^{kx}/k.","F(x) = **e^{"+a+"x}/"+a+" + C**."];}
  else if(k===2){f="x e^{"+a+"x}";ref=function(x){return x*Math.exp(a*x);};show="e^("+a+"x)(x/"+a+" − 1/"+(a*a)+") + C";steps=["By parts: u = x, dv = e^{"+a+"x}dx → du = dx, v = e^{"+a+"x}/"+a+".","∫ = x e^{"+a+"x}/"+a+" − ∫e^{"+a+"x}/"+a+" dx = **e^{"+a+"x}(x/"+a+" − 1/"+(a*a)+") + C**."];}
  else if(k===3){var A=Math.abs(a);f="x cos("+A+"x)";ref=function(x){return x*Math.cos(A*x);};show="x sin("+A+"x)/"+A+" + cos("+A+"x)/"+(A*A)+" + C";steps=["By parts: u = x, dv = cos("+A+"x)dx → v = sin("+A+"x)/"+A+".","∫ = x sin("+A+"x)/"+A+" − ∫sin("+A+"x)/"+A+" dx = **x sin("+A+"x)/"+A+" + cos("+A+"x)/"+(A*A)+" + C**."];}
  else if(k===4){f="x/(x² + "+b+")";ref=function(x){return x/(x*x+b);};show="(1/2)ln(x^2 + "+b+") + C";steps=["Substitute u = x² + "+b+", du = 2x dx.","∫ = ½∫du/u = **½ ln(x² + "+b+") + C**."];}
  else if(k===5){var n=m.R(2,4);f="x(x² + "+b+")^{"+n+"}";ref=function(x){return x*Math.pow(x*x+b,n);};show="(x^2 + "+b+")^"+(n+1)+"/"+(2*(n+1))+" + C";steps=["Substitute u = x² + "+b+", du = 2x dx.","∫ = ½∫u^{"+n+"} du = **(x² + "+b+")^{"+(n+1)+"}/"+(2*(n+1))+" + C**."];}
  else {var A3=Math.abs(a);f="sin("+A3+"x)";ref=function(x){return Math.sin(A3*x);};show="−cos("+A3+"x)/"+A3+" + C";steps=["∫sin(kx) dx = −cos(kx)/k.","F(x) = **−cos("+A3+"x)/"+A3+" + C**."];}
  return {q:"Find an antiderivative: ∫ "+f+" dx. Type F(x) (the + C is optional).",fields:[{label:"F(x) =",ans:show,show:show,type:"expr",ref:ref,mode:"anti",dom:[0.2,1.8]}],steps:steps};}},
{id:"defint",topic:"I4",name:"Definite integral of a polynomial",make:function(m){
  var c=[m.R(-5,5),m.R(-4,4),m.R(-3,3)];if(m.R(0,1))c.push(nz(m,-2,2));if(c.every(function(v){return !v;}))c[0]=2;var a=m.R(-2,1),b=a+m.R(1,3),Fb=pintVal(c,b),Fa=pintVal(c,a),v=Fb-Fa;
  return {q:"Evaluate ∫_{"+a+"}^{"+b+"} ("+poly(c)+") dx.",fields:[{label:"value",ans:String(v),show:fx(v,6),type:"num",tol:1e-6}],
    steps:["Antiderivative F(x) = "+pintStr(c)+".","F("+b+") − F("+a+") = "+fx(Fb,6)+" − ("+fx(Fa,6)+") = **"+fx(v,6)+"**."]};}},
{id:"riem",topic:"I5",name:"Riemann sums, trapezoid, Simpson",make:function(m){
  var c=[m.R(0,4),m.R(-2,3),m.R(1,3)],a=m.R(0,2),n=m.pick([2,4,4,6]),h=m.pick([0.5,1]),b=a+n*h,rule=m.pick(["left","right","midpoint","trapezoidal","Simpson"]);
  var xs=[],i,s=0,rows=[];for(i=0;i<=n;i++)xs.push(a+i*h);
  if(rule==="left"){for(i=0;i<n;i++){s+=pval(c,xs[i]);rows.push(["x = "+xs[i],fx(pval(c,xs[i]))]);}s*=h;}
  else if(rule==="right"){for(i=1;i<=n;i++){s+=pval(c,xs[i]);rows.push(["x = "+xs[i],fx(pval(c,xs[i]))]);}s*=h;}
  else if(rule==="midpoint"){for(i=0;i<n;i++){var mx=xs[i]+h/2;s+=pval(c,mx);rows.push(["x = "+mx,fx(pval(c,mx))]);}s*=h;}
  else if(rule==="trapezoidal"){for(i=0;i<=n;i++){var w=(i===0||i===n)?1:2;s+=w*pval(c,xs[i]);rows.push(["x = "+xs[i]+" (×"+w+")",fx(pval(c,xs[i]))]);}s*=h/2;}
  else {for(i=0;i<=n;i++){var w2=(i===0||i===n)?1:(i%2?4:2);s+=w2*pval(c,xs[i]);rows.push(["x = "+xs[i]+" (×"+w2+")",fx(pval(c,xs[i]))]);}s*=h/3;}
  var exact=pintVal(c,b)-pintVal(c,a);
  return {q:"Approximate ∫_{"+a+"}^{"+b+"} ("+poly(c)+") dx with the "+rule+(rule==="trapezoidal"||rule==="Simpson"?" rule":" sum")+" and n = "+n+".",fields:[{label:"approximation",ans:String(s),show:fx(s,6),type:"num",tol:1e-6}],
    steps:["Δx = ("+b+" − "+a+")/"+n+" = "+h+".",{table:{head:["Point","f"],rows:rows}},"Sum the values (with the weights) and multiply by "+(rule==="trapezoidal"?"Δx/2":rule==="Simpson"?"Δx/3":"Δx")+": **"+fx(s,6)+"**.","For comparison, the exact value is "+fx(exact,6)+"."+(rule==="Simpson"?" Simpson is exact for polynomials up to degree 3.":"")]};}},
{id:"taylor",topic:"D5",name:"Maclaurin series coefficients",make:function(m){
  var a=nz(m,-3,3),k=m.R(2,5),t=m.R(0,4),coef,show,f,why;
  function fact(n){var r=1;for(var i=2;i<=n;i++)r*=i;return r;}
  if(t===0){f="e^{"+a+"x}";coef=Math.pow(a,k)/fact(k);show=frac(Math.pow(a,k),fact(k));why="e^{u} = Σuⁿ/n! with u = "+a+"x: the x^{"+k+"} term is "+a+"^{"+k+"}x^{"+k+"}/"+k+"!.";}
  else if(t===1){f="1/(1 − "+a+"x)";coef=Math.pow(a,k);show=String(coef).replace("-","−");why="1/(1 − u) = Σuⁿ with u = "+a+"x: coefficient "+a+"^{"+k+"}.";}
  else if(t===2){f="ln(1 + "+Math.abs(a)+"x)";var A=Math.abs(a);coef=Math.pow(-1,k+1)*Math.pow(A,k)/k;show=frac(Math.pow(-1,k+1)*Math.pow(A,k),k);why="ln(1 + u) = u − u²/2 + u³/3 − … with u = "+A+"x: coefficient (−1)^{"+(k+1)+"}·"+A+"^{"+k+"}/"+k+".";}
  else if(t===3){var kk=k%2?k:k+1;k=kk;f="sin("+a+"x)";coef=Math.pow(-1,(k-1)/2)*Math.pow(a,k)/fact(k);show=frac(Math.pow(-1,(k-1)/2)*Math.pow(a,k),fact(k));why="sin u = u − u³/3! + u⁵/5! − … with u = "+a+"x: the x^{"+k+"} coefficient is (−1)^{"+((k-1)/2)+"}·"+a+"^{"+k+"}/"+k+"!.";}
  else {var ke=k%2?k+1:k;k=ke;f="cos("+a+"x)";coef=Math.pow(-1,k/2)*Math.pow(a,k)/fact(k);show=frac(Math.pow(-1,k/2)*Math.pow(a,k),fact(k));why="cos u = 1 − u²/2! + u⁴/4! − … with u = "+a+"x: the x^{"+k+"} coefficient is (−1)^{"+(k/2)+"}·"+a+"^{"+k+"}/"+k+"!.";}
  return {q:"What is the coefficient of x^{"+k+"} in the Maclaurin series of "+f+"?",fields:[{label:"coefficient",ans:String(coef),show:show,type:"num",tol:1e-6}],steps:[why,"Coefficient = **"+show+"**."]};}},
{id:"newton",topic:"A6",name:"Newton's method steps",make:function(m){
  var c=[m.R(-9,-1),m.R(-3,3),0,1];var x0=m.R(1,3),x1,x2,f=function(x){return pval(c,x);},d=function(x){return pval(pder(c),x);};
  x1=x0-f(x0)/d(x0);x2=x1-f(x1)/d(x1);if(!isFinite(x2)||d(x0)===0){c=[-4,2,0,1];x0=1;x1=x0-f(x0)/d(x0);x2=x1-f(x1)/d(x1);}
  return {q:"Apply Newton's method to "+poly(c)+" = 0 with x₀ = "+x0+". Find x₁ and x₂ (4 decimals).",fields:[{label:"x₁",ans:String(x1),show:fx(x1,4),type:"num",abs:0.0006},{label:"x₂",ans:String(x2),show:fx(x2,4),type:"num",abs:0.0006}],
    steps:["f′(x) = "+poly(pder(c))+"; x_{n+1} = x_n − f(x_n)/f′(x_n).","x₁ = "+x0+" − ("+fx(f(x0))+")/("+fx(d(x0))+") = **"+fx(x1,4)+"**.","x₂ = "+fx(x1,4)+" − ("+fx(f(x1),5)+")/("+fx(d(x1),4)+") = **"+fx(x2,4)+"**."]};}},
{id:"linap",topic:"D6",name:"Linear approximation",make:function(m){
  var t=m.R(0,2);
  if(t===0){var a=m.R(2,10),h=m.pick([-0.3,-0.2,-0.1,0.1,0.2,0.3,0.4]),x=a*a+h,L=a+h/(2*a);return {q:"Use a linear approximation to estimate √"+fx(x,2)+".",fields:[{label:"estimate",ans:String(L),show:fx(L,5),type:"num",abs:0.00006}],steps:["f(x) = √x at a = "+(a*a)+": f = "+a+", f′ = 1/(2√x) = 1/"+(2*a)+".","L = "+a+" + ("+fx(h,2)+")/"+(2*a)+" = **"+fx(L,5)+"** (true value "+fx(Math.sqrt(x),5)+")."]};}
  if(t===1){var b=m.pick([2,3,4,5]),h2=m.pick([-0.2,-0.1,0.1,0.2,0.3]),x2=b*b*b+h2,L2=b+h2/(3*b*b);return {q:"Use a linear approximation to estimate ∛"+fx(x2,2)+".",fields:[{label:"estimate",ans:String(L2),show:fx(L2,5),type:"num",abs:0.00006}],steps:["f(x) = ∛x at a = "+(b*b*b)+": f = "+b+", f′ = 1/(3x^{2/3}) = 1/"+(3*b*b)+".","L = "+b+" + ("+fx(h2,2)+")/"+(3*b*b)+" = **"+fx(L2,5)+"**."]};}
  var n=m.R(3,8),e=m.pick([0.01,0.02,0.03,0.05,-0.02,-0.01]),L3=1+n*e;return {q:"Use a linear approximation to estimate ("+fx(1+e,2)+")^{"+n+"}.",fields:[{label:"estimate",ans:String(L3),show:fx(L3,4),type:"num",abs:0.00006}],steps:["(1 + u)ⁿ ≈ 1 + nu near u = 0.","1 + "+n+"·("+fx(e,2)+") = **"+fx(L3,4)+"** (true "+fx(Math.pow(1+e,n),5)+")."]};}},
{id:"extrema",topic:"A2",name:"Absolute extrema on a closed interval",make:function(m){
  var p=m.R(-2,1),q=p+m.R(1,3);/* f' = 3(x-p)(x-q) → f = x^3 - 3(p+q)/2 x^2 + 3pq x + c */
  var c0=m.R(-5,5),A=-1.5*(p+q),B=3*p*q,f=function(x){return x*x*x+A*x*x+B*x+c0;};
  var a=p-m.R(1,2),b=q+m.R(0,2),cands=[a,b,p,q],vals=cands.map(f),mx=Math.max.apply(null,vals),mn=Math.min.apply(null,vals);
  var shown=A%1===0?poly([c0,B,A,1]):"x³ "+(A<0?"− ":"+ ")+Math.abs(A)+"x² "+(B<0?"− ":"+ ")+Math.abs(B)+"x "+(c0<0?"− ":"+ ")+Math.abs(c0);
  return {q:"Find the absolute maximum and minimum values of f(x) = "+shown+" on ["+a+", "+b+"].",fields:[{label:"maximum value",ans:String(mx),show:fx(mx,4),type:"num",tol:1e-6},{label:"minimum value",ans:String(mn),show:fx(mn,4),type:"num",tol:1e-6}],
    steps:["f′(x) = 3x² "+(2*A<0?"− ":"+ ")+Math.abs(2*A)+"x "+(B<0?"− ":"+ ")+Math.abs(B)+" = 3(x − ("+p+"))(x − ("+q+")): critical numbers "+p+" and "+q+".",{table:{head:["x","f(x)"],rows:cands.map(function(x,i){return [String(x)+(i<2?" (endpoint)":" (critical)"),fx(vals[i],4)];})}},"Largest **"+fx(mx,4)+"**, smallest **"+fx(mn,4)+"**."]};}},
{id:"area",topic:"G1",name:"Area between a parabola and a line",make:function(m){
  var p=m.R(-3,1),q=p+m.R(1,4);/* x^2 = (p+q)x - pq */
  var mm=p+q,c=-p*q,A=Math.pow(q-p,3)/6;
  return {q:"Find the area of the region between y = x² and y = "+poly([c,mm])+".",fields:[{label:"area",ans:String(A),show:frac(Math.pow(q-p,3),6),type:"num",tol:1e-6}],
    steps:["Intersections: x² = "+poly([c,mm])+" ⇔ x² "+(mm?(mm>0?"− ":"+ ")+(Math.abs(mm)===1?"":Math.abs(mm))+"x ":"")+(c?(c>0?"− ":"+ ")+Math.abs(c):"")+" = 0 ⇔ (x − ("+p+"))(x − ("+q+")) = 0: x = "+p+" and x = "+q+".","The line is on top between them: A = ∫_{"+p+"}^{"+q+"} ("+poly([c,mm])+" − x²) dx.","For a parabola and a line this always equals (q − p)³/6 = "+(q-p)+"³/6 = **"+frac(Math.pow(q-p,3),6)+"**."]};}},
{id:"volume",topic:"G2",name:"Volume of revolution (disk)",make:function(m){
  var k=m.R(1,3),n=m.pick([1,2,0.5]),b=m.R(1,3);var expo=2*n+1,V=Math.PI*k*k*Math.pow(b,expo)/expo;var f=n===0.5?(k===1?"":k)+"√x":(k===1?"":k)+"x"+sup(n);
  return {q:"The region under y = "+f+" for 0 ≤ x ≤ "+b+" is rotated about the x-axis. Find the volume (you may type pi).",fields:[{label:"volume",ans:String(V),show:fx(V/Math.PI,5)+"π ≈ "+fx(V,4),type:"num",tol:1e-5}],
    steps:["Disk method: V = ∫₀^{"+b+"} π[f(x)]² dx = π∫₀^{"+b+"} "+(k*k===1?"":k*k)+"x"+sup(2*n)+" dx.","= π·"+(k*k)+"·"+b+"^{"+expo+"}/"+expo+" = **"+fx(V/Math.PI,5)+"π ≈ "+fx(V,4)+"**."]};}},
{id:"geo",topic:"Q3",name:"Geometric series",make:function(m){
  var a=nz(m,-6,9),num=nz(m,-4,4),den=m.R(2,5),r=num/den;if(m.R(0,4)===0){num=den+m.R(0,2);r=num/den;}
  var conv=Math.abs(r)<1,f={label:"sum (or type diverges)"};
  if(conv){f.type="num";f.ans=String(a/(1-r));f.show=frac(a*den,den-num);f.tol=1e-6;}else{f.type="text";f.ans="diverges";f.acc=["diverges","divergent","diverge","d","inf","∞"];}
  return {q:"Find Σ_{n=0}^{∞} "+a+"·("+frac(num,den)+")ⁿ, or say it diverges.",fields:[f],steps:["Geometric series with first term "+a+" and ratio r = "+frac(num,den)+".",conv?"|r| < 1, so the sum is a/(1 − r) = "+a+"/(1 − ("+frac(num,den)+")) = **"+frac(a*den,den-num)+"**.":"|r| ≥ 1, so the series **diverges**."]};}},
{id:"radius",topic:"Q5",name:"Radius of convergence",make:function(m){
  var k=m.R(2,6),c=m.R(-3,3),p=m.pick([0,1,2]);var term="(x "+(c<0?"+ "+(-c):"− "+c)+")ⁿ/("+(p?"n"+sup(p)+"·":"")+k+"ⁿ)";var conv=p===2;
  return {q:"Find the radius of convergence R of Σ_{n=1}^{∞} "+term+". Does the series converge at x = "+(c+k)+"?",fields:[{label:"R",ans:String(k),type:"num",tol:0},{label:"converges at x = "+(c+k)+"? (yes/no)",ans:conv?"yes":"no",type:"text",acc:conv?["yes","y"]:["no","n"]}],
    steps:["Ratio test: |a_{n+1}/a_n| = |x − "+c+"|/"+k+(p?" · (n/(n + 1))"+sup(p):"")+" → |x − "+c+"|/"+k+".","Converges when |x − "+c+"| < "+k+": **R = "+k+"**.","At x = "+(c+k)+" the terms are "+(p?"1/n"+sup(p):"1")+": "+(p===2?"a convergent p-series (p = 2), so **yes**.":p===1?"the harmonic series, which diverges: **no**.":"terms do not → 0: **no**.")]};}},
{id:"improper",topic:"I6",name:"Improper integrals",make:function(m){
  var p=m.pick([2,3,0.5,1,1.5,4,0.25]),inf=m.R(0,1);var conv=inf?p>1:p<1,val=inf?1/(p-1):1/(1-p);
  var f={label:"value (or type diverges)"};if(conv){f.type="num";f.ans=String(val);f.show=fx(val,4);f.tol=1e-6;}else{f.type="text";f.ans="diverges";f.acc=["diverges","divergent","diverge","d","inf","∞"];}
  var ps=p===0.5?"1/2":p===1.5?"3/2":p===0.25?"1/4":String(p);
  return {q:"Evaluate "+(inf?"∫₁^∞":"∫₀¹")+" dx/x^{"+ps+"}, or say it diverges.",fields:[f],
    steps:[inf?"Type I: lim_{t→∞} ∫₁^{t} x^{−"+ps+"} dx.":"Type II (blows up at 0): lim_{t→0⁺} ∫_{t}^{1} x^{−"+ps+"} dx.",p===1?"The antiderivative is ln x, and ln t → "+(inf?"∞":"−∞")+": **diverges**.":"Antiderivative x^{1−p}/(1 − p) = x^{"+fx(1-p,2)+"}/"+fx(1-p,2)+".",p===1?"Rule: ∫ dx/x diverges at both ends.":(conv?"The limit is finite: **"+fx(val,4)+"**.":"The limit is infinite: **diverges**."),inf?"Rule: ∫₁^∞ dx/x^{p} converges iff p > 1.":"Rule: ∫₀¹ dx/x^{p} converges iff p < 1."]};}},
{id:"avg",topic:"G3",name:"Average value of a function",make:function(m){
  var c=[m.R(-4,4),m.R(-3,3),nz(m,-3,3)],a=m.R(-2,1),b=a+m.R(1,4),v=(pintVal(c,b)-pintVal(c,a))/(b-a);
  return {q:"Find the average value of f(x) = "+poly(c)+" on ["+a+", "+b+"].",fields:[{label:"average",ans:String(v),show:fx(v,5),type:"num",tol:1e-6}],
    steps:["f_avg = (1/(b − a))∫_a^b f dx.","∫ = "+fx(pintVal(c,b)-pintVal(c,a),5)+"; divide by "+(b-a)+": **"+fx(v,5)+"**."]};}},
{id:"rates",topic:"A1",name:"Related rates",make:function(m){
  var t=m.R(0,2);
  if(t===0){var r=m.R(2,12),dr=m.pick([0.5,1,2,3]),dv=4*Math.PI*r*r*dr;return {q:"The radius of a sphere grows at "+dr+" cm/s. How fast does its volume grow when r = "+r+" cm? (You may type pi.)",fields:[{label:"dV/dt (cm³/s)",ans:String(dv),show:fx(dv/Math.PI,4)+"π ≈ "+fx(dv,3),type:"num",tol:1e-5}],steps:["V = (4/3)πr³ → dV/dt = 4πr²·dr/dt.","= 4π·"+(r*r)+"·"+dr+" = **"+fx(dv/Math.PI,4)+"π ≈ "+fx(dv,3)+" cm³/s**."]};}
  if(t===1){var L=m.pick([5,10,13,17,25]),tri={5:[3,4],10:[6,8],13:[5,12],17:[8,15],25:[7,24]}[L],x=tri[0],y=tri[1],dx=m.pick([0.5,1,2]),dy=-x*dx/y;return {q:"A "+L+" m ladder leans on a wall. Its foot slides away at "+dx+" m/s. How fast does the top move when the foot is "+x+" m from the wall? (negative = down)",fields:[{label:"dy/dt (m/s)",ans:String(dy),show:fx(dy,4),type:"num",tol:1e-5}],steps:["x² + y² = "+(L*L)+"; when x = "+x+", y = "+y+".","2x x′ + 2y y′ = 0 → y′ = −x x′/y = −"+x+"·"+dx+"/"+y+" = **"+fx(dy,4)+" m/s**."]};}
  var r2=m.R(2,10),dr2=m.pick([0.5,1,1.5,2]),da=2*Math.PI*r2*dr2;return {q:"A circular ripple's radius grows at "+dr2+" m/s. How fast does the area grow when r = "+r2+" m? (You may type pi.)",fields:[{label:"dA/dt (m²/s)",ans:String(da),show:fx(da/Math.PI,4)+"π ≈ "+fx(da,3),type:"num",tol:1e-5}],steps:["A = πr² → dA/dt = 2πr·dr/dt = 2π·"+r2+"·"+dr2+" = **"+fx(da/Math.PI,4)+"π ≈ "+fx(da,3)+" m²/s**."]};}},
{id:"recur",topic:"Q2",name:"Limit of a recursive sequence",make:function(m){
  if(m.R(0,1)){var c=m.pick([2,3,5,6,7,10,12]),L=Math.sqrt(c);return {q:"a₁ = 1, a_{n+1} = (a_n + "+c+"/a_n)/2. Assuming it converges, find its limit.",fields:[{label:"limit",ans:String(L),show:"√"+c+" ≈ "+fx(L,5),type:"num",tol:1e-6}],steps:["Let L = lim a_n; take limits on both sides: L = (L + "+c+"/L)/2.","2L² = L² + "+c+" → L² = "+c+"; the terms are positive: **L = √"+c+" ≈ "+fx(L,5)+"**."]};}
  var c2=m.pick([2,6,12,20,1,3]),L2=(1+Math.sqrt(1+4*c2))/2;return {q:"a₁ = 1, a_{n+1} = √("+c2+" + a_n). Assuming it converges, find its limit.",fields:[{label:"limit",ans:String(L2),show:fx(L2,5),type:"num",tol:1e-6}],steps:["L = √("+c2+" + L) → L² − L − "+c2+" = 0.","L = (1 + √(1 + "+(4*c2)+"))/2 (the positive root) = **"+fx(L2,5)+"**."]};}}
];
/* tidy display: 1x → x, e^{1x} → e^{x}, "+ −3" → "− 3" */
function clean(t){return typeof t!=="string"?t:t.replace(/(^|[^0-9.])1(x|e\^)/g,"$1$2").replace(/(^|[^0-9.])−1(x|e\^)/g,"$1−$2").replace(/\+ ?[−-] ?/g,"− ").replace(/− −/g,"+ ").replace(/\(− /g,"(−");}
function deep(v){if(typeof v==="string")return clean(v);if(Array.isArray(v))return v.map(deep);if(v&&typeof v==="object"&&!(v instanceof Function)){var o={};for(var k in v){o[k]=(k==="ref"||k==="_f"||k==="ans"||k==="acc"||k==="type")?v[k]:deep(v[k]);}return o;}return v;}
G.forEach(function(g){var mk=g.make;g.make=function(m){var x=mk(m);x.q=clean(x.q);x.steps=deep(x.steps);x.fields=x.fields.map(function(f){var o=deep(f);return o;});return x;};});
window.DRILL_GENS=(window.DRILL_GENS||[]).concat(G);
})();
