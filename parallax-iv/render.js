// 3D orthographic projection. Every level-one cell gets the full projected
// second-level point set as a stamp. All cells of a given tail share it exactly.
const add=(u,v)=>u.map((a,i)=>a+v[i]),minus=(u,v)=>u.map((a,i)=>a-v[i]);
const mid=[45,45,45],knot=[45,48,27],gold='#ffbf71',aqua='#71fbf2';
const hues=['#ffb15a','#52e1eb','#d8dff0'];
const indexOfDir=d=>DATA.dirs.findIndex(v=>v.every((x,i)=>x===d[i]));
const rings=DATA.loops.map(c=>new Set(c.map(pack)));
const clamp=(x,m,M)=>Math.min(M,Math.max(m,x));
function makeCanvas(w,h=w){
  const cv=document.createElement('canvas');cv.width=w;cv.height=h;return cv
}
function projection(cv,fast){
  const px=fast?1:clamp(devicePixelRatio,1.7,2.25);
  const w=Math.round(px*cv.clientWidth),h=Math.round(px*cv.clientHeight);
  if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
  let a=Math.cos(yaw),b=Math.sin(yaw),c=Math.cos(pitch),d=Math.sin(pitch);
  if(axis==='X'){a=0;b=1;c=1;d=0}
  if(axis==='Y'){a=1;b=0;c=1;d=0}
  if(axis==='Z'){a=1;b=0;c=0;d=1}
  const center=mid.map((x,i)=>x+focus*(knot[i]-x));
  const unit=Math.min(w,h)*zoom*(axis?1/98:1/123)*(axis?1:12.2**focus);
  function project(v){
    const x=v[0]-center[0],y=v[1]-center[1],z=v[2]-center[2];
    return [w/2+unit*(a*x+b*y),h/2+unit*(b*d*x-a*d*y-c*z),b*c*x-a*c*y+d*z]
  }
  return {w,h,unit,a,b,c,d,px,project,ctx:cv.getContext('2d',{alpha:false})}
}
function stamp(cam,bit,theme){
  const {unit,a,b,c,d}=cam;
  const R=Math.ceil(unit*.93+3),W=2*R+1,s=unit/91;
  const sprite=makeCanvas(W),g=sprite.getContext('2d'),im=g.createImageData(W,W),rgba=im.data;
  // In axial views the projected measures agree. Accumulation retains the
  // actual per-cell multiplicities from the chosen mask.
  const plane=new Float64Array(W*W);
  for(const v of masks[bit]){
    const x=(v[0]-45)*s,y=(v[1]-45)*s,z=(v[2]-45)*s;
    const u=R+a*x+b*y,r=R+b*d*x-a*d*y-c*z;
    const l=Math.floor(u),t=Math.floor(r),h=u-l,k=r-t,i=t*W+l;
    plane[i]+=(1-h)*(1-k);plane[i+1]+=h*(1-k);
    plane[i+W]+=(1-h)*k;plane[i+W+1]+=h*k
  }
  const gain=clamp(.92*unit*unit/3396,.0006,2.8);
  const base=[[255,126,37],[15,175,210],[156,180,226]][theme];
  for(let i=0;i<plane.length;i++){
    if(!plane[i])continue;
    const v=plane[i]*gain;
    const k=1-Math.exp(-(v**.72)*.44);
    const goal=[[255,248,213],[222,255,255],[255,255,255]][theme];
    for(let j=0;j<3;j++)rgba[4*i+j]=base[j]+(goal[j]-base[j])*k;
    rgba[4*i+3]=255*(1-Math.exp(-v*1.28))
  }
  g.putImageData(im,0,0);
  return sprite
}
function route(which,fine){
  const loop=DATA.loops[which];
  if(!fine)return loop;
  const raw=[];
  loop.forEach((p,i)=>{
    const key=[i-1,i+1].map(j=>indexOfDir(minus(loop[(j+16)%16],p))).join('');
    for(const v of DATA.paths[which][key])raw.push(add(p,minus(v,mid).map(x=>x/91)))
  });
  return raw
}
function strokePath(ctx,line,color,width,alpha=1,closed=false){
  ctx.beginPath();
  for(let i=0;i<line.length;i++)ctx[i?'lineTo':'moveTo'](line[i][0],line[i][1]);
  if(closed)ctx.closePath();
  ctx.strokeStyle=color;ctx.lineWidth=width;ctx.globalAlpha=alpha;ctx.stroke()
}
function diskView(cam){
  const {ctx:g,project,px}=cam;
  const r=DATA.loops[0].map(project);
  g.save();strokePath(g,r,'#ffcf86',px,.8,true);
  g.globalAlpha=.19;g.fillStyle='#ffb45e';g.fill();
  const [x,y]=project([45,48,28]);g.globalAlpha=1;g.fillStyle='#fff';g.strokeStyle='#10131b';g.lineWidth=2*px;
  g.beginPath();g.arc(x,y,5*px,0,2*Math.PI);g.fill();g.stroke();g.restore()
}
function strokes(cam,components){
  const {ctx:g,project,px,unit}=cam,segments=[];
  for(const bit of components){
    let line=route(+bit,refined).map(project);
    for(let i=0;i<line.length;i++){
      const p=line[i],q=line[(i+1)%line.length];
      segments.push({p,q,bit:+bit,z:p[2]+q[2]})
    }
  }
  g.save();g.lineCap='round';g.lineJoin='round';
  segments.sort((p,q)=>p.z-q.z);
  const width=refined?Math.max(px*1.4,unit/55):Math.max(px*4,unit*.086);
  if(!refined)for(const {p,q} of segments)strokePath(g,[p,q],'#05090d',width*1.95,.94);
  for(const {p,q,bit} of segments){
    const col=bit?aqua:gold;
    if(!refined&&p[2]+q[2]>0)strokePath(g,[p,q],'#05090d',width*1.95,.94);
    strokePath(g,[p,q],col,width,.95);
    if(!refined)strokePath(g,[p,q],'#fffcf2',width*.32,.77)
  }
  g.restore();
  if(disk)diskView(cam)
}
function marker(cam,point,color){
  const {ctx:g,project,px}=cam,[x,y]=project(point);
  g.save();g.translate(x,y);g.scale(px,px);
  g.lineWidth=2;g.fillStyle='#0a0e16';g.strokeStyle=color;
  g.beginPath();g.arc(0,0,8,0,2*Math.PI);g.fill();g.stroke();
  g.fillStyle='#fff';g.beginPath();g.arc(0,0,3.1,0,2*Math.PI);g.fill();g.restore()
}
function paint(fast=false){
  const cv=$('art');if(!cv.clientWidth||!cv.clientHeight)return;
  const cam=projection(cv,fast),{ctx:g,w,h,px,project,unit}=cam;
  g.fillStyle='#080c12';g.fillRect(0,0,w,h);
  const paths=tab==='paths',close=paths&&detail!=='all',cut=paths&&detail==='rings';
  const bits=paths?(pair==='both'?['0','1']:[pair]):[current[0]];
  const cells=[],temp=makeCanvas(w,h),ctx=temp.getContext('2d');
  for(const bit of bits){
    const tail=paths?bit:current[1];
    const s=stamp(cam,tail,axis?2:+bit),r=s.width>>1;
    for(const p of masks[bit]){
      const [x,y,z]=project(p);
      if(x < -r||x>w+r||y < -r||y>h+r)continue;
      const ring=rings[bit].has(pack(p));
      if(cut&&!ring&&focus>.99)continue;
      const gain=axis?1:clamp(.83+z*unit/Math.min(w,h)*1.22,.27,1);
      cells.push({p,x,y,z,bit,s,r,alpha:gain*(close&&!ring&&focus>.95?.15:1)})
    }
  }
  cells.sort((p,q)=>p.z-q.z);
  hitCells=cells;
  ctx.globalCompositeOperation=axis?'lighter':'source-over';
  for(const {s,r,x,y,alpha} of cells){
    ctx.globalAlpha=alpha;ctx.drawImage(s,Math.round(x)-r,Math.round(y)-r)
  }
  g.drawImage(temp,0,0);
  g.save();g.globalCompositeOperation='screen';g.globalAlpha=axis?.13:.41;
  g.filter='blur('+Math.max(2,Math.round(2.4*px))+'px)';g.drawImage(temp,0,0);
  if(!fast&&!axis){g.globalAlpha=.18;g.filter='blur('+Math.round(px*10)+'px)';g.drawImage(temp,0,0)}
  g.restore();
  if(!axis){
    if(close&&focus>.99)strokes(cam,bits);
    if(!close&&paths&&pair==='both'&&focus===0){
      const [x,y]=project(knot);
      g.save();g.strokeStyle='#eaf1f3';g.setLineDash([4*px,4*px]);g.lineWidth=1.35*px;
      g.beginPath();g.arc(x,y,4.75*unit,0,2*Math.PI);g.stroke();g.restore()
    }
    if(!paths&&selected)marker(cam,selected,'#ffffff')
  }
}
