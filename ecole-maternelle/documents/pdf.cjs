// node pdf.cjs <dossier> [nom...] : convertit les pages HTML en PDF
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const d=path.resolve(process.argv[2]),n=process.argv.slice(3);const b=await chromium.launch();
for(const f of fs.readdirSync(d).filter(f=>f.endsWith('.html')&&(!n.length||n.some(x=>f.startsWith(x))))){const p=await b.newPage();await p.goto('file://'+path.join(d,f));await p.evaluate(()=>document.fonts.ready);
const t=await p.title();await p.pdf({path:path.join(d,f.replace('.html','.pdf')),printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:`<div style="font:7.5px Arial;width:100%;padding:0 16mm;display:flex;justify-content:space-between;color:#5f5850"><span>${t}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`});await p.close()}
await b.close()})()
