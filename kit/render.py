"""Render The Sports Ledger post HTML files to Instagram-ready JPEGs.

Usage (from the repo root):
    python3 kit/render.py OUT_DIR file1.html [file2.html ...]

Each HTML file is one 1080x1350 slide (a plain <div> root, no font links needed).
Fonts (Space Grotesk, Inter, JetBrains Mono) are installed from npm on first run
into kit/.fonts and injected automatically. Output: OUT_DIR/01.jpg, 02.jpg, ... in
the order given. Needs Python Playwright and a Chrome/Chromium binary.
"""
import pathlib, shutil, subprocess, sys
from playwright.sync_api import sync_playwright

KIT = pathlib.Path(__file__).resolve().parent
FONTS = KIT / ".fonts"
CSS = ["space-grotesk/500.css", "space-grotesk/700.css", "inter/400.css", "inter/500.css",
       "inter/600.css", "jetbrains-mono/500.css"]


def ensure_fonts():
    base = FONTS / "node_modules" / "@fontsource"
    if not (base / "space-grotesk").exists():
        FONTS.mkdir(exist_ok=True)
        subprocess.run(["npm", "i", "--silent", "--prefix", str(FONTS), "@fontsource/space-grotesk",
                        "@fontsource/inter", "@fontsource/jetbrains-mono"], check=True)
    return "".join(f'<link rel="stylesheet" href="file://{base}/{c}">' for c in CSS)


def browser_path():
    for name in ("google-chrome", "chromium", "chromium-browser"):
        p = shutil.which(name)
        if p:
            return p
    return None  # fall back to Playwright's bundled browser


def main():
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    files = [pathlib.Path(f).resolve() for f in sys.argv[2:]]
    links = ensure_fonts()
    with sync_playwright() as p:
        kw = {"args": ["--allow-file-access-from-files"]}
        if browser_path():
            kw["executable_path"] = browser_path()
        b = p.chromium.launch(**kw)
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for i, f in enumerate(files, 1):
            html = f.read_text()
            html = html.replace("<head>", "<head>" + links, 1) if "<head>" in html else links + html
            tmp = f.with_suffix(".render.html"); tmp.write_text(html)
            pg.goto(f"file://{tmp}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            pg.screenshot(path=str(out / f"{i:02d}.jpg"), type="jpeg", quality=92,
                          clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
            tmp.unlink()
            print(out / f"{i:02d}.jpg")
        b.close()


if __name__ == "__main__":
    main()
