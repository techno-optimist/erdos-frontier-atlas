"""Offline checks of the unresolved pairs. Requires Playwright and Chromium."""
from pathlib import Path
import os
import sys
from playwright.sync_api import sync_playwright


def test(browser, width, theme):
    page = browser.new_page(viewport={"width": width, "height": 950},
                            offline=True, accept_downloads=True, color_scheme=theme)
    page.set_default_timeout(4500)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: errors.append(r.url) if not r.url.startswith("file:") else None)
    page.goto((Path(__file__).resolve().parent / "index.html").as_uri())

    for attr in range(3):
        page.select_option("#attr", str(attr))
        for control in ("rate", "count"):
            page.click("#"+control)
            buttons = page.locator("#grid button")
            assert buttons.count() > 0
            assert page.locator("#grid .axis").count() == 2
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            assert page.evaluate("""() => Array.from(el('grid').children).every(v=>{
                const r=v.getBoundingClientRect(), g=el('grid').getBoundingClientRect();
                return r.width>11 && r.height>11 && r.right<=g.right+1 && r.left>=g.left-1;
            })""")
            page.locator("#grid button.active").focus()
            page.keyboard.press("ArrowDown")
            page.keyboard.press("ArrowLeft")
            buttons.nth(2).click()
            address = page.url
            page.reload()
            assert page.url == address
            assert page.locator("#grid button.active").get_attribute("data-key") == buttons.nth(2).get_attribute("data-key")
            if width == 1280:
                result = page.evaluate("""() => {
                    function verify(n, target) {
                        const svg=el('tree'+n);
                        const points=[...svg.querySelectorAll('circle')].map(c=>['cx','cy'].map(k=>+c.getAttribute(k)));
                        const adj=Array.from({length:n},()=>[]);
                        const lookup=(a,b)=>points.findIndex(([x,y])=>a===x && b===y);
                        if(points.length!==n || svg.querySelectorAll('line').length!==n-1)return false;
                        for(const edge of svg.querySelectorAll('line')) {
                            const [a,b,c,d]=['x1','y1','x2','y2'].map(k=>+edge.getAttribute(k));
                            const u=lookup(a,b),v=lookup(c,d);
                            adj[u].push(v); adj[v].push(u);
                        }
                        let diam=0;
                        for(let i=0;i<n;i++) {
                            const [x,y]=points[i];
                            if(x<5 || x>355 || y<5 || y>147)return false;
                            for(const [a,b] of points.slice(0,i))if(Math.hypot(a-x,b-y)<10.2)return false;
                            const seen=new Map([[i,0]]);
                            for(const [j,d] of seen)for(const k of adj[j])if(!seen.has(k))seen.set(k,d+1);
                            if(seen.size!==n)return false;
                            diam=Math.max(diam,...seen.values());
                        }
                        const attr=[Math.max(...adj.map(a=>a.length)),adj.filter(a=>a.length===1).length,diam];
                        return attr[metric]===target;
                    }
                    if(nodes.size!==frontier.panels[metric].length)return 'panel';
                    let total=0;
                    for(const [key,{p,button}] of nodes) {
                        select(key,false,false);
                        if(!verify(19,p[0]) || !verify(17,p[1]))return key;
                        if(getComputedStyle(button).backgroundColor.endsWith(', 0)')) return 'transparent';
                        total+=p[2];
                    }
                    return total===frontier.size ? 'OK' : 'total';
                }""")
                assert result == "OK", result
    assert not errors, errors
    page.close()
    print(width, theme, "PASS")


if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        try:
            for size in (320, 390, 768, 820, 1280):
                test(browser, size, "dark" if size in (320, 820) else "light")
        finally:
            browser.close()
