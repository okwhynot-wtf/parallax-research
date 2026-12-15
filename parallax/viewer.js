'use strict';
const $=id=>document.getElementById(id), views=['space','X','Y','Z'];
const set=(id,t)=>$(id).textContent=t, active=(id,on)=>$(id).setAttribute('aria-pressed',String(on));
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)), fmt=x=>x.toLocaleString('en-US');
const home=[3*Math.PI/4,Math.asin(1/Math.sqrt(3))],PI=Math.PI, half=PI/2;
let [yaw,pitch]=home, zoom=1, view='space', mode='twins', show='mass', level=3, step=2;
let spin=false, frame=0, last=0, start=0, code='EOEEEEEE', repeat=false, sameInk=false;
const cached=new Map(), touch=new Map();
function wordAt(n){
  return n<8||repeat?code[n%8]:'E';
}
const digits=c=>c=='E'?D.even:D.odd;
function centers(word){
  if(cached.has(word))return cached.get(word);
  const p=new Float32Array(3*112**word.length);
  let k=0,base=8**word.length;
  const v=[...word].map(digits);
  function emit(x,y,z,d){
    if(d===v.length){p[k++]=(x+.5)/base-.5;p[k++]=(y+.5)/base-.5;p[k++]=(z+.5)/base-.5;return}
    const V=v[d];
    for(let i=0;i<112;i++){const a=V[i];emit(8*x+a[0],8*y+a[1],8*z+a[2],d+1)}
  }
  emit(0,0,0,0);
  if(cached.size>=4)cached.delete(cached.keys().next().value);
  cached.set(word,p);
  return p
}
const palettes=[
  [[0,0,0],[115,44,8],[231,123,37],[255,194,104],[255,236,186],[255,250,232]],
  [[0,0,0],[9,59,79],[28,153,175],[102,222,223],[187,247,243],[235,254,255]],
  [[0,0,0],[51,48,76],[128,132,170],[181,194,223],[221,230,251],[250,250,255]]
].map(colors=>{
  let pal=new Uint8Array(3*4096);
  for(let i=0;i<4096;i++){
    let f=5*(1-Math.exp(-Math.pow(i/410,.76))), j=Math.floor(f);
    for(let c=0;c<3;c++)pal[3*i+c]=colors[j][c]+(f-j)*(colors[j+1][c]-colors[j][c])
  }
  return pal
});
function camera(canvas){
  const panes=mode=='twins'?[$('paneA'),$('paneB')]:[canvas.parentElement];
  const top=Math.max(...panes.map(p=>{const title=p.querySelector('.info');return title.offsetTop+title.offsetHeight+4}));
  const bottom=Math.min(...panes.map(p=>p.querySelector('.tag').offsetTop));
  canvas.style.top=top+'px';
  canvas.style.height=Math.max(80,bottom-top-3)+'px';
  canvas.style.width=Math.min(...panes.map(p=>p.clientWidth))+'px';
  let w=canvas.clientWidth,h=canvas.clientHeight;
  const px=Math.min(2,Math.max(1.4,devicePixelRatio),1800/Math.max(w,h));
  const W=Math.round(w*px),H=Math.round(h*px);
  if(canvas.width!==W||canvas.height!==H){canvas.width=W;canvas.height=H}
  let ctx=canvas.getContext('2d');
  ctx.clearRect(0,0,W,H);
  let a=Math.cos(yaw),b=Math.sin(yaw),c=Math.cos(pitch),d=Math.sin(pitch);
  if(view=='X'){a=0;b=1;c=1;d=0}
  if(view=='Y'){a=1;b=0;c=1;d=0}
  if(view=='Z'){a=1;b=0;c=0;d=1}
  let ox=W/2,oy=H/2,s=1;
  if(mode=='link')s=Math.min(W*.85,H*.99)*zoom;
  else{
    const pts=D.even.concat(D.odd).map(v=>project(v.map(x=>(x-3.5)/8)));
    const [l,r,t,f]=[0,1].flatMap(k=>[Math.min(...pts.map(p=>p[k])),Math.max(...pts.map(p=>p[k]))]);
    const extra=show=='net'?.05:.135;
    s=Math.min(W*.92/(r-l+extra),H*.97/(f-t+extra))*zoom;
    ox-=s*((l+r)/2-W/2);oy-=s*((t+f)/2-H/2)
  }
  function project([x,y,z]){
    return [ox+s*(a*x+b*y),oy+s*(b*d*x-a*d*y-c*z),b*c*x-a*c*y+d*z]
  }
  return {W,H,ox,oy,s,a,b,c,d,px,project,ctx};
}
function mass(cam,word,theme){
  let {W,H,ox,oy,s,a,b,c,d,px,ctx}=cam;
  const flat=view!='space'||sameInk;
  const p=centers(word),N=p.length/3;
  let buf=flat?new Float64Array(W*H):new Float32Array(W*H);
  const x0=a*s,x1=b*s,y0=b*d*s,y1=-a*d*s,y2=-c*s;
  let radius=word.length===1?Math.min(65,s*.024):word.length===2?Math.min(12,s*.0031):0;
  if(radius<1)radius=0;
  let stamp=[];
  if(radius){
    const lim=Math.ceil(2.7*radius);
    for(let y=-lim;y<=lim;y++)for(let x=-lim;x<=lim;x++){
      let k=Math.exp(-(x*x+y*y)/(2*radius*radius));
      if(k>.025)stamp.push([x,y,Math.round(65536*k)/65536])
    }
  }
  for(let i=0;i<p.length;i+=3){
    const x=p[i],y=p[i+1],z=p[i+2], u=ox+x0*x+x1*y,v=oy+y0*x+y1*y+y2*z;
    let gain=flat?1:1.1+1.35*(b*c*x-a*c*y+d*z);
    gain=Math.max(.23,gain);
    if(radius){
      let U=Math.round(u),V=Math.round(v);
      if(U<-3*radius||U>W+3*radius||V<-3*radius||V>H+3*radius)continue;
      for(let j=0;j<stamp.length;j++){
        let t=stamp[j],xx=U+t[0],yy=V+t[1];
        if(xx>=0&&xx<W&&yy>=0&&yy<H)buf[yy*W+xx]+=gain*t[2]
      }
    }else{
      if(u<0||u>=W-1||v<0||v>=H-1)continue;
      const l=u|0,t=v|0,f=flat?Math.round((u-l)*1024)/1024:u-l,g=flat?Math.round((v-t)*1024)/1024:v-t,r=t*W+l;
      buf[r]+=gain*(1-f)*(1-g);buf[r+1]+=gain*f*(1-g);
      buf[r+W]+=gain*(1-f)*g;buf[r+W+1]+=gain*f*g
    }
  }
  const img=ctx.createImageData(W,H), out=img.data;
  const k=radius?(word.length==1?320:245):clamp(s*s/N*133,1,650);
  const pal=palettes[flat?2:theme];
  for(let i=0;i<buf.length;i++){
    if(buf[i]<=0)continue;
    let r=3*Math.min(4095,Math.round(buf[i]*k));
    out[i*4]=pal[r]+9;out[i*4+1]=pal[r+1]+12;out[i*4+2]=pal[r+2]+18;out[i*4+3]=255;
  }
  // Opaque black-blue background prevents differences from CSS across axis views.
  const temp=document.createElement('canvas');temp.width=W;temp.height=H;
  temp.getContext('2d').putImageData(img,0,0);
  ctx.fillStyle='#090c12';ctx.fillRect(0,0,W,H);ctx.drawImage(temp,0,0);
  ctx.save();ctx.globalCompositeOperation='screen';ctx.globalAlpha=.26;
  ctx.filter='blur('+Math.max(3,Math.round(px*4))+'px)';ctx.drawImage(temp,0,0);ctx.restore()
}
const hues=[[255,179,83],[76,216,225],[203,144,247],[148,232,164],[251,146,118]];
const tone=(i,t)=>'rgb('+hues[i].map(c=>clamp(Math.round(c*t),0,255)).join(',')+')';
function contacts(cam,odd){
  const {project,ctx,s,px}=cam;
  const groups=odd?D.dustGroups:[D.even], segs=[];
  for(let h=0;h<groups.length;h++){
    let group=groups[h],k=odd?h+1:0, a=group.map(u=>project(u.map(x=>(x-3.5)/8)));
    for(let i=0;i<group.length;i++){
      segs.push({z:a[i][2]+.003,a:a[i],h:k});
      for(let j=0;j<i;j++)if(group[i].reduce((l,x,d)=>l+Math.abs(x-group[j][d]),0)==1){
        segs.push({z:(a[i][2]+a[j][2])/2,a:a[i],b:a[j],h:k})
      }
    }
  }
  segs.sort((u,v)=>u.z-v.z);
  let r=clamp(.011*s,3*px,11*px);
  for(let v of segs){
    let [x,y]=v.a, t=clamp(.82+.69*v.z,.35,1.24);
    if(v.b){
      ctx.strokeStyle=tone(v.h,t);ctx.lineWidth=r*.58;
      ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(...v.b.slice(0,2));ctx.stroke()
    }else{
      let g=ctx.createRadialGradient(x-r*.29,y-r*.34,.03*r,x,y,r);
      g.addColorStop(0,tone(v.h,t*1.75));g.addColorStop(.45,tone(v.h,t));g.addColorStop(1,tone(v.h,t*.43));
      ctx.fillStyle=g;ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.fill()
    }
  }
}
function refine(line){
  const refined=[];
  for(let i=0;i<line.length;i++){
    const p=line[i];
    function dir(j){return D.directions.findIndex(e=>p.every((x,d)=>x+e[d]==line[j][d]))}
    const pair=''+dir((i+line.length-1)%line.length)+dir((i+1)%line.length);
    for(let q of D.turns[pair])refined.push(p.map((x,d)=>8*x+q[d]))
  }
  return refined
}
const paths=[D.cycles];
function linked(cam){
  const {project,ctx,s,px}=cam;
  while(paths.length<step)paths.push(paths[paths.length-1].map(refine));
  let lines=paths[step-1],edges=[];
  for(let i=0;i<2;i++){
    const v=lines[i].map(p=>project(p.map((x,k)=>((x+.5)/8**step-[.4375,.3125,.375][k])*1.56)));
    for(let j=0;j<v.length;j++){
      let u=v[j],w=v[(j+1)%v.length];edges.push([u,w,(u[2]+w[2])/2,i])
    }
  }
  const width=clamp([.025,.010,.0034,.0013][step-1]*s,1.25*px,30*px);
  ctx.lineCap='round';
  edges.sort((a,b)=>a[2]-b[2]);
  for(let [u,w,z,i] of edges){
    ctx.beginPath();ctx.moveTo(u[0],u[1]);ctx.lineTo(w[0],w[1]);
    const t=clamp(.88+.72*z,.42,1.35);
    if(step<=2){ctx.lineWidth=width+px*2;ctx.strokeStyle=tone(i,t*.4);ctx.stroke()}
    ctx.lineWidth=width;ctx.strokeStyle=tone(i,t*1.05);ctx.stroke();
    if(step<=2){ctx.lineWidth=.42*width;ctx.strokeStyle=tone(i,t*1.35);ctx.stroke()}
  }
}
function paint(){
  let ca=camera($('a'));
  if(mode=='link'){linked(ca);return}
  const word=mode=='code'?Array.from({length:level},(_,i)=>wordAt(start+i)).join(''):'E'.repeat(level);
  if(show=='net')contacts(ca,word[0]=='O');else mass(ca,word,word[0]=='O'?1:0);
  if(mode=='twins'){
    let cb=camera($('b'));
    if(show=='net')contacts(cb,true);else mass(cb,'O'.repeat(level),1);
  }
}
function draw(t){
  frame=0;
  if(spin){
    if(last)yaw+=Math.min(t-last,140)*.00032;
    last=t
  }
  paint();
  if(spin)redraw()
}
function redraw(){if(!frame)frame=requestAnimationFrame(draw)}
function codeInfo(){
  [...$('bits').children].forEach((el,i)=>{
    el.textContent=code[i];el.className=code[i]=='O'?'odd':'';
    el.setAttribute('aria-label','Level '+(i+1)+', '+(code[i]=='E'?'even':'odd')+'. Click to switch.')
  });
  active('forever',!repeat);active('repeat',repeat);
  const j=code.lastIndexOf('O')+1;
  let c=1n,m=1n,e=0n;
  for(let r=0;r<j;r++){c=4n*m-e;e=150n*m+2n*e;m*=112n}
  const dust=repeat&&j;
  set('result',dust?'Cantor dust':j?fmt(c)+' connected components':'One connected continuum');
  set('formula',dust?'Odd levels recur indefinitely.':j?'Last odd level = '+j+'   ·   even tail':'All levels use the even rule.');
  set('trail','Level '+(start+1));
  set('explain',repeat?'The block defines one exact similarity rule every eight levels. One odd letter in it breaks all paths in the limit.':'With an even tail, each component contains linked curves. Try repeating the block to see what changes.');
}
function update(){
  let twin=mode=='twins',net=show=='net',flat=view!='space';
  for(let m of ['twins','link','code'])active(m,mode==m);
  for(let m of views)active(m,m==view);
  for(let m of ['mass','net'])active(m,m==show);
  active('ink',sameInk||flat);$('ink').hidden=mode!='twins'||net||flat;
  active('orbit',spin);set('orbit',spin?'Ⅱ Pause':'▷ Orbit');
  $('scene').className=mode;$('paneB').hidden=mode!='twins';$('program').hidden=mode!='code';
  $('display').hidden=mode=='link';$('depthRow').hidden=mode!='link'&&show=='net';
  [...$('depth').children].forEach((el,i)=>{
    el.hidden=i==3&&mode!='link';el.setAttribute('aria-pressed',i+1==(mode=='link'?step:level))
  });
  if(twin){
    set('labelA','Even rule  /  E');set('labelB','Odd rule  /  O');
    set('titleA','Thread');set('titleB','Dust');
    set('subA','Path connected');set('subB','Totally disconnected');
    let shared=fmt(112**level)+' cell centres';
    set('tagA',net?'1 group   ·   150 joins':shared);
    set('tagB',net?'4 groups   ·   150 joins':shared);
    set('caption',net?'First-level face contacts. The three small groups on the right each have five cells.':flat?'Identical projected mass along '+view+'. Drag either view to separate the images.':'Choose X, Y or Z to line up both shadows. Contacts shows how the first generation joins.');
  }else if(mode=='link'){
    set('labelA','Thread  /  Two disjoint cycles');set('titleA','The linked paths');
    set('subA','Absolute linking number 1');
    set('tagA',D.lengths[step-1].map(fmt).join('  +  ')+' cells');
    set('caption','Depth '+step+' shows the polygon through the cell centres. Every refinement stays inside the previous cells.');
  }else{
    codeInfo();
    const seq=Array.from({length:net?1:level},(_,i)=>wordAt(start+i)).join(' ');
    set('labelA','Inside a copy  /  '+seq);set('titleA','Level '+(start+1));
    set('subA',wordAt(start)=='E'?'Even rule':'Odd rule');
    set('tagA',net?'Local contacts':'Local mass  ·  '+fmt(112**level)+' centres');
    set('caption','The view starts at the selected scale. The component count refers to the entire infinite set.');
  }
  redraw()
}
function halt(){spin=false;last=0}
function homeView(){halt();[yaw,pitch]=mode=="link"?[.70,.46]:home;view='space';zoom=1}
for(let id of ['twins','link','code'])$(id).onclick=()=>{mode=id;homeView();show='mass';update()};
$('orbit').onclick=()=>{spin=!spin;last=0;view='space';update()};
$('reset').onclick=()=>{homeView();update()};
for(let id of views)$(id).onclick=()=>{
  if(id=='space')homeView();else{
    halt();view=id;yaw=id=='X'?half:0;pitch=id=='Z'?half:0;zoom=1
  }
  update()
};
for(let id of ['net','mass'])$(id).onclick=()=>{show=id;update()};
$('ink').onclick=()=>{sameInk=!sameInk;update()};
[...$('depth').children].forEach((el,i)=>el.onclick=()=>{if(mode=='link')step=i+1;else level=i+1;update()});
for(let i=0;i<8;i++){
  const btn=document.createElement('button');$('bits').append(btn);
  btn.onclick=()=>{code=code.slice(0,i)+(code[i]=='E'?'O':'E')+code.slice(i+1);start=i;update()}
}
$('forever').onclick=()=>{repeat=false;update()};$('repeat').onclick=()=>{repeat=true;update()};
$('prev').onclick=()=>{start=(start+7)%8;update()};$('next').onclick=()=>{start=(start+1)%8;update()};
$('clear').onclick=()=>{start=0;code='EEEEEEEE';repeat=false;update()};
$('notes').onclick=()=>{halt();update();$('modal').showModal()};
$('close').onclick=()=>$('modal').close();
$('modal').onclick=e=>{if(e.target===$('modal'))$('modal').close()};
$('save').onclick=()=>{
  paint();let aa=$('a'),bb=$('b'),t=document.createElement('canvas');
  t.width=aa.width+(mode=='twins'?bb.width:0);t.height=Math.max(aa.height,mode=='twins'?bb.height:0);
  let ctx=t.getContext('2d');ctx.fillStyle='#090c12';ctx.fillRect(0,0,t.width,t.height);
  ctx.drawImage(aa,0,0);if(mode=='twins')ctx.drawImage(bb,aa.width,0);
  const a=document.createElement('a');a.download='Parallax-'+mode+'-'+view+'.png';a.href=t.toDataURL();a.click()
};
function turn(x,y){halt();view='space';yaw+=x;pitch=clamp(pitch+y,-half,half);update()}
function gap(){const [p,q]=touch.values();return Math.max(1,Math.hypot(p.x-q.x,p.y-q.y))}
for(let canvas of [$('a'),$('b')]){
  canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);touch.set(e.pointerId,{x:e.clientX,y:e.clientY})};
  canvas.onpointermove=e=>{
    let p=touch.get(e.pointerId);if(!p)return;
    const d=touch.size==2?gap():0,dx=e.clientX-p.x,dy=e.clientY-p.y;
    p.x=e.clientX;p.y=e.clientY;
    if(d){zoom=clamp(zoom*gap()/d,.5,7);redraw()}else if(dx||dy)turn(-.008*dx,.008*dy)
  };
  canvas.onlostpointercapture=canvas.onpointerup=canvas.onpointercancel=e=>touch.delete(e.pointerId);
  canvas.onwheel=e=>{e.preventDefault();zoom=clamp(zoom*Math.exp(-.0014*e.deltaY),.5,7);redraw()};
  canvas.onkeydown=e=>{
    const action={ArrowLeft:[-.1,0],ArrowRight:[.1,0],ArrowUp:[0,-.1],ArrowDown:[0,.1]}[e.key];
    if(action){e.preventDefault();turn(...action)}
  }
}
new ResizeObserver(redraw).observe($('scene'));
window.addEventListener('resize',redraw);
update();
