// Run the C++ sampler from this directory, piping its output to this script.
// Test one successful pair per rectangle, independent of the navigation order.
'use strict';
const fs=require('node:fs'), assert=require('node:assert/strict');
const source=fs.readFileSync('eighteen.html','utf8');
function script(name) {
  const start='<script id="'+name+'" type="text/plain">';
  const pos=source.indexOf(start);
  assert(pos>=0);
  return source.slice(pos+start.length,source.indexOf('</script>',pos)).trim();
}
const {inventory,find18Route}=Function(script('engine')+'\nreturn {inventory,find18Route}')();
const {index,trees}=inventory(require('node:zlib').gunzipSync(Buffer.from(script('hosts'),'base64')).toString('utf8'));
assert.equal(index.rows.length,155457);

// Compare by a rooted string at a vertex of maximum degree, trying all
// possible images of this vertex. The engine uses integer codes at centers.
function key(a,u,prev) {
  const parts=[];
  for(let b=a[u]&~prev;b;b&=b-1)parts.push(key(a,31-Math.clz32(b&-b),1<<u));
  return '('+parts.sort().join('')+')';
}
function check(host,child,move,target) {
  const {image,tree}=move;
  assert.equal(image.length,child.a.length);
  assert.equal(new Set(image).size,image.length);
  for(const i of image)assert(Number.isInteger(i)&&i>=0&&i<host.a.length);
  const rest=host.a.slice();
  for(let i=0;i<image.length;i++)for(let j=0;j<i;j++)if(child.a[i]&(1<<j)){
    const x=image[i],y=image[j];
    assert(rest[x]&(1<<y));
    rest[x]^=1<<y;
    rest[y]^=1<<x;
  }
  assert.deepEqual(rest,tree);
  const degrees=rest.map(m=>m.toString(2).replaceAll('0','').length);
  const k=target.a.length;
  assert.equal(degrees.filter(Boolean).length,k);
  assert.equal(degrees.reduce((a,b)=>a+b,0),2*(k-1));
  const seen=new Set([degrees.findIndex(Boolean)]);
  for(const x of seen)for(let b=rest[x];b;b&=b-1)seen.add(31-Math.clz32(b&-b));
  assert.equal(seen.size,k);
  const d=target.max;
  const want=key(target.a,target.d.indexOf(d),0);
  assert(degrees.some((e,i)=>e===d && key(rest,i,0)===want));
}

let n=0,x=0,y=0,h=0;
const input=require('node:readline').createInterface({input:process.stdin});
input.on('line',line=>{
  const [row,a,b]=line.split(' ').map(Number);
  assert.equal(row,n++);
  const top=trees[18][a], blue=trees[16][b];
  // Try precisely this row first, even if an earlier route could also work.
  index.last=row;
  const hit=find18Route(index,top,blue);
  assert.equal(hit?.row,row);
  const spec=index.rows[row],middle=index.get(spec);
  assert.equal(hit.k,spec.k);
  const forward=spec.k===18;
  if(forward)x++; else y++;
  check(index.root,middle,hit.first,forward?top:blue);
  if(!hit.second) {
    assert(forward && spec.code==='-' && spec.ids.length===0);
    assert.deepEqual(middle.a,Array.from({length:16},(_,i)=>((1<<(16-i))-1)&~(1<<i)));
    h++;
  } else {
    if(spec.ids)assert(spec.ids.includes(hit.id));
    check(middle,index.bank14[hit.id],hit.second,forward?blue:top);
  }
});
input.on('close',()=>{
  assert.equal(n,index.rows.length);
  assert.equal(h,1);
  console.log('Passed one pair per rectangle.',{n,x,y,h});
});
