// node gridw.js <path>... : width/left of the Featured In The Media logo grid + first cell width at 1440 and 1920, mobile section height
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const path of process.argv.slice(2)) for(const w of [1440,1920,390]){const p=await b.newPage({viewport:{width:w,height:900}});
 await p.goto('https://marketixdigital.com.au'+path+'?gw='+Date.now(),{waitUntil:'load',timeout:90000});
 await p.addStyleTag({content:'*{content-visibility:visible!important}'});await p.waitForTimeout(600);
 const r=await p.evaluate(()=>{const secs=[...document.querySelectorAll('[data-elementor-type="wp-page"] > .e-con')];
   const s=secs.find(x=>/As Featured In The Media/.test(x.textContent));if(!s)return 'none';
   const img=s.querySelector('.elementor-widget-image');const grid=img.parentElement.closest('.e-con');const gr=grid.getBoundingClientRect();
   return `grid ${Math.round(gr.width)}px @x=${Math.round(gr.left)} | cell ${Math.round(img.getBoundingClientRect().width)}px | logos ${s.querySelectorAll('.elementor-widget-image').length} | section h ${Math.round(s.getBoundingClientRect().height)}`});
 console.log(String(w).padEnd(5),path.padEnd(36),r);await p.close()}
await b.close()})()
