// Three available even hosts. Keep all width-four choices on the odd side.
'use strict';
const assert = require('node:assert/strict');
const {optionSets, placements, intersect} = require('../escape/windows.js');
const reference = require('../escape/escape.js').catalogue();
const {sets, words} = optionSets(4, true);
const fixed = ['0137f', '1127f', '1235f'];
const ids = fixed.map(word => {
  if (!words.includes(word)) words.push(word);
  return words.indexOf(word);
});
assert.equal(ids[0], 0);
const ordinary = placements(words[0], words[0]);
const direct = new Set([...reference.alternatives[0].keys(),
                        ...reference.alternatives[2].keys()]);
const all = intersect(words, [ids], sets, ordinary);
const hit = new Set(all);
assert.ok([...direct].every(w => hit.has(w)));
assert.deepEqual([ordinary.size, direct.size, all.length], [38329, 14645, 15021]);

// Check the permutations in the three examples. The second group has just
// two nonempty rows, so choosing distinct positions for those two suffices.
function check(a, b, want) {
  const masks = word => [...word].map(c => parseInt(c, 16));
  const left = masks(a);
  const [u, v] = masks(b).filter(Boolean);
  const out = new Set();
  for (let i = 0; i < 5; ++i) for (let j = 0; j < 5; ++j) {
    if (i === j || (left[i] & u) || (left[j] & v)) continue;
    const rows = left.slice();
    rows[i] |= u;
    rows[j] |= v;
    out.add(rows.sort((x, y) => x-y).map(x => x.toString(16)).join(''));
  }
  assert.deepEqual([...out].sort(), want);
}
check('0122f', '00150', fixed);
check('11242', '0003d', [fixed[1]]);
check('12258', '00107', [fixed[2]]);

if (process.argv.includes('--compare')) {
  const augmented = sets.map(s => [...new Set([...s, ids[1]])]);
  const prior = intersect(words, augmented, sets, ordinary);
  const combined = new Set([...prior, ...reference.alternatives[2].keys()]);
  assert.ok([...combined].every(w => hit.has(w)));
  assert.deepEqual([prior.length, combined.size], [6468, 14786]);
  console.log('Beyond the earlier calculation plus III', all.length - combined.size);
}
console.log('PASS additional', all.length, 'total', ordinary.size + all.length);
if (process.argv.includes('--list')) for (const word of all) console.log(word);
