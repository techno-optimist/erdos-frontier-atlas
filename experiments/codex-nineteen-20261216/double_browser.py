"""Optional offline smoke test. Requires Playwright and Chromium."""
import csv
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

page_path = Path(__file__).with_name("double.html").resolve()


def exercise(browser, width, height, theme):
    page = browser.new_page(viewport=dict(width=width, height=height), offline=True,
                            accept_downloads=True, color_scheme=theme)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: errors.append(r.url) if not r.url.startswith("file:") else None)
    page.set_default_timeout(4000)
    page.goto(page_path.as_uri())

    def check(a):
        assert not errors, errors
        assert page.inner_text("#total") == f"{15-a} + {a}"
        assert page.inner_text("#checked") == "171 / 171"
        assert page.evaluate("document.documentElement.scrollWidth") <= width
        assert page.evaluate("""() => {
          const circles = [...document.querySelectorAll('#tree circle')].map(n =>
            ['cx','cy','r'].map(k=>+n.getAttribute(k)));
          return circles.length===17 && circles.every(([x,y,r],i) =>
            x>=r && y>=r && x+r<=724 && y+r<=336 &&
            circles.slice(0,i).every(([u,v,t])=>Math.hypot(u-x,v-y)>r+t));
        }""")
        assert page.locator(".chip").count() >= 8
        assert page.evaluate("""[...document.querySelectorAll('.chip[aria-pressed=true] .weight')]
                            .reduce((n,e)=>n+Number(e.textContent),0)""") == a

    check(7)
    if "--shots" in sys.argv and width in (390, 1280):
        page.screenshot(path=f"split-{width}.jpg", quality=83, full_page=True)
    page.click("#star")
    check(0)
    page.click("#reverse")
    check(15)
    page.click("#even")
    check(7)
    page.focus("#split")
    page.keyboard.press("End")
    for a in range(15, -1, -1):
        check(a)
        page.keyboard.press("ArrowLeft")
    page.locator(".chip").first.click()
    check(int(page.locator(".weight").first.inner_text()))
    page.select_option("#source", "stars")
    page.select_option("#x", "1")
    page.select_option("#w", "0")
    page.select_option("#v", index=1)
    page.click("#even")
    check(7)
    page.click("#reverse")
    check(8)
    page.select_option("#source", "paths")
    page.select_option("#x", "0")
    check(8)
    with page.expect_download() as event:
        page.click("#save")
    with event.value.path().open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len({(r["u"], r["v"]) for r in rows}) == 171
    assert sum(r["tree_after"] == "17" for r in rows) == 16
    assert not errors, errors
    print("passed", width, theme)
    page.close()


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        for size in [(1280, 900, "light"), (390, 810, "light"), (820, 960, "dark"),
                     (320, 680, "dark"), (768, 800, "light")]:
            exercise(browser, *size)
        browser.close()
