"""Exercise the local file with Playwright. No server or network required."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

CHECK = r"""
() => {
 const assert=(ok,why)=>{if(!ok)throw Error(why)};
 const ids=new Set(all.map(edgeId));
 const hist=sizes.map(()=>new Set());
 const examined=new Set();
 let n=0,min=1e6,clear=1e6,worst='';
 const name=(t)=>{
   const g=graph(t),seen=new Set();
   function visit(x,from) {
     assert(!seen.has(x),'cycle');
     seen.add(x);
     return '('+g.get(x).filter(y=>y!==from).map(y=>visit(y,x)).sort().join('')+')';
   }
   const words=[];
   for(const v of g.keys()) {
     seen.clear();words.push(visit(v,-1));assert(seen.size===t.length+1,'disconnected');
   }
   return words.sort()[0];
 };
 const checkLayout=(t)=>{
   const p=layout(t);
   for(const [v,[x,y]] of p) {
     assert(x>=16 && y>=16 && x<=464 && y<=284,'clipped');
     for(const [w,[u,z]] of p)if(v!==w)min=Math.min(min,Math.hypot(x-u,y-z));
     for(const [i,j] of t)if(i!==v&&j!==v){
       const [a,b]=p.get(i),[c,d]=p.get(j);
       const m=Math.max(0,Math.min(1,((x-a)*(c-a)+(y-b)*(d-b))/((c-a)**2+(d-b)**2)));
       const dist=Math.hypot(x-a-m*(c-a),y-b-m*(d-b));
       if(dist<clear){clear=dist;worst=JSON.stringify(t)}
     }
   }
 };
 function descend(i,a){
    if(i===9){
      n++;
      const trees=strategy(a);
      const left=new Set(ids);
      trees.forEach((t,d)=>{
        assert(t.length===sizes[d]-1,'wrong order');
        for(const e of t)assert(left.delete(edgeId(e)),'extra edge');
        const key=JSON.stringify(t);
        if(!examined.has(key)){
          examined.add(key);checkLayout(t);hist[d].add(name(t));
        }
      });
      assert(left.size===0,'unused edge');
      return;
    }
    for(let k=0;k<counts[i];k++)descend(i+1,[...a,k]);
 }
 descend(0,[]);
 assert(n===12408 && hist.every((x,i)=>x.size===counts[i]),'choice counts');
 assert(min>32 && clear>17,'spacing '+min+' '+clear+' '+worst);
 return [n,examined.size,min,clear];
}
"""

def test(browser, width, theme):
    page = browser.new_page(viewport={"width":width,"height":960}, offline=True, color_scheme=theme)
    page.set_default_timeout(4000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: errors.append(r.url) if not r.url.startswith("file:") else None)
    page.goto((Path(__file__).resolve().parent / "index.html").as_uri())
    if width == 1160:
        print("All branches, layouts and clearances", page.evaluate(CHECK))
    assert page.locator("#tree circle").count() == 15
    page.locator("#options button").last.click()
    assert page.locator("#title").inner_text() == "Star"
    page.locator("#steps button").nth(5).click()
    page.locator("select").select_option("46")
    before = page.locator("#tree").inner_html()
    page.locator("#next").click()
    page.locator("select").select_option("10")
    page.reload()
    page.locator("#prev").click()
    assert page.locator("#tree").inner_html() == before
    page.locator("#matrix .placed").first.hover()
    assert page.locator("#tree .selected").count() == 1
    for i, k in enumerate((1,1,2,2,2,47,11,3,1)):
        page.locator("#steps button").nth(i).click()
        assert page.locator("#tree circle").count() == 19 - 2*i
        assert page.locator("#matrix .current").count() == 18 - 2*i
        assert page.locator("#matrix .even").count() == 81
        if k>2:
            assert page.locator("option").count() == k
        assert page.evaluate("""() => {
           const l=document.querySelector('ul').getBoundingClientRect();
           return document.documentElement.scrollWidth<=innerWidth &&
             [...document.querySelectorAll('#matrix text, #matrix rect')].every(e=>{
               const b=e.getBoundingClientRect();
               return b.right<l.left||b.bottom<l.top||b.top>l.bottom;
             });
        }""")
    assert page.locator("#matrix .free").count() == 0
    page.locator("#next").click()
    assert page.locator("#title").inner_text() == "Path"
    assert not errors, errors
    page.close()
    print(width,theme,'PASS',flush=True)


if __name__=="__main__":
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"),headless=True)
        for width in (1160,320,390,744,850,1300):
            test(browser,width,"dark" if width in (390,744,1300) else "light")
        browser.close()
