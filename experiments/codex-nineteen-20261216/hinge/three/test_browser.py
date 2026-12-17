"""Check all six actual drawings and their squares offline with Playwright."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

CHECK = """() => {
    const edges=cls=>[...document.querySelectorAll('#board .'+cls)].map(v=>v.dataset.edge).sort();
    const moves=edges('gone'), stay=edges('stay');
    if(moves.length!==14 || stay.length!==42 || new Set([...moves,...stay]).size!==56)
      throw Error('edge counts');
    const points=[...document.querySelectorAll('#opening g')].map(g=>{
      const {x,y,width,height}=g.getBBox();
      if(x<0||x+width>450||y<0||y+height>330)throw Error('clipping');
      const c=g.querySelector('circle');
      return [c.cx.baseVal.value,c.cy.baseVal.value,g.querySelector('text').textContent];
    });
    if(points.length!==15||new Set(points.map(p=>p[2])).size!==15)throw Error('labels');
    for(const [x,y,u] of points)for(const [a,b,v] of points)
      if(u!==v&&Math.hypot(x-a,y-b)<37)throw Error('nodes too close');
    const endpoint=(line,k)=>points.find(([x,y])=>Math.hypot(
      Number(line.getAttribute('x'+k))-x,Number(line.getAttribute('y'+k))-y)<.01)[2];
    const drawing=[...document.querySelectorAll('#opening line')].map(
      e=>[endpoint(e,1),endpoint(e,2)].sort().join(':')).sort();
    if(String(drawing)!==String(moves))throw Error('tree and matrix differ');
    if(document.documentElement.scrollWidth>innerWidth)throw Error('overflow');
    return [...moves,...stay].sort().join(';');
}"""


def test(browser, width, theme):
    page = browser.new_page(viewport={"width":width,"height":960}, offline=True, color_scheme=theme)
    page.set_default_timeout(4000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: errors.append(r.url) if not r.url.startswith("file:") else None)
    page.goto((Path(__file__).resolve().parent / "index.html").as_uri())
    hosts = set()
    for i in range(3):
        page.locator("nav button").nth(i).click()
        before = page.evaluate(CHECK)
        hosts.add(before)
        page.locator("#options button").last.click()
        assert before == page.evaluate(CHECK)
        assert "of 44" in page.locator("#type").inner_text()
        page.locator("#board .stay").last.click()
        assert "Available" in page.locator("#inspect").inner_text()
        picked = page.locator("#inspect").inner_text()
        page.locator("#board").press("ArrowLeft")
        assert picked != page.locator("#inspect").inner_text()
    assert len(hosts) == 3
    assert not errors, errors
    page.close()
    print(width, theme, "PASS", flush=True)


if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"), headless=True)
        for width in (1160, 320, 390, 744, 850, 1300):
            test(browser, width, "dark" if width in (390, 744, 1300) else "light")
        browser.close()
