#!/usr/bin/env node
"use strict";

// Run node pivot_check.js from any directory. No packages or browser required.
// Read the exact solver used by the page, keeping the checks independent.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const page = fs.readFileSync(path.join(__dirname, "pivot.html"), "utf8");
const scripts = new Map(Array.from(page.matchAll(/<script id="([^"]+)">([\s\S]*?)<\/script>/g),
  m => [m[1], new vm.Script(m[2], {filename: "pivot.html/" + m[1]})]));
assert.deepEqual([...scripts.keys()], ["solver","interface"]);
const context = vm.createContext({});
scripts.get("solver").runInContext(context);
const P = vm.runInContext("Pivot",context);

const bit = Array.from({length:51}, (_,i) => 1n << BigInt(i));
const pop = mask => mask.toString(2).replace(/0/g, "").length;
const sorted = it => Array.from(it).sort((a,b) => a-b);
const totals = {trees:0, colorings:0, directions:0, examples:0, cuts:0, layouts:0};

function verify(parents, cut, fill) {
  assert(cut>=0n && fill>=0n && (cut|fill)<bit[parents.length] && !(cut&fill));
  for (let i=1;i<parents.length;i++) {
    const u = bit[i], v = bit[parents[i]];
    if (!(cut&(u|v))) assert(Boolean(u&fill)!==Boolean(v&fill));
  }
}

function checkBest(t, costs, best) {
  const ordered = sorted(costs.keys());
  assert.deepEqual(sorted(best.keys()),ordered);
  for (const [n,w] of best) {
    verify(t.parents,w.cut,w.fill);
    assert.equal(pop(w.fill),n);
    assert.equal(w.size,n);
    assert.equal(w.used,costs.get(n));
    assert.equal(pop(w.cut),w.used);
  }
  const intact = ordered.filter(n => costs.get(n)===0);
  assert.equal(t.lo,intact[0]);
  assert.equal(t.hi,intact[intact.length-1]);
  for (let k=0;k<=3;k++) {
    const want=[];
    for (let g=t.lo;g<=t.hi;g++) if (!costs.has(g) || costs.get(g)>k) want.push(g);
    assert.deepEqual(Array.from(P.gaps(t,best,k)),want);
  }
}

// Small trees. Try every assignment in the alphabet open, filled, removed
// with at most three removals, rejecting conflicts as soon as they arise.
function brute(parents) {
  const cuts = new Map(), costs = new Map();
  function put(i,cut,fill,used) {
    if (i===parents.length) {
      totals.colorings++;
      if (!cuts.has(cut)) cuts.set(cut,new Set());
      cuts.get(cut).add(fill);
      const n=pop(fill);
      costs.set(n, Math.min(used,costs.get(n)??Infinity));
      return;
    }
    const p = i ? bit[parents[i]] : 0n;
    if (!i || p&(cut|fill)) put(i+1,cut,fill,used);
    if (!(p&fill)) put(i+1,cut,fill|bit[i],used);
    if (used<3) put(i+1,cut|bit[i],fill,used+1);
  }
  put(0,0n,0n,0);
  return {cuts,costs};
}

// Cut v and compare each branch to every brute-force coloring, including
// reachable targets. A strict crossing can coexist with an equality elsewhere.
function signs(t,cuts) {
  const n=t.n, full=bit[n]-1n, descendants=bit.slice(0,n);
  for (let i=n-1;i>0;i--) descendants[t.parents[i]] |= descendants[i];
  const X = [...cuts.get(0n)].find(m=>pop(m)===t.hi && (t.hi!==t.lo || (m&1n)));
  assert.equal(t.x,X);
  for (let v=0;v<n;v++) {
    const fills=cuts.get(bit[v]), expected=new Map();
    for (let u=0;u<n;u++) if (t.parents[u]===v || t.parents[v]===u) {
      const piece=t.parents[u]===v ? descendants[u] : full^descendants[v];
      const other=full^piece^bit[v];
      const one=(X&piece)|(other&~X), others=full^bit[v]^one;
      const crosses=new Set();
      for (const f of fills) {
        const a=pop(f), b=pop(f^piece);
        for (let g=a+1;g<b;g++) crosses.add(g);
      }
      expected.set(u,{piece,one,others,crosses});
      const reverse=P.signs(t,u,0).find(row=>row.via===v);
      // Edge reversal swaps the two *counts*, even if a sign is zero.
      assert.equal(pop(one),pop(reverse.others));
      assert.equal(pop(others),pop(reverse.one));
    }
    for (let g=0;g<=n;g++) {
      const got=P.signs(t,v,g);
      assert.deepEqual(sorted(got.map(row=>row.via)),sorted(expected.keys()));
      for (const d of got) {
        totals.directions++;
        const e=expected.get(d.via);
        assert.equal(d.piece,e.piece);
        assert.equal(d.one,e.one);
        assert.equal(d.others,e.others);
        assert.equal(Boolean(d.cross),e.crosses.has(g));
        if (d.cross) {
          const {a,b,left,right}=d.cross;
          assert(fills.has(left) && fills.has(right) && (left^right)===e.piece);
          assert(pop(left)===a && a<g && g<b && b===pop(right));
          assert.equal(P.nextMove(t,{cut:bit[v],fill:left},g,e.piece).fill,right);
        }
      }
    }
  }
}

function small(parents) {
  totals.trees++;
  const t=P.graph(parents), {cuts,costs}=brute(parents);
  checkBest(t,costs,P.solutions(t));
  for (let k=0;k<=2;k++) {
    const want=sorted(costs.keys()).filter(g=>costs.get(g)<=k);
    assert.deepEqual(sorted(P.solutions(t,k).keys()),want);
  }
  for (const [cut,fills] of cuts) {
    const fixed=P.orientations(P.parts(t,cut));
    const want=new Set(Array.from(fills,pop));
    assert.deepEqual(sorted(fixed.keys()),sorted(want));
    for (const [n,f] of fixed) assert(fills.has(f) && pop(f)===n);
    // Restoring the first removed vertex may force some pieces to flip.
    // The proposed repair should attain the minimum number of recolorings.
    if (cut) {
      const w={cut,fill:fills.values().next().value}, i=bit.findIndex(b=>Boolean(cut&b));
      const repaired=P.edit(t,w,i,"remove",3), options=cuts.get(cut^bit[i]);
      assert.equal(repaired.cut,cut^bit[i]);
      assert(options.has(repaired.fill));
      const changed=f=>pop((w.fill^f)&~cut);
      assert.equal(changed(repaired.fill),Math.min(...Array.from(options,changed)));
    }
  }
  signs(t,cuts);
}
function trees(parents) {
  small(parents);
  if (parents.length<7) for (let i=0;i<parents.length;i++) trees([...parents,i]);
}

// Larger examples. Enumerate deletion sets directly. Label components
// in parent order, then multiply their two-term counting polynomials with
// Boolean coefficients, packed as the bits of one nonnegative integer.
function allCuts(t) {
  const costs=new Map(), color=[0];
  for (let i=1;i<t.n;i++) color[i]=1-color[t.parents[i]];
  function visit(cut,from,k) {
    totals.cuts++;
    const labels=[], groups=[];
    for (let i=0;i<t.n;i++) if (!(cut&bit[i])) {
      const parent=labels[t.parents[i]];
      if (parent===undefined) {
        labels[i]=groups.length;
        groups.push([0,0]);
      } else labels[i]=parent;
      groups[labels[i]][color[i]]++;
    }
    let polynomial=1n;
    for (const [a,b] of groups)
      polynomial=(polynomial<<BigInt(a))|(polynomial<<BigInt(b));
    const fixed=P.orientations(P.parts(t,cut));
    for (const [n,f] of fixed) {
      assert(polynomial&bit[n]);
      polynomial^=bit[n];
      assert.equal(pop(f),n);
      verify(t.parents,cut,f);
      costs.set(n,Math.min(k,costs.get(n)??Infinity));
    }
    assert.equal(polynomial,0n);
    if (k<3) for (let i=from;i<t.n;i++) visit(cut|bit[i],i+1,k+1);
  }
  visit(0n,0,0);
  checkBest(t,costs,P.solutions(t));
  return costs;
}

function layout(t,width,height) {
  const {xy,radius:r}=P.layout(t,width,height);
  assert(r>8);
  const area=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
  for (let i=0;i<t.n;i++) {
    const [x,y]=xy[i];
    assert(x>=r && x<=width-r && y>=r && y<=height-r);
    for (let j=0;j<i;j++) assert(Math.hypot(xy[j][0]-x,xy[j][1]-y)>2*r+2);
    if (!i) continue;
    const a=xy[i], b=xy[t.parents[i]], dx=b[0]-x, dy=b[1]-y;
    for (let j=0;j<t.n;j++) if (j!==i && j!==t.parents[i]) {
      const c=xy[j], projection=(c[0]-x)*dx+(c[1]-y)*dy;
      if (projection>0 && projection<dx*dx+dy*dy)
        assert(Math.abs(area(a,b,c))>(r+1)*Math.hypot(dx,dy));
      if (j>i && t.parents[j]!==i && t.parents[j]!==t.parents[i]) {
        const d=xy[t.parents[j]];
        assert(area(a,b,c)*area(a,b,d)>=0 || area(c,d,a)*area(c,d,b)>=0);
      }
    }
  }
  totals.layouts++;
}

function example(t) {
  totals.examples++;
  const costs=allCuts(t), best=P.solutions(t);
  const want=t.extra ? [] : Array.from({length:t.L},(_,i)=>t.goal+i);
  assert.deepEqual(Array.from(P.gaps(t,best,t.k)),want);
  assert.equal(costs.get(t.goal),t.extra ? 1 : t.k+1);
  const start=P.start(t);
  verify(t.parents,start.cut,start.fill);
  assert(pop(start.cut)<=t.k);
  if (t.extra) {
    assert.equal(pop(start.fill),6);
    assert(P.signs(t,0,6).some(d=>!!d.cross));
  } else {
    const move=P.nextMove(t,start,t.goal);
    assert(pop(start.fill)<t.goal && pop(move.fill)>=t.goal+t.L);
    assert.equal(start.fill^move.fill,move.piece);
    if (t.k) for (const g of want) {
      const directions=P.signs(t,0,g);
      assert.equal(directions.length,3);
      for (const d of directions) {
        assert(d.cross && pop(d.one)<g && pop(d.others)>g);
        assert.equal(P.nextMove(t,{cut:1n,fill:d.cross.right},g,d.piece).fill,d.cross.left);
      }
    }
  }
  for (let i=0;i<t.n;i++) {
    const flip=P.edit(t,start,i,"flip",t.k);
    if (start.cut&bit[i]) assert.equal(flip,null);
    else {
      verify(t.parents,flip.cut,flip.fill);
      assert.equal(P.edit(t,flip,i,"flip",t.k).fill,start.fill);
    }
    const next=P.edit(t,start,i,"remove",t.k);
    if (!t.k) assert.equal(next,null);
    else {
      verify(t.parents,next.cut,next.fill);
      assert(pop(next.cut)<=t.k);
      assert.equal(Boolean(next.cut&bit[i]),!Boolean(start.cut&bit[i]));
    }
  }
  for (const [width,small,big] of [[280,282,356],[330,289,357],[398,348,430],
       [402,315,435],[480,315,435],[580,390,465],[700,365,490]])
    layout(t,width,t.n>25 ? big : small);
}

trees([-1]);
assert.equal(totals.trees,874);
for (let k=0;k<=5;k++) for (let L=1;L<=6;L++) {
  let order=L+3;
  for (let j=0;j<k;j++) order=1+3*order;
  assert.equal(P.minimum(k,L),order);
  if (order>49) assert.throws(()=>P.build(k,L),/at most 49/);
  else {
    const t=P.build(k,L);
    assert.equal(t.n,order);
    example(t);
  }
}
example(P.build(1,1,true));
for (const [n,parameters] of Object.entries(P.settings))
  assert.equal(P.build(...parameters).n,Number(n));

// Regressions for illegal states and a misleading jump-only criterion.
const t=P.build(1,1), w=P.start(t);
assert.equal(pop(w.fill),5);
assert.equal(pop(P.nextMove(t,w,6).fill),7);
assert.equal(P.edit(t,w,1,"remove",1).cut,2n);
assert.equal(P.edit(t,{cut:3n,fill:t.x&~3n},2,"remove",2),null);
assert.throws(()=>P.graph([-1,1]),/parent/);
assert.throws(()=>P.check(t,{cut:1n,fill:1n}),/Conflicting/);
assert.throws(()=>P.check(t,{cut:0n,fill:0n}),/Equal colors/);
assert.throws(()=>P.check(t,{cut:0n,fill:t.x|bit[t.n]}),/Conflicting/);
assert.deepEqual(Array.from(P.gaps(t,P.solutions(t),1)),[6]);
assert.equal(totals.examples,15);
console.log("PASS",totals);
