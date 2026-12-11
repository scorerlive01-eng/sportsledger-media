import sys, pathlib, subprocess, os
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "kit"))
import render
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).parent
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
only = [int(x) for x in sys.argv[2:]] if len(sys.argv) > 2 and sys.argv[2] != "frames" else None
frames_mode = len(sys.argv) > 2 and sys.argv[2] == "frames"
html = (HERE / "reel.html").read_text().replace("<head>", "<head>" + render.ensure_fonts(), 1)
tmp = HERE / "reel.render.html"; tmp.write_text(html)
FPS = 30
with sync_playwright() as p:
    kw = {"args": ["--allow-file-access-from-files"]}
    if render.browser_path(): kw["executable_path"] = render.browser_path()
    b = p.chromium.launch(**kw); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready")
    durs = pg.evaluate("DUR")
    if frames_mode:
        for i, d in enumerate(durs):
            pg.evaluate(f"draw({i},{d-0.3})"); pg.screenshot(path=str(OUT / f"frame{i}.jpg"), type="jpeg", quality=85, clip={"x":0,"y":0,"width":1080,"height":1920})
    else:
        for i, d in enumerate(durs):
            if only and i not in only: continue
            part = OUT / f"s{i}.part.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), str(part)], stdin=subprocess.PIPE)
            for f in range(int(round(d * FPS))):
                pg.evaluate(f"draw({i},{f / FPS})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=92, clip={"x":0,"y":0,"width":1080,"height":1920}))
            ff.stdin.close()
            if ff.wait() == 0: os.replace(part, OUT / f"s{i}.mp4")
            print("scene", i, "done", flush=True)
    b.close()
tmp.unlink()
