// Offline cross-check, Node 18+ with no dependencies. Run from any directory.
'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const source=fs.readFileSync(path.join(__dirname,'fifteen.html'),'utf8');
function script(name) {
  const start='<script id="'+name+'" type="text/plain">';
  const pos=source.indexOf(start);
  assert(pos>=0);
  return source.slice(pos+start.length,source.indexOf('</script>',pos)).trim();
}
const input=script('hosts');
assert.equal(input,fs.readFileSync(path.join(__dirname,
  '../../../certificates/erdos-743-parity/hosts15.txt'),'utf8').trim());
const {inventory,solve}=Function(script('engine')+'\nreturn {inventory, solve}')();
const db=inventory(input);
const counts=[0,1,1,1,2,3,6,11,23,47,106,235,551,1301,3159,7741];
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
  for(const {k,edges} of solve(db,choice)){
    assert(!orders.has(k));orders.add(k);
    const adj=Array.from({length:15},()=>[]);
    assert.equal(edges.length,k-1);
    for(const [i,j] of edges){
      assert(i>=0 && j>=0 && i<15 && j<15 && i!==j);
      assert.equal(i+j<15,!!(k%2));
      const hash=15*Math.min(i,j)+Math.max(i,j);
      assert(!used.has(hash));used.add(hash);
      adj[i].push(j);adj[j].push(i);
    }
    const seen=new Set([edges[0][0]]);
    for(const i of seen)for(const j of adj[i])seen.add(j);
    assert.equal(seen.size,k);
    assert.equal(key(adj),keys[k][choice[k]]);
  }
  assert.equal(orders.size,14);
  assert.equal(used.size,105);
}
check(counts.map(()=>0));
check(counts.map(n=>Math.max(n-1,0)));
check([0,0,0,0,1,1,4,8,16,35,45,56,30,155,29,195]);
const seen=counts.map(()=>new Set());
for(let i=0;i<counts[15];i++){
  const choice=counts.map((n,k)=>k<2?0:(i+k*k)%n);
  choice.forEach((t,k)=>seen[k].add(t));
  check(choice);
}
for(let k=2;k<=15;k++)assert.equal(seen[k].size,counts[k]);
console.log('Passed 7744 sequences including every shape at every order individually.');
