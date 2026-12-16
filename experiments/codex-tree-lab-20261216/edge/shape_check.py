"""Compare the offline page's exact sums with ordered.py. Python 3.9+ and Node 18+."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
Tree = runpy.run_path(str(HERE / 'ordered.py'))["Tree"]


def fingerprint(k, reverse):
    g = Tree()
    heights = [2, 3, 2]
    parts = [g.component(v, b, 2, k, True) for b, v in enumerate(heights)]
    for a, b in zip(parts, parts[1:]):
        g.edge(a[1 if reverse else 2], b[2 if reverse else 1])
    smoothing = g.component(2, 0, 2, k, False)
    head = g.add()
    g.edge(g.add(head), smoothing[3])
    g.edge(head, parts[0][3])
    g.orient()
    m = 3 * 2**k - 2
    digest = sha256()
    for signs in product((1, -1), repeat=3):
        forced = {row[0]: (1 - sign * (-1)**v)//2
                  for row, sign, v in zip(parts, signs, heights)}
        count = g.weight(m*(1+m)**2, forced)
        digest.update(f"{count:x}\n".encode("ascii"))
    return digest.hexdigest()


CHECK = r"""
const assert = require("node:assert/strict");
const {createHash} = require("node:crypto");
const code = require("node:fs").readFileSync(0,"utf8");
const B = require("node:vm").runInNewContext(code+"\nBend;", {}, {timeout:1000});
for (let k=1; k<=12; k++) for (const reversed of [false,true]) {
  for (let mask=0;mask<4;mask++) {
    const links=[!!(mask&1),!!(mask&2)];
    const t=B.tree(k,links,reversed);
    const degree=Array(t.n).fill(0), parent=degree.map((_,i)=>i);
    const root=i=>parent[i]===i?i:parent[i]=root(parent[i]);
    for(const [a,b] of t.edges) {
      assert(0<=a&&a<t.n&&0<=b&&b<t.n);
      assert.notEqual(root(a),root(b));
      parent[root(a)]=root(b);
      degree[a]++;degree[b]++;
    }
    assert.equal(t.n,786+396*k);
    assert.equal(t.components,3-links.filter(Boolean).length);
    assert.equal(t.edges.length,t.n-t.components);
    assert(degree.every(n=>n>0&&n<=3));
    assert(t.prob.every(p=>p>0&&p<1));
    assert(Math.abs(t.prob.reduce((s,x)=>s+x)-1)<1e-12);
    assert.equal(t.bad.filter(Boolean).length,4);
    if (k===8&&mask===3) assert.equal(Math.floor(1e6*t.chance),4865);
    if (mask===3) {
      const sha=createHash("sha256");
      for (const x of t.masses) sha.update(x.toString(16)+"\n");
      console.log(sha.digest("hex"));
    }
  }
}
let r=201216;
for(let M=2;M<=96;M++) for (let t=0;t<20;t++) {
  const h=Array.from({length:17},(_,j)=>t===0?1:t<=17?(j===t-1?100:1):
    (r=(r*48271)%2147483647)%100+1);
  const {points,widths,cdf}=B.law(h,M);
  assert.equal(points.length,M+1);
  assert(widths.every(a=>a>0));
  let sum=0,dist=0;
  points.forEach((x,j)=>{
    if (j) sum+=widths[j-1];
    assert(Math.abs(sum-x)<1e-12);
    // Integrate directly from the piecewise linear heights.
    let area=0,whole=0;
    for(let i=0;i<16;i++){
      const u=Math.max(0,Math.min(1,16*x-i));
      area+=u*((2-u)*h[i]+u*h[i+1]);whole+=h[i]+h[i+1];
    }
    assert(Math.abs(area/whole-j/M)<1e-12);
    assert(Math.abs(cdf(x)-j/M)<1e-12);
    dist=Math.max(dist,Math.abs(area/whole-j/(M+1)),Math.abs((j+1)/(M+1)-area/whole));
  });
  assert(Math.abs(dist-1/(M+1))<1e-12);
}
"""


if __name__ == "__main__":
    page = (HERE / "shape.html").read_text(encoding="utf-8")
    source = page.split('<script id="math">')[1].split('</script>')[0]
    run = subprocess.run(["node", "-e", CHECK], input=source, text=True,
                         stdout=subprocess.PIPE, check=True)
    expected = [fingerprint(k, r) for k in range(1, 13) for r in (False, True)]
    if run.stdout.splitlines() != expected:
        raise ValueError("exact center weights disagree")
    print("PASS 96 forests, 192 exact center sums, 1900 quantile trials")
