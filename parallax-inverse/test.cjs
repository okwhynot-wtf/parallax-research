'use strict';
const path=require('path'),assert=require('assert/strict'),{pathToFileURL}=require('url');
let chromium;
try {({chromium}=require('playwright'))} catch {({chromium}=require('../hopf-loom/node_modules/playwright'))}
(async()=>{
 const b=await chromium.launch({headless:true});
 const page=await b.newPage({viewport:{width:1450,height:910},acceptDownloads:true});
 const errors=[];page.on('pageerror',e=>errors.push(String(e)));
 await page.goto(pathToFileURL(path.resolve(__dirname,'Parallax-II.html')).href);
 async function flush(){await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve(true)))))}
 async function click(selector){await page.click(selector);await flush()}
 async function get(selector){return page.textContent(selector)}
 async function enter(f){
   await page.fill('#fraction',f);
   await page.press('#fraction','Enter');await flush();
 }
 const pixels=()=>page.evaluate(()=>{
   const c=document.getElementById('art');
   const rgba=c.getContext('2d').getImageData(0,0,c.width,c.height).data;
   return crypto.subtle.digest('SHA-256',rgba).then(x=>Array.from(new Uint8Array(x)).join('-'))
 });
 await flush();assert.equal(await page.inputValue('#fraction'),'2/7');
 assert.equal(await get('#moment'),'-75/511');
 if(process.env.CAPTURE)await page.screenshot({path:path.join(__dirname,'Parallax-II.png'),fullPage:true});
 for(let view of ['#X','#Y','#Z','#diag']){
   await click('#thread');await click(view);let a=await pixels();
   await click('#dust');await click(view);let d=await pixels();
   assert.equal(a===d,view!=='#diag');
 }
 await click('#thread');await click('#line');let a=await pixels();
 await click('#break');await click('#line');
 assert.equal(await pixels(),a);
 assert.equal(await get('#property'),'Cantor dust');
 await click('#inspect');assert.match(await get('#name'),/Level 5/);assert.notEqual(await pixels(),a);
 await click('#inspect');assert.match(await get('#inspect'),/5/);
 await click('#hold');assert.equal(await get('#property'),'414,836,944 components');
 assert.equal(await page.inputValue('#fraction'),'32775/114688');
 await click('#repeat');assert.equal(await page.inputValue('#fraction'),'4794514/16777215');
 await enter('1/3');assert.equal(await get('#property'),'Path connected');assert.equal(await get('#moment'),'-25/171');
 await enter('20/63');assert.equal(await get('#property'),'Cantor dust');assert.equal(await get('#shadows'),'Match Thread');
 await click('#thread');await click('#digits .column:nth-child(2) button:nth-child(4)');await click('#hold');
 assert.equal(await get('#property'),'298 components');
 let p=await page.inputValue('#fraction');
 await page.selectOption('#quantity','moment');
 const m=await page.inputValue('#fraction');
 await click('#dust');await enter(m);assert.equal(await get('#property'),'298 components');
 await page.selectOption('#quantity','position');assert.equal(await page.inputValue('#fraction'),p);
 await enter('5/7');assert.equal(await get('#name'),'Reflected Thread');assert.equal(await get('#shadows'),'Differ from Thread');
 await click('#shadow');assert.equal(await page.inputValue('#fraction'),'2/7');
 await enter('1/2');assert.ok(await page.isVisible('#warn'));assert.equal(await get('#name'),'Thread');
 await enter('3/7');assert.equal(await get('#name'),'Reflected Dust');
 await page.selectOption('#quantity','moment');
 assert.equal(await page.inputValue('#fraction'),'411/511');await enter('0/1');assert.ok(await page.isVisible('#warn'));
 await enter('−75/511');assert.equal(await get('#name'),'Thread');await enter('-411/511');assert.equal(await get('#name'),'Dust');
 const total=await page.evaluate(()=>{
   let n=0;
   for(const prefix of ['','3','22224','254354354235']){
     for(const period of ['2','3','4','5','25','24','253','2253452433','23245352','2534243525']){
       pre=prefix;cycle=period;
       const P=hit(0),M=moment(),key=word(0,60);
       for(const type of ['position','moment']){
         pre='';cycle='2';document.getElementById('quantity').value=type;
         decode(type==='position'?P:M);
         if(word(0,60)!==key||hit(0)!==P||moment()!==M||!document.getElementById('warn').hidden)throw Error('Round trip mismatch: '+key);
         n++
       }
     }
   }
   return n
 });
 assert.equal(total,80);
 console.log('PASS. Three exact image comparisons and oblique difference, hidden break, component counts and 80 fraction and moment round trips.');
 await click('#thread');await click('#more');
 assert.equal(await page.locator('article h2').count(),12);
 await click('#close');await click('#orbit');await page.waitForTimeout(180);assert.ok(await page.evaluate(()=>yaw>home[0]));
 await click('#oblique');const saving=page.waitForEvent('download');await click('#save');const saved=await saving;
 assert.equal(await saved.failure(),null);
 for(const [width,height] of [[1440,900],[1280,720],[940,680],[768,850],[390,844],[320,650]]){
   await page.setViewportSize({width,height});await flush();
   await click('#break');await click('#inspect');
   const layout=await page.evaluate(()=>({
     width:document.documentElement.scrollWidth,
     visible:document.getElementById('art').getBoundingClientRect().height>180,
     controls:[...document.querySelectorAll('#digits button')].every(e=>e.offsetWidth>=25)
   }));
   assert.ok(layout.width<=width&&layout.visible&&layout.controls, JSON.stringify([width,layout]));
 }
 assert.deepEqual(errors,[]);
 await b.close();console.log('PASS. Notes, orbit, save and six layout sizes. No page errors.')
})().catch(e=>{console.error(e);process.exit(1)})
