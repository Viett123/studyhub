/* Study Hub loader: one artifact, many subjects.
   The chosen subject is kept in localStorage; switching subjects reloads the page with that subject's files,
   so every subject runs on the same engine (app.js, study.js, viz.js) with its own data and progress. */
(function(){
"use strict";
var SUBJECTS=[
  {id:"ca",name:"Computer Architecture",short:"Comp. Arch.",mono:"CA",key:"cag",hue:"indigo",exam:"2026-12-23",time:"9:30",len:120,
   sub:"Lectures 1–12 and both exercise sheets",method:"Exact procedures: generated questions with code-checked answers, K-maps, MIPS.",
   files:["ca/tools-ca.js","mipstrace.js","dpath.js","ca/subject.js","viz.js","schem.js","circuits.js","study.js","ca/topics-ca1.js","ca/topics-ca2.js","ca/topics-ca3.js","ca/course-part1.js","ca/course-mips.js","ca/topics-ca4.js","ca/topics-ca5.js","ca/course-proc.js","ca/topics-board.js","ca/gen.js","app.js"]},
  {id:"algebra",name:"Algebra",short:"Algebra",mono:"Σ",key:"lrg",hue:"violet",exam:"2026-12-28",time:"9:30",len:90,
   sub:"Logic, relations, number theory and linear algebra",method:"Past papers, textbook practice and proofs in the teacher's format.",
   files:["algebra/subject.js","viz.js","study.js","algebra/topics-logic.js","algebra/topics-relations.js","algebra/topics-class.js","algebra/topics-visual.js","algebra/topics-nt.js","algebra/topics-la.js","algebra/topics-exam.js","algebra/topics-books.js","algebra/topics-board2.js","algebra/tools-math.js","app.js"]},
  {id:"ics",name:"Introduction to CS",short:"Intro CS",mono:"CS",key:"ics1",hue:"amber",exam:"2026-12-30",time:"9:30",len:90,sub:"Weeks 1–8 and the IoT lectures, final 80%",
   files:["ca/tools-ca.js","ics/subject.js","viz.js","schem.js","circuits.js","study.js","ics/topics-1.js","ics/topics-2.js","ics/topics-3.js","ics/topics-4.js","ics/mcq-bank.js","prog/mcq.js","ics/drill-gens.js","drills.js","app.js"],method:"Definitions, comparisons and calculations: a 208-question bank plus endless code-checked number drills."},
  {id:"calc",name:"Calculus",short:"Calculus",mono:"∫",key:"calc1",hue:"teal",exam:"2027-01-04",time:"9:30",len:90,sub:"All seven slide chapters, final 100%",
   files:["calc/mathx.js","calc/tools-calc.js","calc/subject.js","viz.js","study.js","calc/topics-1.js","calc/topics-2.js","calc/topics-3.js","calc/topics-4.js","calc/topics-board.js","calc/drill-gens.js","drills.js","app.js"],method:"Worked example, then the same method with new numbers: 23 code-checked drill types, a grapher, two 90-minute mocks, plus the past paper shown in class."},
  {id:"law",name:"Law and Data Protection",short:"Law",mono:"§",key:"law1",hue:"rose",exam:"2027-01-05",time:"13:30",len:90,sub:"Chapters 1–6: law, the state, the GDPR",
   files:["law/subject.js","viz.js","study.js","law/topics-1.js","law/topics-2.js","law/topics-3.js","law/mcq-bank.js","prog/mcq.js","app.js"],method:"Article cards, scenarios in four steps (issue, rule, apply, conclusion), a 124-question classification bank. Revision only: no assignment help."},
  {id:"prog",name:"Programming 1 (C)",short:"Programming",mono:"C",key:"pg1",hue:"sky",exam:"2027-01-07",time:"13:30",len:120,sub:"50-question multiple-choice final, open book",
   files:["prog/subject.js","viz.js","study.js","prog/topics-c.js","prog/topics-board.js","prog/mcq-bank.js","prog/mcq.js","app.js"],method:"Predict-the-output tracing, memory diagrams, a timed 50-question bank checked by compiling."},
];
function $(id){return document.getElementById(id);}
function get(k){try{var v=localStorage.getItem(k);return v?JSON.parse(v):null;}catch(e){return null;}}
function set(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c];});}
var reduce=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;

var cur=get("hub-subject")||"home";
var subj=SUBJECTS.filter(function(s){return s.id===cur&&!s.soon;})[0];
if(!subj)cur="home";

/* ---------- header tabs ---------- */
function tabs(){
  var nav=$("subjTabs"),h="<button type=\"button\" class=\"stab"+(cur==="home"?" on":"")+"\" data-go=\"home\"><span class=\"stab-m\">⌂</span><span>Home</span></button>";
  SUBJECTS.forEach(function(s){h+="<button type=\"button\" class=\"stab hue-"+s.hue+(cur===s.id?" on":"")+(s.soon?" soon":"")+"\" data-go=\""+s.id+"\""+(s.soon?" title=\"Guide coming soon\"":"")+(cur===s.id?" aria-current=\"page\"":"")+"><span class=\"stab-m\">"+esc(s.mono)+"</span><span>"+esc(s.short)+"</span></button>";});
  nav.innerHTML=h;
  nav.addEventListener("click",function(e){var b=e.target.closest("[data-go]");if(!b)return;var id=b.dataset.go;var s=SUBJECTS.filter(function(x){return x.id===id;})[0];
    if(s&&s.soon){toast(s.name+": the guide is being built. Your materials are in.");return;}go(id);});
  var on=nav.querySelector(".on");if(on&&on.scrollIntoView)setTimeout(function(){on.scrollIntoView({inline:"center",block:"nearest"});},50);
}
function go(id,hash){
  if(id===cur&&!hash){if(id==="home")return;location.hash="home";return;}
  set("hub-subject",id);if(hash)set("hub-goto",hash);else set("hub-goto",null);
  document.body.classList.add("leaving");
  setTimeout(function(){try{history.replaceState(null,"",location.pathname+location.search);}catch(e){}location.reload();},reduce?0:220);
}
window.HUB={go:go,subjects:SUBJECTS,current:cur};
$("brandHome").addEventListener("click",function(){go("home");});

var toastT=null;
function toast(msg){var t=$("hubToast");if(!t){t=document.createElement("div");t.id="hubToast";t.className="toast";t.setAttribute("role","status");document.body.appendChild(t);}
  t.textContent=msg;t.classList.add("show");clearTimeout(toastT);toastT=setTimeout(function(){t.classList.remove("show");},2600);}
window.HUB.toast=toast;

/* ---------- theme on the home page (app.js handles it inside a subject) ---------- */
function homeTheme(){
  var box=$("themeBox"),saved=get("guide-theme");if(saved==="sage"||saved==="paper")saved="light";
  function apply(t){if(t)document.documentElement.setAttribute("data-reading",t);else document.documentElement.removeAttribute("data-reading");
    box.querySelectorAll("button").forEach(function(b){b.setAttribute("aria-pressed",String((b.dataset.t==="auto"&&!t)||b.dataset.t===t));});}
  apply(saved);
  box.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var t=b.dataset.t==="auto"?null:b.dataset.t;set("guide-theme",t);apply(t);});
}

/* ---------- home dashboard ---------- */
function today(){var d=new Date();d.setHours(0,0,0,0);return d;}
function daysTo(iso){if(!iso)return null;var p=iso.split("-");var d=new Date(+p[0],+p[1]-1,+p[2]);return Math.round((d-today())/864e5);}
function fmtDate(iso){if(!iso)return "date to confirm";var p=iso.split("-");return new Date(+p[0],+p[1]-1,+p[2]).toLocaleDateString("en-GB",{weekday:"short",day:"numeric",month:"short"});}
function ring(frac,label,sub){
  var r=30,c=2*Math.PI*r,off=c*(1-Math.max(0,Math.min(1,frac)));
  return "<div class=\"ring\"><svg viewBox=\"0 0 72 72\" width=\"72\" height=\"72\" aria-hidden=\"true\"><circle cx=\"36\" cy=\"36\" r=\""+r+"\" class=\"ring-bg\"/><circle cx=\"36\" cy=\"36\" r=\""+r+"\" class=\"ring-fg\" style=\"stroke-dasharray:"+c.toFixed(1)+";--off:"+off.toFixed(1)+";--full:"+c.toFixed(1)+"\"/></svg><span class=\"ring-t\"><b>"+label+"</b>"+(sub?"<small>"+sub+"</small>":"")+"</span></div>";
}
function isoOf(d){return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");}
function sById(id){return SUBJECTS.filter(function(s){return s.id===id;})[0];}
function planHTML(){
  var P=window.HUB_PLAN||{},t=today(),key=isoOf(t),day=P[key];
  var h="<h3 class=\"hub-h\">Today's plan</h3>";
  if(!day){h+="<div class=\"plan-card\"><p class=\"plan-empty\">"+(key>"2027-01-07"?"All exams are done. Well played.":"No plan for today yet.")+"</p></div>";}
  else{var mins=day.reduce(function(n,b){return n+(Array.isArray(b)?b[1]:0);},0);
    h+="<div class=\"plan-card\"><p class=\"plan-sum\">About <b>"+(Math.round(mins/30)/2)+" hours</b> of study, plus 15 minutes of due reviews to start.</p><ol class=\"plan-list\">"+day.map(function(b,i){
      if(!Array.isArray(b)){var s=sById(b.exam);return "<li class=\"plan-exam hue-"+s.hue+"\" style=\"--i:"+i+"\"><span class=\"smono sm\">"+esc(s.mono)+"</span><span class=\"plan-what\"><b>Exam: "+esc(s.name)+"</b><span>"+esc(s.time)+" · "+s.len+" minutes · onsite, VGU</span></span><span class=\"plan-luck\">Good luck</span></li>";}
      var s2=sById(b[0]);return "<li class=\"hue-"+s2.hue+"\" style=\"--i:"+i+"\"><span class=\"smono sm\">"+esc(s2.mono)+"</span><span class=\"plan-what\"><b>"+esc(s2.short)+" · "+b[1]+" min</b><span>"+esc(b[2])+"</span></span>"+(s2.soon?"<span class=\"plan-soon\">Guide coming</span>":"<button type=\"button\" class=\"btn ghost\" data-open=\""+s2.id+"\">Open</button>")+"</li>";}).join("")+"</ol></div>";}
  // the next 14 days
  h+="<div class=\"days\" aria-label=\"The next two weeks\">";
  for(var k=0;k<14;k++){var d=new Date(t);d.setDate(t.getDate()+k);var kk=isoOf(d),dd=P[kk]||[],ex=dd.filter(function(b){return !Array.isArray(b);})[0];
    var subs=dd.filter(Array.isArray).sort(function(a,b){return b[1]-a[1];}).slice(0,3);
    h+="<div class=\"day"+(k===0?" now":"")+(ex?" ex hue-"+sById(ex.exam).hue:"")+"\" style=\"--i:"+k+"\" title=\""+esc(dd.filter(Array.isArray).map(function(b){return sById(b[0]).short+" "+b[1]+" min";}).join(", "))+"\"><span class=\"day-w\">"+d.toLocaleDateString("en-GB",{weekday:"short"})+"</span><span class=\"day-n\">"+d.getDate()+"</span>"+(ex?"<span class=\"day-ex\">"+esc(sById(ex.exam).mono)+" exam</span>":"<span class=\"day-dots\">"+subs.map(function(b){return "<i class=\"hue-"+sById(b[0]).hue+"\"></i>";}).join("")+"</span>")+"</div>";}
  h+="</div>";
  return h;
}
function renderHome(){
  document.body.classList.add("is-home");
  var hub=$("hub"),now=new Date(),hr=now.getHours(),greet=hr<12?"Good morning":hr<18?"Good afternoon":"Good evening";
  var live=SUBJECTS.filter(function(s){return !s.soon;});
  var sums={};live.forEach(function(s){sums[s.id]=get("hub-sum-"+s.key);});
  var exams=SUBJECTS.map(function(s){var e=(sums[s.id]&&sums[s.id].exam)||s.exam||null;return {s:s,e:e,d:daysTo(e)};});
  var nextEx=exams.filter(function(x){return x.d!==null&&x.d>=0;}).sort(function(a,b){return a.d-b.d;})[0];
  var due=live.reduce(function(n,s){return n+((sums[s.id]&&sums[s.id].due)||0);},0);
  var h="<section class=\"hero\"><div class=\"hero-l\"><p class=\"hero-date\">"+esc(now.toLocaleDateString("en-GB",{weekday:"long",day:"numeric",month:"long"}))+"</p><h2>"+greet+", Việt.</h2>"+
    "<p class=\"hero-sub\">"+(due?"You have <b>"+due+"</b> review"+(due>1?"s":"")+" due today. Start there, then learn something new.":"Nothing is due for review. A good day to learn a new topic.")+"</p>"+
    "<div class=\"hero-btns\">"+(due?"<button type=\"button\" class=\"btn big\" data-due>Start today's reviews</button>":"")+(nextEx&&!nextEx.s.soon?"<button type=\"button\" class=\"btn big"+(due?" ghost":"")+"\" data-open=\""+nextEx.s.id+"\">Continue "+esc(nextEx.s.short)+"</button>":"")+"</div></div>";
  if(nextEx){h+="<div class=\"hero-r count\"><span class=\"count-n\" data-count=\""+nextEx.d+"\">"+nextEx.d+"</span><span class=\"count-l\">day"+(nextEx.d===1?"":"s")+" until<br><b>"+esc(nextEx.s.name)+"</b><br>"+esc(fmtDate(nextEx.e))+"</span></div>";}
  h+="</section>";
  h+=planHTML();
  // subjects
  h+="<h3 class=\"hub-h\">Your subjects</h3><div class=\"sgrid\">";
  SUBJECTS.forEach(function(s,i){var m=sums[s.id];
    if(s.soon){h+="<article class=\"scard soon hue-"+s.hue+"\" style=\"--i:"+i+"\"><div class=\"scard-top\"><span class=\"smono\">"+esc(s.mono)+"</span><span class=\"pill\">Being built</span></div><h4>"+esc(s.name)+"</h4><p class=\"smeth\">"+esc(s.method)+"</p><p class=\"sfoot\">Materials received · exam "+esc(fmtDate(s.exam))+"</p></article>";return;}
    var frac=m&&m.total?m.studied/m.total:0,d=daysTo((m&&m.exam)||s.exam);
    h+="<article class=\"scard hue-"+s.hue+"\" style=\"--i:"+i+"\"><div class=\"scard-top\"><span class=\"smono\">"+esc(s.mono)+"</span>"+(m&&m.due?"<span class=\"pill due\">"+m.due+" due</span>":"")+"</div><h4>"+esc(s.name)+"</h4>"+
      "<div class=\"srow\">"+ring(frac,m?Math.round(frac*100)+"%":"New",m?m.studied+"/"+m.total:"")+"<div class=\"sstats\"><span><b>"+(m?m.exDone:0)+"</b> of "+(m?m.exTotal:"…")+" exercises</span><span>"+(d===null?"Exam date to confirm":d>=0?"<b>"+d+"</b> days to the exam":"Exam date passed")+"</span>"+(m&&m.next?"<span class=\"snext\">Next: "+esc(m.next)+" · "+esc((m.nextTitle||"").replace(/:.*$/,""))+"</span>":"")+"</div></div>"+
      "<p class=\"smeth\">"+esc(s.method)+"</p><div class=\"sbtns\"><button type=\"button\" class=\"btn\" data-open=\""+s.id+"\">"+(m&&m.studied?"Continue":"Start")+"</button>"+(m&&m.due?"<button type=\"button\" class=\"btn ghost\" data-review=\""+s.id+"\">Review</button>":"")+"</div></article>";});
  h+="</div>";
  // exam timeline
  var ordered=exams.slice().sort(function(a,b){return (a.d===null?999:a.d)-(b.d===null?999:b.d);});
  h+="<h3 class=\"hub-h\">Exam timeline</h3><ol class=\"tline\">"+ordered.map(function(x,i){return "<li style=\"--i:"+i+"\" class=\"hue-"+x.s.hue+(x.d!==null&&x.d>=0&&x.d<=14?" near":"")+"\"><span class=\"tdot\"></span><span class=\"tname\">"+esc(x.s.name)+"</span><span class=\"tdate\">"+(x.e?esc(fmtDate(x.e))+(x.s.time?", "+esc(x.s.time):"")+(x.d!==null&&x.d>=0?" · in "+x.d+" day"+(x.d===1?"":"s"):""):"date to confirm")+"</span></li>";}).join("")+"</ol>";
  h+="<h3 class=\"hub-h\">How a study day works</h3><div class=\"steps\"><div class=\"step\" style=\"--i:0\"><span>1</span><b>Reviews first</b><p>15 minutes of due reviews in every subject. Pulling things from memory is what makes them stick.</p></div><div class=\"step\" style=\"--i:1\"><span>2</span><b>One new topic</b><p>45–60 minutes: the definition, the worked example, then the exercises on paper.</p></div><div class=\"step\" style=\"--i:2\"><span>3</span><b>Practice elsewhere</b><p>30–45 minutes of questions in a different subject, mixed, before you check the answers.</p></div></div>";
  hub.innerHTML=h;hub.hidden=false;
  hub.addEventListener("click",function(e){var b=e.target.closest("[data-open],[data-review],[data-due]");if(!b)return;
    if(b.dataset.open)go(b.dataset.open);else if(b.dataset.review)go(b.dataset.review,"review");
    else{var first=live.filter(function(s){return sums[s.id]&&sums[s.id].due;})[0];if(first)go(first.id,"review");}});
  // count-up animation
  var cn=hub.querySelector("[data-count]");if(cn&&!reduce){var target=+cn.dataset.count,t0=null;var stepF=function(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/700);cn.textContent=String(Math.round(target*(1-Math.pow(1-p,3))));if(p<1)requestAnimationFrame(stepF);};cn.textContent="0";requestAnimationFrame(stepF);}
  homeTheme();
  $("brandSub").textContent="Việt · VGU Computer Science";
  document.title="Study Hub";
}

/* ---------- subject loading ---------- */
function loadSeq(files,done){var i=0;(function next(){if(i>=files.length){done();return;}var s=document.createElement("script");s.src=files[i++];s.onload=next;s.onerror=function(){$("bootText").textContent="Could not load "+files[i-1]+". Reload the page to try again.";};document.body.appendChild(s);})();}
function startSubject(){
  document.body.classList.add("is-subject","hue-"+subj.hue);
  $("brandSub").textContent=subj.name;document.title=subj.name+" · Study Hub";
  var goto=get("hub-goto");if(goto){set("hub-goto",null);try{history.replaceState(null,"","#"+goto);}catch(e){location.hash=goto;}}
  $("shell").hidden=false;
  $("bootText").textContent="Opening "+subj.name+"…";
  loadSeq(subj.files,function(){document.body.classList.remove("booting");});
}

tabs();
if(cur==="home"){renderHome();document.body.classList.remove("booting");}
else startSubject();
})();
