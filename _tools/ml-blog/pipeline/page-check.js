const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
const root=process.argv[2], out=process.argv[3], slug=process.argv[5]||'ml-basics-06-cnn';
(async()=>{
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1280,height:900}});
 await p.route('**/*', r=>{ const u=new URL(r.request().url()); if(u.hostname!=='site.local') return r.abort();
   let f=path.join(root, decodeURIComponent(u.pathname)); if(f.endsWith('/')) f+='index.html';
   if(!fs.existsSync(f)) return r.fulfill({status:404,body:''});
   const ext=path.extname(f); const ct={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.svg':'image/svg+xml','.png':'image/png','.json':'application/json','.woff2':'font/woff2'}[ext]||'application/octet-stream';
   r.fulfill({status:200,body:fs.readFileSync(f),headers:{'content-type':ct}}); });
 await p.goto('http://site.local/posts/'+slug+'/'); await p.waitForTimeout(1500);
 await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>{i.loading='eager'; if(i.dataset.src) i.src=i.dataset.src;}));
 await p.waitForTimeout(3000);
 const rep=await p.evaluate(()=>{
   const r=[];
   document.querySelectorAll('article pre, article table, article .table-wrapper, article .highlight, article td.rouge-code').forEach(e=>{ const sc=e.closest('.code-header')?e:e; if(e.scrollWidth>e.clientWidth+2) r.push(['overflow',e.tagName,e.scrollWidth,e.clientWidth,e.textContent.slice(0,60).replace(/\n/g,' ')]); });
   document.querySelectorAll('article img').forEach(i=>{ if(!i.complete||i.naturalWidth===0) r.push(['badimg',i.src]); });
   return r; });
 console.log(JSON.stringify(rep,null,0));
 for (const [id,txt] of (JSON.parse(process.argv[4]||'[]'))) {
   const y = await p.evaluate(t=>{const all=[...document.querySelectorAll('h2, h3, p, blockquote, li, td, strong, code')]; const e=all.find(e=>e.textContent.includes(t)); if(!e) return null; return e.getBoundingClientRect().top+window.scrollY;}, txt);
   console.log(id,y); if(y===null) continue;
   await p.screenshot({path:`${out}/${id}.png`, fullPage:true, clip:{x:260,y:Math.max(0,y-80),width:760,height:1000}}); }
 await b.close();})();
