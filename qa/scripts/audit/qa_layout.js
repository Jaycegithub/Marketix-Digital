// node qa_layout.js pages.json out.jsonl : every page at 1440 / 768 / 390 - JS errors, overflow, broken images, fonts, placeholder/debug text, dead buttons
const {chromium}=require('playwright');const fs=require('fs');
const pages=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];
const VP=[['desktop',1440,900],['tablet',768,1024],['mobile',390,844]];
const BAD=/lorem ipsum|add your heading text here|i am text block|click edit button|sample text|\bTODO\b|\bTBD\b|\btest(ing)? (page|content|post)\b|\[insert|\bxxx+\b|Fatal error|Warning: |Notice: |Deprecated: |Undefined (index|variable|array key)|\bNaN\b|\bundefined\b|\{\{|\}\}|dev\.marketix/i;
(async()=>{const b=await chromium.launch();
 for(const [vn,w,h] of VP){const ctx=await b.newContext({viewport:{width:w,height:h},userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130 Safari/537.36 MXQA'});
  for(const url of pages){const p=await ctx.newPage();const errs=[];
   p.on('pageerror',e=>errs.push('pageerror: '+String(e.message).slice(0,150)));
   p.on('console',m=>{if(m.type()==='error'&&!/^%c/.test(m.text())&&!/Permissions policy/.test(m.text()))errs.push('console: '+m.text().slice(0,150))});
   p.on('requestfailed',r=>{const u=r.url();if(/marketixdigital/.test(u))errs.push('reqfail: '+u.slice(0,120)+' '+(r.failure()||{}).errorText)});
   p.on('response',r=>{if(r.status()>=400&&/marketixdigital\.com\.au/.test(r.url()))errs.push('http'+r.status()+': '+r.url().slice(0,120))});
   let res={vp:vn,url};
   try{const r=await p.goto(url,{waitUntil:'load',timeout:90000});res.status=r&&r.status();
    await p.mouse.move(100,100);
    await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=800){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}window.scrollTo(0,0)});
    await p.waitForTimeout(1000);
    Object.assign(res,await p.evaluate(BADs=>{const BAD=new RegExp(BADs,'i');const vw=document.documentElement.clientWidth;
     const over=document.documentElement.scrollWidth-vw;
     const wide=[];if(over>1){document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>vw+2&&r.width>0&&getComputedStyle(e).position!=='fixed'&&wide.length<3){let c=e.closest('.elementor-element');wide.push((c?c.dataset.id:'')+' '+e.tagName+'.'+String(e.className).slice(0,40)+' r='+Math.round(r.right))}})}
     const imgs=[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.offsetParent&&!/data:/.test(i.currentSrc||i.src)).map(i=>((i.currentSrc||i.src||i.getAttribute('data-src')||'nosrc')+' '+(i.closest('.elementor-element')||{dataset:{}}).dataset.id).slice(-80));
     const txt=document.body.innerText;const bad=[];let m;const re=new RegExp(BAD.source,'gi');while((m=re.exec(txt))&&bad.length<5){bad.push(txt.slice(Math.max(0,m.index-40),m.index+40).replace(/\s+/g,' '))}
     const dead=[...document.querySelectorAll('a.elementor-button, .elementor-button-wrapper a, a.elementor-cta')].filter(a=>a.offsetParent&&(!a.getAttribute('href')||a.getAttribute('href')==='#')).map(a=>a.innerText.trim().slice(0,40));
     const forms=[...document.querySelectorAll('form.elementor-form')].map(f=>({name:f.getAttribute('name'),pageurl:!!f.querySelector('[name="form_fields[page_url]"]'),hp:!!f.querySelector('[name="form_fields[field_hp]"]'),btn:!!f.querySelector('button[type=submit]')}));
     const h1=document.querySelectorAll('h1').length;
     const font=document.fonts.check('16px Poppins');
     const tiny=[...document.querySelectorAll('p,li,a,span,h1,h2,h3,h4,h5,h6')].filter(e=>e.offsetParent&&e.childElementCount===0&&e.innerText.trim().length>3&&parseFloat(getComputedStyle(e).fontSize)<11).length;
     return {over,wide,imgs,bad,dead,forms,h1,font,tiny}},BAD.source));
   }catch(e){res.error=String(e.message).slice(0,150)}
   res.errs=[...new Set(errs)].slice(0,6);fs.appendFileSync(out,JSON.stringify(res)+'\n');await p.close();await new Promise(r=>setTimeout(r,300));}
  await ctx.close();}
 await b.close();})();
