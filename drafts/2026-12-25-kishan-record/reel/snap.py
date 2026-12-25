import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "kit"))
import render
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).parent
html = (HERE / "reel.html").read_text().replace("<head>", "<head>" + render.ensure_fonts(), 1)
tmp = HERE / "reel.snap.html"; tmp.write_text(html)
with sync_playwright() as p:
    kw = {"args": ["--allow-file-access-from-files"]}
    if render.browser_path(): kw["executable_path"] = render.browser_path()
    b = p.chromium.launch(**kw); pg = b.new_page(viewport={"width":1080,"height":1920})
    pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready")
    for spec in sys.argv[2:]:
        i,t = spec.split(":"); pg.evaluate(f"draw({i},{t})")
        pg.screenshot(path=f"{sys.argv[1]}/snap_{i}_{t}.jpg", type="jpeg", quality=90)
    b.close()
tmp.unlink()
