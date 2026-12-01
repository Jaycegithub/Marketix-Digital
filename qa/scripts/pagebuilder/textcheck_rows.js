// node textcheck_rows.js <name> <rows,comma> : every doc text block in those rows must appear on zz-preview-<name>
const {chromium}=require('playwright');const fs=require('fs');const {open}=require('./pw.js');
const norm=s=>s.replace(/[–—]/g,'-').replace(/…/g,'...').replace(/[‘’]/g,"'").replace(/[“”]/g,'"').replace(/ /g,' ').replace(/\s+/g,' ').trim().toLowerCase();
(async()=>{const [n,rs]=process.argv.slice(2);const rows=JSON.parse(fs.readFileSync(__dirname+`/${n}.json`));const b=await chromium.launch();
 const {c,p}=await open(b,`zz-preview-${n}`,1440,'tc');const txt=norm(await p.evaluate(()=>document.body.textContent));const miss=[];let total=0;
 for(const r of rs.split(',').map(Number)) for(const cell of rows[r]||[]) for(const bl of cell){const t=norm(bl.text||'');if(!t||t==='[image]')continue;total++;if(!txt.includes(t))miss.push(r+': '+bl.text.slice(0,90))}
 console.log(`== ${n}: ${total-miss.length}/${total} blocks found`);miss.forEach(m=>console.log('   MISSING',m));await b.close()})()
