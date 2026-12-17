// Check all the illustrated requests independently of the selection logic.
const fs=require('node:fs'), assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const source=html.split('<script id="proof">')[1].split('</script>')[0];
const {profiles,model,validate,edgeList,radial,forestLayout}=Function(
  source+'\nreturn {profiles,model,validate,edgeList,radial,forestLayout}')();

function checkTree(E,order){
  const parts=new Map();
  for(const [x,y] of E){
    if(!parts.has(x))parts.set(x,x);
    if(!parts.has(y))parts.set(y,y);
    const a=parts.get(x), b=parts.get(y);
    assert.notEqual(a,b);
    for(const [z,c] of parts)if(c===a)parts.set(z,b);
  }
  assert.equal(parts.size,order);
  return new Set(parts.values()).size;
}

let smallest=Infinity,near=Infinity,bad=0;
function plot(E,map){
  const points=[...map.values()];
  function side(p,q,r) {
    const [x,y]=map.get(p),[u,v]=map.get(q),[a,b]=map.get(r);
    return Math.sign(Math.round(((a-x)*(v-y)-(b-y)*(u-x))*1000));
  }
  for(const [p,q] of E)for(const [r,s] of E){
    assert(!(side(p,q,r)*side(p,q,s)<0 && side(r,s,p)*side(r,s,q)<0),"crossing");
  }
  assert.equal(new Set(points.map(p=>p.join())).size,points.length);
  for(const [x,y] of points)for(const [u,v] of points)if(x!==u||y!==v){
    smallest=Math.min(smallest,Math.hypot(x-u,y-v));
  }
  for(const [p,q] of E){
    const [x,y]=map.get(p),[u,v]=map.get(q);
    const dx=u-x,dy=v-y;
    for(const [i,[a,b]] of map)if(p!==i&&q!==i){
      const t=Math.max(0,Math.min(1,((a-x)*dx+(b-y)*dy)/(dx*dx+dy*dy)));
      const r=Math.hypot(x+t*dx-a,y+t*dy-b);
      near=Math.min(near,r);
      if(r<12)bad++;
    }
  }
}
let good=0,short=0;
for(const [id,[name,sizes]] of profiles.entries()){
  const d=sizes.reduce((a,b)=>a+b);
  for(let j=d+1;j<=18;j++)for(const way of ["even","hub"]){
    const m=model(id,j,way);
    assert.equal(checkTree(m.red,19),1);
    assert.equal(checkTree(m.blue,j),1);
    const limit=d+sizes.length;
    const expected=Math.max(1,1+limit-j);
    assert.equal(checkTree(m.stays,Math.max(limit,j)),expected);
    assert.equal(m.ok,j>=limit);
    const used=m.red.concat(m.blue).filter(e=>!e[0]).map(e=>e[1]);
    assert.deepEqual(used.sort((a,b)=>a-b),Array.from({length:18},(_,i)=>i+1));
    const degree=(E,x)=>E.filter(e=>e.includes(x)).length;
    const branches=E=>E.filter(e=>e[0]===0).map(e=>degree(E,e[1])-1).filter(Boolean).sort((a,b)=>b-a);
    assert.deepEqual(branches(m.red),sizes);
    const free=j-d-1;
    assert.deepEqual(branches(m.blue),way==="hub"?(free?[free]:[]):
      Array.from({length:d},(_,i)=>Math.floor((free+d-1-i)/d)).filter(Boolean));
    if(m.ok){
      ++good;
      const list=edgeList(m).trim().split("\n").slice(1).map(l=>l.split(","));
      assert.equal(list.length,j+17);
      assert.equal(list.filter(r=>r[3]==="spoke").length,18);
      for(const [type,E] of [["spanning",m.red],["donor",m.blue]])
        assert.deepEqual(list.filter(r=>r[2]===type).map(([x,y])=>[x==="x"?0:+x,+y]),E);
    }else{++short;assert.throws(()=>edgeList(m));}
    plot(m.red,radial(m.red,0));
    plot(m.blue,radial(m.blue,0));
    plot(m.stays,forestLayout(m.stays));
    assert.throws(()=>validate({...m,ok:!m.ok}));
    assert.throws(()=>validate({...m,stays:m.stays.slice(1)}));
  }
}
assert.equal(good,56);assert.equal(short,58);
assert(smallest>=28 && near>=20 && !bad,"labels too close");
console.log({good,short,smallest,near,bad});
