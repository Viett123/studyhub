/* Calculators for number theory and linear algebra. Built lazily by app.js through SUBJECT.tools.
   Exact arithmetic only (BigInt and fractions), so results can be used to check hand work. */
(function(){
"use strict";
function G(){return window.GUIDE;}
function esc(s){return G().esc(s);}
function card(id,title,what){var c=G().el("section","card tool");c.id=id;c.innerHTML="<div class=\"card-head\"><span class=\"badge\">Tool</span><h3>"+title+"</h3></div><div class=\"nut\"><p><span class=\"lab\">What it does.</span> "+what+"</p></div>";return c;}
function onEnter(c,fn){c.querySelectorAll("input").forEach(function(i){i.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();fn();}});});}
function big(s,name){s=String(s).trim().replace(/[−–]/g,"-");if(!/^-?\d+$/.test(s))throw new Error(name+" must be a whole number, for example 35.");return BigInt(s);}
function mod(a,n){var r=a%n;return r<0n?r+n:r;}
function babs(a){return a<0n?-a:a;}

/* ---------- number theory ---------- */
function euclidRows(a,b){var rows=[];while(b!==0n){rows.push([a,b,a/b,a%b]);var t=a%b;a=b;b=t;}return {rows:rows,g:a};}
function egcd(a,b){var r0=a,r1=b,s0=1n,s1=0n,t0=0n,t1=1n,rows=[];while(r1!==0n){var q=r0/r1;rows.push([r0,r1,q,r0-q*r1,s1,t1]);var r2=r0-q*r1,s2=s0-q*s1,t2=t0-q*t1;r0=r1;r1=r2;s0=s1;s1=s2;t0=t1;t1=t2;}return {g:r0,s:s0,t:t0,rows:rows};}
function phi(n){var r=n,m=n,fs=[];for(var p=2n;p*p<=m;p++){if(m%p===0n){fs.push(p);while(m%p===0n)m/=p;r=r/p*(p-1n);}}if(m>1n){fs.push(m);r=r/m*(m-1n);}return {v:r,f:fs};}
function powSteps(a,e,n){var bits=e.toString(2),rows=[],r=1n,base=mod(a,n);for(var i=0;i<bits.length;i++){r=r*r%n;var sq=r;if(bits[i]==="1")r=r*base%n;rows.push([bits[i],sq,r]);}return {r:r,rows:rows,bits:bits};}

window.toolMod=function(){
  var c=card("tool-mod","Modular arithmetic and RSA checker","Type a, b and a modulus n. You get gcd(a, b) with the Euclid table, Bézout coefficients, a mod n, the inverse of a mod n, φ(n), and aᵇ mod n by square-and-multiply. Use it to check your hand work: the exam has no calculator.");
  c.insertAdjacentHTML("beforeend","<div class=\"row\"><label for=\"mdA\">a</label><input type=\"text\" id=\"mdA\" value=\"87\" style=\"width:110px\" inputmode=\"numeric\"><label for=\"mdB\">b</label><input type=\"text\" id=\"mdB\" value=\"7\" style=\"width:110px\" inputmode=\"numeric\"><label for=\"mdN\">n</label><input type=\"text\" id=\"mdN\" value=\"91\" style=\"width:110px\" inputmode=\"numeric\"><button class=\"btn\" type=\"button\" id=\"mdGo\">Compute</button></div><div class=\"out\" id=\"mdOut\"></div>");
  function run(){
    var out=c.querySelector("#mdOut");
    try{
      var a=big(c.querySelector("#mdA").value,"a"),b=big(c.querySelector("#mdB").value,"b"),n=big(c.querySelector("#mdN").value,"n");
      if(n<2n)throw new Error("n must be at least 2.");
      if(babs(a)>10n**30n||babs(b)>10n**30n||n>10n**30n)throw new Error("Keep the numbers below 10³⁰.");
      var A=babs(a),B=babs(b),h="";
      if(A===0n&&B===0n)h+="<p>gcd(0, 0) is not defined.</p>";
      else{
        var E=egcd(A,B);
        h+="<h4>gcd("+A+", "+B+") by the Euclidean algorithm</h4><div class=\"tablewrap\"><table class=\"mat\"><thead><tr><th>a</th><th>b</th><th>q = a div b</th><th>r = a mod b</th></tr></thead><tbody>"+E.rows.map(function(r){return "<tr><td>"+r[0]+"</td><td>"+r[1]+"</td><td>"+r[2]+"</td><td>"+r[3]+"</td></tr>";}).join("")+"</tbody></table></div>";
        h+="<p><b>gcd = "+E.g+"</b>. Bézout: "+E.g+" = ("+String(E.s).replace("-","−")+")·"+A+" + ("+String(E.t).replace("-","−")+")·"+B+".</p>";
      }
      var am=mod(a,n),G2=egcd(am,n).g;
      h+="<div class=\"tablewrap\"><table><tbody><tr><th>a mod n</th><td class=\"m\">"+a+" mod "+n+" = "+am+"</td></tr>";
      if(G2===1n){var inv=mod(egcd(am,n).s,n);h+="<tr><th>a⁻¹ mod n</th><td class=\"m\">"+inv+" (check: "+am+" · "+inv+" = "+(am*inv)+" ≡ 1)</td></tr>";}
      else h+="<tr><th>a⁻¹ mod n</th><td class=\"m\">none, because gcd("+am+", "+n+") = "+G2+" ≠ 1</td></tr>";
      if(n<=10n**14n){var P=phi(n);h+="<tr><th>φ(n)</th><td class=\"m\">"+P.v+"  (prime factors of "+n+": "+P.f.join(", ")+")</td></tr>";}
      h+="</tbody></table></div>";
      if(b>=0n){
        var W=powSteps(a,b,n);
        h+="<h4>"+a+"<sup>"+b+"</sup> mod "+n+" by square-and-multiply</h4><p>b in binary: <span class=\"m\">"+W.bits+"</span>. For each bit: square, and if the bit is 1 also multiply by a.</p><div class=\"tablewrap\"><table class=\"mat\"><thead><tr><th>bit</th><th>after squaring</th><th>after multiplying</th></tr></thead><tbody>"+W.rows.map(function(r){return "<tr><td>"+r[0]+"</td><td>"+r[1]+"</td><td>"+(r[0]==="1"?r[2]:"—")+"</td></tr>";}).join("")+"</tbody></table></div><p><b>"+a+"<sup>"+b+"</sup> ≡ "+W.r+" (mod "+n+")</b>.</p>";
      }
      out.innerHTML=h;
    }catch(e){out.innerHTML="<div class=\"err\">"+esc(e.message)+"</div>";}
  }
  c.querySelector("#mdGo").addEventListener("click",run);onEnter(c,run);setTimeout(run,0);return c;
};

/* ---------- exact fractions ---------- */
function gcdB(a,b){a=babs(a);b=babs(b);while(b){var t=a%b;a=b;b=t;}return a;}
function F(n,d){d=d===undefined?1n:d;if(d===0n)throw new Error("Division by zero.");if(d<0n){n=-n;d=-d;}var g=gcdB(n,d)||1n;return {n:n/g,d:d/g};}
function add(a,b){return F(a.n*b.d+b.n*a.d,a.d*b.d);}
function sub(a,b){return F(a.n*b.d-b.n*a.d,a.d*b.d);}
function mul(a,b){return F(a.n*b.n,a.d*b.d);}
function div(a,b){return F(a.n*b.d,a.d*b.n);}
function isZ(a){return a.n===0n;}
function fs(a){return a.d===1n?a.n.toString().replace("-","−"):(a.n.toString().replace("-","−")+"/"+a.d);}
function parseFrac(t){t=t.replace(/[−–]/g,"-");var m=/^(-?\d+)(?:\/(\d+))?$/.exec(t)||/^(-?\d*)\.(\d+)$/.exec(t);if(!m)throw new Error("I could not read the entry \""+t+"\". Use whole numbers, fractions like -3/4, or decimals like 0.5.");if(t.indexOf(".")>=0){var ip=m[1]===""||m[1]==="-"?m[1]+"0":m[1],dp=m[2],den=10n**BigInt(dp.length),neg=ip[0]==="-";var v=BigInt(ip.replace("-",""))*den+BigInt(dp);return F(neg?-v:v,den);}return F(BigInt(m[1]),m[2]?BigInt(m[2]):1n);}
function parseMatrix(s){var rows=s.trim().split(/\n|;/).map(function(r){return r.trim();}).filter(Boolean).map(function(r){return r.split(/[\s,]+/).filter(Boolean).map(parseFrac);});if(!rows.length)throw new Error("Type a matrix: one row per line, entries separated by spaces.");var w=rows[0].length;rows.forEach(function(r,i){if(r.length!==w)throw new Error("Row "+(i+1)+" has "+r.length+" entries but row 1 has "+w+".");});if(rows.length>6||w>7)throw new Error("Keep it to at most 6 rows and 7 columns.");return rows;}
function copy(M){return M.map(function(r){return r.slice();});}
function matHTML(M,aug){return "<div class=\"tablewrap\"><table class=\"mat\"><tbody>"+M.map(function(r){return "<tr>"+r.map(function(x,j){return "<td"+(aug&&j===r.length-aug?" style=\"border-left:2px solid var(--rule2)\"":"")+">"+fs(x)+"</td>";}).join("")+"</tr>";}).join("")+"</tbody></table></div>";}
function rref(M0,limitCols){var M=copy(M0),m=M.length,n=M[0].length,lc=limitCols||n,steps=[],piv=[],r=0;
  for(var c=0;c<lc&&r<m;c++){var p=-1;for(var i=r;i<m;i++)if(!isZ(M[i][c])){p=i;break;}if(p<0)continue;
    if(p!==r){var t=M[p];M[p]=M[r];M[r]=t;steps.push("R"+(r+1)+" ↔ R"+(p+1));}
    var pv=M[r][c];if(!(pv.n===1n&&pv.d===1n)){M[r]=M[r].map(function(x){return div(x,pv);});steps.push("R"+(r+1)+" ← R"+(r+1)+" · "+fs(div(F(1n),pv)));}
    for(var k=0;k<m;k++){if(k===r||isZ(M[k][c]))continue;var f=M[k][c];M[k]=M[k].map(function(x,j){return sub(x,mul(f,M[r][j]));});steps.push("R"+(k+1)+" ← R"+(k+1)+(f.n<0n?" + ":" − ")+(babs(f.n)===1n&&f.d===1n?"":fs(F(babs(f.n),f.d))+"·")+"R"+(r+1));}
    piv.push(c);r++;}
  return {M:M,piv:piv,steps:steps};}
function det(M){var A=copy(M),n=A.length,d=F(1n);for(var c=0;c<n;c++){var p=-1;for(var i=c;i<n;i++)if(!isZ(A[i][c])){p=i;break;}if(p<0)return F(0n);if(p!==c){var t=A[p];A[p]=A[c];A[c]=t;d=F(-d.n,d.d);}d=mul(d,A[c][c]);for(var k=c+1;k<n;k++){var f=div(A[k][c],A[c][c]);A[k]=A[k].map(function(x,j){return sub(x,mul(f,A[c][j]));});}}return d;}

window.toolMatrix=function(){
  var c=card("tool-mat","Matrix checker","Type a matrix, one row per line, entries separated by spaces (fractions like 3/4 are fine). You get the row operations to reduced echelon form, the rank, a null-space basis and, for a square matrix, the determinant and the inverse. Tick \"augmented\" to treat the last column as b and solve Ax = b.");
  c.insertAdjacentHTML("beforeend","<div class=\"row\"><label for=\"mxA\" class=\"sr\">Matrix</label><textarea id=\"mxA\" rows=\"4\" spellcheck=\"false\" style=\"flex:2;font-family:var(--mono);min-height:96px\">2 1 2\n0 3 -1\n4 1 1</textarea></div><div class=\"row\"><label><input type=\"checkbox\" id=\"mxAug\"> augmented (last column is b)</label><button class=\"btn\" type=\"button\" id=\"mxGo\">Analyse</button></div><div class=\"out\" id=\"mxOut\"></div>");
  function run(){
    var out=c.querySelector("#mxOut");
    try{
      var M=parseMatrix(c.querySelector("#mxA").value),aug=c.querySelector("#mxAug").checked,m=M.length,n=M[0].length,nv=aug?n-1:n;
      if(aug&&n<2)throw new Error("An augmented matrix needs at least two columns.");
      var R=rref(M,nv),h="<h4>Reduced row-echelon form</h4>"+(R.steps.length?"<p class=\"m\">"+R.steps.map(esc).join("; ")+"</p>":"<p>Already reduced.</p>")+matHTML(R.M,aug?1:0);
      var rank=R.piv.length;h+="<p>Pivot columns: "+(R.piv.map(function(x){return x+1;}).join(", ")||"none")+". <b>Rank "+rank+"</b>, so "+(nv-rank)+" free variable"+(nv-rank===1?"":"s")+".</p>";
      if(aug){
        var bad=R.M.some(function(r){return r.slice(0,nv).every(isZ)&&!isZ(r[nv]);});
        if(bad)h+="<p><span class=\"pill bad\">Inconsistent</span> A row reads [0 … 0 | c] with c ≠ 0, so there is no solution.</p>";
        else if(rank===nv){h+="<p><span class=\"pill good\">Unique solution</span> x = ("+R.piv.map(function(_,i){return fs(R.M[i][nv]);}).join(", ")+").</p>";}
        else h+="<p><span class=\"pill good\">Infinitely many solutions</span> a particular solution plus the null-space vectors below.</p>";
      }
      var free=[];for(var j=0;j<nv;j++)if(R.piv.indexOf(j)<0)free.push(j);
      if(free.length){var basis=free.map(function(f){var v=[];for(var j=0;j<nv;j++)v.push(F(0n));v[f]=F(1n);R.piv.forEach(function(pc,i){v[pc]=F(-R.M[i][f].n,R.M[i][f].d);});return v;});
        h+="<h4>Null space of the coefficient matrix</h4><p>dim Nul(A) = "+free.length+". Basis (one vector per free variable x"+free.map(function(f){return f+1;}).join(", x")+"):</p><p class=\"m\">"+basis.map(function(v){return "("+v.map(fs).join(", ")+")";}).join("<br>")+"</p>";}
      else h+="<p>Nul(A) = {0}: the columns are linearly independent.</p>";
      if(!aug&&m===n){
        var D=det(M);h+="<h4>Determinant</h4><p><b>det A = "+fs(D)+"</b>"+(isZ(D)?": A is not invertible.":".")+"</p>";
        if(!isZ(D)){var I=M.map(function(r,i){return r.concat(M.map(function(_,j){return F(i===j?1n:0n);}));});var RI=rref(I,n);h+="<h4>Inverse</h4>"+matHTML(RI.M.map(function(r){return r.slice(n);}));}
      }
      out.innerHTML=h;
    }catch(e){out.innerHTML="<div class=\"err\">"+esc(e.message)+"</div>";}
  }
  c.querySelector("#mxGo").addEventListener("click",run);setTimeout(run,0);return c;
};

/* link topics to the tools */
var LINK={T1:["mod"],T2:["mod"],T3:["mod"],T5:["mod"],S1:["mat"],S2:["mat"],S3:["mat"],X2:["mat"],D1:["mat"],D2:["mat"],W1:["mat"],W2:["mat"],W3:["mat"]};
(window.TOPICS||[]).forEach(function(t){if(LINK[t.id])t.tools=(t.tools||[]).concat(LINK[t.id]);});
window.MATH_TOOLS={egcd:egcd,phi:phi,powSteps:powSteps,rref:rref,det:det,parseMatrix:parseMatrix,fs:fs};
})();
