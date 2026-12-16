"""Optional browser smoke test for the offline page. Requires Python Playwright."""
import csv
from io import StringIO
from pathlib import Path
import os,sys
from playwright.sync_api import sync_playwright


def exercise(browser,width,scheme):
    page=browser.new_page(viewport={'width':width,'height':844},
        color_scheme=scheme,accept_downloads=True,offline=True,
        reduced_motion='reduce' if width<600 else 'no-preference')
    issues=[]
    page.on("pageerror",lambda e:issues.append(str(e)))
    page.on("request",lambda r:issues.append(r.url) if r.url.startswith('http') else None)
    page.on("console",lambda m:issues.append(m.text) if m.type=="error" else None)
    page.set_default_timeout(3500)
    page.goto(target.as_uri())

    def ready():
        assert '171 / 171' in page.inner_text('#status')
        assert not issues,issues
        assert page.locator('#tree line').count()==16
        assert page.locator('#tree circle').count()==17
        assert page.locator('#ledger tr').count()==19
        assert page.evaluate('document.body.scrollWidth')<=width
        assert page.evaluate("""()=>{
          const v=[...document.querySelectorAll('#tree circle')].map(c=>{
            const b=c.getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2,b.width/2]
          });
          return v.every(([x,y,r],i)=>v.slice(i+1).every(([a,b,s])=>Math.hypot(x-a,y-b)>=r+s))
        }""")
    ready()
    assert page.inner_text('#headline')=='The near-star'
    page.click('#before')
    page.wait_for_timeout(410)
    assert page.inner_text('#headline')=='The star'
    ready()
    page.click('#after')
    page.wait_for_timeout(410)
    ready()
    page.click('[data-k="9"]')
    assert page.evaluate('result.d')==2
    page.click('[data-donor="3"]')
    assert page.inner_text('#donorTitle')=='Follow tree 3'
    page.click('#clear')
    assert page.evaluate('result.d')==0
    assert page.locator('#detail').is_hidden()
    page.select_option('#u','4')
    page.select_option('#w','8')
    assert page.locator('[data-k="3"]').is_disabled()
    page.select_option('#w','4')
    assert page.input_value('#u')!='4'
    ready()
    for sample in ('stars','paths','mixed'):
        page.select_option('#sample',sample)
        for preset in ('1','2','7','long','twin'):
            page.click('[data-preset="'+preset+'"]')
            ready()
            assert page.evaluate('result.d')==({'long':2,'twin':2}.get(preset) or int(preset))
        page.click('[data-preset="long"]')
        page.select_option('#w','4')
        ready()
    page.click('summary')
    ready()
    assert page.locator('#ledger b').count()==8
    with page.expect_download() as event:
        page.click('#save')
    rows=list(csv.DictReader(StringIO(event.value.path().read_text())))
    assert len(rows)==171
    assert len({(r['vertex_a'],r['vertex_b']) for r in rows})==171
    assert sum(r['tree_before']!=r['tree_after'] for r in rows)==4
    page.select_option('#w','8')
    page.select_option('#sample','stars')
    assert page.locator('[data-preset="7"]').is_disabled()
    page.click('[data-preset="1"]')
    ready()
    print('PASS',width,scheme,'offline controls, comparison, CSV and node spacing',flush=True)
    page.close()


if __name__=='__main__':
    target=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('swap.html')).resolve()
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get('BROWSER_BINARY') or None)
        for w,scheme in [(1280,'light'),(820,'dark'),(390,'dark'),(320,'light')]:
            exercise(browser,w,scheme)
        browser.close()
