const fs=require('fs');
const {mathjax}=require('mathjax-full/js/mathjax.js');
const {TeX}=require('mathjax-full/js/input/tex.js');
const {SVG}=require('mathjax-full/js/output/svg.js');
const {liteAdaptor}=require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler}=require('mathjax-full/js/handlers/html.js');
const {AllPackages}=require('mathjax-full/js/input/tex/AllPackages.js');
const ad=liteAdaptor(); RegisterHTMLHandler(ad);
const doc=mathjax.document('',{InputJax:new TeX({packages:AllPackages}),OutputJax:new SVG()});
const ent=s=>s.replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&amp;/g,'&').replace(/&quot;/g,'"').replace(/&#39;/g,"'");
for (const f of process.argv.slice(2)){
  const s=fs.readFileSync(f,'utf8'); const ex=[...s.matchAll(/\\\(([\s\S]*?)\\\)/g)].map(m=>[m[1],false]).concat([...s.matchAll(/\\\[([\s\S]*?)\\\]/g)].map(m=>[m[1],true]));
  let bad=0;
  for (const [t,d] of ex){ const n=doc.convert(ent(t),{display:d}); const h=ad.outerHTML(n); if(/merror|data-mjx-error/.test(h)){bad++; console.log('ERR',f.split('/').slice(-2)[0],JSON.stringify(t).slice(0,120));}}
  console.log(f.split('/').slice(-2)[0],'exprs',ex.length,'errors',bad);
}
