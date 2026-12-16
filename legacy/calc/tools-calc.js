/* Calculus tools: an interactive grapher (function, derivative, tangent, Riemann sums, Newton)
   and a limit table. Built lazily by app.js through SUBJECT.tools. */
(function(){
"use strict";
function G(){return window.GUIDE;}
function esc(s){return G().esc(s);}
function card(id,title,what){var c=G().el("section","card tool");c.id=id;c.innerHTML="<div class=\"card-head\"><span class=\"badge\">Tool</span><h3>"+title+"</h3></div><div class=\"nut\"><p><span class=\"lab\">What it does.</span> "+what+"</p></div>";return c;}
function fx(x,d){if(!isFinite(x))return x>0?"∞":x<0?"−∞":"undefined";return String(+x.toFixed(d===undefined?6:d)).replace("-","−");}

window.toolGraph=function(){
  var c=card("tool-graph","Function grapher","Type any function of x. See its graph with f′ (dashed), the tangent line at a point you drag, a Riemann, trapezoid or Simpson approximation of ∫f with the exact value next to it, and Newton's method from a starting point. Use it to check your sketches and your answers.");
  c.insertAdjacentHTML("beforeend",
    "<div class=\"gt-grid\"><label>f(x) =<input type=\"text\" id=\"gtF\" value=\"x^3 - 3x + 1\" spellcheck=\"false\" autocomplete=\"off\"></label>"+
    "<label>x from<input type=\"text\" id=\"gtX0\" value=\"-3\"></label><label>to<input type=\"text\" id=\"gtX1\" value=\"3\"></label>"+
    "<label>y from<input type=\"text\" id=\"gtY0\" value=\"auto\"></label><label>to<input type=\"text\" id=\"gtY1\" value=\"auto\"></label></div>"+
    "<p class=\"gt-help\">Write 3x^2, sin(2x), e^(-x), ln(x), sqrt(x), abs(x), arctan(x), pi. Use brackets: 1/(2x), not 1/2x.</p>"+
    "<div class=\"gt-opts\"><label class=\"gt-chk\"><input type=\"checkbox\" id=\"gtD\" checked> show f′</label><label class=\"gt-chk\"><input type=\"checkbox\" id=\"gtT\" checked> tangent at x =</label><input type=\"range\" id=\"gtA\" min=\"0\" max=\"1000\" value=\"650\" aria-label=\"Tangent point\"><span id=\"gtAv\" class=\"m\"></span></div>"+
    "<div class=\"gt-opts\"><label>Area: <select id=\"gtR\"><option value=\"\">off</option><option value=\"shade\">exact (shaded)</option><option value=\"left\">left sum</option><option value=\"right\">right sum</option><option value=\"mid\">midpoint</option><option value=\"trap\">trapezoidal</option><option value=\"simp\">Simpson</option></select></label><label>a<input type=\"text\" id=\"gtRa\" value=\"0\" class=\"gt-s\"></label><label>b<input type=\"text\" id=\"gtRb\" value=\"2\" class=\"gt-s\"></label><label>n<input type=\"range\" id=\"gtRn\" min=\"2\" max=\"40\" step=\"2\" value=\"6\"><span id=\"gtRnv\" class=\"m\">6</span></label></div>"+
    "<div class=\"gt-opts\"><label>Newton from x₀ =<input type=\"text\" id=\"gtN\" value=\"\" placeholder=\"e.g. 2\" class=\"gt-s\"></label></div>"+
    "<div id=\"gtOut\" aria-live=\"polite\"></div>");
  var $=function(id){return c.querySelector("#"+id);};
  function num(id,def){var v=$(id).value.trim();if(v===""||v==="auto")return def;try{return MATHX.num(v);}catch(e){return def;}}
  function run(){
    var out=$("gtOut"),f;
    try{f=MATHX.compile($("gtF").value);f(0.5);}catch(e){out.innerHTML="<p class=\"err\">"+esc(e.message)+"</p>";return;}
    var x0=num("gtX0",-3),x1=num("gtX1",3);if(!(x1>x0)){out.innerHTML="<p class=\"err\">The x range needs “from” smaller than “to”.</p>";return;}
    var ys=[];for(var i=0;i<=200;i++){var y=f(x0+(x1-x0)*i/200);if(isFinite(y))ys.push(y);}
    ys.sort(function(a,b){return a-b;});var lo=ys.length?ys[Math.floor(ys.length*0.03)]:-1,hi=ys.length?ys[Math.ceil(ys.length*0.97)-1]:1;if(hi-lo<1e-9){lo-=1;hi+=1;}var padY=(hi-lo)*0.12;
    var y0=num("gtY0",lo-padY),y1=num("gtY1",hi+padY);if(!(y1>y0)){y0=lo-1;y1=hi+1;}
    var a=x0+(x1-x0)*(+$("gtA").value)/1000;$("gtAv").textContent=fx(a,3);
    var src=$("gtF").value,d={f:[{e:src,c:0}],x:[x0,x1],y:[y0,y1],w:560,h:340,pts:[]};
    if($("gtD").checked){d.f.push({fn:function(x){return MATHX.deriv(f,x);},c:1,dash:1});}
    var info=[];
    if($("gtT").checked){var m=MATHX.deriv(f,a),fa=f(a);d.tangent=[{x:a}];d.pts.push([a,fa]);info.push("Tangent at x = "+fx(a,3)+": slope f′ = "+fx(m,5)+", line y = "+fx(fa,4)+(m<0?" − ":" + ")+fx(Math.abs(m),4)+"(x "+(a<0?"+ "+fx(-a,3):"− "+fx(a,3))+").");}
    var mode=$("gtR").value,ra=num("gtRa",0),rb=num("gtRb",1),n=+$("gtRn").value;$("gtRnv").textContent=n;
    if(mode&&rb>ra){var ex=MATHX.integrate(f,ra,rb),dx=(rb-ra)/n,s=0,k;
      if(mode==="shade"){d.shade=[{a:ra,b:rb}];info.push("∫ from "+fx(ra,3)+" to "+fx(rb,3)+" of f(x) dx ≈ <b>"+fx(ex,6)+"</b> (net area).");}
      else{
        if(mode==="left"||mode==="right"||mode==="mid"){for(k=0;k<n;k++){var xs=ra+k*dx+(mode==="left"?0:mode==="right"?dx:dx/2);s+=f(xs);}s*=dx;d.riemann={a:ra,b:rb,n:n,rule:mode==="mid"?"mid":mode};}
        else if(mode==="trap"){s=(f(ra)+f(rb))/2;for(k=1;k<n;k++)s+=f(ra+k*dx);s*=dx;d.riemann={a:ra,b:rb,n:n,rule:"trap"};}
        else{s=f(ra)+f(rb);for(k=1;k<n;k++)s+=(k%2?4:2)*f(ra+k*dx);s*=dx/3;d.shade=[{a:ra,b:rb}];}
        info.push({left:"Left sum",right:"Right sum",mid:"Midpoint sum",trap:"Trapezoidal rule",simp:"Simpson's rule"}[mode]+" with n = "+n+": <b>"+fx(s,6)+"</b>. Exact ≈ "+fx(ex,6)+", error "+fx(s-ex,6)+".");}}
    var nv=$("gtN").value.trim();
    if(nv){var xn;try{xn=MATHX.num(nv);}catch(e){xn=NaN;}
      if(isFinite(xn)){var rows=[];for(k=0;k<7;k++){var fv=f(xn),dv=MATHX.deriv(f,xn);rows.push("<tr><td>"+k+"</td><td class=\"m\">"+fx(xn,8)+"</td><td class=\"m\">"+fx(fv,8)+"</td></tr>");if(!isFinite(fv)||Math.abs(dv)<1e-12){rows.push("<tr><td colspan=\"3\">f′ is 0 or undefined here: Newton's method stops.</td></tr>");break;}xn=xn-fv/dv;}
        info.push("<div class=\"tablewrap\"><table><thead><tr><th>n</th><th>x_n</th><th>f(x_n)</th></tr></thead><tbody>"+rows.join("")+"</tbody></table></div>");}}
    var html=MATHX.graph(d);
    out.innerHTML=html+info.map(function(t){return t.charAt(0)==="<"?t:"<p>"+t+"</p>";}).join("");
  }
  c.querySelectorAll("input,select").forEach(function(i){i.addEventListener(i.type==="range"||i.type==="checkbox"||i.tagName==="SELECT"?"input":"change",run);if(i.type==="text")i.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();run();}});});
  c.querySelectorAll("select,input[type=checkbox]").forEach(function(i){i.addEventListener("change",run);});
  setTimeout(run,0);
  return c;
};

window.toolLimit=function(){
  var c=card("tool-limit","Limit table","Type f(x) and the point a. You get f(x) for x approaching a from the left and from the right, like the tables in the lecture. A table suggests a limit; algebra or L'Hospital proves it.");
  c.insertAdjacentHTML("beforeend","<div class=\"gt-grid\"><label>f(x) =<input type=\"text\" id=\"ltF\" value=\"(x-1)/(x^2-1)\" spellcheck=\"false\" autocomplete=\"off\"></label><label>a =<input type=\"text\" id=\"ltA\" value=\"1\"></label></div><div class=\"row\"><button type=\"button\" class=\"btn\" id=\"ltGo\">Make the table</button></div><div id=\"ltOut\" aria-live=\"polite\"></div>");
  function run(){var out=c.querySelector("#ltOut"),f,a;
    try{f=MATHX.compile(c.querySelector("#ltF").value);a=MATHX.num(c.querySelector("#ltA").value);}catch(e){out.innerHTML="<p class=\"err\">"+esc(e.message)+"</p>";return;}
    var hs=[0.1,0.01,0.001,0.0001,0.00001],rows=hs.map(function(h){return "<tr><td class=\"m\">"+fx(a-h,6)+"</td><td class=\"m\">"+fx(f(a-h),7)+"</td><td class=\"m\">"+fx(a+h,6)+"</td><td class=\"m\">"+fx(f(a+h),7)+"</td></tr>";}).join("");
    var L=f(a-1e-6),R=f(a+1e-6),same=isFinite(L)&&isFinite(R)&&Math.abs(L-R)<1e-3*Math.max(1,Math.abs(L));
    out.innerHTML="<div class=\"tablewrap\"><table><thead><tr><th>x → a⁻</th><th>f(x)</th><th>x → a⁺</th><th>f(x)</th></tr></thead><tbody>"+rows+"</tbody></table></div><p>"+(same?"Both sides approach about <b>"+fx((L+R)/2,5)+"</b>.":"The two sides do not agree (or blow up): the two-sided limit probably does not exist; look at the one-sided limits.")+" f(a) itself is "+fx(f(a),6)+".</p>";}
  c.querySelector("#ltGo").addEventListener("click",run);c.querySelectorAll("input").forEach(function(i){i.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();run();}});});
  setTimeout(run,0);return c;
};
})();
