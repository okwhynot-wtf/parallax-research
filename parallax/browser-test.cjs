'use strict';
const path=require('path'), {pathToFileURL}=require('url'), assert=require('assert/strict');
let chromium;
try {({chromium}=require('playwright'))} catch {({chromium}=require('../hopf-loom/node_modules/playwright'))}
(async()=>{
  const b=await chromium.launch({headless:true});
  const page=await b.newPage({viewport:{width:1440,height:920},acceptDownloads:true});
  const errors=[];
  page.on('pageerror',err=>errors.push(String(err)));
  await page.goto(pathToFileURL(path.join(__dirname,'Parallax.html')).href);
  const flush=async()=>page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve(true)))));
  const click=async s=>{await page.click(s);await flush()};
  const equal=()=>page.evaluate(()=>{
    const pixels=['a','b'].map(id=>{
      const el=document.getElementById(id);
      return new Uint32Array(el.getContext('2d').getImageData(0,0,el.width,el.height).data.buffer)
    });
    const [a,b]=pixels;
    if(a.length!==b.length||new Set(a).size<30)return false;
    return a.every((p,i)=>p===b[i])
  });
  const layout=async()=>page.evaluate(()=>[document.documentElement.scrollWidth<=innerWidth,...['paneA','paneB'].map(id=>{
    const s=document.getElementById(id);
    if(s.hidden)return true;
    const bounds=s.querySelector('canvas').getBoundingClientRect();
    return s.querySelector('.info').getBoundingClientRect().bottom<=bounds.top+1 && s.querySelector('.tag').getBoundingClientRect().top>=bounds.bottom-1
  })]);
  await flush();assert.deepEqual(await layout(),[true,true,true]);
  if(process.env.CAPTURE)await page.screenshot({path:path.join(__dirname,'Parallax.png')});
  await click('#ink');assert.equal(await equal(),false);
  for(let n=1;n<=3;n++){
    await click('#depth button:nth-child('+n+')');
    for(const id of ['X','Y','Z']){
      await click('#'+id);
      assert.equal(await equal(),true,'pixel mismatch at '+id+' depth '+n)
    }
  }
  console.log('PASS. Three axes at each of three depths, every stored RGBA value matches.');
  await click('#space');await click('#net');
  assert.ok((await page.textContent('#tagB')).includes('4 groups'));
  await click('#link');
  for(let j=1;j<=4;j++){
    await click('#depth button:nth-child('+j+')');
    assert.equal(await page.evaluate(()=>paths[step-1].every((p,i)=>p.length===D.lengths[step-1][i])),true)
  }
  await click('#code');assert.ok((await page.textContent('#result')).includes('298'));
  await click('#repeat');assert.ok((await page.textContent('#result')).includes('dust'));
  await click('#clear');await click('#bits button:nth-child(1)');
  assert.ok((await page.textContent('#result')).startsWith('4 connected'));
  await click('#next');assert.ok((await page.textContent('#trail')).includes('2'));
  await click('#notes');assert.equal(await page.locator('article h2').count(),10);
  await click('#close');
  await click('#twins');await click('#orbit');
  assert.ok(await page.evaluate(()=>yaw>home[0]));await click('#reset');
  const d=page.waitForEvent('download');await click('#save');const down=await d;
  assert.equal(await down.failure(),null);
  for(let [width,height] of [[390,844],[320,640],[810,650],[1281,721],[1920,1080]]){
    await page.setViewportSize({width,height});await flush();
    await click('#X');assert.deepEqual(await layout(),[true,true,true], 'layout at '+width);
    assert.ok(await equal(),'axes at '+width);
    if(width===390){
      await click('#code');assert.deepEqual(await layout(),[true,true,true]);await click('#twins')
    }
  }
  assert.deepEqual(errors,[]);
  console.log('PASS. Controls, route lengths, code, notes, download, orbit and responsive layouts.');
  await b.close()
})().catch(e=>{console.error(e);process.exit(1)})
