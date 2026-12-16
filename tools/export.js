// Export legacy hub data (topics, parts, prereqs, MCQ banks, mocks) to content/<course>.json
const fs=require('fs'),vm=require('vm'),path=require('path');
const HUB='/home/claude/guides/hub', OUT=path.join(__dirname,'..','content');
const L=fs.readFileSync(HUB+'/loader.js','utf8');
const ctx0=vm.createContext({});vm.runInContext(L.match(/var SUBJECTS=(\[[\s\S]*?\n\]);/)[1].replace(/^/,'this.SUBJECTS='),ctx0);
const SUBJECTS=ctx0.SUBJECTS;
const SKIP=/(^|\/)(app|viz|study|drills|schem|mipstrace|dpath|mcq|gen|drill-gens|tools-[a-z]+|mathx)\.js$/;
const index=[];
for(const s of SUBJECTS){
  const files=s.files.filter(f=>!SKIP.test(f));
  const el=()=>({style:{},classList:{add(){},remove(){}},appendChild(){},setAttribute(){},addEventListener(){}});
  const ctx={console,setTimeout(){},document:{addEventListener(){},querySelector(){return null},querySelectorAll(){return []},getElementById(){return null},createElement:el},navigator:{},localStorage:{getItem(){return null},setItem(){}},matchMedia(){return{matches:false}}};
  ctx.window=ctx;vm.createContext(ctx);
  for(const f of files){try{vm.runInContext(fs.readFileSync(HUB+'/'+f,'utf8'),ctx,{filename:f})}catch(e){console.error(s.id,f,e.message)}}
  const S=ctx.SUBJECT,T=ctx.TOPICS||[];
  const add=ctx.CLASS_ADD||{},vis=ctx.VISUALS||{};
  T.forEach(t=>{if(vis[t.id]){t.visual=vis[t.id].items;t.real=vis[t.id].real;}const x=add[t.id];if(x)['explain','example','exercises'].forEach(k=>{if(x[k])t[k]=(t[k]||[]).concat(x[k]);});});
  const order={};(S.parts||[]).forEach((p,i)=>order[p.name]=i);const orig=T.slice();
  T.sort((p,q)=>p.part!==q.part?(order[p.part]??99)-(order[q.part]??99):orig.indexOf(p)-orig.indexOf(q));
  const clean=JSON.parse(JSON.stringify({id:s.id,name:s.name,short:s.short,mono:s.mono,hue:s.hue,exam:s.exam,time:s.time,len:s.len,sub:s.sub,method:s.method,
    intro:S.homeSub,parts:(S.parts||[]).map(p=>p.name),prereq:S.prereq||{},mocks:S.exams||[],tools:(S.tools||[]).map(t=>({id:t.id,name:t.name})),toolLinks:S.toolLinks||{},
    topics:T,mcq:ctx.MCQ_BANK||[]}));
  if(s.id==="prog"){clean.len=90;s.len=90;}
  fs.writeFileSync(path.join(OUT,s.id+".json"),JSON.stringify(clean));
  index.push({id:s.id,name:s.name,short:s.short,mono:s.mono,hue:s.hue,exam:s.exam,time:s.time,len:s.len,topics:T.length,mcq:(ctx.MCQ_BANK||[]).length});
  console.log(s.id,T.length,'topics',(ctx.MCQ_BANK||[]).length,'mcq',(S.exams||[]).length,'mocks');
}
fs.writeFileSync(path.join(OUT,'index.json'),JSON.stringify(index,null,1));
