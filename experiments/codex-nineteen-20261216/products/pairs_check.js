// Reconstruct all 192 choices from the triangle's CSV ledger. Check
// that each outside/inside choice has the claimed independence.
'use strict';
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
const code=read('pairs.html').split('<script id="engine">')[1].split('</script>')[0];
const {make,layout,csv,EXAMPLES}=Function(code+'\nreturn {make,layout,csv,EXAMPLES};')();
const sources=read('../destinations/bank120.txt').trim().split(/\r?\n/);
for(const [id,g] of Object.entries(EXAMPLES.bank))
  assert.deepEqual(g,sources[id].trim().split(/\s+/).map(Number));
assert.deepEqual(EXAMPLES.cases.map(c=>c.seed),read('small.txt').trim().split(/\r?\n/).slice(1));

// Tree comparison by taking the smallest rooted word over all roots.
function word(edges,k){
  const g=new Map();
  for(const [i,j] of edges){
    if(!g.has(i))g.set(i,[]);
    if(!g.has(j))g.set(j,[]);
    g.get(i).push(j);g.get(j).push(i);
  }
  assert.equal(edges.length,k-1);
  assert.equal(g.size,k);
  const seen=new Set([edges[0][0]]);
  for(const x of seen)for(const y of g.get(x))seen.add(y);
  assert.equal(seen.size,k);
  function branch(x,p){
    return '('+g.get(x).filter(i=>i!==p).map(i=>branch(i,x)).sort().join('')+')';
  }
  if(k!==17&&k!==19)assert.ok([...g.values()].some(r=>r.length===k-1));
  return [...seen].map(x=>branch(x,-1)).sort()[0];
}
function check(row){
  const groups=Array.from({length:20},()=>[]);
  const lines=csv(row).trim().split('\n');
  assert.equal(lines.shift(),'i,j,tree');
  assert.equal(lines.length,171);
  const pairs=new Set();
  for(const line of lines){
    const [i,j,k]=line.split(',').map(Number);
    assert.ok([i,j,k].every(Number.isInteger)&&0<=i&&i<j&&j<=18&&k>=2&&k<=19);
    assert.equal(i+j<19,k%2===1);
    pairs.add(19*i+j);
    groups[k].push([i,j]);
  }
  assert.equal(pairs.size,171);
  const shapes=groups.map((e,k)=>k>=2&&word(e,k));
  for(const k of [17,19]){
    const {live,coords,w,h}=layout(row.result[k],k);
    assert.equal(live.length,k);
    for(const x of live){
      const [a,b]=coords[x];
      assert.ok(Math.min(a,b,w-a,h-b)>13);
      for(const y of live)if(x!==y)
        assert.ok(Math.hypot(coords[y][0]-a,coords[y][1]-b)>26);
    }
  }
  return [shapes[row.k],shapes[36-row.k]];
}
let n=0;
for(let trial=0;trial<3;trial++){
  const outer=[],inner=[];
  for(let a=0;a<8;a++)for(let b=0;b<8;b++){
    const [x,y]=check(make(trial,a,b));
    if(!b)outer[a]=x;
    if(!a)inner[b]=y;
    assert.equal(x,outer[a]);
    assert.equal(y,inner[b]);
    ++n;
  }
  assert.equal(new Set(outer).size,8);
  assert.equal(new Set(inner).size,8);
}
const sample=make(0,0,0);
sample.owner[19]=sample.owner[19]===19?17:19;
assert.throws(()=>check(sample));
EXAMPLES.cases[1].outer[0]='0'.repeat(19);
assert.throws(()=>make(1,0,0),/injection/);
EXAMPLES.cases[2].inner[0][1]='';
assert.throws(()=>make(2,0,0),/injection/);
console.log('PASS',n,'partitions, each with 171 edges, both independence checks and three controls');
