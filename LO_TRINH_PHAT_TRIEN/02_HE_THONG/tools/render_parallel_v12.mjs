#!/usr/bin/env node
/**
 * render_parallel_v12.mjs — V12.1 Multi-Core Parallel Chrome CDP -> Rec.709 MP4 Studio Renderer (12-Core CPU)
 *
 * Upgrades in V12.1:
 *   1. OS-allocated collision-free CDP ports (100% safe when 4 Antigravity instances render in parallel!).
 *   2. Strictly awaits `document.readyState`, `document.fonts.ready`, `window.__V10_READY`, and verifies
 *      `typeof window.renderFrame === 'function'` BEFORE frame 0 (eliminates blank/half-loaded frames!).
 *   3. Broadcast Rec.709 color metadata (`bt709` primaries/trc/colorspace, TV range) so YouTube colors stay vivid.
 *   4. Fast `--img-format jpeg` (Q96, default — ~2x faster pipe) or `--img-format png` (lossless).
 *   5. Instant `--preview-frames 0,5,15,30` mode: dumps PNG frames at chosen seconds into `--out` dir in ~2s!
 *
 * Usage:
 *   node 02_HE_THONG/tools/render_parallel_v12.mjs --html scene.html --out out.mp4 --dur 58.2 --fps 30 --w 1080 --h 1920 --workers 6 [--audio mix.wav]
 *   node 02_HE_THONG/tools/render_parallel_v12.mjs --html scene.html --out /tmp/previews --preview-frames 0.5,5,15,30 --w 1080 --h 1920
 */
import { spawn } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import net from 'node:net';
import os from 'node:os';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2);
const getArg = (k, def) => {
  const i = args.indexOf(k);
  return i >= 0 && args[i + 1] ? args[i + 1] : def;
};

const htmlPath = getArg('--html', '');
const audioPath = getArg('--audio', '');
const outPath = getArg('--out', '');
const previewFramesArg = getArg('--preview-frames', '');
const dur = parseFloat(getArg('--dur', '10'));
const fps = parseInt(getArg('--fps', '30'), 10);
const width = parseInt(getArg('--w', '1080'), 10);
const height = parseInt(getArg('--h', '1920'), 10);
const crf = getArg('--crf', '18');
const imgFormat = getArg('--img-format', 'jpeg').toLowerCase() === 'png' ? 'png' : 'jpeg';
const cpuCount = os.cpus().length;
const defaultWorkers = Math.max(1, Math.min(6, Math.floor(cpuCount / 2)));
const reqWorkers = parseInt(getArg('--workers', String(defaultWorkers)), 10);
const chromeBin = getArg('--chrome', '/usr/bin/google-chrome');

if (!htmlPath || !outPath || !existsSync(htmlPath)) {
  console.error('Usage: node render_parallel_v12.mjs --html <scene.html> --out <out.mp4|preview_dir> --dur <sec> [--fps 30] [--w 1080] [--h 1920] [--workers 6] [--img-format jpeg|png] [--audio mix.wav] [--preview-frames 0,5,15]');
  process.exit(1);
}

const totalFrames = Math.max(1, Math.round(dur * fps));
const workers = Math.max(1, Math.min(reqWorkers, totalFrames >= 24 ? reqWorkers : 1));
const tmpRoot = mkdtempSync(path.join(os.tmpdir(), 'render-v12-par-'));
const activeChildren = new Set();

function cleanupAll() {
  for (const ch of activeChildren) {
    try { ch.kill('SIGKILL'); } catch {}
  }
  try {
    if (existsSync(tmpRoot)) rmSync(tmpRoot, { recursive: true, force: true });
  } catch {}
}

process.on('SIGINT', () => { cleanupAll(); process.exit(130); });
process.on('SIGTERM', () => { cleanupAll(); process.exit(143); });

function getFreePort() {
  return new Promise((resolve, reject) => {
    const srv = net.createServer();
    srv.unref();
    srv.on('error', reject);
    srv.listen(0, '127.0.0.1', () => {
      const { port } = srv.address();
      srv.close(() => resolve(port));
    });
  });
}

class CDP {
  constructor(wsUrl) {
    this.ws = new WebSocket(wsUrl);
    this.id = 0;
    this.pending = new Map();
    this.ready = new Promise((resolve, reject) => {
      this.ws.addEventListener('open', resolve);
      this.ws.addEventListener('error', reject);
    });
    this.ws.addEventListener('message', (ev) => {
      const msg = JSON.parse(ev.data.toString());
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(msg.error.message || JSON.stringify(msg.error)));
        else resolve(msg.result);
      }
    });
    this.ws.addEventListener('close', () => {
      for (const [, { reject }] of this.pending) {
        reject(new Error('CDP WebSocket closed unexpectedly'));
      }
      this.pending.clear();
    });
  }
  async send(method, params = {}) {
    await this.ready;
    const id = ++this.id;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  close() {
    try { this.ws.close(); } catch {}
  }
}

async function waitForCDP(port, chromeProc) {
  for (let i = 0; i < 90; i++) {
    if (chromeProc.exitCode !== null) {
      throw new Error(`Chrome worker on port ${port} exited early (code=${chromeProc.exitCode})`);
    }
    try {
      const r = await fetch(`http://127.0.0.1:${port}/json/list`);
      if (r.ok) {
        const list = await r.json();
        const page = list.find(t => t.type === 'page');
        if (page && page.webSocketDebuggerUrl) return page.webSocketDebuggerUrl;
      }
    } catch {}
    await new Promise(r => setTimeout(r, 120));
  }
  throw new Error(`Timed out waiting for Chrome CDP on port ${port}`);
}

async function initScenePage(cdp) {
  await cdp.send('Page.enable');
  await cdp.send('Emulation.setDeviceMetricsOverride', {
    width, height, deviceScaleFactor: 1, mobile: false,
  });
  await cdp.send('Page.navigate', { url: pathToFileURL(path.resolve(htmlPath)).href });

  let ready = false;
  for (let i = 0; i < 150; i++) {
    const chk = await cdp.send('Runtime.evaluate', {
      expression: 'document.readyState === "complete" && typeof window.renderFrame === "function"',
      returnByValue: true,
    });
    if (chk?.exceptionDetails) {
      throw new Error(`Page init JS exception: ${chk.exceptionDetails.exception?.description || chk.exceptionDetails.text}`);
    }
    if (chk?.result?.value === true) {
      ready = true;
      break;
    }
    await new Promise(r => setTimeout(r, 80));
  }
  if (!ready) {
    throw new Error(`Timed out waiting for document.readyState==='complete' && window.renderFrame on ${htmlPath}`);
  }

  // Strictly wait for fonts, all <img> elements, AND optional async window.__V10_READY promise!
  const assetReady = await cdp.send('Runtime.evaluate', {
    expression: `Promise.all([
      document.fonts ? document.fonts.ready : Promise.resolve(),
      window.__V10_READY ? Promise.resolve(window.__V10_READY) : Promise.resolve(),
      ...Array.from(document.images || []).map(img => img.complete ? Promise.resolve() : new Promise(res => { img.onload = res; img.onerror = res; }))
    ]).then(() => true)`,
    awaitPromise: true,
    returnByValue: true,
  });
  if (assetReady?.exceptionDetails) {
    throw new Error(`Asset/font preload exception: ${assetReady.exceptionDetails.exception?.description || assetReady.exceptionDetails.text}`);
  }
}

async function renderPreviewFrames(timesSec, outDir) {
  mkdirSync(outDir, { recursive: true });
  const userDataDir = path.join(tmpRoot, 'profile_preview');
  const port = await getFreePort();
  const chrome = spawn(chromeBin, [
    '--headless=new', '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage',
    '--hide-scrollbars', `--user-data-dir=${userDataDir}`, `--remote-debugging-port=${port}`,
    `--window-size=${width},${height}`, 'about:blank',
  ], { stdio: ['ignore', 'ignore', 'ignore'] });
  activeChildren.add(chrome);

  try {
    const wsUrl = await waitForCDP(port, chrome);
    const cdp = new CDP(wsUrl);
    await initScenePage(cdp);
    const written = [];
    for (let i = 0; i < timesSec.length; i++) {
      const tSec = timesSec[i];
      const ev = await cdp.send('Runtime.evaluate', {
        expression: `Promise.resolve(window.renderFrame(${tSec.toFixed(6)})).then(() => new Promise(r => requestAnimationFrame(() => r(true))))`,
        awaitPromise: true,
        returnByValue: true,
      });
      if (ev?.exceptionDetails) {
        throw new Error(`JS error at preview t=${tSec.toFixed(3)}s: ${ev.exceptionDetails.exception?.description || ev.exceptionDetails.text}`);
      }
      const shot = await cdp.send('Page.captureScreenshot', { format: 'png' });
      const fp = path.join(outDir, `preview_${String(i + 1).padStart(2, '0')}_${tSec.toFixed(2).replace('.', 'p')}s.png`);
      writeFileSync(fp, Buffer.from(shot.data, 'base64'));
      written.push(fp);
    }
    cdp.close();
    return written;
  } finally {
    try { chrome.kill('SIGKILL'); } catch {}
    activeChildren.delete(chrome);
  }
}

async function renderChunk(workerIdx, startFrame, endFrame, chunkMp4) {
  const userDataDir = path.join(tmpRoot, `profile_${workerIdx}`);
  const port = await getFreePort();
  const chrome = spawn(chromeBin, [
    '--headless=new',
    '--no-sandbox',
    '--disable-gpu',
    '--disable-dev-shm-usage',
    '--allow-file-access-from-files',
    '--hide-scrollbars',
    `--user-data-dir=${userDataDir}`,
    `--remote-debugging-port=${port}`,
    `--window-size=${width},${height}`,
    'about:blank',
  ], { stdio: ['ignore', 'ignore', 'ignore'] });
  activeChildren.add(chrome);

    // V12.3 Zero-Jitter: Encode each worker chunk as intra-only (-g 1 -bf 0) to guarantee
    // ZERO B-frame PTS/DTS stutter or dropped frames at chunk boundaries!
    const inCodec = imgFormat === 'png' ? 'png' : 'mjpeg';
    const ff = spawn('ffmpeg', [
      '-y', '-hide_banner', '-loglevel', 'error',
      '-f', 'image2pipe', '-vcodec', inCodec, '-framerate', String(fps), '-i', '-',
      '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '10', '-g', '1', '-bf', '0',
      '-pix_fmt', 'yuv420p',
      '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
      '-r', String(fps),
      chunkMp4,
    ], { stdio: ['pipe', 'ignore', 'pipe'] });
  activeChildren.add(ff);

  let ffErr = '';
  ff.stderr.on('data', d => { ffErr += d.toString(); });
  const ffDone = new Promise((resolve, reject) => {
    ff.on('exit', code => code === 0 ? resolve() : reject(new Error(`Worker ${workerIdx} ffmpeg exit ${code}: ${ffErr}`)));
  });

  try {
    const wsUrl = await waitForCDP(port, chrome);
    const cdp = new CDP(wsUrl);
    await initScenePage(cdp);

    // V12.3 Zero-Jitter Synchronous Frame Capture:
    // If scene has a full-size <canvas>, read pixel buffer synchronously via canvas.toDataURL()
    // in the exact same JS turn as renderFrame(tSec) -> 0 stale frames, 0 frozen duplicates!
    const hasMainCanvas = await cdp.send('Runtime.evaluate', {
      expression: `(() => {
        const c = document.querySelector('canvas');
        return Boolean(c && c.width === ${width} && c.height === ${height});
      })()`,
      returnByValue: true,
    });
    const useSyncCanvas = Boolean(hasMainCanvas?.result?.value);
    const mime = imgFormat === 'png' ? 'image/png' : 'image/jpeg';
    const dataPrefixRe = /^data:image\/[a-z]+;base64,/;
    const shotParams = imgFormat === 'png' ? { format: 'png' } : { format: 'jpeg', quality: 96 };

    for (let f = startFrame; f < endFrame; f++) {
      const tSec = f / fps;
      let buf;
      if (useSyncCanvas) {
        const ev = await cdp.send('Runtime.evaluate', {
          expression: `Promise.resolve(window.renderFrame(${tSec.toFixed(6)})).then(() => {
            const c = document.querySelector('canvas');
            return c.toDataURL('${mime}', 0.96);
          })`,
          awaitPromise: true,
          returnByValue: true,
        });
        if (ev?.exceptionDetails) {
          throw new Error(`JS error at frame ${f} (t=${tSec.toFixed(3)}s): ${ev.exceptionDetails.exception?.description || ev.exceptionDetails.text}`);
        }
        buf = Buffer.from(String(ev.result.value || '').replace(dataPrefixRe, ''), 'base64');
      } else {
        const ev = await cdp.send('Runtime.evaluate', {
          expression: `new Promise(res => { window.renderFrame(${tSec.toFixed(6)}); requestAnimationFrame(() => requestAnimationFrame(() => res(true))); })`,
          awaitPromise: true,
          returnByValue: true,
        });
        if (ev?.exceptionDetails) {
          throw new Error(`JS error at frame ${f} (t=${tSec.toFixed(3)}s): ${ev.exceptionDetails.exception?.description || ev.exceptionDetails.text}`);
        }
        const shot = await cdp.send('Page.captureScreenshot', shotParams);
        buf = Buffer.from(shot.data, 'base64');
      }
      if (!ff.stdin.write(buf)) {
        await new Promise(r => ff.stdin.once('drain', r));
      }
    }

    ff.stdin.end();
    await ffDone;
    cdp.close();
  } finally {
    try { chrome.kill('SIGKILL'); } catch {}
    activeChildren.delete(chrome);
    activeChildren.delete(ff);
  }
}

async function concatChunks(chunkFiles) {
  mkdirSync(path.dirname(path.resolve(outPath)), { recursive: true });
  const listPath = path.join(tmpRoot, 'concat.txt');
  writeFileSync(listPath, chunkFiles.map(f => `file '${f.replace(/'/g, "'\\''")}'`).join('\n') + '\n', 'utf-8');

  // V12.3 Zero-Jitter: Final clean Rec.709 encode from intra-only chunks (0 chunk-boundary stutter!)
  const ffArgs = [
    '-y', '-hide_banner', '-loglevel', 'error',
    '-f', 'concat', '-safe', '0', '-i', listPath,
  ];
  if (audioPath && existsSync(audioPath)) {
    ffArgs.push('-i', audioPath);
  }
  ffArgs.push(
    '-c:v', 'libx264', '-profile:v', 'high', '-level', '4.0',
    '-preset', 'medium', '-crf', crf,
    '-maxrate', '5000k', '-bufsize', '10000k',
    '-g', String(fps * 2), '-keyint_min', String(fps), '-bf', '2',
    '-r', String(fps),
    '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
  );
  if (audioPath && existsSync(audioPath)) {
    ffArgs.push('-c:a', 'aac', '-b:a', '192k', '-shortest');
  }
  ffArgs.push('-movflags', '+faststart', outPath);

  await new Promise((resolve, reject) => {
    const p = spawn('ffmpeg', ffArgs, { stdio: ['ignore', 'ignore', 'pipe'] });
    let err = '';
    p.stderr.on('data', d => { err += d.toString(); });
    p.on('exit', code => code === 0 ? resolve() : reject(new Error(`Concat ffmpeg exit ${code}: ${err}`)));
  });
}

(async () => {
  const t0 = Date.now();
  try {
    if (previewFramesArg) {
      const times = previewFramesArg.split(',').map(s => parseFloat(s.trim())).filter(v => !Number.isNaN(v) && v >= 0);
      if (!times.length) throw new Error('Invalid --preview-frames list');
      const files = await renderPreviewFrames(times, outPath);
      const sec = ((Date.now() - t0) / 1000).toFixed(2);
      console.log(`[RENDER V12 PREVIEW OK] ${files.length} PNG frame(s) -> ${outPath} in ${sec}s`);
      return;
    }

    const framesPerWorker = Math.ceil(totalFrames / workers);
    const jobs = [];
    const chunkFiles = [];

    for (let wi = 0; wi < workers; wi++) {
      const sf = wi * framesPerWorker;
      const ef = Math.min(totalFrames, sf + framesPerWorker);
      if (sf >= ef) break;
      const chunkMp4 = path.join(tmpRoot, `chunk_${String(wi).padStart(2, '0')}.mp4`);
      chunkFiles.push(chunkMp4);
      jobs.push(renderChunk(wi, sf, ef, chunkMp4));
    }

    console.log(`[RENDER V12.1 PARALLEL] ${totalFrames} frames (${dur}s @ ${fps}fps, ${width}x${height}, ${imgFormat.toUpperCase()}, Rec.709) across ${jobs.length} Chrome workers (CPU=${cpuCount})...`);
    await Promise.all(jobs);
    await concatChunks(chunkFiles);
    const sec = ((Date.now() - t0) / 1000).toFixed(2);
    console.log(`[RENDER V12.1 OK] ${outPath} | ${totalFrames} frames @ ${fps}fps in ${sec}s (${(totalFrames / parseFloat(sec)).toFixed(1)} fps effective)`);
  } catch (err) {
    console.error('[RENDER V12.1 FAIL]', err.message || err);
    process.exitCode = 1;
  } finally {
    cleanupAll();
  }
})();
