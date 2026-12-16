// Offline cross-check, Node 18+ with no dependencies. Run from any directory.
'use strict';
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const source=fs.readFileSync(path.join(__dirname,'eighteen.html'),'utf8');
function script(name) {
  const start='<script id="'+name+'" type="text/plain">';
  const pos=source.indexOf(start);
  assert(pos>=0);
  return source.slice(pos+start.length,source.indexOf('</script>',pos)).trim();
}
const input=require('node:zlib').gunzipSync(Buffer.from(script('hosts'),'base64')).toString('utf8');
const names=['hosts15','extra16','extra17','rectangles','splits',
  'leaves18','destinations','crossing','continued','deeper','harder','islands'];
assert.equal(input,names.map((file,i)=>fs.readFileSync(path.join(__dirname,
  (i<5?'../../../certificates/erdos-743-parity/':'')+file+'.txt'),'utf8')).join('\0'));
const {inventory,solve}=Function(script('engine')+'\nreturn {inventory, solve}')();
const bytes=Buffer.from(script('hints'),'base64');
const hints=bytes.length?require('node:zlib').gunzipSync(bytes):null;
const db=inventory(input,process.argv.includes('--no-hints')?null:hints);
assert.equal(db.index.rows.length,155457);
const counts=[0,1,1,1,2,3,6,11,23,47,106,235,551,1301,3159,7741,19320,48629,123867];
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
let checked=0;
const even=new Set(),odd=new Set();
function check(choice,starter=null) {
  const used=new Set(), orders=new Set();
  const trace={};
  const items=solve(db,choice,trace);
  if(starter)assert.deepEqual({items,trace},starter);
  for(const {k,edges} of items){
    assert(!orders.has(k));orders.add(k);
    const adj=Array.from({length:18},()=>[]);
    assert.equal(edges.length,k-1);
    for(const [i,j] of edges){
      assert(i>=0 && j>=0 && i<18 && j<18 && i!==j);
      assert.equal(i+j>=18,!!(k%2));
      const hash=18*Math.min(i,j)+Math.max(i,j);
      assert(!used.has(hash));used.add(hash);
      adj[i].push(j);adj[j].push(i);
    }
    const seen=new Set([edges[0][0]]);
    for(const i of seen)for(const j of adj[i])seen.add(j);
    assert.equal(seen.size,k);
    assert.equal(key(adj),keys[k][choice[k]]);
  }
  assert.equal(orders.size,17);
  assert.equal(used.size,153);
  even.add(trace.even);odd.add(trace.kind);checked++;
  return trace;
}
assert.equal(check(counts.map(()=>0)).kind,'direct');
check(counts.map(n=>Math.max(n-1,0)));
const home=[0,0,0,0,1,1,4,8,16,35,45,113,289,12,0,10,18286,1307,386];
const ex=(x,y,z)=>Object.assign(home.slice(),{18:x,16:y,14:z});
const info=check(home,JSON.parse(script('starter')));
assert.equal(info.kind,'split');
assert.equal(info.splits,5);
assert.equal(info.even,'triple');
assert.equal(info.examined,84);
assert.equal(info.options,276);
assert.equal(check(ex(386,18286,1)).examined,2);
assert.equal(check(ex(386,18286,3158)).examined,234);
assert.equal(check(Object.assign(home.slice(),{13:155})).splits,1);
assert.equal(check(Object.assign(home.slice(),{17:38752,15:3469})).kind,'forward');
assert.equal(check(Object.assign(home.slice(),{17:42840,15:1455})).kind,'reverse');
assert.equal(check(ex(123866,19319,3158)).even,'standard');
assert.equal(check(ex(73625,14275,884)).even,'joint');
assert.equal(check(ex(111341,0,488)).even,'leaves');
assert.equal(check(ex(70205,0,2803)).even,'path');
assert.equal(check(ex(54078,6786,2065)).even,'first18');
assert.equal(check(ex(119124,193,3158)).even,'first16');
// Alternate two destination lists to check the prefix trie on repeated queries.
for(let i=0;i<3;i++)for(const [x,y,row,id] of [[119124,193,155145,691],[110634,8961,82632,372]]){
  db.index.last=row;
  const t=check(ex(x,y,3158));
  assert.equal(t.row,row);assert.equal(t.destination,id);
}
assert.throws(()=>solve(db,Object.assign(home.slice(),{18:123867})),/Unknown tree/);
assert.equal(even.size,7);assert.equal(odd.size,4);
const choice=i=>counts.map((n,k)=>k<2?0:(i+k*k)%n);
for(let i=0;i<100;i++)check(choice(i*401));
console.log('Passed',checked,'sequences and all eleven route types.');
if(process.argv.includes('--joint')){
  for(const [pair,options] of db.conditional){
    assert(options.length>0);
    for(const z of [0,1,3158])check(ex(Math.floor(pair/19320),pair%19320,z));
  }
  console.log('Checked star, second and path continuations for',db.conditional.size,'conditional pairs.');
}
if(process.argv.includes('--every')){
  // Shorten the search for the even pair by alternating two families.
  // Every shape at every size occurs. The proof of simultaneous coverage
  // is entirely separate from these checks of individual page outputs.
  const seen=counts.map(()=>new Set());
  for(let i=0;i<counts[18]+counts[16];i++){
    const a=choice(i);
    a[18]=i<counts[18]?i:0;
    a[16]=i<counts[18]?0:i-counts[18];
    a.forEach((t,k)=>seen[k].add(t));
    check(a);
    if((i+1)%2000===0)console.log('Checked',i+1,new Date().toISOString());
  }
  for(let k=2;k<=18;k++)assert.equal(seen[k].size,counts[k]);
  console.log('All shapes occurred in',checked,'verified packings.');
}
