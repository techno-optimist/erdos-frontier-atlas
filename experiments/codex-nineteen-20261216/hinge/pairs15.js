'use strict';
// Two possible first requests, then arbitrary online play. See PAIRS15.md.
const assert = require('node:assert/strict');
const {catalogue, pop} = require('./tail9.js');
const {expand, openings} = require('./subdivided15.js');
const witnesses = [
  [1,2,7,11,15,21,32,63,95,127],
  [3,6,11,23,29,33,63,79,127],
  [1,3,4,11,15,31,53,63,66,127],
  [1,2,5,7,15,27,33,63,94,127],
  [1,2,3,7,15,29,40,63,87,127],
  [3,5,11,15,22,35,63,93,127],
  [1,3,5,10,15,30,35,63,85,127],
  [1,2,7,11,15,31,33,63,84,127],
  [1,1,2,6,11,13,21,30,63,99,127],
  [1,1,3,4,7,14,27,32,63,95,127],
  [1,1,2,6,11,23,25,37,63,78,127],
  [1,3,5,10,15,21,38,63,91,127],
  [1,2,7,10,23,29,33,63,79,127],
  [1,1,2,3,5,15,22,43,60,95,127],
  [1,1,3,7,10,12,21,46,63,83,127],
  [1,1,2,4,11,14,19,31,63,101,127],
  [1,1,2,2,5,11,13,20,46,63,83,127],
  [1,3,4,7,15,26,33,63,95,127],
  [1,1,3,11,12,19,30,37,63,70,127],
  [1,1,2,5,11,14,21,39,62,91,127],
  [1,1,2,5,11,15,19,30,63,100,127],
  [1,1,2,3,7,14,29,33,63,94,127],
  [2,3,3,5,23,24,45,63,79,127],
  [1,2,3,4,9,15,22,35,63,93,127],
  [1,1,3,6,11,22,29,33,63,78,127],
  [1,1,2,3,7,13,30,39,56,95,127],
  [1,1,1,1,2,5,10,14,30,53,63,66,127],
  [1,1,3,3,6,9,11,20,38,63,92,127],
  [1,1,2,2,4,13,22,25,47,63,67,127],
  [1,1,2,6,11,23,28,33,63,79,127]
];

function census(full) {
  const all = catalogue(15), n = all.length;
  assert.equal(n,7741);
  const ids = new Map(all.map((t,i) => [t,i]));
  const star = '(' + '()'.repeat(14) + ')';
  const w = Math.ceil(n/32);
  const joint = Array.from({length:n}, () => new Uint32Array(w));
  let tested = 0;
  const signatures = new Set();
  function test(low) {
    const key = low.slice().sort((a,b) => a-b).join(',');
    assert(!signatures.has(key));
    signatures.add(key);
    assert(low.length + 7 < 31 && low.every(m => Number.isInteger(m) && m > 0 && m < 128));
    for (let i = 0; i < 7; ++i)
      assert.equal(low.filter(m => (m >> i) & 1).length, 8-i);
    const hits = openings(low);
    assert(hits.has(star));
    const labels = Array.from(hits, t => ids.get(t));
    const options = new Uint32Array(w);
    for (const h of labels) {
      assert(h !== undefined);
      options[h >> 5] |= 1 << (h & 31);
    }
    for (const h of labels) {
      const row = joint[h];
      for (let i = 0; i < w; ++i) row[i] |= options[i];
    }
    ++tested;
    if (full && tested%1000 === 0) console.log('hosts tested',tested);
  }
  if (full) expand(test);
  else witnesses.forEach(test);

  const degrees = joint.map(row => row.reduce((s,x) => s + pop(x),0));
  assert.equal(degrees[ids.get(star)], n);
  const pairs = (degrees.reduce((s,x) => s+x,0)-n)/2;
  const complete = degrees.filter(d => d === n).length;
  console.log('hosts, complete rows, covered pairs, remaining pairs',tested,complete,pairs,n*(n-1)/2-pairs);
  assert.deepEqual([tested,complete,pairs], full ? [12181,147,29943313] : [30,4,28047731]);
  const path = '(' + ('('.repeat(7)+')'.repeat(7)).repeat(2) + ')';
  const double = '(' + ('('+'()'.repeat(6)+')').repeat(2) + ')';
  assert(ids.has(path) && ids.has(double));
  const d = ids.get(double);
  assert.equal(joint[ids.get(path)][d>>5] & (1 << (d&31)), 0);
  console.log('PASS star and every order-15 tree');
}
// Positive witness outside the clique-extension family.
function pathAndDouble() {
  const {decode13,keys13} = require('./tail13.js');
  const winners = keys13().map(decode13);
  function edges(low,labels) {
    const g = winners.find(row => row.slice(6).join() === low.join());
    assert(g && g.length === labels.length && new Set(labels).size === labels.length);
    const out = new Set();
    for (let i = 0; i < g.length; ++i)
      for (let j = 0; j < i; ++j)
        if ((g[i] >> j) & 1) out.add(edge(labels[i],labels[j]));
    assert.equal(out.size,42);
    return out;
  }
  function edge(u,v) {
    assert(u !== v);
    return Math.min(u,v)*20+Math.max(u,v);
  }
  const fromDouble = edges([1,1,3,4,11,14,16,31,39,63],
    Array.from({length:16},(_,i) => i));
  for (const v of [7,8,9,10,13,17,18]) fromDouble.add(edge(5,v));
  for (const v of [6,11,12,13,14,16,19]) fromDouble.add(edge(15,v));
  const fromPath = edges([1,1,2,5,6,13,19,31,42,63],
    [5,15,0,1,2,3,17,18,16,10,6,8,14,13,11,4]);
  const route = [19,15,12,4,13,3,10,1,14,0,7,5,9,2,11];
  assert.equal(new Set(route).size,15);
  for (let j = 1; j < route.length; ++j) fromPath.add(edge(route[j-1],route[j]));
  assert.equal(fromDouble.size,56);
  assert.deepEqual(fromDouble,fromPath);
  console.log('PASS path and D outside the collection');
}
pathAndDouble();
census(process.argv[2] === '--all');
