"""Optional Playwright check of the offline product gallery."""
from pathlib import Path
import os
import sys
import csv
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent


def exercise(browser, w, h, theme):
    page = browser.new_page(viewport=dict(width=w, height=h), offline=True,
                            accept_downloads=True, color_scheme=theme)
    problems = []
    page.on("pageerror", lambda e: problems.append(str(e)))
    page.on("request", lambda r: problems.append(r.url) if not r.url.startswith("file:") else None)
    page.set_default_timeout(4000)
    page.goto((HERE / "pairs.html").as_uri())

    def check():
        assert not problems, problems
        assert page.inner_text("#balance") == "171 / 171 edges"
        assert page.locator("#triangle button").count() == 171
        assert page.locator("#triangle .on[aria-current=true]").count() == 1
        assert page.locator("svg circle").count() == 36
        assert page.locator("svg line").count() == 34
        assert page.evaluate("document.documentElement.scrollWidth") <= w
        assert page.evaluate("""() => {
          const elements=[...document.querySelectorAll('.inspector span')].map(el=>{
            const range=document.createRange();
            range.selectNodeContents(el);
            return range.getBoundingClientRect();
          });
          for (const el of document.querySelectorAll('#triangle button')){
            const a=el.getBoundingClientRect();
            if (elements.some(b=>a.left<b.right && b.left<a.right &&
                 a.top<b.bottom && b.top<a.bottom))return false;
          }
          return true;
        }"""), "inspector overlap"

    check()
    if "--shots" in sys.argv and w in (1280, 390, 820):
        page.screenshot(path=f"pairs-{w}.jpg", quality=86, full_page=True)
    page.locator("#tile19").focus()
    page.keyboard.press("ArrowDown")
    page.keyboard.press("ArrowRight")
    assert page.inner_text("#edge") == "1 — 2"
    for trial in ("1", "2", "0"):
        page.select_option("#example", trial)
        for pos in (0, 1):
            group = page.locator(".steps").nth(pos)
            text = group.locator("span").inner_text()
            group.locator("button").last.click()
            assert group.locator("span").inner_text() != text
            check()
            group.locator("button").first.click()
            assert group.locator("span").inner_text() == text
        page.locator("[data-owner='17']").first.click()
        assert page.locator(".drawing line.lit").count() == 1
        assert page.inner_text("#owner") == "Tree on 17 points"
        check()
    with page.expect_download() as event:
        page.click("#export")
    with event.value.path().open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len({(r["i"], r["j"]) for r in rows}) == 171
    assert all(sum(int(r["tree"]) == k for r in rows) == k-1 for k in range(2, 20))
    assert not problems, problems
    page.close()
    print("passed", w, theme, flush=True)


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        for size in [(1280, 940, "light"), (390, 820, "light"), (820, 970, "dark"),
                     (320, 640, "dark"), (768, 900, "light")]:
            exercise(browser, *size)
        browser.close()
