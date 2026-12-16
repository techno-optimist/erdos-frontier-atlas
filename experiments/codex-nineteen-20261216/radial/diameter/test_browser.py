"""Offline checks of the diameter-four map. Requires Playwright and Chromium."""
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

    def check():
        assert not errors, errors
        assert page.evaluate("document.documentElement.scrollWidth") <= width
        for n in (19, 17):
            assert page.locator(f'#tree{n} circle').count() == n
            assert page.get_attribute(f'#tree{n} path', 'd').count('M') == n-1
        assert page.locator('#key button[aria-current=true]').count() == 1

    check()
    assert page.inner_text('#pair') == '33322 × 33221'
    page.click('#next17')
    assert page.inner_text('#pair') != '33322 × 33221'
    page.click('#back17')
    assert page.inner_text('#pair') == '33322 × 33221'
    page.select_option('#code19', 'F1')
    assert page.inner_text('#heading') == 'Strict removal'
    page.select_option('#code17', '11000000000000')
    check()
    page.click('#cells', position={'x': 2, 'y': 2})
    x, y = page.evaluate('pos')
    page.keyboard.press('ArrowRight')
    page.keyboard.press('ArrowDown')
    assert page.evaluate('pos') == [x+1, y+1]
    for button in page.locator('#key button').all():
        button.click()
        assert button.get_attribute('aria-current') == 'true'
        path = page.get_attribute('#more', 'href').split('#')[0]
        assert (Path(__file__).resolve().parent / path).is_file()
        first = page.inner_text('#pair')
        button.click()
        assert first != page.inner_text('#pair')
        check()
    if width == 1280:
        assert page.evaluate("""() => {
          const seen = Array(proofs.length).fill(0);
          for (let axis = 0; axis < 2; axis++) {
            const n = 19 - axis * 2;
            for (const [i, code] of sets[axis].entries()) {
              change(axis, i);
              const svg = $('tree' + n);
              if (svg.querySelectorAll('circle').length !== n ||
                  svg.querySelectorAll('.leaf').length !== n-1-code.replaceAll('0','').length ||
                  svg.querySelector('path').getAttribute('d').split('M').length !== n)
                return false;
            }
          }
          for (let x=0; x<width; x++) for (let y=0; y<height; y++) {
            const n = decisions[x][y];
            seen[n]++;
            if (!proofs[n][3](sets[0][x], sets[1][y]).length) return false;
          }
          return seen.every((n, i) => n === atlas.counts[i]);
        }""")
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
