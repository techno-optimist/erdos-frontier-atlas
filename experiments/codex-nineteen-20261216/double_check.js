// Run with Node from any directory. No browser, network or packages.
'use strict';
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
const sources=read('../codex-tree-lab-20261216/packing/swap.html');
const block=read('double.html').split('<script id="packing">')[1].split('</script>')[0];
assert.equal(block.match(/^const STARTERS=.*$/m)[0],sources.match(/^const STARTERS=.*$/m)[0]);
const {start,options,sums,swap,csv,census}=Function(block+'\nreturn {start,options,sums,swap,csv,census};')();

// This check uses maps keyed by edge strings and a union-find on each order.
function edge(a,b){return a<b?a+','+b:b+','+a}
function inspect(trees){
  const owner=new Map();
  for(let k=2;k<=19;k++){
    const p=new Map();
    function root(a){
      assert.ok(Number.isInteger(a)&&a>=0&&a<19);
      if(!p.has(a))p.set(a,a);
      return a===p.get(a)?a:root(p.get(a));
    }
    for(const [u,v] of trees[k]){
      const i=root(u),j=root(v);
      assert.notEqual(i,j);
      p.set(i,j);
      assert.ok(!owner.has(edge(u,v)));
      owner.set(edge(u,v),k);
    }
    assert.equal(p.size,k);
    assert.equal(new Set([...p.keys()].map(root)).size,1);
  }
  assert.equal(owner.size,171);
  return owner;
}
let starts=0,centers=0,checks=0;
function verify(data,before,v,r,a){
  const {x}=data;
  const after=inspect(r.after);
  const rows=csv(data,r).trim().split('\n');
  assert.equal(rows.shift(),'u,v,tree_before,tree_after');
  assert.equal(rows.length,171);
  const keys=new Set();
  for(const row of rows){
    const [i,j,u,w]=row.split(',').map(Number);
    assert.ok(i<j);
    keys.add(edge(i,j));
    assert.equal(u,before.get(edge(i,j)));
    assert.equal(w,after.get(edge(i,j)));
  }
  assert.equal(keys.size,171);
  // Every other tree must agree edge for edge under the reported permutation.
  for(const [key,k] of before)if(k!==17){
    const [i,j]=key.split(',').map(Number);
    const f=t=>!r.changed.has(k)?t:t===x?v:t===v?x:t;
    assert.equal(after.get(edge(f(i),f(j))),k);
  }
  for(const [u,d] of [[x,16-a],[v,1+a],...data.A.filter(u=>u!==v).map(u=>[u,1])]){
    assert.equal(r.after[17].filter(e=>e.includes(u)).length,d);
  }
  assert.equal(after.get(edge(x,v)),17);
  checks++;
}
for(const example of ['mixed','paths','stars'])for(const x of [0,1])for(let w=0;w<18;w++)if(w!==x){
  const data=start(example,x,w);
  const before=inspect(data.initial);
  starts++;
  const partners=options(data);
  assert.ok(partners.length);
  for(const {v,groups} of partners){
    assert.ok(groups.length>=8);
    const ways=sums(groups);
    for(let a=0;a<16;a++)verify(data,before,v,swap(data,v,ways[a]),a);
    // Check every single toggle, including groups skipped by the shortest sum.
    groups.forEach((g,i)=>verify(data,before,v,swap(data,v,[i]),g.leaves.length));
    centers++;
  }
}
assert.equal(starts,102);
const data=start('mixed',0,7), v=options(data)[0].v;
assert.throws(()=>swap(data,v,[1,1]),/Invalid group/);
assert.throws(()=>start('mixed',0,0),/Bad example/);
data.initial[17][2]=data.initial[17][1];
assert.throws(()=>census(data.initial),/Repeated edge/);
assert.throws(()=>inspect(data.initial));
console.log({starts,centers,checks,controls:'passed'});
