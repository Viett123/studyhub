/* Question bank for Programming 1: practice by topic with instant feedback, or a timed exam like the real one
   (50 questions, 90 minutes). Output questions were answered by compiling and running the code with gcc. */
(function(){
"use strict";
var S=window.SUBJECT||{},KEY=(S.key||"pg1")+"-mcq-v1",BANK=window.MCQ_BANK||[],CFG=S.mcq||{};
var INTRO=CFG.intro||"Every \"what is the output\" question was answered by compiling and running the code with gcc, so the key is the real output. New and missed questions come first.";
var PILL=CFG.pill||"output checked with gcc";
var EXAMS=CFG.exams||[[50,90,"Full exam: 50 in 90 min"],[25,45,"Half: 25 in 45 min"]];
var EXNOTE=CFG.examNote||(CFG.exams?"Under time pressure, with the answers revealed at the end.":"Like the final: 1 minute 48 seconds per question, answers revealed at the end.");
function G(){return window.GUIDE;}
function esc(s){return G().esc(s);}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
function iso(){var d=new Date();return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");}
var data=null;
function load(){if(!data){data=G().store(KEY)||{};data.seen=data.seen||{};data.exams=data.exams||[];}return data;}
function save(){G().store(KEY,data);}
function record(q,ok){load();var s=data.seen[q.id]||[0,0];s[1]++;if(ok)s[0]++;data.seen[q.id]=s;save();}
function stats(){load();var tot=0,right=0;Object.keys(data.seen).forEach(function(k){tot+=data.seen[k][1];right+=data.seen[k][0];});return {tot:tot,right:right,distinct:Object.keys(data.seen).length};}
/* choose questions: unseen first, then the ones most often missed, then the rest, spread across topics */
function pick(pool,n){load();
  var score=function(q){var s=data.seen[q.id];if(!s)return 0;return 1+s[0]/s[1];};
  var sorted=shuffle(pool.slice()).sort(function(a,b){return score(a)-score(b);});
  var by={},out=[];sorted.forEach(function(q){(by[q.topic]=by[q.topic]||[]).push(q);});
  var keys=shuffle(Object.keys(by));
  while(out.length<n&&keys.some(function(k){return by[k].length;})){keys.forEach(function(k){if(out.length<n&&by[k].length)out.push(by[k].shift());});}
  return shuffle(out);
}
function prep(q){var order=shuffle(q.options.map(function(_,i){return i;}));return {q:q,order:order,pick:null};}
function qHTML(it,n,total){
  var q=it.q,t=G().topicById(q.topic);
  return "<div class=\"mq-top\"><span class=\"badge\">"+esc(q.topic)+"</span><span class=\"mq-tt\">"+(t?G().fmt(t.title.replace(/:.*$/,"")):"")+"</span><span class=\"fc-n\">"+n+" / "+total+"</span></div>"+
    "<p class=\"mq-q\">"+G().fmt(q.q)+"</p>"+(q.code?"<pre class=\"code mq-code\"><code>"+esc(q.code)+"</code></pre>":"")+
    "<div class=\"mq-opts\" role=\"radiogroup\" aria-label=\"Answer options\">"+it.order.map(function(oi,k){return "<button type=\"button\" class=\"mq-opt"+(it.pick===oi?" picked":"")+"\" role=\"radio\" aria-checked=\""+(it.pick===oi)+"\" data-oi=\""+oi+"\"><span class=\"mq-l\">"+"ABCDEF"[k]+"</span><span class=\"mq-t"+(q.verified?"":" txt")+"\">"+esc(q.options[oi])+"</span></button>";}).join("")+"</div>";
}
function fmtTime(s){s=Math.max(0,Math.round(s));return Math.floor(s/60)+":"+String(s%60).padStart(2,"0");}

function render(v){
  var st=stats(),last=load().exams.slice(-1)[0],best=load().exams.reduce(function(b,e){return Math.max(b,e.score10);},0);
  var parts={};G().topics.forEach(function(t){(parts[t.part]=parts[t.part]||[]).push(t);});
  var opts="<option value=\"all\">All topics, mixed</option>"+Object.keys(parts).map(function(p){return "<optgroup label=\""+esc(p)+"\">"+parts[p].filter(function(t){return BANK.some(function(q){return q.topic===t.id;});}).map(function(t){var n=BANK.filter(function(q){return q.topic===t.id;}).length;return "<option value=\""+t.id+"\">"+t.id+" · "+esc(G().plain(t.title).replace(/:.*$/,""))+" ("+n+")</option>";}).join("")+"</optgroup>";}).join("");
  v.innerHTML="<p class=\"crumb\">Question bank</p><section class=\"card\"><div class=\"card-head\"><h3>Question bank: "+BANK.length+" exam-style questions</h3></div>"+
    "<div class=\"mq-stats\"><div><b>"+st.distinct+"</b><span>of "+BANK.length+" seen</span></div><div><b>"+(st.tot?Math.round(100*st.right/st.tot)+"%":"–")+"</b><span>accuracy</span></div><div><b>"+(last?last.score10.toFixed(1):"–")+"</b><span>last exam /10</span></div><div><b>"+(best?best.toFixed(1):"–")+"</b><span>best exam /10</span></div></div>"+
    "<p>"+esc(INTRO)+"</p>"+
    "<div class=\"mq-modes\"><div class=\"mq-mode\"><h4>Practice</h4><p>Instant feedback and the reason after every question.</p><div class=\"row\"><label for=\"mqT\" class=\"sr\">Topic</label><select id=\"mqT\">"+opts+"</select><label for=\"mqN\" class=\"sr\">How many</label><select id=\"mqN\"><option>10</option><option>20</option><option>5</option></select><button type=\"button\" class=\"btn\" id=\"mqGo\">Start practice</button></div></div>"+
    "<div class=\"mq-mode\"><h4>Timed exam</h4><p>"+esc(EXNOTE)+"</p><div class=\"row\">"+EXAMS.map(function(e,k){return "<button type=\"button\" class=\"btn"+(k?" ghost":"")+"\" data-ex=\""+e[0]+"\" data-min=\""+e[1]+"\">"+esc(e[2])+"</button>";}).join("")+"</div></div></div>"+
    (load().exams.length?"<details class=\"how\"><summary>Your exam history</summary><div class=\"inner\"><ul class=\"upc\">"+load().exams.slice(-8).reverse().map(function(e){return "<li><span>"+e.date+" · "+e.n+" questions · "+e.mins+" min</span><span><b>"+e.right+"/"+e.n+"</b> = "+e.score10.toFixed(1)+"/10</span></li>";}).join("")+"</ul></div></details>":"")+
    "</section><div class=\"mq-area\"></div>";
  if(pending){v.querySelector("#mqT").value=pending;pending=null;}
  v.querySelector("#mqGo").addEventListener("click",function(){var t=v.querySelector("#mqT").value,n=+v.querySelector("#mqN").value;var pool=t==="all"?BANK:BANK.filter(function(q){return q.topic===t;});practice(v,pick(pool,Math.min(n,pool.length)));});
  v.querySelectorAll("[data-ex]").forEach(function(b){b.addEventListener("click",function(){var n=Math.min(+b.dataset.ex,BANK.length);exam(v,pick(BANK,n),(+b.dataset.min||n*1.8)*60);});});
}

function practice(v,qs){
  var area=v.querySelector(".mq-area"),i=0,right=0,items=qs.map(prep),missed={};
  function show(){
    if(i>=items.length){
      var miss=Object.keys(missed);
      area.innerHTML="<section class=\"card mq-done\"><h3>"+right+" of "+items.length+" right</h3><div class=\"mq-bar\"><span style=\"width:"+Math.round(100*right/items.length)+"%\"></span></div>"+
        (miss.length?"<p>Topics to go back to: "+miss.map(function(k){return "<a href=\"#"+k+"\">"+k+"</a>";}).join(", ")+". Topics you have already studied come back in review tomorrow.</p>":"<p>All correct. Try the timed exam next.</p>")+"<button type=\"button\" class=\"btn\" id=\"mqAgain\">Practise again</button></section>";
      miss.forEach(function(k){if(window.STUDY&&STUDY.isStudied(k))STUDY.grade(k,0);});
      area.querySelector("#mqAgain").addEventListener("click",function(){render(v);});render(v);v.querySelector(".mq-area").replaceWith(area);return;}
    var it=items[i];
    area.innerHTML="<section class=\"card mq\">"+qHTML(it,i+1,items.length)+"<div class=\"mq-fb\" aria-live=\"polite\"></div></section>";
    area.querySelectorAll(".mq-opt").forEach(function(b){b.addEventListener("click",function(){
      if(it.pick!==null)return;it.pick=+b.dataset.oi;var ok=it.pick===0;if(ok)right++;else missed[it.q.topic]=1;record(it.q,ok);
      area.querySelectorAll(".mq-opt").forEach(function(x){var oi=+x.dataset.oi;x.disabled=true;if(oi===0)x.classList.add("right");else if(oi===it.pick)x.classList.add("wrong");});
      area.querySelector(".mq-fb").innerHTML="<div class=\"mq-why "+(ok?"ok":"no")+"\"><b>"+(ok?"Correct.":"Not quite.")+"</b> "+G().fmt(it.q.why)+(it.q.verified?" <span class=\"pill info\">"+esc(PILL)+"</span>":"")+"</div><button type=\"button\" class=\"btn\" id=\"mqNext\">"+(i+1<items.length?"Next question":"See results")+"</button>";
      var nx=area.querySelector("#mqNext");nx.focus();nx.addEventListener("click",function(){i++;show();});
    });});
    area.scrollIntoView({block:"start",behavior:"smooth"});
  }
  show();
}

var timer=null;
function exam(v,qs,secs){
  var area=v.querySelector(".mq-area"),items=qs.map(prep),cur=0,end=Date.now()+secs*1000,startT=Date.now();
  v.querySelector(".card").hidden=true;
  function grid(){return "<div class=\"mq-grid\" aria-label=\"Question navigator\">"+items.map(function(it,k){return "<button type=\"button\" class=\"mq-cell"+(it.pick!==null?" done":"")+(k===cur?" on":"")+(it.flag?" flag":"")+"\" data-k=\""+k+"\" aria-label=\"Question "+(k+1)+"\">"+(k+1)+"</button>";}).join("")+"</div>";}
  function show(){
    var it=items[cur],answered=items.filter(function(x){return x.pick!==null;}).length;
    area.innerHTML="<section class=\"card mq exam\"><div class=\"mq-exbar\"><span class=\"mq-clock\" id=\"mqClock\">"+fmtTime((end-Date.now())/1000)+"</span><span>"+answered+" of "+items.length+" answered</span><button type=\"button\" class=\"btn ghost\" id=\"mqFlag\">"+(it.flag?"Unmark":"Mark for later")+"</button><button type=\"button\" class=\"btn\" id=\"mqSubmit\">Submit</button></div>"+qHTML(it,cur+1,items.length)+
      "<div class=\"mq-nav\"><button type=\"button\" class=\"btn ghost\" id=\"mqPrev\""+(cur?"":" disabled")+">Previous</button><button type=\"button\" class=\"btn ghost\" id=\"mqNx\""+(cur<items.length-1?"":" disabled")+">Next</button></div>"+grid()+"</section>";
    area.querySelectorAll(".mq-opt").forEach(function(b){b.addEventListener("click",function(){it.pick=+b.dataset.oi;if(cur<items.length-1){cur++;}show();});});
    area.querySelector("#mqPrev").addEventListener("click",function(){cur--;show();});
    area.querySelector("#mqNx").addEventListener("click",function(){cur++;show();});
    area.querySelector("#mqFlag").addEventListener("click",function(){it.flag=!it.flag;show();});
    area.querySelector("#mqSubmit").addEventListener("click",function(){var left=items.filter(function(x){return x.pick===null;}).length;if(left&&!confirmBtn(this,left))return;finish();});
    area.querySelectorAll(".mq-cell").forEach(function(b){b.addEventListener("click",function(){cur=+b.dataset.k;show();});});
  }
  function confirmBtn(b,left){if(b.dataset.armed==="1")return true;b.dataset.armed="1";b.textContent=left+" unanswered: submit anyway?";return false;}
  function tick(){var c=document.getElementById("mqClock");var left=(end-Date.now())/1000;if(c){c.textContent=fmtTime(left);c.classList.toggle("low",left<300);}if(left<=0){finish();}}
  clearInterval(timer);timer=setInterval(tick,1000);
  function finish(){
    clearInterval(timer);timer=null;
    var right=0,per={};items.forEach(function(it){var ok=it.pick===0;if(ok)right++;record(it.q,ok);var p=per[it.q.topic]=per[it.q.topic]||[0,0];p[1]++;if(ok)p[0]++;});
    var score10=Math.round(100*right/items.length)/10,mins=Math.round((Date.now()-startT)/60000);
    load().exams.push({date:iso(),n:items.length,right:right,score10:score10,mins:mins});save();
    var weak=Object.keys(per).filter(function(k){return per[k][0]<per[k][1];}).sort(function(a,b){return per[a][0]/per[a][1]-per[b][0]/per[b][1];});
    weak.forEach(function(k){if(per[k][0]/per[k][1]<0.7&&window.STUDY&&STUDY.isStudied(k))STUDY.grade(k,0);});
    v.querySelector(".card").hidden=false;render(v);v.querySelector(".card").hidden=true;
    var a2=v.querySelector(".mq-area");
    a2.innerHTML="<section class=\"card mq-done\"><p class=\"crumb\">Exam result</p><div class=\"mq-score\"><b>"+score10.toFixed(1)+"</b><span>/10 · "+right+" of "+items.length+" right · "+mins+" min</span></div><div class=\"mq-bar\"><span style=\"width:"+Math.round(100*right/items.length)+"%\"></span></div>"+
      "<h4>By topic</h4><div class=\"tablewrap\"><table><thead><tr><th>Topic</th><th>Right</th></tr></thead><tbody>"+Object.keys(per).sort().map(function(k){var t=G().topicById(k);return "<tr><td><a href=\"#"+k+"\">"+k+"</a> "+(t?esc(G().plain(t.title).replace(/:.*$/,"")):"")+"</td><td>"+per[k][0]+" / "+per[k][1]+"</td></tr>";}).join("")+"</tbody></table></div>"+
      (weak.length?"<p>Weakest: "+weak.slice(0,4).map(function(k){return "<a href=\"#"+k+"\">"+k+"</a>";}).join(", ")+". Studied topics under 70% come back in review tomorrow.</p>":"")+
      "<h4>Review every question</h4><ol class=\"mq-review\">"+items.map(function(it){var ok=it.pick===0;return "<li class=\""+(ok?"ok":"no")+"\"><p>"+G().fmt(it.q.q)+"</p>"+(it.q.code?"<pre class=\"code mq-code\"><code>"+esc(it.q.code)+"</code></pre>":"")+"<p><b>"+(ok?"Correct":"Your answer: "+(it.pick===null?"none":esc(it.q.options[it.pick])))+"</b>"+(ok?"":" · Right answer: <code>"+esc(it.q.options[0])+"</code>")+"</p><p class=\"mq-w\">"+G().fmt(it.q.why)+"</p></li>";}).join("")+"</ol>"+
      "<button type=\"button\" class=\"btn\" id=\"mqBack\">Back to the question bank</button></section>";
    v.querySelector(".card").hidden=true;
    a2.querySelector("#mqBack").addEventListener("click",function(){render(v);});
    a2.scrollIntoView({block:"start"});
  }
  show();
}
var pending=null;
window.MCQ={start:function(topic){pending=topic;}};
/* a link under every topic to its questions */
window.TOPIC_LINKS=(window.TOPIC_LINKS||[]).concat([function(t){var n=BANK.filter(function(q){return q.topic===t.id;}).length;if(!n)return null;
  var p=G().el("p","gen-link","<a href=\"#bank\">Practise "+t.id+" in the question bank ("+n+" question"+(n>1?"s":"")+")</a>");p.querySelector("a").addEventListener("click",function(){pending=t.id;});return p;}]);
S.views=(S.views||[]).concat([{id:"bank",icon:"◉",name:"Question bank",render:render}]);
})();
