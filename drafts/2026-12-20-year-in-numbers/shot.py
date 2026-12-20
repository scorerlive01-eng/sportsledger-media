import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "kit"))
import render
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    kw = {"args": ["--allow-file-access-from-files"]}
    if render.browser_path(): kw["executable_path"] = render.browser_path()
    b = p.chromium.launch(**kw); pg = b.new_page(viewport={"width":1080,"height":1920})
    for src, out in zip(sys.argv[1::2], sys.argv[2::2]):
        h = pathlib.Path(src).read_text().replace("<head>", "<head>" + render.ensure_fonts(), 1)
        t = pathlib.Path(src).resolve().with_suffix(".tmp.html"); t.write_text(h)
        pg.goto(t.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        pg.screenshot(path=out, type="jpeg", quality=92); t.unlink()
    b.close()
