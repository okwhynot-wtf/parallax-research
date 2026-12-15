// Renderer adapted from the first Parallax explorer.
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
function mass(cam,word,theme){
  let {W,H,ox,oy,s,a,b,c,d,px,ctx}=cam;
  const flat=['X','Y','Z','diag'].includes(view);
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
