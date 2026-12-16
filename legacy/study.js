/* Study system: prerequisite roadmap, warm-up recall, spaced review, mixed practice, practice exams.
   Research basis (see the "How this plan works" box on the plan page):
   - practice testing and distributed practice: highest utility (Dunlosky et al., 2013)
   - spacing gap near 10-20% of the time until the test (Cepeda et al., 2008)
   - interleaved practice of different problem types (Rohrer et al., 2020)
   - worked example first, then problems (worked-example effect; fading as you improve) */
(function(){
"use strict";
var G=null,S=null,KEY="";
var DAY=86400000;
function today(){var d=new Date();d.setHours(0,0,0,0);return d.getTime();}
function iso(t){var d=new Date(t);return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");}
function fromIso(s){var p=String(s||"").split("-");if(p.length!==3)return null;var d=new Date(+p[0],+p[1]-1,+p[2]);d.setHours(0,0,0,0);return isNaN(d)?null:d.getTime();}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
function interleave(items){ // no two consecutive from the same topic when possible
  var by={};items.forEach(function(it){(by[it.t.id]=by[it.t.id]||[]).push(it);});
  Object.keys(by).forEach(function(k){shuffle(by[k]);});
  var out=[],last=null;
  while(true){
    var keys=Object.keys(by).filter(function(k){return by[k].length;});
    if(!keys.length)break;
    keys.sort(function(a,b){return by[b].length-by[a].length;});
    var pick=keys.find(function(k){return k!==last;})||keys[0];
    out.push(by[pick].shift());last=pick;
  }
  return out;
}

/* ---------- state ---------- */
var st={rv:{},exam:null,log:[]};
function load(){var s=G.store(KEY+"-study-v1");if(s&&typeof s==="object"){st.rv=s.rv||{};st.exam=s.exam||null;st.log=s.log||[];}if(!st.exam&&S&&S.examDate)st.exam=S.examDate;}
function save(){G.store(KEY+"-study-v1",st);}
var BASE=[1,3,7,14,30,60];
function daysToExam(){var e=fromIso(st.exam);if(!e)return null;return Math.round((e-today())/DAY);}
function gapFor(stage){
  var g=BASE[Math.min(stage,BASE.length-1)];
  var d=daysToExam();
  if(d!==null&&d>0){g=Math.max(1,Math.min(g,Math.round(d*0.2)));} // keep reviews inside ~20% of the time left
  return g;
}
function status(t){
  var r=st.rv[t.id];
  if(!r)return {k:"new",label:"Not started"};
  if(r.stage>=3)return {k:"solid",label:"Solid"};
  if(r.due<=today())return {k:"due",label:"Review due"};
  return {k:"learning",label:"Learning"};
}
function markStudied(t){
  if(!st.rv[t.id]){st.rv[t.id]={stage:0,due:today()+gapFor(0)*DAY,since:today(),hist:[]};}
  save();
}
function grade(t,result){ // result: 2 got it, 1 shaky, 0 missed
  var r=st.rv[t.id]||{stage:0,due:today(),since:today(),hist:[]};
  if(result===2)r.stage=Math.min(r.stage+1,BASE.length-1);
  else if(result===0)r.stage=0;
  var g=result===1?Math.max(1,Math.ceil(gapFor(r.stage)/2)):(result===0?1:gapFor(r.stage));
  r.due=today()+g*DAY;r.hist=(r.hist||[]).concat([[iso(today()),result]]).slice(-20);
  st.rv[t.id]=r;save();
}

/* ---------- prerequisites ---------- */
function pre(t){return (S.prereq&&S.prereq[t.id])||[];}
function ready(t){return pre(t).every(function(id){var p=G.topicById(id);return !p||status(p).k!=="new";});}
function nextUp(){return G.topics.find(function(t){return status(t).k==="new"&&ready(t);});}
function dueTopics(){return G.topics.filter(function(t){var r=st.rv[t.id];return r&&r.due<=today();});}

/* ---------- cards ---------- */
function cardsFor(t,n){
  var cards=[{t:t,kind:"def",q:"In a nutshell: what is <b>"+G.fmt(t.title)+"</b>? Say it in your own words first.",a:G.bodyHTML([t.nutshell])}];
  var ex=(t.exercises||[]).map(function(e,i){return {t:t,kind:"ex",q:(e.pre?G.fmt(e.q)+G.bodyHTML([e.pre]):G.fmt(e.q)),a:G.bodyHTML(e.a),i:i};});
  shuffle(ex);
  return cards.concat(ex).slice(0,n||2);
}

/* ---------- views ---------- */
var E;
function sideTop(side,main){
  E=G.el;
  [["plan","◎","Study plan"],["review","↻","Review"],["mixed","⇄","Mixed practice"],["exam","◷","Practice exam"]].concat((S.views||[]).map(function(x){return [x.id,x.icon,x.name];})).forEach(function(x){
    var a=E("a","studylink","<span class=\"code\">"+x[1]+"</span><span>"+x[2]+"</span><span class=\"tick\" data-badge=\""+x[0]+"\"></span>");a.href="#"+x[0];a.dataset.id=x[0];side.appendChild(a);
    var v=E("div","view");v.id="v-"+x[0];v.hidden=true;main.appendChild(v);
  });
}
function homeTop(){
  var due=dueTopics().length,bank=window.GEN?GEN.dueItems().length:0,nx=nextUp(),d=daysToExam();
  var h="<div class=\"today\"><div class=\"today-item\"><span class=\"today-k\">Next topic</span>"+(nx?"<a href=\"#"+nx.id+"\">"+nx.id+" · "+G.fmt(nx.title)+"</a>":"<span>All topics started</span>")+"</div>";
  h+="<div class=\"today-item\"><span class=\"today-k\">Review today</span>"+(due||bank?"<a href=\"#review\">"+(due?due+" topic"+(due>1?"s":""):"")+(due&&bank?" + ":"")+(bank?bank+" saved question"+(bank>1?"s":""):"")+" due</a>":"<span>Nothing due</span>")+"</div>";
  h+="<div class=\"today-item\"><span class=\"today-k\">Exam</span>"+(d===null?"<a href=\"#plan\">Set your exam date</a>":(d>=0?"<span>"+d+" day"+(d===1?"":"s")+" left</span>":"<span>Date passed</span>"))+"</div></div>";
  return h;
}
function hubSummary(){try{var ts=G.topics,dm=G.doneMap?G.doneMap():{},exT=0,exD=0;ts.forEach(function(t){exT+=(t.exercises||[]).length;});exD=Object.keys(dm).filter(function(k){return dm[k];}).length;
  var bank=window.GEN?GEN.dueItems().length:0;
  G.store("hub-sum-"+KEY,{name:S.homeTitle||"",total:ts.length,studied:ts.filter(function(t){return st.rv[t.id];}).length,due:dueTopics().length+bank,exDone:exD,exTotal:exT,exam:st.exam||null,next:(nextUp()||{}).id||null,nextTitle:nextUp()?G.plain(nextUp().title):null,at:iso(today())});}catch(e){}}
function badge(){hubSummary();
  var b=document.querySelector("[data-badge=\"review\"]");if(b){var n=dueTopics().length+(window.GEN?GEN.dueItems().length:0);b.textContent=n?String(n):"";b.className="tick"+(n?" due":"");}
}

function planView(v){
  var d=daysToExam(),counts={new:0,learning:0,due:0,solid:0};
  G.topics.forEach(function(t){counts[status(t).k]++;});
  var total=G.topics.length,left=counts.new;
  var h="<p class=\"crumb\">Study plan</p><section class=\"card\"><div class=\"card-head\"><h3>Your roadmap to the exam</h3></div>";
  h+="<div class=\"plan-top\"><label class=\"plan-date\">Exam date <input type=\"date\" id=\"examDate\" value=\""+(st.exam||"")+"\"></label>";
  h+="<div class=\"plan-stats\">";
  [["new","Not started"],["learning","Learning"],["due","Review due"],["solid","Solid"]].forEach(function(k){h+="<span class=\"st st-"+k[0]+"\"><b>"+counts[k[0]]+"</b> "+k[1]+"</span>";});
  h+="</div></div>";
  if(d!==null&&d>0){
    var perDay=Math.ceil(left/Math.max(1,d-Math.min(7,Math.floor(d/4))));
    h+="<p class=\"plan-pace\">With <b>"+d+" days</b> left: learn about <b>"+(left?Math.max(1,perDay):0)+" new topic"+(perDay===1?"":"s")+" a day</b>, do every review the plan gives you, and keep the last "+Math.min(7,Math.floor(d/4))+" days for mixed practice and practice exams.</p>";
  }else if(d===null)h+="<p class=\"plan-pace\">Set your exam date and the review gaps will fit the time you have left.</p>";
  h+="<details class=\"how\"><summary>How this plan works</summary><div class=\"inner\">"+
    "<p><b>Test yourself instead of rereading.</b> Each review asks you to recall the definition and solve a problem before you see the answer. Practice testing and spreading study over days are the two techniques with the strongest evidence (Dunlosky et al., 2013).</p>"+
    "<p><b>Spaced reviews.</b> A topic you mark as studied comes back after 1, 3, 7, 14 and 30 days, moving up when you get it right and back to 1 day when you miss. With an exam date set, gaps stay under about 20% of the days left, which matches where retention peaked in spacing experiments (Cepeda et al., 2008).</p>"+
    "<p><b>Mixed practice.</b> Problems from different topics are shuffled so you must first decide which method fits. In a randomized trial with 787 students, mixed practice beat one-topic-at-a-time practice on a test a month later (Rohrer et al., 2020).</p>"+
    "<p><b>Example, then exercise.</b> Each topic shows a worked example before the exercises. Studying worked examples helps most at the start and less as you improve, so later reviews use problems only.</p>"+
    "<p><b>Prerequisites first.</b> The roadmap below unlocks a topic once the topics it builds on are started.</p></div></details>";
  h+="</section>";
  // roadmap by part
  (S.parts||[]).forEach(function(p){
    h+="<section class=\"card road\"><h3 class=\"road-h\">"+G.esc(p.name)+"</h3><ol class=\"road-list\">";
    G.topics.filter(function(t){return t.part===p.name;}).forEach(function(t){
      var s=status(t),pr=pre(t),r=ready(t);
      h+="<li class=\"road-item rs-"+s.k+(r?"":" locked")+"\"><a href=\"#"+t.id+"\"><span class=\"road-dot\" aria-hidden=\"true\"></span><span class=\"road-id\">"+t.id+"</span><span class=\"road-t\">"+G.fmt(t.title)+"</span><span class=\"road-s\">"+(r||s.k!=="new"?s.label:"Needs "+pr.filter(function(id){var q=G.topicById(id);return q&&status(q).k==="new";}).join(", "))+"</span></a>"+
        (pr.length?"<span class=\"road-pre\">builds on "+pr.join(", ")+"</span>":"")+"</li>";
    });
    h+="</ol></section>";
  });
  v.innerHTML=h;
  var inp=v.querySelector("#examDate");
  inp.addEventListener("change",function(){st.exam=inp.value||null;Object.keys(st.rv).forEach(function(k){var r=st.rv[k];var cap=today()+gapFor(r.stage)*DAY;if(r.due>cap)r.due=cap;});save();planView(v);badge();});
}

/* flashcard session used by review and warm-up */
function session(v,items,opts){
  var i=0,res={};
  function show(){
    if(i>=items.length){finish();return;}
    var c=items[i];
    v.querySelector(".sess").innerHTML="<div class=\"fc\"><div class=\"fc-top\"><span class=\"badge\">"+c.t.id+"</span><span class=\"fc-tt\">"+G.fmt(c.t.title)+(c.bank?" <span class=\"pill info\">saved question</span>":"")+"</span><span class=\"fc-n\">"+(i+1)+" / "+items.length+"</span></div>"+
      "<div class=\"fc-q\">"+c.q+"</div><button type=\"button\" class=\"btn fc-reveal\">Show answer</button><div class=\"fc-a\" hidden><div class=\"inner\">"+c.a+"</div>"+
      "<p class=\"fc-ask\">How did you do?</p><div class=\"fc-grade\"><button type=\"button\" class=\"btn g0\" data-g=\"0\">Missed it</button><button type=\"button\" class=\"btn g1\" data-g=\"1\">Shaky</button><button type=\"button\" class=\"btn g2\" data-g=\"2\">Got it</button></div></div></div>";
    G.initViz(v);
    v.querySelector(".fc-reveal").addEventListener("click",function(e){e.target.hidden=true;v.querySelector(".fc-a").hidden=false;v.querySelector(".fc-grade .g2").focus();});
    v.querySelectorAll(".fc-grade button").forEach(function(b){b.addEventListener("click",function(){
      var g=+b.dataset.g,id=c.t.id;res[id]=Math.min(res[id]===undefined?2:res[id],g);if(c.bank&&window.GEN)GEN.grade(c.bank,g);i++;show();});});
  }
  function finish(){
    var ids=Object.keys(res),got=ids.filter(function(k){return res[k]===2;}).length;
    if(opts.grade)ids.forEach(function(k){grade(G.topicById(k),res[k]);});
    var miss=ids.filter(function(k){return res[k]===0;});
    v.querySelector(".sess").innerHTML="<div class=\"fc done\"><h4>Session finished</h4><p>"+got+" of "+ids.length+" topic"+(ids.length>1?"s":"")+" fully right."+(opts.grade?" Your next review dates are updated.":"")+"</p>"+
      (miss.length?"<p>Go back over: "+miss.map(function(k){return "<a href=\"#"+k+"\">"+k+"</a>";}).join(", ")+". They come back tomorrow.</p>":"")+"<p><a href=\"#plan\">Back to the study plan</a></p></div>";
    badge();if(opts.after)opts.after();
  }
  show();
}
function reviewView(v){
  var due=dueTopics(),bank=window.GEN?GEN.dueItems():[];
  var h="<p class=\"crumb\">Review</p><section class=\"card\"><div class=\"card-head\"><h3>Today's review</h3></div>";
  if(!due.length&&!bank.length){
    var upcoming=G.topics.filter(function(t){return st.rv[t.id];}).sort(function(a,b){return st.rv[a.id].due-st.rv[b.id].due;}).slice(0,5);
    h+="<p>Nothing is due today."+(upcoming.length?" Coming up:":" Mark a topic as studied (button at the bottom of each topic) and it will appear here when it is time to review it.")+"</p>";
    if(upcoming.length)h+="<ul class=\"upc\">"+upcoming.map(function(t){return "<li><a href=\"#"+t.id+"\">"+t.id+" · "+G.fmt(t.title)+"</a><span>"+iso(st.rv[t.id].due)+"</span></li>";}).join("")+"</ul>";
    h+="</section>";v.innerHTML=h;return;
  }
  h+="<p>"+(due.length?due.length+" topic"+(due.length>1?"s are":" is")+" due (2 questions each)":"")+(due.length&&bank.length?" and ":"")+(bank.length?Math.min(bank.length,8)+" of your saved questions "+(Math.min(bank.length,8)>1?"are":"is")+" due":"")+", mixed together. Answer on paper before you reveal.</p><div class=\"sess\"></div></section>";
  v.innerHTML=h;
  var items=[];due.forEach(function(t){items=items.concat(cardsFor(t,2));});
  if(window.GEN)items=items.concat(GEN.cards(bank.slice(0,8)));
  session(v,interleave(items),{grade:true});
}
function mixedView(v){
  var pool=G.topics.filter(function(t){return st.rv[t.id]||Object.keys(G.doneMap()).some(function(k){return k.indexOf("ex-"+t.id+"-")===0;});});
  var note="";
  if(pool.length<3){pool=G.topics.slice();note="<p class=\"note\">You have studied fewer than 3 topics, so this set uses the whole course. Once you mark topics as studied, mixed practice uses only those.</p>";}
  var h="<p class=\"crumb\">Mixed practice</p><section class=\"card\"><div class=\"card-head\"><h3>Mixed practice</h3></div>"+note+
    "<p>10 problems from different topics, shuffled. For each one, first name the topic or method, then solve it.</p><div class=\"row\"><button type=\"button\" class=\"btn\" id=\"mxGo\">Start a new set</button></div><div class=\"sess\"></div></section>";
  v.innerHTML=h;
  v.querySelector("#mxGo").addEventListener("click",function(){
    var items=[];pool.forEach(function(t){(t.exercises||[]).forEach(function(e,i){items.push({t:t,kind:"ex",q:(e.pre?G.fmt(e.q)+G.bodyHTML([e.pre]):G.fmt(e.q)),a:G.bodyHTML(e.a),i:i});});});
    shuffle(items);var pick=[],per={};
    items.forEach(function(it){if(pick.length<10&&(per[it.t.id]||0)<2){pick.push(it);per[it.t.id]=(per[it.t.id]||0)+1;}});
    session(v,interleave(pick),{grade:true});
  });
}
function examView(v){
  var exams=S.exams||[];
  var h="<p class=\"crumb\">Practice exam</p><section class=\"card\"><div class=\"card-head\"><h3>Practice exams</h3></div>"+
    "<p>Work on paper under time pressure, then mark yourself with the answer key. Questions you lose points on send their topic back into review tomorrow.</p><ul class=\"exams\">";
  exams.forEach(function(x,i){var best=(st.log||[]).filter(function(l){return l.id===x.id;}).map(function(l){return l.score;});
    h+="<li><button type=\"button\" class=\"btn ghost\" data-ex=\""+i+"\">"+G.esc(x.title)+"</button><span>"+x.minutes+" min · "+x.questions.length+" questions"+(x.source?" · "+G.esc(x.source):"")+(best.length?" · best "+Math.max.apply(null,best).toFixed(1)+"/10":"")+"</span></li>";});
  h+="</ul><div class=\"exam-area\"></div></section>";
  v.innerHTML=h;
  v.querySelectorAll("[data-ex]").forEach(function(b){b.addEventListener("click",function(){runExam(v,exams[+b.dataset.ex]);});});
}
var timer=null;
function runExam(v,x){
  clearInterval(timer);
  var area=v.querySelector(".exam-area"),end=Date.now()+x.minutes*60000,tot=x.questions.reduce(function(s,q){return s+q.points;},0);
  var h="<div class=\"exam-bar\"><b>"+G.esc(x.title)+"</b><span class=\"clock\" aria-live=\"off\"></span><button type=\"button\" class=\"btn\" id=\"exStop\">I'm done: show the answer key</button></div><ol class=\"exq\">";
  x.questions.forEach(function(q,i){h+="<li><div class=\"exq-h\"><span class=\"badge\">"+G.esc(q.topic||"")+"</span><span class=\"pts\">"+q.points+" pt"+(q.points===1?"":"s")+"</span></div><div class=\"inner\">"+G.bodyHTML([].concat(q.q))+"</div><div class=\"exq-a\" hidden><div class=\"inner\">"+G.bodyHTML([].concat(q.a))+"</div><label class=\"score\">Your points <input type=\"number\" min=\"0\" max=\""+q.points+"\" step=\"0.25\" data-i=\""+i+"\"> / "+q.points+"</label></div></li>";});
  h+="</ol><div class=\"exam-res\"></div>";
  area.innerHTML=h;G.initViz(area);area.scrollIntoView({block:"start"});
  var clock=area.querySelector(".clock");
  function tick(){var s=Math.max(0,Math.round((end-Date.now())/1000));clock.textContent=Math.floor(s/60)+":"+String(s%60).padStart(2,"0")+" left";clock.classList.toggle("low",s<300);if(!s)clearInterval(timer);}
  tick();timer=setInterval(tick,1000);
  area.querySelector("#exStop").addEventListener("click",function(){
    clearInterval(timer);area.querySelectorAll(".exq-a").forEach(function(a){a.hidden=false;});clock.textContent="Answer key shown";
    this.hidden=true;
    var res=area.querySelector(".exam-res");
    res.innerHTML="<div class=\"row\"><button type=\"button\" class=\"btn\" id=\"exScore\">Save my score</button></div>";
    res.querySelector("#exScore").addEventListener("click",function(){
      var got=0,weak={};
      area.querySelectorAll(".score input").forEach(function(inp){var q=x.questions[+inp.dataset.i];var p=Math.max(0,Math.min(q.points,parseFloat(inp.value)||0));got+=p;if(p<q.points&&q.topic){(q.topic+"").split(/[ ,]+/).forEach(function(id){if(G.topicById(id))weak[id]=1;});}});
      var score=Math.round(got/tot*100)/10;
      st.log.push({id:x.id,score:score,date:iso(today())});
      Object.keys(weak).forEach(function(id){grade(G.topicById(id),0);});save();badge();
      res.innerHTML="<div class=\"fc done\"><h4>"+score.toFixed(1)+" / 10</h4><p>"+got+" of "+tot+" points."+(Object.keys(weak).length?" These topics go back into review tomorrow: "+Object.keys(weak).map(function(k){return "<a href=\"#"+k+"\">"+k+"</a>";}).join(", ")+".":" Nothing to send back to review.")+"</p></div>";
    });
  });
}

/* ---------- topic hooks ---------- */
function topicTop(t){
  var p=pre(t).map(function(id){return G.topicById(id);}).filter(Boolean);
  if(!p.length)return null;
  var box=G.el("details","warm");
  box.innerHTML="<summary>Warm-up: recall what this topic builds on ("+p.map(function(x){return x.id;}).join(", ")+")</summary><div class=\"warm-in\">"+
    p.map(function(x){return "<div class=\"warm-c\"><p><span class=\"badge\">"+x.id+"</span> What is "+G.fmt(x.title)+"? Answer, then check.</p><details><summary>Check</summary><div class=\"inner\">"+G.bodyHTML([x.nutshell])+"</div></details></div>";}).join("")+"</div>";
  return box;
}
function topicBottom(t){
  var box=G.el("div","studied");
  function paint(){
    var s=status(t),r=st.rv[t.id];
    box.innerHTML=s.k==="new"?"<p>Done with the example and exercises? Mark the topic as studied and it will come back for review at the right time.</p><button type=\"button\" class=\"btn\">Mark as studied</button>":
      "<p><span class=\"pill info\">"+s.label+"</span> Next review: <b>"+iso(r.due)+"</b>. <a href=\"#review\">Open review</a></p>";
    var b=box.querySelector("button");if(b)b.addEventListener("click",function(){markStudied(t);paint();badge();});
    if(partsList().indexOf(t.part)>=0&&partDone(t.part)&&s.k!=="new")box.appendChild(G.el("p","sum-ready","<span class=\"pill good\">Chapter finished</span> All "+partTopics(t.part).length+" topics of "+G.esc(t.part)+" are studied. <a href=\"#"+sumId(t.part)+"\">Do the chapter summary</a>"));
    var bb=box.querySelector("button");if(bb)bb.addEventListener("click",sumTicks);
    if(window.GEN&&GEN.topicLink){var gl=GEN.topicLink(t);if(gl)box.appendChild(gl);}
    (window.TOPIC_LINKS||[]).forEach(function(fn){var x=fn(t);if(x)box.appendChild(x);});
  }
  paint();box._paint=paint;return box;
}

/* ---------- chapter summaries ----------
   After a chapter: free recall on a blank page first (retrieval beats rereading), then the one-page summary,
   then a short interleaved check across the chapter's topics. */
var CKEY=null,ch=null;
function chLoad(){if(!ch){CKEY=KEY+"-chap-v1";ch=G.store(CKEY)||{};ch.recall=ch.recall||{};ch.seen=ch.seen||{};ch.check=ch.check||{};}return ch;}
function chSave(){G.store(CKEY,ch);}
function partsList(){return (S.parts||[]).map(function(x){return x.name;}).filter(function(p){return G.topics.filter(function(t){return t.part===p;}).length>=2;});}
function partTopics(p){return G.topics.filter(function(t){return t.part===p;});}
function partDone(p){var ts=partTopics(p);return ts.length&&ts.every(function(t){return st.rv[t.id];});}
function sumId(p){return "sum-"+(partsList().indexOf(p)+1);}
function partEnd(p,side,main){
  if(partsList().indexOf(p)<0)return;
  var id=sumId(p);
  var a=G.el("a","sumlink","<span class=\"code\">Σ</span><span>Chapter summary</span><span class=\"tick\" data-sum=\""+id+"\"></span>");a.href="#"+id;a.dataset.id=id;side.appendChild(a);
  var v=G.el("div","view");v.id="v-"+id;v.hidden=true;main.appendChild(v);
}
function sumTicks(){partsList().forEach(function(p){var t=document.querySelector("[data-sum=\""+sumId(p)+"\"]");if(!t)return;var done=partDone(p);t.textContent=done?(chLoad().check[p]?"✓":"new"):"";t.className="tick"+(done&&!ch.check[p]?" due":"");});}
function notesOf(t){var out=[];function walk(items){(items||[]).forEach(function(it){if(it&&typeof it==="object"&&it.note)out.push(it.note);});}walk(t.explain);walk(t.example);return out;}
function examHits(ids){
  return (S.exams||[]).map(function(ex){var pts=0,qs=[];ex.questions.forEach(function(q,i){var tp=String(q.topic||"").split(/[\s,]+/);if(tp.some(function(x){return ids.indexOf(x)>=0;})){pts+=q.points||0;qs.push(i+1);}});
    var tot=ex.questions.reduce(function(a,q){return a+(q.points||0);},0);return {t:ex.title,pts:pts,tot:tot,qs:qs};}).filter(function(x){return x.qs.length;});
}
function summaryView(v,p){
  chLoad();var ts=partTopics(p),ids=ts.map(function(t){return t.id;}),done=ts.filter(function(t){return st.rv[t.id];}).length;
  ch.seen[p]=iso(today());chSave();
  var h="<p class=\"crumb\">"+G.esc(p)+" · chapter summary</p><section class=\"card\"><div class=\"card-head\"><h3>"+G.esc(p)+": chapter summary</h3></div>";
  h+="<p>"+done+" of "+ts.length+" topics studied."+(done<ts.length?" You can use this page any time, but it works best once the whole chapter is done.":" Chapter finished.")+(ch.check[p]?" Last chapter check: <b>"+ch.check[p][1]+"</b> on "+ch.check[p][0]+".":"")+"</p>";
  h+="<details class=\"how\"><summary>Why this order</summary><div class=\"inner\"><p>Step 1 asks you to write down everything you remember before you see the summary. Pulling it out of memory makes it stick far better than rereading (practice testing is one of the two highest-rated techniques in Dunlosky et al., 2013), and it shows you exactly what you have forgotten. Step 2 is the summary to compare against. Step 3 mixes questions from the whole chapter, because the exam mixes them too.</p></div></details></section>";
  // step 1: recall
  h+="<section class=\"card\"><div class=\"card-head\"><span class=\"badge\">1</span><h3>Blank-page recall</h3></div><p>Without looking at anything, write the chapter's main ideas, definitions, rules and the typical exam tasks. Five minutes is enough. Bullet points are fine.</p>"+
     "<label for=\"rc-"+sumId(p)+"\" class=\"sr\">Your recall</label><textarea class=\"recall\" id=\"rc-"+sumId(p)+"\" rows=\"8\" placeholder=\"Everything you remember about "+G.esc(p)+"…\"></textarea>"+
     "<div class=\"row\"><button type=\"button\" class=\"btn\" data-act=\"cmp\">Compare with the summary</button><button type=\"button\" class=\"btn ghost\" data-act=\"fb\" hidden>Ask Claude what I missed</button><span class=\"rc-saved\" aria-live=\"polite\"></span></div><div class=\"rc-fb\" aria-live=\"polite\"></div></section>";
  // step 2: summary
  h+="<section class=\"card sumcard\"><div class=\"card-head\"><span class=\"badge\">2</span><h3>The chapter on one page</h3></div><div class=\"sum-body\""+(ch.recall[p]?"":" hidden")+">";
  h+="<dl class=\"sum-dl\">"+ts.map(function(t){return "<dt><a href=\"#"+t.id+"\"><span class=\"badge\">"+t.id+"</span> "+G.fmt(t.title)+"</a>"+(st.rv[t.id]?"":" <span class=\"pill\">not studied yet</span>")+"</dt><dd>"+G.fmt(t.nutshell)+"</dd>";}).join("")+"</dl>";
  var notes=[];ts.forEach(function(t){notesOf(t).forEach(function(n){notes.push([t.id,n]);});});
  if(notes.length)h+="<h4>Traps to avoid</h4><ul class=\"sum-traps\">"+notes.slice(0,10).map(function(n){return "<li><span class=\"badge\">"+n[0]+"</span> "+G.fmt(n[1])+"</li>";}).join("")+"</ul>";
  var pre={},post={};ts.forEach(function(t){((S.prereq||{})[t.id]||[]).forEach(function(q){if(ids.indexOf(q)<0)pre[q]=1;});});
  Object.keys(S.prereq||{}).forEach(function(k){if(ids.indexOf(k)>=0)return;(S.prereq[k]||[]).forEach(function(q){if(ids.indexOf(q)>=0)post[k]=1;});});
  var lk=function(o){return Object.keys(o).map(function(k){var t=G.topicById(k);return t?"<a href=\"#"+k+"\">"+k+"</a>":"";}).filter(Boolean).join(", ");};
  if(Object.keys(pre).length||Object.keys(post).length)h+="<h4>How it connects</h4><p>"+(Object.keys(pre).length?"Builds on "+lk(pre)+". ":"")+(Object.keys(post).length?"Needed later for "+lk(post)+".":"")+"</p>";
  var hits=examHits(ids);
  if(hits.length)h+="<h4>Where it shows up in the exams</h4><div class=\"tablewrap\"><table><thead><tr><th>Paper</th><th>Questions</th><th>Points</th></tr></thead><tbody>"+hits.map(function(x){return "<tr><td>"+G.esc(x.t)+"</td><td>Q"+x.qs.join(", Q")+"</td><td>"+x.pts+(x.tot?" of "+x.tot:"")+"</td></tr>";}).join("")+"</tbody></table></div><p class=\"note\">Points count a whole question even if it also uses another chapter.</p>";
  h+="</div><p class=\"sum-lock\""+(ch.recall[p]?" hidden":"")+">Do step 1 first, then the summary opens. <button type=\"button\" class=\"btn ghost\" data-act=\"skip\">Open it anyway</button></p></section>";
  // step 3: check
  h+="<section class=\"card\"><div class=\"card-head\"><span class=\"badge\">3</span><h3>Chapter check</h3></div><p>"+Math.min(10,ts.length*2)+" questions mixed from all "+ts.length+" topics. Answer on paper, then grade yourself; your review schedule updates.</p><button type=\"button\" class=\"btn\" data-act=\"check\">Start the chapter check</button><div class=\"sess\"></div></section>";
  v.innerHTML=h;G.initViz(v);
  var ta=v.querySelector("textarea.recall");ta.value=ch.recall[p]||"";
  var tm=null;ta.addEventListener("input",function(){clearTimeout(tm);tm=setTimeout(function(){ch.recall[p]=ta.value;chSave();v.querySelector(".rc-saved").textContent="Saved";},500);});
  function openSum(){v.querySelector(".sum-body").hidden=false;v.querySelector(".sum-lock").hidden=true;}
  v.querySelector("[data-act=cmp]").addEventListener("click",function(){ch.recall[p]=ta.value;chSave();openSum();if(sampleFn&&ta.value.trim().length>20)v.querySelector("[data-act=fb]").hidden=false;v.querySelector(".sumcard").scrollIntoView({block:"start"});});
  v.querySelector("[data-act=skip]").addEventListener("click",openSum);
  var fbBtn=v.querySelector("[data-act=fb]");if(sampleFn&&ch.recall[p]&&ch.recall[p].trim().length>20)fbBtn.hidden=false;
  fbBtn.addEventListener("click",function(){
    var out=v.querySelector(".rc-fb");fbBtn.disabled=true;out.innerHTML="<p class=\"gen-wait\">Claude is comparing your recall with the chapter…</p>";
    var key=ts.map(function(t){return t.id+" "+G.plain(t.title)+": "+G.plain(t.nutshell);}).join("\n");
    var prompt="You are a strict but kind university tutor. A first-year student wrote, from memory, everything they remember about the chapter \""+p+"\". Compare it with the chapter's key points.\n\nKEY POINTS:\n"+key+"\n\nSTUDENT'S RECALL:\n"+ta.value.slice(0,4000)+"\n\nReply in at most 8 short lines, plain text, no preamble, in this order: one line on what they got right; then the most exam-relevant points they missed (name the topic id); then anything they stated wrongly, corrected. Use **bold** for key terms. Do not repeat the key points list.";
    sampleFn(prompt,{cache:false}).then(function(r){out.innerHTML="<div class=\"note\">"+(r.text||"").split(/\n+/).filter(function(x){return x.trim();}).map(function(x){return "<p>"+G.fmt(x.replace(/^[-•*]\s*/,""))+"</p>";}).join("")+"</div>";fbBtn.disabled=false;})
      .catch(function(e){out.innerHTML="<div class=\"err\">"+(e&&e.code==="rate_limited"?"Claude is busy. Try again in a minute.":"Claude could not give feedback this time.")+"</div>";fbBtn.disabled=false;});
  });
  v.querySelector("[data-act=check]").addEventListener("click",function(e){
    e.target.hidden=true;var items=[];ts.forEach(function(t){items=items.concat(cardsFor(t,2));});items=interleave(items).slice(0,10);
    session(v,items,{grade:true,after:function(){var right=0,n=0;/* score from schedule results */ts.forEach(function(t){var r=st.rv[t.id];if(r&&r.hist&&r.hist.length&&r.hist[r.hist.length-1][0]===iso(today())){n++;if(r.hist[r.hist.length-1][1]===2)right++;}});ch.check[p]=[iso(today()),right+" of "+n+" topics fully right"];chSave();sumTicks();}});
  });
  sumTicks();
}
var sampleFn=null;
if(window.claude&&typeof window.claude.use==="function"){window.claude.use("sample").then(function(s){if(s)sampleFn=s;}).catch(function(){});}
function onRoute(h){
  var v=document.getElementById("v-"+h);
  if(h==="plan")planView(v);
  else if(h==="review")reviewView(v);
  else if(h==="mixed")mixedView(v);
  else if(h==="exam")examView(v);
  else if(h.indexOf("sum-")===0&&v){var p=partsList()[+h.slice(4)-1];if(p)summaryView(v,p);}
  else if((S.views||[]).some(function(x){return x.id===h;})){(S.views||[]).filter(function(x){return x.id===h;})[0].render(v);}
  else{var sb=document.querySelector("#v-"+h+" .studied");if(sb&&sb._paint)sb._paint();}
  badge();sumTicks();
}
window.STUDY={isStudied:function(id){return !!st.rv[id];},grade:function(id,g){var t=G.topicById(id);if(t)grade(t,g);},interleave:interleave,session:function(v,items,o){session(v,items,o||{});},init:function(g){G=g;S=window.SUBJECT||{};KEY=g.key;load();},sideTop:sideTop,partEnd:partEnd,homeTop:homeTop,topicTop:topicTop,topicBottom:topicBottom,onRoute:onRoute};
})();
