// Render the three mathematical views into a single high-resolution plate.
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
let chromium;
try {({chromium}=require('playwright'))}catch{({chromium}=require('../hopf-loom/node_modules/playwright'))}
(async()=>{
 const b=await chromium.launch();
 try{
 const p=await b.newPage({viewport:{width:1250,height:1120}});
 await p.goto(pathToFileURL(path.join(__dirname,'Parallax-III.html')).href);
 const data=await p.evaluate(()=>{
   const out=document.createElement('canvas');
   const W=2160,H=1080;
   out.width=W;out.height=H;
   const g=out.getContext('2d');
   const bg='#090c12',fg='#f5f3ed',mute='#b8c4d2',warm='#ffbf75',sea='#7fe4df';
   g.fillStyle=bg;g.fillRect(0,0,W,H);
   function txt(text,x,y,color,font,align='center'){
     g.fillStyle=color;g.textAlign=align;g.font=font;g.fillText(text,x,y)
   }
   function rule(x,y,u,v){g.strokeStyle='#313c4b';g.lineWidth=2;g.beginPath();g.moveTo(x,y);g.lineTo(u,v);g.stroke()}
   txt('P A R A L L A X   I I I     /     T H E   I N F I N I T E   P O I N T',62,56,sea,'600 22px Segoe UI','left');
   txt('Two magnifications of the same dust',58,137,fg,'65px Georgia','left');
   txt('Identical diffraction and three axial shadows',W-62,131,mute,'29px Segoe UI','right');
   rule(59,179,W-59,179);
   mode='zoom';alpha='24';guide=false;
   const titles=['Thread','Dust at depth 258','Dust at depth 269'];
   const small=['The linked reference','Within 2.02 × 10⁻¹⁰ of a cube width','At least 1/28 of a cube width away'];
   for(let i=0;i<3;i++){
     depth=[0n,258n,269n][i];
     const color=i?sea:warm;
     const x=384+696*i;
     const w=i?position().w:'2'.repeat(32);
     const cv=document.createElement('canvas');paint(cv,w.slice(0,3),i?1:0,null,null,false);
     const h=646*cv.height/cv.width;
     g.drawImage(cv,x-323,570-h/2,646,h);
     txt(titles[i],x,246,color,'44px Georgia');
     txt(w.slice(0,16)+'…',x,924,color,'32px Consolas,monospace');
     txt(small[i],x,977,fg,'28px Segoe UI');
   }
   for(let x of [732,1428])rule(x,215,x,988);
   rule(59,1014,W-59,1014);
   txt('Each image shows three levels. The bounds apply to the infinite shapes.',62,1057,mute,'24px Segoe UI','left');
   txt('15 December 2026',W-62,1057,mute,'24px Segoe UI','right');
   return out.toDataURL().split(',')[1]
 });
 fs.writeFileSync(path.join(__dirname,'Eleven-levels.png'),Buffer.from(data,'base64'))
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
