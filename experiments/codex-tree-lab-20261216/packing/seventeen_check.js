// Offline cross-check, Node 18+ with no dependencies. Run from any directory.
'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const source=fs.readFileSync(path.join(__dirname,'seventeen.html'),'utf8');
function script(name) {
  const start='<script id="'+name+'" type="text/plain">';
  const pos=source.indexOf(start);
  assert(pos>=0);
  return source.slice(pos+start.length,source.indexOf('</script>',pos)).trim();
}
const input=require('node:zlib').gunzipSync(Buffer.from(script('hosts'),'base64')).toString('utf8');
const names=['hosts15','extra16','extra17','rectangles','splits'];
assert.equal(input,names.map(file=>fs.readFileSync(path.join(__dirname,
  '../../../certificates/erdos-743-parity/'+file+'.txt'),'utf8')).join('\0'));
const {inventory,solve}=Function(script('engine')+'\nreturn {inventory, solve}')();
const db=inventory(input);
const counts=[0,1,1,1,2,3,6,11,23,47,106,235,551,1301,3159,7741,19320,48629];
assert.deepEqual(db.trees.map(row=>row.length),counts);

// A different test for unlabelled equality. Root at every vertex, encode
// ordered subtrees as sorted strings, and compare the lexicographic minima.
function key(g) {
  function branch(i,prev){
    return '('+g[i].filter(v=>v!==prev).map(v=>branch(v,i)).sort().join('')+')';
  }
  return g.map((adj,v)=>adj.length?branch(v,-1):'z').sort()[0];
}
const keys=db.trees.map((row,k)=>{
  if(k<2)return [];
  const codes=row.map(tree=>key(tree.a.map(mask=>Array.from({length:k},(_,j)=>j)
    .filter(j=>mask&(1<<j)))));
  assert.equal(new Set(codes).size,counts[k]);
  return codes;
});
function check(choice) {
  const used=new Set(), orders=new Set();
  const trace={};
  for(const {k,edges} of solve(db,choice,trace)){
    assert(!orders.has(k));orders.add(k);
    const adj=Array.from({length:17},()=>[]);
    assert.equal(edges.length,k-1);
    for(const [i,j] of edges){
      assert(i>=0 && j>=0 && i<17 && j<17 && i!==j);
      assert.equal(i+j<17,!!(k%2));
      const hash=17*Math.min(i,j)+Math.max(i,j);
      assert(!used.has(hash));used.add(hash);
      adj[i].push(j);adj[j].push(i);
    }
    const seen=new Set([edges[0][0]]);
    for(const i of seen)for(const j of adj[i])seen.add(j);
    assert.equal(seen.size,k);
    assert.equal(key(adj),keys[k][choice[k]]);
  }
  assert.equal(orders.size,16);
  assert.equal(used.size,136);
  return trace;
}
assert.equal(check(counts.map(()=>0)).kind,'direct');
check(counts.map(n=>Math.max(n-1,0)));
const home=[0,0,0,0,1,1,4,8,16,35,45,113,289,505,1718,3469,6748,38752];
assert.equal(check(home).kind,'forward');
assert.equal(check(Object.assign(home.slice(),{17:42840,15:1455})).kind,'reverse');
const hard=Object.assign(home.slice(),{17:1307,16:200,15:10,14:0,13:12,12:30,11:56});
const info=check(hard);
assert.equal(info.kind,'split');
assert.equal(info.splits,5);
assert.equal(check(Object.assign(hard.slice(),{13:155})).splits,1);
assert.throws(()=>solve(db,Object.assign(home.slice(),{17:48629})),/Unknown tree/);
const every=process.argv.includes('--every');
const seen=counts.map(()=>new Set());
const trials=every?counts[17]:100;
for(let i=0;i<trials;i++){
  const choice=counts.map((n,k)=>k<2?0:((every?i:401*i)+k*k)%n);
  choice.forEach((t,k)=>seen[k].add(t));
  check(choice);
  if((i+1)%2000===0)console.log('Checked',i+1);
}
if(every)for(let k=2;k<=17;k++)assert.equal(seen[k].size,counts[k]);
console.log('Passed',trials+6,'sequences and all four search routes.');
