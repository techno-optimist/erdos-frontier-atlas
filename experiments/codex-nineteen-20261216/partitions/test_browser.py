"""Offline checks of the two tree families. Requires Playwright and Chromium."""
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

    def check(n):
        assert not errors, errors
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert page.locator("svg .edge").count() == 2 * (n-1)
        assert page.locator("svg .node").count() == 2 * (n-1)
        assert page.locator("svg .origin").count() == 2
        assert page.locator("#walk .node.selected").count() == page.locator("#spread .node.selected").count() > 0
        assert page.locator("#buttons [aria-pressed=true]").count() == 1

    for n, size in ((19, 376), (17, 223)):
        page.click(f"#n{n}")
        check(n)
        assert page.locator("#shape option").count() == size
        page.click("#buttons button:nth-child(3)")
        address = page.url
        page.reload()
        assert page.url == address
        assert page.locator("#buttons [aria-pressed=true]").inner_text() == "3"
        page.click("#path")
        page.focus("#prev")
        page.keyboard.press("Enter")
        assert page.inner_text("#right") == "Star"
        check(n)
        page.click("#next")
        assert page.inner_text("#rule").lower().startswith("split")
        for step in ("bundle", "same", "sample"):
            page.click("#" + step)
            check(n)
        page.select_option("#shape", index=1)
        page.click("#buttons button:last-child")
        check(n)
        if width in (320, 1280):
            # Check the geometry directly without hundreds of history writes.
            result = page.evaluate("""() => {
              for (const t of bank) for (const side of ['walk','spread']) {
                draw(side,t);
                const pts = [...el(side).querySelectorAll('circle:not(.guide)')].map(c =>
                  ['cx','cy','r'].map(a=>Number(c.getAttribute(a))));
                if (pts.length!==order) return 'size';
                for (let i=0; i<pts.length; ++i) {
                  const [x,y,r] = pts[i];
                  if (!(Math.abs(x)+r<180 && Math.abs(y)+r<170)) return 'bounds';
                  for (const [u,v,s] of pts.slice(0,i))
                    if (Math.hypot(x-u,y-v) <= r+s+2) return t.key + ' ' + side;
                }
              }
              return 'OK';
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
