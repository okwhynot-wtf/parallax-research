// Render a loop of mathematical mass projections from the two 112-map masks.
const path=require('path'),fs=require('fs'),{pathToFileURL}=require('url');
const {spawn,execFileSync}=require('child_process'), {once}=require('events');
let chromium;
try {({chromium}=require('playwright'))} catch {({chromium}=require('../hopf-loom/node_modules/playwright'))}
(async()=>{
  const browser=await chromium.launch({headless:true});
  const page=await browser.newPage({viewport:{width:1600,height:900}});
  page.on('pageerror',e=>{throw e});
  await page.goto(pathToFileURL(path.resolve(__dirname,'Parallax.html')).href);
  const ffmpeg=process.env.FFMPEG||execFileSync('python',['-c','import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())'],{encoding:'utf8'}).trim();
  const enc=spawn(ffmpeg,['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-r','24','-i','pipe:0','-an','-pix_fmt','yuv420p','-c:v','libx264','-preset','fast','-crf','15','-movflags','+faststart',path.join(__dirname,'Parallax.mp4')],{stdio:['pipe','ignore','inherit'],windowsHide:true});
  const done=once(enc,'close');
  await page.evaluate(()=>{
    const film=document.createElement('canvas');film.width=1600;film.height=900;
    const q=film.getContext('2d');
    sameInk=true;halt();
    for(const el of document.querySelectorAll('.info'))el.style.display='none';
    for(const el of document.querySelectorAll('.tag'))el.style.cssText='height:1px;bottom:0;visibility:hidden';
    $('scene').style.cssText='height:660px;flex:none';
    window.renderStill=(i)=>{
      let sec=i/24, first=sec<6, f=clamp(first?(sec-1.25)/4.2:(sec-7.4)/4.1,0,1);
      f=f*f*(3-2*f);
      const [y0,p0]=home;
      yaw=first?half+(y0-half)*f:y0*(1-f);
      pitch=first?p0*f:p0+(half-p0)*f;
      view=first&&f===0?'X':!first&&f===1?'Z':'space';
      paint();
      q.fillStyle='#090c12';q.fillRect(0,0,1600,900);
      q.textAlign='center';
      const label=(s,x,y,font,colour)=>{q.font=font;q.fillStyle=colour;q.fillText(s,x,y)};
      for(let j=0;j<2;j++){
        let v=j?$('b'):$('a'),cx=400+800*j;
        let w=v.width/1.4,h=v.height/1.4;
        q.drawImage(v,cx-w/2,462-h/2,w,h);
        label(j?'Dust':'Thread',cx,89,'54px Georgia',j?'#83e0e2':'#ffc77c');
        label(j?'TOTALLY DISCONNECTED':'PATH CONNECTED',cx,124,'18px Consolas','#c1c7d3');
      }
      q.strokeStyle='#303641';q.lineWidth=1;q.beginPath();q.moveTo(800,50);q.lineTo(800,780);q.stroke();
      label('P A R A L L A X',800,62,'17px Consolas','#9eaeba');
      const axis=view!='space';
      const caption=axis?'Along a coordinate axis, the projected masses coincide.':(first&&f===1||!first&&f===0)?'Along the diagonal, a different pattern emerges in each.':'Same scale, same ink, same viewing direction.';
      label(caption,800,842,'26px Georgia','#e6e8ee');
      return film.toDataURL('image/jpeg',.975).split(',')[1];
    }
  });
  let lastKey=-1,buf;
  for(let i=0;i<312;i++){
    const key=i<=30?0:i>=131&&i<=177?131:i>=276?276:i;
    if(lastKey!==key){buf=Buffer.from(await page.evaluate(i=>renderStill(i),key),'base64');lastKey=key}
    if(!enc.stdin.write(buf))await once(enc.stdin,'drain');
    if([0,90,140,225,285].includes(i)&&fs.existsSync('lab'))fs.writeFileSync('lab/film'+i+'.jpg',buf);
  }
  enc.stdin.end();let [rc]=await done;await browser.close();
  if(rc!==0)throw Error('Encoder error '+rc);
  console.log('Rendered 312 frames at 24 fps.');
})().catch(e=>{console.error(e);process.exit(1)})
