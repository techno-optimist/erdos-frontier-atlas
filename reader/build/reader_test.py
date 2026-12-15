from playwright.sync_api import sync_playwright
from pathlib import Path
import sys, os
url=(Path(__file__).resolve().parents[1] / 'downloads' / 'Atlas.html').as_uri()
with sync_playwright() as pw:
    b=pw.chromium.launch(headless=True,executable_path=os.environ.get('CHROMIUM'),args=['--disable-background-networking'])
    page=b.new_page(viewport={"width":1410,"height":960})
    errors=[]
    page.on("pageerror",lambda err:errors.append(str(err)))
    page.on("console",lambda msg:errors.append(msg.text[:260]) if msg.type=="error" else None)
    page.on("request",lambda req:errors.append(req.url[:110]) if req.url.startswith(('http:', 'https:')) else None)
    page.goto(url)
    def go(where):
        page.evaluate("id=>location.hash=id",where)
        page.wait_for_function("id=>document.body.dataset.chapter===id",arg=where,timeout=5500)
        page.evaluate("()=>document.fonts.ready.then(()=>true)")
    go("guide")
    print(page.title(),page.evaluate("()=>[indices.length,flattened.length,document.links.length]"))
    go("276/escape")
    page.locator("#size").click()
    if page.evaluate("()=>getComputedStyle(reading).fontSize")!='21px':
        raise ValueError('size')
    page.locator("#size").click()
    page.locator("#size").click()
    page.locator("#lic").click()
    page.locator("#closeLic").click()
    page.keyboard.press("/")
    page.keyboard.type("prism")
    page.keyboard.press("Enter")
    page.wait_for_function("()=>document.body.dataset.chapter==='699/listing/prism'")
    page.set_viewport_size({"width":390,"height":844})
    page.locator("#contents").click()
    page.locator('nav .back').click()
    go("guide")
    go("502/parity")
    go("guide/results")
    print("basic checks",errors,flush=True)
    if "--all" in sys.argv:
        ids=page.evaluate("()=>indices.map(i=>[i.id,i.md])")
        anchors=set()
        for width in [390,1280]:
            page.set_viewport_size({"width":width,"height":880})
            violations=[]
            for i,(id,md) in enumerate(ids):
                if not md and width>500:continue
                go(id)
                found=page.evaluate(r"""()=>{
                const bad=[];
                if(document.documentElement.scrollWidth>innerWidth+1)bad.push(['page width',document.documentElement.scrollWidth]);
                for(let n of reading.querySelectorAll('p,h1,h2,h3,h4,li,blockquote'))if(n.scrollWidth>n.clientWidth+2)bad.push([n.tagName,n.scrollWidth-n.clientWidth,n.textContent.slice(0,60)]);
                if(!reading.querySelector('h1')) bad.push(['no heading']);
                if(/KATEXREF|SOURCEFRAG|(?<!=)undefined(?!-behavior)|\\\(|\\\[/.test(reading.innerText)&&current.md)bad.push(['leftovers']);
                for(const a of document.querySelectorAll('a[href^="#"]:not(#skip)'))if(!index[a.hash.slice(1).split('@')[0]])bad.push(['href',a.hash]);
                for(const a of reading.querySelectorAll('a[data-path]')) bad.push(['link',a.dataset.path]);
                return [bad,[...reading.querySelectorAll('a[href*="@"]')].map(a=>a.hash)]
                }""")
                anchors.update(found[1])
                if found[0]:violations.append([id,found[0][:6]])
                if i%50==0:print("checked",width,i,flush=True)
            print("width",width,"violations",len(violations),flush=True)
            if violations: raise AssertionError(violations[:5])
        for a in sorted(anchors):
            id,name=a[1:].split('@',1)
            go(id)
            if not page.evaluate('id=>!!document.getElementById(id)',name):
                raise AssertionError("missed anchor "+a)
    print('errors',errors[:15],flush=True)
    b.close()
    if errors: raise AssertionError(errors[:5])
