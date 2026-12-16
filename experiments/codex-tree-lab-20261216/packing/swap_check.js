// Independent verification for swap.html, Node 18+ without dependencies.
// node swap_check.js
// node swap_check.js --source         also rebuild all three 18-point inputs
// node swap_check.js --source /path/to/eighteen.html
'use strict';
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'swap.html'),'utf8');
const body=html.split('<script id="engine">')[1].split('</script>')[0];
const {STARTERS,initial,pack,split,donors,csv,verify}=Function(body+
    '\nreturn {STARTERS,initial,pack,split,donors,csv,verify}')();

function source(filename){
  const input=fs.readFileSync(filename,'utf8');
  const script=name=>input.split('<script id="'+name+'" type="text/plain">')[1].split('</script>')[0].trim();
  const unzip=name=>require('node:zlib').gunzipSync(Buffer.from(script(name),'base64'));
  const {solve,inventory}=Function(script('engine')+'\nreturn {solve,inventory}')();
  const db=inventory(unzip('hosts').toString('utf8'),unzip('hints'));
  const mixed=[0,0,0,0,1,1,4,8,16,35,45,113,289,12,0,10,18286,1307,386];
  const stars=db.trees.map(()=>0),paths=db.trees.map(row=>Math.max(0,row.length-1));
  for(const [sample,choices] of Object.entries({mixed,stars,paths})){
    const got={};
    for(const {k,edges} of solve(db,choices,{}))got[k]=edges.map(e=>e.map(v=>18-v));
    assert.deepEqual(got,STARTERS[sample]);
  }
  console.log('Reconstructed all three inputs from the 18-point solver.');
}
if(process.argv[2]==='--source')source(process.argv[3]||path.join(__dirname,'eighteen.html'));

// Classify by the least balanced-parenthesis code over all possible roots.
// Cache codes of repeated trees, independently of the claimed trade map.
const codes=new Map();
function code(edges,adj){
  const id=edges.join('/');
  if(!codes.has(id)){
    function visit(x,from){
      return '('+adj[x].filter(u=>u!==from).map(u=>visit(u,x)).sort().join('')+')';
    }
    codes.set(id,adj.flatMap((nbr,v)=>nbr.length?[visit(v,-1)]:[]).sort()[0]);
  }
  return codes.get(id);
}
function signature([x,y]){return 19*Math.min(x,y)+Math.max(x,y)}
function audit(trees){
  const owners=new Uint8Array(361),shapes=[],graph=[];
  assert.equal(trees.length,20);
  assert.deepEqual(trees[1],[]);
  for(let k=2;k<=19;k++){
    assert.equal(trees[k].length,k-1);
    const adj=Array.from({length:19},()=>[]);
    const parent=adj.map((_,v)=>v);
    const root=x=>parent[x]===x?x:root(parent[x]);
    for(const [x,y] of trees[k]){
      assert(Number.isInteger(x)&&Number.isInteger(y)&&x>=0&&x<19&&y>=0&&y<19);
      assert.notEqual(root(x),root(y),'cycle');
      parent[root(x)]=root(y);
      const id=signature([x,y]);
      assert.equal(owners[id],0,'duplicate');
      owners[id]=k;
      adj[x].push(y);adj[y].push(x);
    }
    assert.equal(adj.filter(a=>a.length).length,k);
    assert.equal(new Set(adj.flatMap((a,v)=>a.length?[root(v)]:[])).size,1);
    shapes[k]=code(trees[k],adj);
    graph[k]=adj;
  }
  for(let x=0;x<19;x++)for(let y=x+1;y<19;y++)assert(owners[19*x+y]);
  return {owners,shapes,graph};
}
function checkCsv(r,old,current){
  const rows=csv(r).trim().split('\n');
  assert.equal(rows.shift(),'vertex_a,vertex_b,tree_before,tree_after');
  assert.equal(rows.length,171);
  let j=0;
  for(let x=0;x<19;x++)for(let y=x+1;y<19;y++){
    const id=x*19+y;
    assert.equal(rows[j++],[x,y,old[id],current[id]].join(','));
  }
}
let count=0,arms=0,max=0;
const orders=[3,5,7,9,11,13,15];
for(const sample of ['mixed','paths','stars'])for(let w=1;w<=17;w++){
  const start=initial(sample,w);
  const orig=audit(start);
  assert.equal(orig.graph[17][0].length,16);
  assert(!orig.graph[17][0].includes(w));
  assert.deepEqual(orig.graph[19][0].slice().sort((a,b)=>a-b),[w,18]);
  for(let k=2;k<=18;k++){
    const deg=Object.values(STARTERS[sample][k].flat().reduce((s,x)=>{s[x]=(s[x]||0)+1;return s},{}));
    assert.equal(deg.length,k);
    if(sample==='paths')assert(Math.max(...deg)<=2);
    if(sample==='stars')assert.equal(Math.max(...deg),k-1);
  }
  function inspect(c){
    const r=pack(c),current=audit(r.after);
    for(let k=2;k<=19;k++)if(k!==17)assert.equal(current.shapes[k],orig.shapes[k]);
    const tree=current.graph[17];
    const changed=new Set(r.trade.map(t=>t.k));
    let swaps=0;
    for(let v=0;v<361;v++)if(orig.owners[v]!==current.owners[v]){
      const a=orig.owners[v],b=current.owners[v];
      assert(a===17&&changed.has(b)||b===17&&changed.has(a));swaps++;
    }
    assert.equal(swaps,2*r.d);
    if(c.kind==='split'){
      assert.deepEqual(changed,new Set(c.orders));
      const sides=c.orders.flatMap(k=>orig.graph[k][c.u]);
      assert.equal(sides.length,r.d);
      assert.deepEqual(new Set(tree[c.u]),new Set([0,...sides]));
      assert.equal(tree[0].length,16-r.d);
      assert.equal(tree[w].length,0);
      max=Math.max(max,r.d);count++;
    }else{
      const distances=Array(19).fill(-1),q=[0];
      distances[0]=0;
      for(const v of q)for(const x of tree[v])if(distances[x]===-1){
        distances[x]=distances[v]+1;q.push(x);
      }
      assert.equal(tree[0].length,14);
      assert.equal(Math.max(...distances),c.kind==='long'?3:2);
      assert.equal(distances.filter(d=>d===2).length,c.kind==='long'?1:2);
      arms++;
    }
    checkCsv(r,orig.owners,current.owners);
  }
  for(let u=1;u<=17;u++)if(u!==w){
    const legal=orders.filter(k=>orig.graph[k][u].length&&!orig.graph[k][u].includes(w));
    assert.deepEqual(donors(start,w,u).filter(d=>!d.reason).map(d=>d.k),legal);
    for(let mask=0;mask<2**legal.length;mask++)inspect({sample,w,u,kind:'split',
      orders:legal.filter((k,i)=>mask>>i&1)});
  }
  for(const kind of ['long','twin'])inspect({sample,w,kind});
  for(const d of [1,2,7]){
    const option=split(sample,w,d,8);
    if(option)assert.equal(pack(option).d,d);
    else assert(sample==='stars'&&w===8&&d===7);
  }
}
assert.equal(count,19006);
assert.equal(arms,102);
const c={sample:'mixed',w:17,u:8,kind:'split',orders:[3]};
assert.throws(()=>pack({...c,w:4}),/Unavailable/);
assert.throws(()=>pack({...c,w:8}),/hub/);
assert.throws(()=>pack({...c,orders:[3,3]}),/Duplicate/);
const broken=pack(c).after;
broken[2][0]=broken[17][0];
assert.throws(()=>verify(broken),/twice/);
console.log(count,'donor selections,',arms,'arm examples, largest transfer',max);
console.log('PASS all 171 edges, CSV ownership, tree shapes and four negative controls.');
