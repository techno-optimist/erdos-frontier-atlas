// Offline checks for index.html. Run with Node 20 or newer.
"use strict";
const fs=require("node:fs"), path=require("node:path");
const check=require("node:assert/strict");
const html=fs.readFileSync(path.join(__dirname,"index.html"),"utf8");
const trees=JSON.parse(html.split('<script id="trees" type="application/json">')[1].split("</script>")[0]);
const src=html.slice(html.indexOf("function optimum("),html.indexOf("function paint("));
const optimum=Function("trees","k",src+"\nreturn best()");

const all=new Set();
let subsets=0;
check.equal(trees.length,14);
for(const [index,edges] of trees.entries()){
  const k=index+2, points=new Set(edges.flat());
  check.equal(edges.length,k-1);
  check.equal(points.size,k);
  const seen=new Set([edges[0][0]]);
  for(const i of seen)for(const [u,v] of edges){
    if(i===u)seen.add(v);
    if(i===v)seen.add(u);
  }
  check.deepEqual(points,seen);
  for(const [u,v] of edges){
    for(const i of [u,v])check(Number.isInteger(i)&&i>=0&&i<15);
    check.notEqual(u,v);
    all.add(Math.min(u,v)*15+Math.max(u,v));
  }
  const best=optimum(trees,k);
  check.equal(best.length,new Set(best).size);
  check(best.every(i=>points.has(i)));
  check(edges.every(([u,v])=>!best.includes(u)||!best.includes(v)));
  // Enumerate all subsets without using the dynamic program.
  const labels=[...points], conflicts=edges.map(([u,v])=>
    (1<<labels.indexOf(u))|(1<<labels.indexOf(v)));
  let largest=0;
  for(let bits=0;bits<(1<<k);bits++){
    subsets++;
    if(conflicts.every(pair=>(bits&pair)!==pair)){
      largest=Math.max(largest,bits.toString(2).replace(/0/g,"").length);
    }
  }
  check.equal(best.length,largest);
}
check.equal(all.size,105);
check.equal(subsets,65532);
const pages=new Set();
for(const [,name] of html.matchAll(/\bhref="([^"]+)"/g)){
  if(name.startsWith("#"))check(html.includes('id="'+name.slice(1)+'"'),name);
  else{
    check(fs.statSync(path.resolve(__dirname,name)).isFile(),name);
    if(name.endsWith(".html"))pages.add(name);
  }
}
function walk(dir){
  for(const item of fs.readdirSync(path.join(__dirname,dir),{withFileTypes:true})){
    const name=dir+item.name;
    if(item.isDirectory())walk(name+"/");
    else if(name.endsWith(".html")&&name!=="index.html")check(pages.has(name),name);
  }
}
walk("");
console.log("PASS",all.size,"edges,",subsets,"subsets and links to",pages.size,"experiments");
