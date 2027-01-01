// render.js <story_dir> stills            -> out/sheet.jpg (middle of every shot)
// render.js <story_dir> frame <sec>       -> out/frame.jpg
// render.js <story_dir> video             -> out/picture.mp4 (FPS=30, WORKERS=3; ONLY=2 redraws just part 2, same WORKERS as before)
const http = require('http'), fs = require('fs'), path = require('path'), { spawn, execFileSync } = require('child_process'); const { chromium } = require('playwright');
const S = path.resolve(process.argv[2]), mode = process.argv[3], O = S + '/out', FPS = +(process.env.FPS || 30), N = +(process.env.WORKERS || 3);
const roots = { nm: process.env.HOME + '/.cache/in-this-town-phone/node_modules', lib: path.resolve(__dirname, '../lib'), story: S };
const types = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const [, k, ...p] = decodeURIComponent(q.url.split('?')[0]).split('/'); const f = path.resolve(roots[k] || '/nope', p.join('/')); if (!roots[k] || !f.startsWith(roots[k]) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
(async () => {
  await new Promise(r => srv.listen(0, '127.0.0.1', r)); const url = `http://127.0.0.1:${srv.address().port}/lib/index.html`;
  const open = async () => { const b = await chromium.launch(); const p = await b.newPage(); p.on('pageerror', e => { console.error('PAGE', e.message); process.exit(1); }); p.on('console', m => m.type() === 'error' && console.error(m.text())); await p.goto(url); await p.waitForFunction('window.ready', null, { timeout: 120000 }); return { b, p }; };
  const shot = (p, t) => p.evaluate(t => window.frame(t), t).then(x => Buffer.from(x, 'base64')); const first = await open(); const info = await first.p.evaluate('window.info');
  if (mode === 'frame') { fs.writeFileSync(O + '/frame.jpg', await shot(first.p, +process.argv[4])); }
  else if (mode === 'stills') {
    fs.rmSync(O + '/st', { recursive: true, force: true }); fs.mkdirSync(O + '/st'); const c = [...info.cuts, info.end]; const t0 = Date.now();
    for (let i = 0; i + 1 < c.length; i++) fs.writeFileSync(`${O}/st/${String(i).padStart(3, '0')}.jpg`, await shot(first.p, (c[i] + c[i + 1]) / 2));
    const n = c.length - 1; execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-i', O + '/st/%03d.jpg', '-vf', `scale=270:480,tile=9x${Math.ceil(n / 9)}`, '-frames:v', '1', O + '/sheet.jpg']); console.log(`${n} shots, ${((Date.now() - t0) / n / 1000).toFixed(2)}s per picture`);
  } else {
    const total = Math.round(info.end * FPS), t0 = Date.now(); let done = 0;
    const only = process.env.ONLY ? process.env.ONLY.split(',').map(Number) : [...Array(N).keys()]; const pages = [first]; while (pages.length < only.length) pages.push(await open());
    await Promise.all(pages.map(async ({ p }, i) => { const w = only[i];
      const a = Math.floor(total * w / N), b = Math.floor(total * (w + 1) / N); const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', FPS, '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', `${O}/part${w}.mp4`], { stdio: ['pipe', 'inherit', 'inherit'] });
      const end = new Promise((res, rej) => ff.on('close', c => c ? rej(new Error('ffmpeg ' + c)) : res()));
      for (let f = a; f < b; f++) { if (!ff.stdin.write(await shot(p, f / FPS))) await new Promise(r => ff.stdin.once('drain', r)); if (++done % 100 === 0) console.log(`${done}/${total} ${((Date.now() - t0) / 1000).toFixed(0)}s`); }
      ff.stdin.end(); await end;
    }));
    fs.writeFileSync(O + '/parts.txt', [...Array(N).keys()].map(w => `file part${w}.mp4`).join('\n')); execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'concat', '-i', O + '/parts.txt', '-c', 'copy', O + '/picture.mp4']); console.log(`${total} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    for (const x of pages.slice(1)) await x.b.close();
  }
  fs.writeFileSync(O + '/cuts.json', JSON.stringify(info)); await first.b.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
