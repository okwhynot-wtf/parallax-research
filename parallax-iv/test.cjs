'use strict';
const {pathToFileURL}=require('url'),path=require('path'),assert=require('assert/strict');
let chromium;
try{({chromium}=require('playwright'))}catch{({chromium}=require('../hopf-loom/node_modules/playwright'))}
(async()=>{
 const browser=await chromium.launch({headless:true});
 try{
 const page=await browser.newPage({viewport:{width:1480,height:912},reducedMotion:'reduce',acceptDownloads:true});
 const errors=[];page.on('pageerror',e=>errors.push(e.stack||e.message));
 page.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
 const flush=()=>page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true)))));
 const click=async q=>{await page.click(q,{timeout:5000});await flush()};
 const shot=async name=>{if(process.env.CAPTURE)await page.screenshot({path:path.join(__dirname,name+'.png'),fullPage:true})};
 const canvasHash=()=>page.evaluate(async()=>{
  const g=$('art'),buf=g.getContext('2d').getImageData(0,0,g.width,g.height).data;
  if(!buf.some((x,j)=>j%4===0&&x>80))throw Error('Empty canvas');
  return [...new Uint8Array(await crypto.subtle.digest('SHA-256',buf))].join('-')
 });
 await page.goto(pathToFileURL(path.resolve(__dirname,'Parallax-IV.html')).href);await flush();
 assert.deepEqual(errors,[]);await shot('Parallax-IV');
 let checks=await page.evaluate(()=>{
   let single=0,faces=0,periods=0,slopes=0,positions=0;
   for(let bit=0;bit<2;bit++){
     const S=masks[bit],s=String(bit);
     for(const v of S){
       const r=decodePoint(exact([],[v]));
       if(r.pre!==''||r.period!==s)throw Error('Fixed digit mismatch '+v);
       single++;
       for(let k=0;k<3;k++){
         const p=v.slice();p[k]++;
         if(p[k]>=91||label.get(pack(p))!==s)continue;
         const end=b=>{const a=[90,b===0?73:38,45];return a.slice(3-k).concat(a.slice(0,3-k))};
         const q=decodePoint(exact([v],[end(1-bit),end(bit)]));
         if(q.count!==2||q.pre!==''||q.period!==s+String(1-bit))throw Error('Boundary mismatch '+v+' '+k);
         faces++
       }
     }
   }
   for(let len=1;len<=10;len++)for(let i=0;i<2**len;i++){
      const w=i.toString(2).padStart(len,'0'),f=samplePoint(w);
      if(digitsOf(decodePoint(f),35)!==expand(w,35))throw Error('Word mismatch');
      const contact=decodePoint(facePoint(w));
      if(digitsOf(contact,35)!==expand(w,35)||contact.count!==2)throw Error('Boundary mismatch');
      periods++
   }
   for(let q=1;q<=16;q++)for(let p=0;p<=q;p++){
     if(gcd(p,q)!==1)continue;
     const w=slope(p,q);slopes++;
     for(let m=0;m<w.length;m++){
       const f=samplePoint(w.slice(m)+w.slice(0,m)),digits=digitsOf(decodePoint(f),512);
       const c=recover(digits).candidates;
       if(c.length!==1||c[0][0]!==p||c[0][1]!==q)throw Error('Slope mismatch');
       positions++
     }
   }
   return {single,faces,periods,slopes,positions}
 });
 console.log(checks);assert.equal(checks.single,6792);assert.equal(checks.faces,6876);
 await click('[data-pair="0"]');const a=await canvasHash();await click('[data-pair="1"]');
 assert.notEqual(await canvasHash(),a);
 for(const ax of 'XYZ'){
   await click('[data-axis="'+ax+'"]');await click('[data-pair="0"]');const h=await canvasHash();
   await click('[data-pair="1"]');assert.equal(await canvasHash(),h,'Axial view '+ax);
 }
 await click('#home');await click('#focusLink');await click('[data-detail="rings"]');
 await click('#disk');await shot('Linked-loops');
 await click('#refine');
 assert.deepEqual(await page.evaluate(()=>[0,1].map(b=>route(b,true).length)),[3780,4186]);
 await click('[data-tab=decode]');await click('#boundary');
 assert.match(await page.textContent('#seam'),/Two valid/);await shot('Reader');
 const saved=await page.evaluate(()=>fields());
 await click('#example');assert.equal(await page.textContent('#decoded'),'Repeating block 0');
 assert.equal(await page.inputValue('#z'),'1/2');
 await click('#example');assert.equal(await page.textContent('#decoded'),'Repeating block 1');
 assert.equal(await page.inputValue('#z'),'8/9');
 await page.fill('#word','111');await click('#generate button');
 assert.equal(await page.textContent('#decoded'),'Repeating block 1');
 for(let i=0;i<3;i++)await page.fill('#'+'xyz'[i],saved[i]);
 await click('#addresses .primary');assert.equal(await page.textContent('#decoded'),'Repeating block 01011');
 await page.fill('#x','1/0');await click('#addresses .primary');assert.match(await page.textContent('#error'),/between/);
 for(let a of 'xyz')await page.fill('#'+a,'0');
 await click('#addresses .primary');assert.match(await page.textContent('#error'),/outside/);
 await click('#sample');await click('#art');assert.equal(await page.textContent('#error'),'');
 await click('[data-tab=lost]');await click('#longer');
 assert.equal(await page.textContent('#report'),'Recovered slope 5/13');
 await click('#erase');assert.equal(await page.textContent('#report'),'Recovered slope 5/13');
 await click('#reveal');await shot('Lost-depth');
 await click('#mystery');await click('#longer');assert.match(await page.textContent('#report'),/^Recovered/);
 await click('#notes');assert.equal(await page.locator('article h2').count(),10);
 await click('#close');
 const [dl]=await Promise.all([page.waitForEvent('download'),click('#save')]);assert.equal(await dl.failure(),null);
 for(const width of [390,810,1024]){
   await page.setViewportSize({width,height:850});
   for(const t of ['paths','decode','lost']){
     await click('[data-tab='+t+']');
     assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),true,'overflow at '+width+' '+t);
     await canvasHash();
   }
 }
 await page.emulateMedia({reducedMotion:'no-preference'});
 await click('[data-tab="paths"]');await click('#focusLink');
 await page.waitForFunction(()=>focus===1&&travel===null);
 assert.deepEqual(errors,[]);
 console.log('PASS. All coordinate cases, slope tests, XYZ pixel equality, controls, zoom, mobile, notes and download.')
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
