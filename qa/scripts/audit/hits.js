const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1350,height:900}});
const hits=[];
p.on('request',r=>{const u=r.url();if(/google-analytics\.com|analytics\.google\.com|googleadservices|googleads\.g\.doubleclick|google\.com\/(pagead|ccm)|bat\.bing\.com\/action|facebook\.com\/tr|gtm\.js|gtag\/js/.test(u)){const q=new URL(u);const pd=r.postData()||'';hits.push([q.host+q.pathname,q.searchParams.get('tid')||q.searchParams.get('id')||'',q.searchParams.get('en')||'',(pd.match(/en=[a-z_]+/g)||[]).join(',')].join(' '))}});
await p.goto(process.argv[2],{waitUntil:'load'});await p.mouse.move(200,200);await p.mouse.wheel(0,400);await p.waitForTimeout(8000);
const tel=await p.$('a[href^="tel:"]');if(tel){await tel.evaluate(a=>a.addEventListener('click',e=>e.preventDefault(),{once:true}));await tel.click({force:true}).catch(()=>{});await p.waitForTimeout(3000)}await p.goto("about:blank");await p.waitForTimeout(2000);
console.log(hits.join('\n'));
const ck=await p.context().cookies();console.log('cookies:',ck.map(c=>c.name).join(' '));await b.close()})();
