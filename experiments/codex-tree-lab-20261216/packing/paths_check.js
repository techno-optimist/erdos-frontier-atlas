// Run with Node 20 or newer. No dependencies, network calls or DOM.
"use strict";
const fs = require("node:fs"), vm = require("node:vm"), path = require("node:path");
const check = require("node:assert/strict");
const text = fs.readFileSync(path.join(__dirname,"paths.html"), "utf8");
const code = text.split('<script id="constructor">')[1].split("</script>")[0];
const {cycles,paths} = vm.runInNewContext(code+"\nmarkedCycles", {});
const range = n=>Array.from({length:n},(_,i)=>i);

function verify(request, result, rooted) {
  const {pairs,n,m,spare} = result;
  check.equal(n,rooted ? request.length-1 : 2*request.length+1);
  check.equal(2*m+1, n);
  check.equal(pairs.length,m);
  const matrix = new Uint8Array(n*n), marks = [spare], sizes=[1], steps=[];
  const scan = (row, closed) => {
    check.equal(new Set(row).size,row.length);
    for (const v of row) check.ok(Number.isInteger(v) && v>=0 && v<n);
    for (let j=closed?0:1; j<row.length; j++) {
      const u=row[j], v=row[(j+row.length-1)%row.length];
      matrix[n*u+v]++;
      matrix[n*v+u]++;
    }
  };
  for (let j=0; j<m; j++) {
    const row=pairs[j], {A,B,d,i,x,cycle}=row;
    check.equal(cycle.length,n);
    const a=cycle.indexOf(A), b=cycle.indexOf(B), step=Math.abs(a-b);
    check.ok(a>=0 && b>=0);
    check.equal(Math.min(step,n-step),d);
    steps.push((x+i)%m);
    marks.push(A,B);
    if (rooted) {
      const {short,long}=row;
      check.equal(short.size,j+2);
      check.equal(long.size,n-j);
      for (const [side,target] of [[short,A],[long,B]]) {
        sizes.push(side.size);
        check.equal(side.path.length,side.size);
        check.equal(side.path[request[side.size]],target);
        scan(side.path,false);
        for (let u=1; u<side.path.length; u++) {
          const delta=Math.abs(cycle.indexOf(side.path[u])-cycle.indexOf(side.path[u-1]));
          check.ok(delta===1 || delta===n-1);
        }
      }
      check.equal(short.line[0],long.line[0]);
      check.equal(short.line[short.size-1],long.line[long.size-1]);
    } else {
      check.equal(request[j],d);
      scan(cycle,true);
    }
  }
  if (rooted) check.deepEqual(sizes.sort((a,b)=>a-b),range(n).map(i=>i+1));
  check.deepEqual(marks.sort((a,b)=>a-b),range(n));
  check.deepEqual(steps.sort((a,b)=>a-b),range(m));
  for (let u=0; u<n; u++) for (let v=0; v<n; v++) check.equal(matrix[n*u+v],+(u!==v));
}
let count=0;
function checkPaths(n, roots) {
  if (roots.length===n+1) {
    verify(roots,paths(roots),true);
    count++;
    return;
  }
  for (let k=0; k*2<roots.length; k++) checkPaths(n,roots.concat(k));
}
for (let n=3; n<=11; n+=2) checkPaths(n,[null]);
console.log("Rooted paths up to reversal, odd n from 3 to 11",count);
check.equal(count,89438);
count=0;
function checkCycles(m, ds) {
  if (ds.length===m) {
    verify(ds,cycles(ds),false);
    count++;
    return;
  }
  for (let d=ds[ds.length-1]||1; d<=m; d++) checkCycles(m,ds.concat(d));
}
for (let m=1; m<=10; m++) checkCycles(m,[]);
console.log("All distance multisets through n=21",count);
check.equal(count,125476);
let state=743;
function random(n) {
  state=(Math.imul(state,1664525)+1013904223)>>>0;
  return Math.floor(n*state/4294967296);
}
count=0;
for (let n=3; n<=41; n+=2) for (let sample=0; sample<50; sample++) {
  const m=n>>1, roots=[null,...range(n).map(i=>random(i+1))];
  const ds=range(m).map(()=>random(m)+1);
  verify(roots,paths(roots),true);
  verify(ds,cycles(ds),false);
  count+=2;
}
console.log("Additional placements through n=41",count);
const hard=[1,...range(17).map(()=>5)];
verify(hard,cycles(hard),false);
for (const bad of [[],[0],[1,3]]) check.throws(()=>cycles(bad));
for (const bad of [[null,0,0],[null,1,0,0],[null,0,-1,1]]) check.throws(()=>paths(bad));
console.log("PASS");
