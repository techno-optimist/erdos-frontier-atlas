"""Offline checks of the one-donor example. Requires Playwright and Chromium."""
from pathlib import Path
import csv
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
        assert page.locator("#red g").count() == 19
        assert page.locator("line.spoke").count() == 18
        assert page.locator("#stays line").count() == int(page.locator("#size").input_value()) - 1

    check()
    if "--shots" in sys.argv and width in (390, 1280):
        page.screenshot(path=f"spokes-{width}.jpg", full_page=True, quality=86)
    page.locator("#red g[data-id='7']").click()
    assert page.locator(".active").count() == 3
    page.select_option("#trace", "0")
    assert page.locator(".active").count() == 2
    page.locator("#size").press("ArrowLeft")
    assert page.locator("#save").is_disabled()
    assert page.inner_text("#middle") == "2 separate trees"
    page.locator("#try").click()
    assert page.inner_text("#middle") == "One surrogate"
    page.select_option("#way", "even")
    for i in range(7):
        page.select_option("#shape", str(i))
        check()
        page.locator("#try").click()
        assert page.locator("#save").is_disabled()
        check()
        page.locator("#try").click()
        assert page.locator("#save").is_enabled()
    with page.expect_download() as event:
        page.locator("#save").click()
    with event.value.path().open(newline="") as stream:
        data = list(csv.DictReader(stream))
    assert len(data) == 31
    assert len({(row["first"], row["second"]) for row in data}) == 31
    assert sum(row["source"] == "spoke" for row in data) == 18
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
