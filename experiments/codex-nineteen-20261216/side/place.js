// Spanning trees left after placing a changed order-17 host.
// The canonical balanced-parenthesis codes use tree centers.
'use strict';
const assert = require('node:assert/strict');
const {placements} = require('../escape/windows.js');
const a = placements('0137','1136'), b = placements('1127','1136');
const all = new Set([...a,...b]);
const ordinary = placements('0137','0137'), moved = placements('1127','0137');
const extra = [...all].filter(t=>!ordinary.has(t) && !moved.has(t)).sort();
assert.ok([...all].every(w=>w.length===38 && /^[()]+$/.test(w)));
assert.deepEqual([a.size,b.size,all.size,extra.length],[24878,6358,27496,11979]);
console.error('Ordinary',a.size,'changed',b.size,'combined',all.size,'outside both strict lists',extra.length);
if (process.argv.includes('--list')) process.stdout.write(extra.join('\n')+'\n');
