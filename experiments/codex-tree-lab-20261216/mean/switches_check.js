// Run with Node, without a browser. Exercise the same pure functions as the page.
"use strict";
const fs=require("node:fs"), path=require("node:path");
const check=require("node:assert/strict");
const read=name=>fs.readFileSync(path.join(__dirname,name),"utf8");
const page=read("switches.html"), payload=read("phases.json").trim();
check(page.includes('<script id="data" type="application/json">'+payload+"</script>"));
const code=page.split('<script id="math">')[1].split("</script>")[0];
const {layout,cutoffs,middle,locate,neighbors,weights}=
  new Function(code+"\nreturn {layout,cutoffs,middle,locate,neighbors,weights};")();
let state=694201;
function random() {
  state=(Math.imul(1664525,state)+1013904223)>>>0;
  return state/2**32;
}
function counts(shape) {
  const n=shape.n, edges=neighbors(shape);
  const back=edges.map((adj,i)=>adj.reduce((m,j)=>i>j?m|1<<j:m,0));
  const sizes=[];
  function visit(i,used,k) {
    if(i===n) {sizes[k]=(sizes[k]||0)+1; return;}
    visit(i+1,used,k);
    if(!(used&back[i])) visit(i+1,used|1<<i,k+1);
  }
  visit(0,0,0);
  return sizes;
}
function geometry(shape) {
  const {pts,paths,radius}=layout(shape);
  check.equal(pts.length,shape.n);
  check.equal(paths.length,shape.n-1);
  check(radius>=9);
  for(const [x,y] of pts)
    check(x>=radius && x<=472-radius && y>=radius && y<=340-radius);
  for(const [i,j] of paths) {
    const [x,y]=pts[i], [u,v]=pts[j];
    const dx=u-x, dy=v-y;
    for(let k=0;k<pts.length;k++) {
      if(k===i || k===j) continue;
      const a=pts[k][0]-x, b=pts[k][1]-y;
      const t=Math.max(0,Math.min(1,(a*dx+b*dy)/(dx*dx+dy*dy)));
      check(Math.hypot(a-t*dx,b-t*dy)>radius+1,"line through vertex");
    }
  }
}
const data=JSON.parse(payload),seen=new Set();
let phases=0,samples=0,changes=0;
for(const [limit,groups] of Object.entries(data)) for(const [cap,table] of Object.entries(groups)) {
  const cuts=cutoffs(table);
  changes+=cuts.length;
  check.equal(cuts.length+1,table.shapes.length);
  table.shapes.forEach((shape,i)=>{
    phases++;
    check(shape.n<=Number(limit));
    const x=middle(cuts,i);
    check.equal(locate(cuts,x),i);
    const a=neighbors(shape);
    check(a.every(adj=>adj.length<=Number(cap)));
    if(!seen.has(shape.parents)) {
      check.deepEqual(counts(shape),shape.ranks);
      geometry(shape);
      seen.add(shape.parents);
    }
    const w=weights(shape,x);
    check(Math.abs(w.marginal.reduce((s,p)=>s+p,0)-w.mean)<1e-10);
    check(Math.abs(w.probability.reduce((s,p)=>s+p,0)-1)<1e-10);
    const score=(s,x)=>{
      const {mean,alpha}=weights(s,x);
      return mean/alpha;
    };
    for(const other of table.shapes) if(other!==shape)
      check(score(other,x)>w.mean/w.alpha);
    if(i>0) {
      const left=table.shapes[i-1], t=cuts[i-1];
      check(Math.abs(score(left,t)-score(shape,t))<1e-12);
    }
    for(let k=0;k<100;k++) {
      const pick=w.sample(random);
      check(new Set(pick).size===pick.length && pick.length<=w.alpha);
      check(pick.every(v=>a[v].every(u=>!pick.includes(u))));
      samples++;
    }
  });
}
check.equal(phases,645);
check.equal(seen.size,137);
check.equal(changes,609);
console.log("PASS",phases,"phases,",changes,"switches,",seen.size,"trees,",samples,"draws");
