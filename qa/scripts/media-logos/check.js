// node check.js : screenshot "As Featured In The Media" on the live homepage (desktop + mobile) and list logo links
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const w of [1440,390]){const p=await b.newPage({viewport:{width:w,height:900}});
 await p.goto('https://marketixdigital.com.au/',{waitUntil:'load',timeout:90000});
 await p.addStyleTag({content:'*{content-visibility:visible!important}'});
 const h=await p.$('h2:has-text("As Featured In The Media")');const sec=await h.evaluateHandle(e=>e.closest('[data-elementor-type="wp-page"] > .e-con'));
 await sec.scrollIntoViewIfNeeded();await p.waitForTimeout(1500);
 const info=await sec.evaluate(s=>[...s.querySelectorAll('.elementor-widget-image')].map(x=>{const a=x.querySelector('a');const i=x.querySelector('img');const r=i.getBoundingClientRect();
   return (i.alt||'(no alt)')+' | '+Math.round(r.width)+'x'+Math.round(r.height)+' | '+(a?a.href.slice(0,60):'no link')}));
 if(w===1440) info.slice(-6).forEach(x=>console.log(x));
 await sec.screenshot({path:__dirname+'/featured_'+w+'.png'});await p.close()}
await b.close()})()
