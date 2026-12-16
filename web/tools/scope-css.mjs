// Build src/styles/legacy.css: old hub content styles scoped under .lx; token blocks -> tokens.css
import fs from 'fs'; import postcss from 'postcss'; import prefix from 'postcss-prefix-selector';
const H='/home/claude/guides/hub';
const src=['style.css','hub.css','theme.css'].map(f=>fs.readFileSync(`${H}/${f}`,'utf8')).join('\n');
const root=postcss.parse(src); const tokens=postcss.root();
root.walkRules(r=>{ if(r.parent.type==='atrule'&&/keyframes/.test(r.parent.name))return;
  if(/:root/.test(r.selector) && r.nodes.every(n=>n.type==='decl'&&n.prop.startsWith('--')||n.type==='decl'&&n.prop==='color-scheme')){
    const p=r.parent; const c=r.clone(); if(p.type==='atrule'){ let a=tokens.nodes.find(n=>n.type==='atrule'&&n.params===p.params); if(!a){a=p.clone({nodes:[]});tokens.append(a);} a.append(c);} else tokens.append(c); r.remove(); }});
root.walkAtRules('import',a=>a.remove());
const out=postcss([prefix({prefix:'.lx',transform(pfx,sel){ if(/^(html|body|:root)/.test(sel))return sel.replace(/^(html|body|:root)(\[[^\]]*\])*/,pfx); return pfx+' '+sel; }})]).process(root.toString(),{from:undefined}).css;
fs.mkdirSync('src/styles',{recursive:true});
fs.writeFileSync('src/styles/legacy.css',out); fs.writeFileSync('src/styles/tokens.css',tokens.toString());
console.log('legacy',out.length,'tokens',tokens.toString().length);
