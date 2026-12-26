"""在相邻的项目目录中检查交互。仅使用本地文件，不访问统计服务。"""
from pathlib import Path

from playwright.sync_api import sync_playwright


def check(page, name):
    if name == "helix-jump":
        page.click("#btnStart")
        page.mouse.move(100, 300)
        page.mouse.down()
        page.mouse.move(210, 300, steps=6)
        page.mouse.up()
        page.wait_for_function("Number(score.innerText) > 0")
        page.keyboard.press("Escape")
        assert page.is_visible("#btnResume")
    elif name == "taylor-lab":
        assert page.locator(".term").count() == 81
        page.goto(page.url.split("#")[0] + "?reload#f=inv&n=5")
        page.wait_for_selector("#domainNote")
    elif name == "physics-playground":
        page.click("#pauseBtn")
        page.set_viewport_size({"width": 844, "height": 390})
        page.wait_for_function("pauseLabel.innerText === '继续' && innerWidth === 844")
        assert "能量漂移" in page.inner_text("#readouts")
        page.click("#stepBtn")
    elif name == "verlet-sandbox":
        page.click("#bPause")
        page.wait_for_function("!scheduled")
        ids = page.evaluate("pts.map(p => p.id)")
        page.set_viewport_size({"width": 844, "height": 390})
        page.wait_for_function("W === 844 && !scheduled")
        assert ids and ids == page.evaluate("pts.map(p => p.id)")


def main():
    root = Path(__file__).resolve().parents[1]
    cases = {
        "helix-jump": "?seed=42",
        "taylor-lab": "#f=exp&n=80",
        "physics-playground": "#double",
        "verlet-sandbox": "?m=cloth",
    }
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, fragment in cases.items():
            file = root / name / "index.html"
            if not file.is_file():
                raise FileNotFoundError(file)
            page = browser.new_page(viewport={"width": 390, "height": 844})
            page.route("https://**/*", lambda route: route.abort())
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.set_default_timeout(5000)
            page.goto(file.as_uri() + fragment)
            check(page, name)
            assert not errors, errors
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            page.close()
            print(name, "通过")
        browser.close()


if __name__ == "__main__":
    main()
