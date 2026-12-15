// Exact arithmetic for rational points. The decoder takes no word or component hint.
const N=91n, pack=v=>(v[0]*91+v[1])*91+v[2];
const masks=DATA.masks, label=new Map();
masks.forEach((S,i)=>S.forEach(v=>label.set(pack(v),String(i))));
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
const fraction=(a,b)=>{const g=gcd(a,b);return [a/g,b/g]};
const fmt=([a,b])=>b===1n?String(a):a+'/'+b;
function read(s){
  const m=/^\s*(\d{1,450})\s*(?:\/\s*(\d{1,450}))?\s*$/.exec(s);
  if(!m)throw Error('Use an integer or a fraction for each coordinate.');
  const a=BigInt(m[1]),b=BigInt(m[2]||1);
  if(!b||a>b)throw Error('Each fraction must lie between zero and one.');
  return fraction(a,b)
}
const expand=(s,n)=>s.repeat(Math.ceil(n/s.length)).slice(0,n);
const digitsOf=(sol,n)=>(sol.pre+expand(sol.period,n)).slice(0,n);
const choose=a=>a[Math.floor(Math.random()*a.length)];
function norm(pre,period){
  for(let i=1;i<=period.length;i++)if(period.length%i===0&&period.slice(0,i).repeat(period.length/i)===period){period=period.slice(0,i);break}
  while(pre.length&&pre.at(-1)===period.at(-1)){
    pre=pre.slice(0,-1);period=period.at(-1)+period.slice(0,-1)
  }
  return {pre,period}
}
function choices(a,b){
  if(a===b)return [[90,b]];
  const t=a*N,q=Number(t/b),r=t%b;
  const ans=[[q,r]];
  if(r===0n&&q>0)ans.push([q-1,b]);
  return ans
}
function decodePoint(f){
  const d=f.map(q=>q[1]),result=[];
  const stack=[{a:f.map(q=>q[0]),s:'',first:null}];
  let limit=false;
  while(stack.length){
    let {a,s,first}=stack.pop();
    const seen=new Map;
    for(;;){
      const key=a.join(',');
      if(seen.has(key)){
        const j=seen.get(key);
        result.push({...norm(s.slice(0,j),s.slice(j)),first});break
      }
      if(s.length>=4096){limit=true;break}
      seen.set(key,s.length);
      const [X,Y,Z]=a.map((t,i)=>choices(t,d[i]));
      const next=[];
      for(let [x,u] of X)for(let [y,v] of Y)for(let [z,w] of Z){
        const triple=[x,y,z],bit=label.get(pack(triple));
        if(bit!==undefined)next.push({a:[u,v,w],s:s+bit,first:first||triple})
      }
      if(!next.length)break;
      const go=next.pop();
      for(const other of next)stack.push(other);
      a=go.a;s=go.s;first=go.first
    }
  }
  if(limit)throw Error('This point exceeds the viewer’s exact 4,096-step cycle test. Membership remains undecided.');
  if(!result.length)throw Error('These coordinates lie outside the family. The previous valid shape remains visible.');
  const {pre,period}=result[0];
  if(result.some(t=>t.pre!==pre||t.period!==period))throw Error('Component mismatch');
  return {pre,period,count:result.length,first:result.map(r=>r.first)}
}
// Exact coordinates from a finite prefix and a periodic address.
function exact(prefix,cycle){
  const value=(v,i)=>v.reduce((s,p)=>s*N+BigInt(p[i]),0n);
  const h=N**BigInt(cycle.length)-1n,den=h*N**BigInt(prefix.length);
  return [0,1,2].map(i=>fraction(value(prefix,i)*h+value(cycle,i),den))
}
function samplePoint(w,pick=null){
  return exact([],Array.from(w,(b,j)=>pick&&j===0?pick:choose(masks[b])))
}
function facePoint(w){
  const x=choose(masks[w[0]].filter(p=>p[0]<90&&label.get(pack([p[0]+1,p[1],p[2]]))===w[0]));
  return exact([x],Array.from(w.slice(1)+w[0],b=>[90,b==='0'?73:38,45]))
}
function slope(p,q){
  let w='';
  for(let j=1;j<=q;j++)w+=Math.floor(j*p/q)-Math.floor((j-1)*p/q);
  return w
}
function recover(bits,maxDen=16){
  const count=Array.from(bits,Number).reduce((x,y)=>x+y,0),n=bits.length,candidates=[];
  for(let q=1;q<=maxDen;q++)for(let p=0;p<=q;p++)
    if(gcd(p,q)===1&&Math.abs(p*n-q*count)<q)candidates.push([p,q]);
  return {count,candidates}
}
