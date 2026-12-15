// Orthographic projections of native grid cell centres, adapted from Parallax II.
// No image textures. Each image is a fresh projection from three dimensions.
const masks=DATA.masks;
const cellkey=p=>p.join(''), owners=new Map;
for(const k of '2345')for(const p of masks[k]){
  const h=cellkey(p);owners.set(h,(owners.get(h)||'')+k)
}
masks.u=[...owners.keys()].sort().map(h=>Array.from(h,Number));
masks.c=masks[2].filter(p=>owners.get(cellkey(p)).length===4);
masks.p=masks[2].filter(p=>owners.get(cellkey(p)).length===1);
masks.s=masks[2].filter(p=>!owners.get(cellkey(p)).includes('4'));
const cache=new Map;
function centers(word){
  if(cache.has(word))return cache.get(word);
  const v=[...word].map(ch=>masks[ch]);
  const skip=word==='uuu'?16:word==='ssss'?12:1;
  const N=Math.ceil(v.reduce((n,m)=>n*m.length,1)/skip);
  const p=new Float32Array(3*N),base=8**word.length;
  let k=0,serial=0;
  function emit(x,y,z,d){
    const V=v[d],end=d+1===v.length;
    // For the two dense special layers only, vary the starting index per parent.
    const start=end&&skip>1?Math.floor((((Math.imul(++serial,2654435761)>>>0)/4294967296))*skip):0;
    for(let i=start;i<V.length;i+=end?skip:1){
      const a=V[i],u=8*x+a[0],r=8*y+a[1],t=8*z+a[2];
      if(end){
        if(k>=p.length)break;
        p[k++]=(u+.5)/base-.5;p[k++]=(r+.5)/base-.5;p[k++]=(t+.5)/base-.5
      }else emit(u,r,t,d+1)
    }
  }
  emit(0,0,0,0);
  if(cache.size>=5)cache.delete(cache.keys().next().value);
  cache.set(word,p.subarray(0,k));
  return cache.get(word)
}
const palettes=[
 [[0,0,0],[108,39,6],[225,105,32],[255,184,96],[255,236,186],[255,250,232]],
 [[0,0,0],[7,56,79],[24,149,168],[99,222,219],[187,247,242],[235,254,255]],
 [[0,0,0],[51,48,76],[128,132,170],[181,194,223],[221,230,251],[250,250,255]]
].map(colors=>{
  let pal=new Uint8Array(3*4096);
  for(let i=0;i<4096;i++){
    let f=5*(1-Math.exp(-Math.pow(i/410,.76))),j=Math.floor(f);
    for(let c=0;c<3;c++)pal[3*i+c]=colors[j][c]+(f-j)*(colors[j+1][c]-colors[j][c])
  }
  return pal
});
function camera(cv,quick){
  const w=$('left').clientWidth,h=$('left').clientHeight,px=quick?1:clamp(devicePixelRatio,1.9,2.4);
  const W=Math.round(w*px),H=Math.round(h*px);
  if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}
  const ctx=cv.getContext('2d',{alpha:false});
  let a=Math.cos(yaw),b=Math.sin(yaw),c=Math.cos(pitch),d=Math.sin(pitch);
  if(axis==='X'){a=0;b=1;c=1;d=0}
  if(axis==='Y'){a=1;b=0;c=1;d=0}
  if(axis==='Z'){a=1;b=0;c=0;d=1}
  let ox=0,oy=0,s=1;
  function point(x,y,z){return [ox+s*(a*x+b*y),oy+s*(b*d*x-a*d*y-c*z)]}
  // Shared framing, independent of shape and depth.
  const pts=masks.u.map(v=>point(...v.map(x=>(x-3.5)/8)));
  const [l,r,top,bot]=[0,1].flatMap(k=>[Math.min(...pts.map(p=>p[k])),Math.max(...pts.map(p=>p[k]))]);
  s=Math.min(.98*W/(r-l+.16),.98*H/(bot-top+.16))*factor;
  ox=W/2-s*(l+r)/2;oy=H/2-s*(top+bot)/2;
  return {W,H,ox,oy,s,a,b,c,d,ctx,px,point}
}
function paint(cv,word,theme,mark,move,quick){
  const {W,H,ox,oy,s,a,b,c,d,ctx,px,point}=camera(cv,quick);
  const flat=!!axis,buf=flat?new Float64Array(W*H):new Float32Array(W*H);
  function cloud(w,scale,offset,strength){
    const p=centers(w),N=p.length/3;
    const step=quick&&N>300000?5:1;
    const gain0=strength*(w[0]==='c'?245:clamp(s*s/N*134*step,.4,900));
    const size=s*scale,x0=a*size,x1=b*size,y0=b*d*size,y1=-a*d*size,y2=-c*size;
    const [cx,cy]=point(...offset);
    for(let i=0;i<p.length;i+=3*step){
      const x=p[i],y=p[i+1],z=p[i+2],u=cx+x0*x+x1*y,v=cy+y0*x+y1*y+y2*z;
      if(u<0||u>=W-1||v<0||v>=H-1)continue;
      let gain=gain0*(flat?1:Math.max(.23,1.1+1.35*(b*c*x-a*c*y+d*z)));
      const l=u|0,t=v|0,f=flat?Math.round((u-l)*1024)/1024:u-l,g=flat?Math.round((v-t)*1024)/1024:v-t,r=t*W+l;
      buf[r]+=gain*(1-f)*(1-g);buf[r+1]+=gain*f*(1-g);
      buf[r+W]+=gain*(1-f)*g;buf[r+W+1]+=gain*f*g
    }
  }
  let scale=1,offset=[0,0,0];
  if(move){
    // Fly into the selected child. The parent and exact next refinement use
    // the same 3D camera transform, so their common marked point stays aligned.
    const v=atQ()?Array(3).fill(+word[0]):[2,2,Number(mark.z[0])];
    const t=move.t,local=v.map(x=>(x-3.5)/8);
    scale=8**t;
    offset=local.map(x=>-x*(scale-1)*8/7);
    if(t<1)cloud(word,scale,offset,(1-t*t)*scale**1.36);
    if(t>0)cloud(move.word,scale/8,local.map((x,i)=>offset[i]+x*scale),Math.sqrt(t)*(scale/8)**1.65)
  }else cloud(word,1,offset,1);
  const img=ctx.createImageData(W,H),out=img.data,pal=palettes[flat?2:theme];
  for(let i=0;i<buf.length;i++){
    if(buf[i]<=0)continue;
    const j=3*Math.min(4095,Math.round(buf[i]));
    out[i*4]=pal[j]+9;out[i*4+1]=pal[j+1]+12;out[i*4+2]=pal[j+2]+18;out[i*4+3]=255
  }
  const temp=document.createElement('canvas');temp.width=W;temp.height=H;
  temp.getContext('2d').putImageData(img,0,0);
  ctx.fillStyle='#090c12';ctx.fillRect(0,0,W,H);ctx.drawImage(temp,0,0);
  ctx.save();ctx.globalCompositeOperation='screen';ctx.globalAlpha=.28;
  ctx.filter='blur('+Math.max(3,Math.round(px*4))+'px)';ctx.drawImage(temp,0,0);ctx.restore();
  if(!mark||!guide||axis)return;
  const map=(x,y,z)=>point(...[x,y,z].map((u,i)=>(u-.5)*scale+offset[i]));
  const pt=z=>map(2/7,2/7,z);
  ctx.save();ctx.lineCap='round';
  function line(A,B){
    ctx.beginPath();ctx.moveTo(...A);ctx.lineTo(...B);
    ctx.strokeStyle='#03050abe';ctx.lineWidth=2.6*px;ctx.stroke();
    ctx.setLineDash([3*px,4*px]);ctx.strokeStyle='#ffffffc0';ctx.lineWidth=1*px;ctx.stroke();ctx.setLineDash([])
  }
  function dot([x,y],hit){
    ctx.save();ctx.translate(x,y);ctx.scale(px,px);
    const r=W/px<270?4.8:6.5;
    if(hit)ctx.rotate(Math.PI/4);
    ctx.fillStyle='#071019';ctx.strokeStyle='#081016';ctx.beginPath();
    if(hit)ctx.rect(-r*.82,-r*.82,1.64*r,1.64*r);else ctx.arc(0,0,r,0,2*Math.PI);
    ctx.fill();ctx.lineWidth=4;ctx.stroke();ctx.strokeStyle=hit?'#7ffef2':'white';ctx.lineWidth=1.8;ctx.stroke();
    ctx.fillStyle=ctx.strokeStyle;ctx.beginPath();ctx.arc(0,0,.39*r,0,2*Math.PI);ctx.fill();ctx.restore()
  }
  if(atQ()){
    const q=theme?octal(mark.w):2/7;
    line(map(0,0,0),map(1,1,1));
    dot(map(q,q,q),true);ctx.restore();return
  }
  line(pt(0),pt(1));
  const P=pt(octal(mark.z));
  if(theme===1&&!move){
    const t=octal(mark.w),Q=map(t,t,t);
    if(Math.hypot(P[0]-Q[0],P[1]-Q[1])>14*px)dot(Q,true);
    else{
      ctx.save();ctx.translate(...Q);ctx.rotate(Math.PI/4);ctx.lineWidth=1.6*px;
      ctx.strokeStyle='#7ffef2';ctx.strokeRect(-10*px,-10*px,20*px,20*px);ctx.restore()
    }
  }
  dot(P,false);ctx.restore()
}
