/* Local shim: gives the classic hub the same window.claude.use("sample") API it had on claude.ai, backed by the local server. */
(function(){
async function sample(prompt,opts){opts=opts||{};
  var r=await fetch("/api/claude",{method:"POST",headers:{"content-type":"application/json"},signal:opts.signal,
    body:JSON.stringify({system:"You are a precise university tutor. Be direct and correct. Use plain text with **bold** for key terms.",messages:[{role:"user",content:String(prompt)}],max_tokens:3000})});
  if(!r.ok){var e=await r.json().catch(function(){return{error:"Request failed"}});throw new Error(e.error||"Request failed");}
  var rd=r.body.getReader(),dec=new TextDecoder(),text="";
  for(;;){var x=await rd.read();if(x.done)break;text+=dec.decode(x.value,{stream:true});if(opts.onText)opts.onText({text:text});}
  return {text:text};}
sample.json=async function(p,o){var r=await sample(p,o);var m=/\{[\s\S]*\}/.exec(r.text||"");return JSON.parse(m?m[0]:"null");};
window.claude={use:function(n){return n==="sample"?Promise.resolve(sample):Promise.reject(new Error("unsupported"));}};
})();
