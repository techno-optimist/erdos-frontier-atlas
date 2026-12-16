// Add a fresh packing of the even trees to every family of options.
'use strict';
const assert = require('node:assert/strict');
const {optionSets, placements, intersect} = require('./windows.js');
const reference = require('./escape.js').catalogue();
const fixed = reference.alternatives[0];
const k = Number(process.argv[2] || 4);
if (![3,4].includes(k)) throw Error('Specify width 3 or 4');
const {words, sets} = optionSets(k, k === 4);
const signature = k === 4 ? '1127f' : '1127';
let id = words.indexOf(signature);
if (id === -1) {
  id = words.length;
  words.push(signature);
}
const ordinary = placements(words[0], words[0]);
const prior = intersect(words, sets, sets, ordinary);
// We may always use a new packing in E1 instead of permuting an existing one.
// Treat this as one extra even option, with no conditions on the odd side.
const augmented = sets.map(set => Array.from(new Set([...set, id])));
const simple = intersect(words, [[0, id]], sets, ordinary);
const all = intersect(words, augmented, sets, ordinary);
const hit = new Set(all);
for (const subset of [fixed.keys(), prior, simple]) {
  for (const key of subset) assert.ok(hit.has(key));
}
const shared = prior.filter(key => fixed.has(key)).length;
const beyond = all.length - fixed.size - prior.length + shared;
assert.deepEqual([ordinary.size, fixed.size], [38329, 6149]);
assert.deepEqual([prior.length, simple.length, all.length],
                 k === 4 ? [379, 6371, 6468] : [104, 6214, 6214]);
console.log('Prior and I overlap', shared, 'beyond their union', beyond);
console.log('PASS width', k, 'extra', all.length, 'total', ordinary.size + all.length);
if (process.argv.includes('--list')) for (const key of all) console.log(key);
