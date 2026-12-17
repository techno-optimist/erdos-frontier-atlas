'use strict';
// Independent positive replay for the online orders 13,11,9,7,5,3.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {first, pop, shape, catalogue} = require('./tail9.js');
const {keys11, decode11} = require('./tail11.js');

function decode13(k) {
  assert(/^[0-7][0-9a-f]{66}$/.test(k));
  const flags = parseInt(k.slice(0,4), 16);
  const g = Array(6).fill(0);
  let bit = 1;
  for (let i = 0; i < 6; ++i) for (let j = i+1; j < 6; ++j) {
    if (flags & bit) {
      g[i] |= 1 << j;
      g[j] |= 1 << i;
    }
    bit *= 2;
  }
  for (let m = 1; m <= 63; ++m) {
    for (let j = parseInt(k[m+3],16); j; --j) {
      assert(g.length < 28);
      for (let x = m; x; x &= x-1) g[first(x)] |= 1 << g.length;
      g.push(m);
    }
  }
  for (let i = 0; i < 6; ++i) assert.equal(pop(g[i] >> (i+1)), 12-2*i);
  return g;
}

function solve(g, bank, types) {
  const full = (1 << g.length) - 1;
  const chosen = [], hits = new Set();
  function flip(a,b) {
    g[a] ^= 1 << b;
    g[b] ^= 1 << a;
  }
  function roots(used) {
    if (chosen.length < 5) {
      for (let p = full ^ used; p; p &= p-1) {
        const v = first(p);
        if ((g[v] & used) !== used || pop(g[v] & ~used) < 10-2*chosen.length) continue;
        chosen.push(v);
        roots(used | (1 << v));
        chosen.pop();
        if (hits.size === types.size) break;
      }
      return;
    }
    function toggleClique() {
      for (let i = 0; i < 5; ++i) for (let j = 0; j < i; ++j) flip(chosen[i], chosen[j]);
    }
    toggleClique();
    for (const low of bank) {
      if (low.length + 5 > g.length) continue;
      function place(idx, taken, prev) {
        if (idx === low.length) {
          const code = shape(g, 13);
          if (code) hits.add(code);
          return;
        }
        const m = low[idx];
        let possible = full ^ taken;
        if (idx && low[idx-1] === m) possible &= ~((2 << prev)-1);
        for (let q = m; q; q &= q-1) possible &= g[chosen[first(q)]];
        for (let x = possible; x; x &= x-1) {
          const v = first(x);
          for (let q = m; q; q &= q-1) flip(v, chosen[first(q)]);
          place(idx+1, taken | (1 << v), v);
          for (let q = m; q; q &= q-1) flip(v, chosen[first(q)]);
          if (hits.size === types.size) break;
        }
      }
      place(0, used, -1);
      if (hits.size === types.size) break;
    }
    toggleClique();
  }
  roots(0);
  assert.deepEqual(hits, types);
}

function keys13() {
  return fs.readFileSync(path.join(__dirname, 'keys13.txt'), 'utf8').trim().split(/\s+/);
}
function check() {
  const keys = keys13(), types = new Set(catalogue(13));
  assert.equal(keys.length, 44);
  assert.deepEqual(keys, [...new Set(keys)].sort());
  assert.equal(types.size, 1301);
  const bank = keys11().map(k => {
    assert(k.startsWith('3ff'));
    const host = decode11(k);
    assert.equal(host.reduce((s,v) => s + pop(v), 0), 60);
    return host.slice(5).sort((a,b) => pop(b)-pop(a) || b-a);
  });
  assert.equal(bank.length, 488);
  for (const k of keys) solve(decode13(k), bank, types);
  console.log('PASS', keys.length, 'hosts,', keys.length*types.size, 'verified 13-tree moves');
}
if (require.main === module) check();
module.exports = {decode13, keys13};
