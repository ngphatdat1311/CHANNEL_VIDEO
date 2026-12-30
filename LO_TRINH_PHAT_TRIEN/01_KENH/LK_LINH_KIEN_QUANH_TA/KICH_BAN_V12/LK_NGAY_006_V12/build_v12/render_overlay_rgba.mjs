import { spawn } from 'node:child_process';
import { existsSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import net from 'node:net';
import os from 'node:os';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2);
const getArg = (k, def) => { const i = args.indexOf(k); return i >= 0 && args[i + 1] ? args[i + 1] : def; };
const htmlPath = getArg('--html', '');
const outPath = getArg('--out', '');
const dur = parseFloat(getArg('--dur', '57.906'));
const fps = parseInt(getArg('--fps', '30'), 10);
const width = parseInt(getArg('--w', '1080'), 10);
const height = parseInt(getArg('--h', '1920'), 10);
const workers = parseInt(getArg('--workers', '6'), 10);
const totalFrames = Math.max(1, Math.round(dur * fps));
const tmpRoot = mkdtempSync(path.join(os.tmpdir(), 'ov-rgba-'));

function getFreePort() {
  return new Promise((resolve, reject) => {
    const srv = net.createServer();
    srv.unref();
    srv.on('error', reject);
    srv.listen(0, '127.0.0.1', () => { const p = srv.address().port; srv.close(() => resolve(p)); });
  });
}

class CDP {
  constructor(wsUrl) {
    this.ws = new WebSocket(wsUrl);
    this.id = 0;
    this.pending = new Map();
    this.ready = new Promise((res, rej) => { this.ws.onopen = res; this.ws.onerror = rej; });
    this.ws.onmessage = (ev) => {
      const m = JSON.parse(ev.data);
      if (m.id && this.pending.has(m.id)) {
        const { res, rej } = this.pending.get(m.id);
        this.pending.delete(m.id);
        if (m.error) rej(new Error(m.error.message));
        else res(m.result);
      }
    };
  }
  async send(method, params = {}) {
    await this.ready;
    const id = ++this.id;
    return new Promise((res, rej) => {
      this.pending.set(id, { res, rej });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  close() { try { this.ws.close(); } catch {} }
}

async function waitForCDP(port) {
  for (let i = 0; i < 80; i++) {
    try {
      const r = await fetch(`http://127.0.0.1:${port}/json/list`);
      const list = await r.json();
      const page = list.find(x => x.type === 'page' && x.webSocketDebuggerUrl);
      if (page) return page.webSocketDebuggerUrl;
    } catch {}
    await new Promise(r => setTimeout(r, 150));
  }
  throw new Error('CDP timeout');
}

async function renderChunk(idx, startF, endF) {
  const port = await getFreePort();
  const profileDir = path.join(tmpRoot, `prof_${idx}`);
  const chunkMov = path.join(tmpRoot, `chunk_${String(idx).padStart(2, '0')}.mov`);
  const chrome = spawn('/usr/bin/google-chrome', [
    '--headless=new', '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage',
    `--remote-debugging-port=${port}`, `--user-data-dir=${profileDir}`,
    `--window-size=${width},${height}`, 'about:blank'
  ], { stdio: 'ignore' });

  try {
    const wsUrl = await waitForCDP(port);
    const cdp = new CDP(wsUrl);
    await cdp.send('Page.enable');
    await cdp.send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: false });
    await cdp.send('Page.navigate', { url: pathToFileURL(path.resolve(htmlPath)).href });
    for (let i = 0; i < 100; i++) {
      const r = await cdp.send('Runtime.evaluate', { expression: `document.readyState === 'complete' && window.__V10_READY === true`, returnByValue: true });
      if (r?.result?.value === true) break;
      await new Promise(res => setTimeout(res, 100));
    }
    await cdp.send('Runtime.evaluate', { expression: `document.fonts ? document.fonts.ready : true`, awaitPromise: true });

    const ff = spawn('ffmpeg', [
      '-y', '-f', 'image2pipe', '-vcodec', 'png', '-r', String(fps), '-i', '-',
      '-c:v', 'qtrle', '-pix_fmt', 'argb', chunkMov
    ], { stdio: ['pipe', 'ignore', 'ignore'] });

    for (let f = startF; f < endF; f++) {
      const tSec = f / fps;
      const ev = await cdp.send('Runtime.evaluate', {
        expression: `(() => { window.renderFrame(${tSec.toFixed(6)}); return document.querySelector('canvas').toDataURL('image/png'); })()`,
        returnByValue: true,
      });
      const b64 = String(ev.result.value).split(',')[1];
      const buf = Buffer.from(b64, 'base64');
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end();
    await new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error(`ffmpeg ${c}`))));
    cdp.close();
  } finally {
    try { chrome.kill('SIGKILL'); } catch {}
  }
  return chunkMov;
}

(async () => {
  const t0 = Date.now();
  const per = Math.ceil(totalFrames / workers);
  const jobs = [];
  for (let i = 0; i < workers; i++) {
    const s = i * per, e = Math.min(totalFrames, (i + 1) * per);
    if (s < e) jobs.push(renderChunk(i, s, e));
  }
  const chunks = await Promise.all(jobs);
  const listFile = path.join(tmpRoot, 'list.txt');
  writeFileSync(listFile, chunks.map(c => `file '${c}'`).join('\n'));
  const ff = spawn('ffmpeg', ['-y', '-f', 'concat', '-safe', '0', '-i', listFile, '-c', 'copy', outPath], { stdio: 'inherit' });
  await new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error(`concat ${c}`))));
  rmSync(tmpRoot, { recursive: true, force: true });
  console.log(`[OVERLAY RGBA OK] ${totalFrames} frames -> ${outPath} in ${((Date.now() - t0)/1000).toFixed(1)}s`);
})();
