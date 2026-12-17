// Offline, dependency-free cross-check of the whole interactive table.
'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const code=html.split('<script>')[1].split('const $=')[0];
const {TABLE,upper,preview,radial,cases,successor,downloadData}=vm.runInNewContext(
  code+';({TABLE,upper,preview,radial,cases,successor,downloadData})');
const bit=x=>1n<<BigInt(x);
function layout(points,n,x,y,w,h,r){
  assert.equal(points.size,n);
  for(const [i,[u,v]]of points){
    assert(u>=x+r&&u<=x+w-r&&v>=y+r&&v<=y+h-r);
    for(const [j,[a,b]] of points)if(i<j)assert(Math.hypot(u-a,v-b)>2*r);
  }
}
function small(word,n){
  assert.equal(word.length,n);
  const {points,v,e}=preview(word);
  assert.equal(e.length,n-1);
  layout(points,n,...v,4.2);
}
function large(graph,arms,leaves){
  const at=new Map();
  for(const [x,y]of graph)for(const i of [x,y])at.set(i,(at.get(i)||0)+1);
  assert.equal(at.size,1+arms*(1+leaves));
  assert.equal([...at.values()].filter(x=>x===1).length,arms*leaves);
  const points=radial(graph);
  layout(points,at.size,0,0,330,330,13);
  for(const [i,[a,b]] of points)for(const [x,y]of graph)if(i!==x&&i!==y){
    const [u,v]=points.get(x),[s,t]=points.get(y);
    const f=Math.min(1,Math.max(0,((a-u)*(s-u)+(b-v)*(t-v))/((s-u)**2+(t-v)**2)));
    assert(Math.hypot(u+f*(s-u)-a,v+f*(t-v)-b)>13);
  }
}
assert.equal(TABLE.rows.length,33);
for(let i=0;i<33;i++){
  const g=upper(i);
  assert.equal(g.remaining.length,56);
  large(g.red,6,2);
  large(g.blue,4,3);
}
assert.equal(TABLE.small.length,1301);
for(const word of TABLE.small)small(word,13);
assert.equal(TABLE.choices.length,48);
let cells=0,changes=0;
const counts={};
for(let k=0;k<48;k++){
  const d=cases(k);
  small(d.word,15);
  const m=d.best.length;
  counts[m]=(counts[m]||0)+1;
  const selected=d.best.reduce((mask,i)=>mask|bit(i),0n);
  const masks=[...new Set(d.columns)];
  // A lower bound independent of the page's search. Find m trees with
  // pairwise disjoint menus. They must use m different placements.
  function disjoint(first,taken,need){
    if(!need)return true;
    for(let i=first;i<=masks.length-need;i++){
      if(!(masks[i]&taken)&&disjoint(i+1,taken|masks[i],need-1))return true;
    }
    return false;
  }
  if(k!==43)assert(disjoint(0,0n,m),'missing lower bound for case '+(k+1));
  else{
    // Case 44 has a singleton and the three sides of a triangle.
    const a=bit(1),b=bit(4),c=bit(31);
    assert.deepEqual([935,1072,1092,1261].map(j=>d.columns[j-1]),[bit(16),a|b,b|c,a|c]);
    assert.equal(m,3);
    assert(!disjoint(0,0n,m));
  }
  for(let j=0;j<1301;j++){
    const mask=d.columns[j];
    assert(mask&selected);
    for(const {i,hits,forced}of d.menu){
      const allowed=Boolean(mask&bit(i));
      assert.equal(hits.includes(j),allowed);
      assert.equal(forced.includes(j),mask===bit(i));
      if(!allowed)continue;
      const next=successor(d,j,i);
      assert(next>=0&&next<1301&&next!==j);
      assert(!(d.columns[next]&bit(i)));
      changes++;
    }
    cells++;
  }
  const {i,hits}=d.menu[0];
  const file=downloadData(k,hits[0],i);
  assert.equal(file.placement,i+1);
  assert.throws(()=>downloadData(k,successor(d,hits[0],i),i),/supporting/);
}
assert.deepEqual(counts,{2:23,3:20,4:1,5:3,7:1});
const example=cases(5);
assert.equal(example.rank,95);
assert.equal(example.menu.filter(x=>x.forced.length).length,7);
assert.equal(example.menu.find(x=>x.i===4).hits.length,1284);
console.log(cells,'tree pairs,',changes,'changes, minimum cover sizes',counts);
