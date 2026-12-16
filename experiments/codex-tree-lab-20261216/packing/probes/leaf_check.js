// Exercise the offline solver with no network or package dependencies.
// Use a separate tree generator and replay each packing as sets of host edges.
"use strict";
const fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
const assert=require("node:assert/strict");
const page=fs.readFileSync(path.join(__dirname,"leaf.html"),"utf8");
const solver=page.split('<script id="solver">')[1].split('</script>')[0];
const ui=vm.runInNewContext(solver+"\n;({graph,decision,anchored,partition,ordinary,example})");
function verify(tree,res,z){
  const n=tree.length+1,p=res.p;
  assert.equal(p.length,n);
  assert.equal(new Set(p).size,n);
  assert.equal(res.centers.length,n/2-1);
  const free=new Set();
  for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(u+v<n)free.add(u*n+v);
  for(const [x,y] of tree){
    const u=p[x],v=p[y];
    assert(Number.isInteger(u)&&u>=0&&u<n&&Number.isInteger(v)&&v>=0&&v<n);
    assert(free.delete(Math.min(u,v)*n+Math.max(u,v)));
  }
  if(z!==undefined)assert.equal(p[z],n/2);
  const parts=ui.partition(tree,res,z);
  for(let j=0;j<res.centers.length;j++){
    const a=res.centers[j],part=[];
    for(const e of free)if(Math.floor(e/n)===a||e%n===a){
      free.delete(e);part.push(e);
    }
    assert.equal(part.length,n-3-2*j);
    assert.equal(parts[j+1].length,part.length);
    if(z!==undefined)assert.equal(part.filter(e=>Math.floor(e/n)===p[z]||e%n===p[z]).length,1);
  }
  assert.equal(free.size,0);
}
// Find a canonical word by deleting leaves down to the center.
function key(tree){
  const adj=Array.from({length:tree.length+1},()=>[]);
  for(const [u,v] of tree){adj[u].push(v);adj[v].push(u);}
  const count=adj.map(a=>a.length);
  let left=count.length,outer=count.map((_,i)=>i).filter(i=>count[i]===1);
  while(left>2){
    const next=[];
    left-=outer.length;
    for(const v of outer)for(const u of adj[v])if(--count[u]===1)next.push(u);
    outer=next;
  }
  function rooted(v,p){
    return "("+adj[v].filter(u=>u!==p).map(u=>rooted(u,v)).sort().join("")+")";
  }
  return outer.map(v=>rooted(v,-1)).sort()[0];
}
function test(tree){
  const a=ui.graph(tree);
  let tips=0,blocked=0;
  for(let i=0;i<a.length;i++)if(a[i].length===1){
    tips++;
    const d=ui.decision(a,i);
    if(d.ok)verify(tree,ui.anchored(a,i),i);
    else blocked++;
  }
  verify(tree,ui.ordinary(a));
  return [tips,blocked,Number(tips===blocked)];
}
// Expected counts are from independent rooted deletion in pruning.py and marks.py.
const expected={
  2:[1,2,0,0],4:[2,5,0,0],6:[6,21,1,0],8:[23,101,5,0],
  10:[106,556,23,1],12:[551,3365,110,1],14:[3159,22007,572,2],
  16:[19320,151264,3100,4]
};
let trees=[[]],total=0;
for(let n=2;n<=16;n++){
  const all=new Map();
  for(const t of trees)for(let v=0;v<n-1;v++){
    const b=t.concat([[v,n-1]]);all.set(key(b),b);
  }
  trees=Array.from(all.values());
  if(n%2)continue;
  const result=[trees.length,0,0,0];
  for(const t of trees)test(t).forEach((v,j)=>result[j+1]+=v);
  assert.deepEqual(result,expected[n]);total+=result[1];
}
assert.equal(total,177321);
for(const name of ["3,3,3","triangle","third"]){
  const example=ui.example(name);
  assert.equal(test(example)[2],1);
  const moved=example.map(e=>e.includes(example.length)?[0,example.length]:e);
  assert.equal(test(moved)[2],0);
}
assert.equal(test(ui.example("3,3,2,1"))[1],2);
console.log("PASS",total,"tip choices through order 16 and the editor examples");
