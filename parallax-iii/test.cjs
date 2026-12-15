'use strict';
const path=require('path'),assert=require('assert/strict'),{pathToFileURL}=require('url');
let chromium;
try {({chromium}=require('playwright'))}catch{({chromium}=require('../hopf-loom/node_modules/playwright'))}
(async()=>{
 const b=await chromium.launch({headless:true});
 try{
 const p=await b.newPage({viewport:{width:1550,height:978},acceptDownloads:true});
 const errors=[];
 p.on('pageerror',e=>errors.push(e.stack||e.message));
 await p.addInitScript(()=>{
  const create=CanvasRenderingContext2D.prototype.createImageData;
  CanvasRenderingContext2D.prototype.createImageData=function(w,h,...rest){
    if(!w||!h)throw new Error('Invalid buffer '+[w,h,innerWidth,innerHeight,this.canvas.id,document.querySelector('[data-tab][aria-pressed=true]')?.textContent]);
    return create.call(this,w,h,...rest)
  }
 });
 p.on('request',r=>{if(!r.url().startsWith('file:'))errors.push(r.url())});
 await p.goto(pathToFileURL(path.join(__dirname,'Parallax-III.html')).href);
 const flush=()=>p.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve(true)))));
 const click=async s=>{await p.click(s,{timeout:6000});await flush()};
 const val=s=>p.textContent(s);
 const ss=async f=>{if(process.env.CAPTURE)await p.screenshot({path:path.join(__dirname,f+'.png'),fullPage:true})};
 const matching=()=>p.evaluate(()=>{
    const grab=c=>c.getContext('2d').getImageData(0,0,c.width,c.height).data;
    const a=grab($('left')),b=grab($('right'));
    if(a.length!==b.length||!a.some((x,j)=>j%4===0&&x>60))return false;
    for(let i=0;i<a.length;i++)if(a[i]!==b[i])return false;
    return true
 });
 const noOverflow=async()=>assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 await flush();
 assert.deepEqual(errors,[]);
 assert.equal(await val('#heightVal'),'1/7');
 assert.equal(await val('#hitVal'),'4/7');
 await ss('Parallax-III');
 assert.equal(await p.evaluate(()=>centers('222').length/3),112**3);
 assert.equal(await p.evaluate(()=>[...owners].length),286);
 const words=await p.evaluate(()=>{
  let tests=0;
  for(let a of ['2345','24']){
   let all='',level=[''];
   for(let n=1;n<=6;n++){
    level=level.flatMap(w=>[...a].map(c=>w+c));
    for(let w of level){
      const k=BigInt(all.length);
      if(locate(w,a)!==k||sequence(k,w.length,a)!==w||toCode(toZ(w))!==w)throw Error('Word '+w);
      all+=w;tests++
    }
   }
   if(sequence(0n,all.length,a)!==all)throw Error('Unexpected concatenation');
   for(const [s,n] of Object.entries(DATA.zooms[a].depths)){
     if(locate(s,a)!==BigInt(n)||sequence(BigInt(n),s.length,a)!==s)throw Error('Large word '+s)
   }
  }
  return tests
 });
 assert.equal(words,5586);
 for(const a of 'XYZ'){
   await click('[data-axis='+a+']');
   assert.ok(await matching(),'Thread and Dust differ along '+a)
 }
 await click('#home');
 for(let [z,q] of [['2','2'],['3','5'],['5','3'],['1235','4253'],['123512351235','425342534253']]){
    await p.fill('#sample',z);await p.press('#sample','Enter');await flush();
    assert.ok((await val('#hitWord')).startsWith('0.'+q));
 }
 await p.fill('#sample','0');assert.equal(await p.locator('#sample').evaluate(e=>e.validity.valid),false);
 await p.fill('#sample','1');await p.press('#sample','Enter');await flush();
 await click('#enter');
 assert.equal(await val('#depth'),'0');
 await click('#thread');
 assert.equal(await val('#depth'),'6,372');assert.match(await val('#result'),/11 matching/);
 await ss('zoom');
 await p.selectOption('#focus','Q');await flush();
 assert.match(await val('#atPoint'),/t = 0\.222/);
 await click('#next');await p.waitForFunction(()=>depth===6373n&&move===null);
 assert.match(await val('#result'),/10 matching/);
 await click('#back');assert.equal(await val('#depth'),'6,372');
 await p.selectOption('#precision','32');await click('#dust');
 assert.equal(await p.evaluate(()=>String(depth)),'582097257437056962084');
 await click('#start');assert.equal(await val('#depth'),'0');
 await click('#auto');await p.waitForFunction(()=>depth>=1n);await click('#auto');
 await p.selectOption('#branch','24');
 await p.fill('#goal','3');assert.equal(await p.locator('#goal').evaluate(e=>e.validity.valid),false);
 await p.selectOption('#precision','6');await click('#thread');
 assert.equal(await val('#depth'),'258');assert.match(await val('#result'),/11 matching/);
 await click('#reveal');assert.equal(await val('#depth'),'269');assert.match(await val('#bMetric'),/^422224/);
 await p.fill('#goal','42');await p.press('#goal','Enter');await flush();
 assert.match(await val('#bMetric'),/^424242/);
 for(let a of 'XYZ'){await click('[data-axis='+a+']');assert.ok(await matching(),'Binary failed '+a)}
 await click('#home');await p.selectOption('#focus','P');await flush();
 await click('#next');await p.waitForFunction(()=>move===null);
 await click('[data-tab=owners]');
 for(let [k,d] of [['s','2.000000'],['c','0.861654'],['u','2.719957'],['p','1.773976']]){
   await click('[data-layer='+k+']');assert.equal(await val('#dimension'),d);
   assert.ok(await p.evaluate(()=>centers(layers[layer][1]).length>10000))
 }
 await ss('Private-points');
 await click('#notes');assert.equal(await p.locator('article h2').count(),10);await click('#close');
 let [dl]=await Promise.all([p.waitForEvent('download'),click('#save')]);
 assert.equal(await dl.failure(),null);
 await p.setViewportSize({width:390,height:844});
 for(let t of ['catalogue','zoom','owners']){await click('[data-tab='+t+']');await noOverflow()}
 await p.setViewportSize({width:1040,height:790});
 for(let t of ['catalogue','zoom','owners']){await click('[data-tab='+t+']');await noOverflow()}
 assert.deepEqual(errors,[]);
 console.log('PASS. Both point modes, all '+words+' prefixes, exact deep jumps, visual layers, notes, PNG, mobile and tablet. Identical X/Y/Z pixels in both shadow tests.')
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
