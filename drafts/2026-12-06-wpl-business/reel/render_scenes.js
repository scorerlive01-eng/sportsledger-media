// Renders scenes.html to one MP4 per scene, then joins them. Run from the folder holding
// scenes.html, fonts/, src/ (v1.mp4, v5.mp4, s2.png, s3.png, s4.png, s6.png).
// Usage: node render_scenes.js out_dir [preview]
const { chromium } = require('playwright');
const { execFileSync, spawn } = require('child_process');
const fs = require('fs'), path = require('path');
const OUT = path.resolve(process.argv[2] || 'out'), PREVIEW = process.argv[3] === 'preview', FPS = 30;
fs.mkdirSync(OUT, { recursive: true });
(async () => {
  // video backgrounds -> 30 fps 1080x1920 JPEG frames
  for (const v of ['v1', 'v5']) {
    const dir = path.resolve('frames', v);
    if (!fs.existsSync(dir)) {
      fs.mkdirSync(dir, { recursive: true });
      execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', `src/${v}.mp4`, '-vf',
        'fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920', '-q:v', '3', `${dir}/%04d.jpg`]);
    }
  }
  for (const s of ['s2', 's3', 's4', 's6']) if (!fs.existsSync(`${s}.png`)) fs.copyFileSync(`src/${s}.png`, `${s}.png`);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('file://' + path.resolve('scenes.html'));
  await pg.evaluate(() => document.fonts.ready);
  const durs = await pg.evaluate(() => DUR), bgs = await pg.evaluate(() => BG);
  const shot = async (i, t) => {
    const fr = bgs[i].video ? 'file://' + path.resolve('frames', bgs[i].video, String(Math.min(150, Math.floor(t * FPS) + 1)).padStart(4, '0') + '.jpg') : null;
    await pg.evaluate(([i, t, fr]) => draw(i, t, fr), [i, t, fr]);
    await pg.evaluate(() => Promise.all([...document.images].map(im => im.complete ? 1 : new Promise(r => { im.onload = r; im.onerror = r; }))));
    return pg.screenshot({ type: 'jpeg', quality: 92 });
  };
  if (PREVIEW) {
    for (let i = 0; i < durs.length; i++) fs.writeFileSync(path.join(OUT, `p${i}.jpg`), await shot(i, durs[i] - 0.4));
  } else {
    for (let i = 0; i < durs.length; i++) {
      const part = path.join(OUT, `s${i}.part.mp4`);
      const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
        '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', String(FPS), part]);
      const n = Math.round(durs[i] * FPS);
      for (let f = 0; f < n; f++) { const buf = await shot(i, f / FPS); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
      ff.stdin.end();
      const code = await new Promise(r => ff.on('close', r));
      if (code === 0) fs.renameSync(part, path.join(OUT, `s${i}.mp4`));
      console.log('scene', i, code === 0 ? 'done' : 'FAILED');
    }
    fs.writeFileSync(path.join(OUT, 'list.txt'), durs.map((_, i) => `file 's${i}.mp4'`).join('\n') + '\n');
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(OUT, 'list.txt'), '-c', 'copy', path.join(OUT, 'reel.mp4')]);
    console.log('reel done');
  }
  await b.close();
})();
