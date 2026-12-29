"""Optional local browser QA. All page requests stay on the loopback server."""
import functools
import http.server
import shutil
import sys
import threading
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
WIDTHS = (320, 375, 390, 768, 1024, 1366, 1440, 1920, 2560)


class Static(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check_layout(page):
    assert page.evaluate("""() => {
      if (document.documentElement.scrollWidth > innerWidth) return false;
      const visible = [...document.querySelectorAll('button, h1, h2, h3, p, mark, img, svg.icon')];
      return visible.every(el => {
        const rect = el.getBoundingClientRect();
        if (!rect.width) return true;
        if (el.matches('svg') && !el.getBBox().width) return false;
        return rect.left >= -1 && rect.right <= innerWidth+1;
      })
    }""")
    assert page.evaluate("""() => [...document.querySelectorAll('.comparison,.bar,.switch')].every(box=>{
      const r=[...box.children].map(c=>c.getBoundingClientRect());
      return r.every((a,i)=>r.slice(i+1).every(b=>
        a.right<=b.left+1 || b.right<=a.left+1 || a.bottom<=b.top+1 || b.bottom<=a.top+1))
    })""")


def audit(page):
    violations = page.evaluate("""async () => (await axe.run(document, {
      runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}
    })).violations.map(v=>[v.id,v.nodes.map(n=>n.target)])""")
    assert not violations, violations


def run(browser, url, axe):
    page = browser.new_page(reduced_motion="reduce")
    page.set_default_timeout(5000)
    errors, requests = [], []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
    page.on("response", lambda r: errors.append(r.status) if r.status >= 400 else None)
    page.on("request", lambda r: requests.append(r.url))
    page.route("**/*", lambda route: route.continue_() if route.request.url.startswith(url)
               else route.abort())
    page.add_init_script(path=axe)
    for path in ("", "privacy.html"):
        page.goto(url + path)
        for link in page.locator("a").evaluate_all("(els)=>els.map(e=>e.href)"):
            if link == "https://github.com/Soneviq/scamlens-ai":
                continue
            assert link.startswith(url)
            target = urlsplit(link)
            file = ROOT / (target.path.lstrip("/") or "index.html")
            assert file.is_file()
            if target.fragment:
                assert f'id="{target.fragment}"' in file.read_text()
    page.goto(url)
    assert page.locator("#examples button").count() == 6
    verdicts = ["Suspicious"] * 4 + ["No obvious warning signs", "Further verification needed"]
    for width in (390, 1440):
        page.set_viewport_size({"width": width, "height": 900})
        for i, verdict in enumerate(verdicts):
            for choice in range(3):
                if page.is_visible("#picker"):
                    page.click("#picker")
                page.locator("#examples button").nth(i).click()
                assert page.is_disabled("#reveal")
                page.locator("input").nth(choice).check()
                page.click("#reveal")
                assert page.inner_text("#verdict") == verdict
                assert page.locator("dd").count() == 4
                assert page.inner_text("#count") == f"{i+1} of 6 reviewed"
        page.click(".reset")
        assert page.inner_text("#count") == "0 of 6 reviewed"
    print("Original links, 36 walkthroughs and reset OK")
    page.goto(url + "research/v13/")
    page.wait_for_selector("#headline")
    page.evaluate("document.fonts.ready")
    assert page.locator("form,input,textarea").count() == 0
    before = len(requests)
    for w in WIDTHS:
        page.set_viewport_size({"width": w, "height": 900})
        for lang in ("en", "el"):
            page.click(f"button[lang={lang}]")
            assert page.locator("html").get_attribute("lang") == lang
            for i in range(3):
                page.locator("#options button").nth(i).click()
                assert page.is_hidden("#step")
                check_layout(page)
                page.focus("#show")
                page.keyboard.press("Enter")
                assert page.is_visible("#step") and page.inner_text("#action")
                assert page.locator("#show").get_attribute("aria-expanded") == "true"
                check_layout(page)
                if w in (320, 1440) and i == 0:
                    audit(page)
                page.keyboard.press("Space")
                assert page.is_hidden("#step")
        print(w, "OK")
    assert len(requests) == before
    assert page.evaluate("localStorage.length+sessionStorage.length+document.cookie.length") == 0
    assert not errors, errors
    assert all(r.startswith(url) for r in requests)
    print("54 walkthroughs, 4 axe scans, keyboard, storage, requests and console OK")


if __name__ == "__main__":
    handler = functools.partial(Static, directory=str(ROOT))
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as pw:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
        try:
            run(browser, f"http://127.0.0.1:{server.server_port}/", Path(sys.argv[1]))
        finally:
            browser.close()
            server.shutdown()
