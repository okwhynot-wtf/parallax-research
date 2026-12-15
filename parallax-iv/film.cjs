// All frames use the actual spatial digits and the two certified cycles.
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {spawn,execFileSync}=require('child_process'),{once}=require('events');
let chromium;
try{({chromium}=require('playwright'))}catch{({chromium}=require('../hopf-loom/node_modules/playwright'))}
(async()=>{
 const b=await chromium.launch({headless:true});
 try{
 const p=await b.newPage({viewport:{width:1600,height:900}});
 await p.goto(pathToFileURL(path.resolve(__dirname,'Parallax-IV.html')).href);
 await p.evaluate(()=>{
   $('space').style.cssText='width:640px;height:508px;min-height:0;flex:none';
   const out=makeCanvas(1600,900),g=out.getContext('2d');
   const ivory='#f3f1e8',muted='#b2bdca',warm='#ffc075',sea='#74e0dd';
   const text=(s,x,y,f,c)=>{g.fillStyle=c;g.font=f;g.fillText(s,x,y)};
   const step=(x,lo,hi)=>{const u=clamp((x-lo)/(hi-lo),0,1);return u*u*(3-2*u)};
   const stages=[
      [0,5.2,'Every point','Two connected fractals','share three shadows and','the same diffraction.','Every point identifies','its whole component.'],
      [5.2,10.5,'The link','Look inside the circle.','Two loops pass through','one another.','Their components never','share a point.'],
      [10.5,15.5,'One crossing','The aqua loop pierces','the gold rectangle once.','','The linking number has','absolute value one.'],
      [15.5,21,'Finer still','Follow the two routes','through thousands of','smaller cells.','The link persists to the','infinite limit.']
   ];
   window.frameOf=(i,staticPlate=false)=>{
     const t=i/24,stage=stages.findIndex(([a,b])=>t>=a&&t<b),[l,r,head,...lines]=stages[stage];
     const f=step(t,5.2,8.7);
     detail=t<5.2?'all':t<9.6?'near':'rings';
     focus=f;zoom=.92+.08*f;refined=stage===3;disk=stage===2;
     yaw=.62+.19*Math.sin(.93*t)+f*(.48+.12*Math.cos(1.7*t));
     pitch=.43+.13*Math.sin(.67*t)+f*.17;
     if(staticPlate){yaw=.68;pitch=.43}
     paint();
     g.fillStyle='#080c12';g.fillRect(0,0,1600,900);
     g.drawImage(cv,502,14);
     const grad=g.createLinearGradient(500,0,600,0);grad.addColorStop(0,'#080c12');grad.addColorStop(1,'#080c1200');
     g.fillStyle=grad;g.fillRect(500,0,100,879);
     text('P A R A L L A X    I V',66,116,'600 22px Segoe UI',sea);
     g.save();g.globalAlpha=staticPlate?1:Math.min(step(t,l,l+.45),1-step(t,r-.34,r));
     text(head,62,246,'67px Georgia',ivory);
     lines.forEach((line,j)=>text(line,66,331+45*j+(j>=3?42:0),'29px Segoe UI',j<3?muted:ivory));
     const left=staticPlate?'0 0 0 0 0 0 …':stage===3?'3,780 cells':'0 0 0 0 0 0 …',right=stage===3?'4,186 cells':'1 1 1 1 1 1 …';
     text(left,66,695,'24px Consolas',warm);text(right,284,695,'24px Consolas',sea);
     g.restore();
     g.fillStyle='#2c3541';g.fillRect(66,794,384,3);g.fillStyle=sea;g.fillRect(66,794,384*(staticPlate?1:t/21),3);
     text('0'+(stage+1)+'   /   04',66,839,'21px Consolas',muted);
     text(stage===0?'Two levels of cell centres':'Finite routes through cell centres',1025,881,'18px Segoe UI',muted);
     return staticPlate?out.toDataURL():out.toDataURL('image/jpeg',.97)
   };
 });
 const frame=async(i,plate=false)=>Buffer.from((await p.evaluate(([i,plate])=>frameOf(i,plate),[i,plate])).split(',')[1],'base64');
 fs.writeFileSync(path.join(__dirname,'Every-point.png'),await frame(65,true));
 if(process.env.STILL)return;
 const exe=process.env.FFMPEG||execFileSync('python',['-c','import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())'],{encoding:'utf8'}).trim();
 const enc=spawn(exe,['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-r','24','-i','pipe:0','-an','-pix_fmt','yuv420p','-c:v','libx264','-preset','fast','-crf','15','-movflags','+faststart',path.join(__dirname,'Parallax-IV.mp4')],{stdio:['pipe','ignore','inherit'],windowsHide:true});
 const closed=once(enc,'close');
 try{
   for(let i=0;i<504;i++){
     const buf=await frame(i);
     if(i%120===0)console.log('Rendering',i,'/ 504');
     if(!enc.stdin.write(buf))await once(enc.stdin,'drain')
   }
 }finally{enc.stdin.end()}
 if((await closed)[0]!==0)throw Error('Video encoding failed.');
 console.log('Saved Parallax-IV.mp4')
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
