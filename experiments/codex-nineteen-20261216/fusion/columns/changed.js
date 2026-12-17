"use strict";
// Direct finite comparison, with no use of the interval inequalities
// during the placement search. No files or modules are needed.

function need(ok, msg) {
    if (!ok) throw Error(msg);
}

function size(x) {
    x -= (x >>> 1) & 0x55555555;
    x = (x & 0x33333333) + ((x >>> 2) & 0x33333333);
    return (((x + (x >>> 4)) & 0x0f0f0f0f) * 0x01010101) >>> 24;
}

const first = mask => 31 - Math.clz32(mask & -mask);
const key = (d, loads) => [d, ...loads.slice().sort((a,b) => a-b)].join("/");

function rules(n, changed, s, minLoad, minHubs) {
    const allowed = new Set(), all = new Set();
    for (let d = minHubs; d < n-s; ++d) {
        function parts(left, low, a) {
            if (left === 0 && a.length >= minHubs) {
                all.add(key(d, a));
                const bound = changed ? d+Number(a[0] <= 2) : d+s-1;
                const fit = changed && a.length === 2
                    ? d === 2 || a[0] <= d || a[1]-a[0] <= 1
                    : n-s-1-d-a[a.length-1] <= bound;
                if (fit)
                    allowed.add(key(d, a));
            }
            if (a.length < d) {
                for (let b = low; b <= left; ++b)
                    parts(left-b, b, [...a, b]);
            }
        }
        parts(n-s-1-d, minLoad, []);
    }
    return {allowed, all};
}

function enumerate(n, changed, s, minLoad, minHubs = changed ? 4 : s+1) {
    need(n < 30, "mask too small");
    const adj = Array.from({length:n}, (_,i) =>
        ((1 << (n-i))-1) & ~(1 << i));
    function toggle(a,b) {
        adj[a] ^= 1 << b;
        adj[b] ^= 1 << a;
    }
    if (changed) {
        toggle(0, n-2);
        toggle(2, n-2);
    }
    const required = minLoad+1;
    const hits = new Set();
    let images = 0;
    const a = new Int8Array(n), b = new Int8Array(n);

    function test(u) {
        // Read the residual shape around u. A nonleaf outside the
        // proposed star of hubs, or an edge among hubs, rules it out.
        let hubs = 0, edges = size(adj[u]);
        if (edges < minHubs) return;
        let loads = [];
        for (let i = 0; i < n; ++i) {
            if (i === u || !(adj[i] & (adj[i]-1))) continue;
            const d = size(adj[i]);
            if (d < required || !(adj[i] & (1 << u)) || (adj[i] & hubs)) return;
            loads.push(d-1);
            edges += d-1;
            hubs |= 1 << i;
        }
        // The core is a star. Counting all the remaining edges here
        // also rules out a detached pair of leaves.
        if (loads.length >= minHubs && edges === n-s-1)
            hits.add(key(size(adj[u]), loads));
    }

    function cut(u, limit, left) {
        if (!left) {
            test(u);
            return;
        }
        for (let i = left-1; i < limit; ++i) {
            toggle(a[i], b[i]);
            cut(u, i, left-1);
            toggle(a[i], b[i]);
        }
    }

    function inspect() {
        ++images;
        let big = 0;
        for (let i = 0; i < n; ++i)
            if (size(adj[i]) >= required) big |= 1 << i;
        if (size(big) < minHubs+1) return;
        for (let q = big; q; q &= q-1) {
            const u = first(q);
            if (size(big & adj[u]) < minHubs) continue;
            // Every tree label is within distance two of the center,
            // even after deletion of the extra edges.
            let near = adj[u] | (1 << u);
            for (let p = adj[u]; p; p &= p-1) near |= adj[first(p)];
            if (size(near) < n-s) continue;
            let edges = 0;
            for (let i = 0; i < n; ++i)
                for (let j = adj[i] & ((1 << i)-1); j; j &= j-1) {
                    a[edges] = i;
                    b[edges++] = first(j);
                }
            need(edges === n-1, "wrong residual edge count");
            cut(u, edges, s);
        }
    }

    // Fix the omitted pair and remove the smaller copy from the host.
    // Each level needs one universal vertex and one pendant neighbor.
    // At size 3 the two endpoints of the path are interchangeable.
    // At size 2 both ends of the edge are interchangeable.
    function place(pool, k) {
        if (k <= 1) {
            inspect();
            return;
        }
        for (let choices = pool; choices; choices &= choices-1) {
            const u = first(choices), bit = 1 << u, rest = pool ^ bit;
            if (rest & ~adj[u]) continue;
            adj[u] ^= rest;
            for (let p = rest; p; p &= p-1) adj[first(p)] ^= bit;
            for (let p = rest; p; p &= p-1) {
                place(rest ^ (p & -p), k-2);
                if (k === 3) break;
            }
            for (let p = rest; p; p &= p-1) adj[first(p)] ^= bit;
            adj[u] ^= rest;
            if (k === 2) break;
        }
    }

    for (let i = 0; i < n; ++i)
        for (let j = 0; j < i; ++j)
            place(((1 << n)-1) ^ (1 << i) ^ (1 << j), n-2);
    const {allowed, all} = rules(n, changed, s, minLoad, minHubs);
    need([...hits].every(k => allowed.has(k)), "unexpected placement");
    need(hits.size === allowed.size, "missing finite placement");
    console.log(changed ? "changed" : "standard", n, "spare", s,
        "minimum", minLoad, "images", images, "attainable", hits.size, "of", all.size);
    return {images, hits};
}

for (let n = 12; n <= 15; ++n) enumerate(n, false, 3, 1);
for (let n = 18; n <= 19; ++n) {
    const {hits} = enumerate(n, false, 3, 2);
    if (n === 19) need(!hits.has("4/2/3/3/3"), "three extra edges");
}
for (let n = 15; n <= 19; ++n) {
    const {images, hits} = enumerate(n, true, 2, 2);
    if (n === 19) {
        need(images === 2395740 && !hits.has("4/3/3/3/3"), "order 19");
        console.log("Attainable at 19", [...hits].sort().join(" "));
    }
}
if (process.argv.includes("--all")) {
    for (let n = 9; n <= 19; ++n) {
        const {images, hits} = enumerate(n, true, 2, 1, 3);
        if (n === 19)
            need(images === 2395740 && hits.size === 125 &&
                 !hits.has("5/3/3/5"), "all changed shapes at 19");
    }
}
if (process.argv.includes("--two")) {
    for (let n = 7; n <= 19; ++n) {
        const {hits} = enumerate(n, true, 2, 1, 2);
        const pairs = [...hits].filter(k => k.split("/").length === 3);
        console.log("Two hubs at", n, "attainable", pairs.length);
        if (n === 16)
            need(!hits.has("3/4/6"), "first two-hub exclusion");
        if (n === 19)
            need(pairs.length === 46 && ["3/4/9", "3/5/8", "4/5/7"].every(k => !hits.has(k)),
                 "two hubs at 19");
    }
}
