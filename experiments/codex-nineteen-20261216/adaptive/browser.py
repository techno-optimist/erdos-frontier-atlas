"""Offline checks of the two conditional placement examples. Requires Playwright and Chromium."""
from pathlib import Path
import json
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

    def check():
        assert not errors, errors
        assert page.evaluate("document.documentElement.scrollWidth") <= width
        for name, n in (("red", 19), ("blue", 17), ("preview15", 15), ("preview13", 13)):
            assert page.locator(f"#{name} circle").count() == n
            assert page.locator(f"#{name} line").count() == n-1
        assert page.locator("#options [aria-pressed=true]").count() == 1
        assert page.locator("#map .active").count() == 1

    check()
    if "--shots" in sys.argv and width in (390, 1280):
        page.screenshot(path=f"seven-{width}.jpg", full_page=True, quality=86)
    assert "05 is forced" in page.inner_text("#status")
    moves = set()
    for _ in range(7):
        moves.add(page.inner_text("#status"))
        page.click("#switch")
    assert len(moves) == 7
    page.click("#showTriangle")
    assert "17 is forced" in page.inner_text("#status")
    page.locator("#examples button").nth(1).click()
    assert page.locator("#options button").all_inner_texts() == ["02", "05"]
    page.locator("#options button").nth(1).click()
    assert "05 works" in page.inner_text("#status")
    check()
    page.locator("#map .plot").first.click()
    page.locator("#map button").last.click()
    assert "32 works" in page.inner_text("#status")
    page.locator("#br").press("End")
    assert page.locator("#b").input_value() == "1301"
    page.locator("#ar").press("Home")
    assert page.locator("#a").input_value() == "1"
    if width > 545:
        page.click("#ap")
        assert page.locator("#a").input_value() == "48"
        page.click("#bn")
        assert page.locator("#b").input_value() == "1"
    page.fill("#a", "60")
    page.locator("#a").press("Enter")
    assert page.locator("#a").input_value() == "48"
    page.click("#reset")
    page.fill("#b", "1296")
    page.locator("#b").press("Enter")
    assert "07 is forced" in page.inner_text("#status")
    with page.expect_download() as event:
        page.click("#download")
    data = json.loads(event.value.path().read_text())
    assert (data["caseNumber"], data["treeNumber"], data["placement"]) == (6, 1296, 7)
    edges = [tuple(sorted(e)) for k in ("red", "blue", "remaining") for e in data[k]]
    assert len(edges) == 90
    assert set(edges) == {(x, y) for x in range(19) for y in range(x+1, 19-x)}
    check()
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
