#!/usr/bin/env node
/**
 * render_chrome_24fps.mjs — Reusable Studio HTML5 + CSS3 + SVG -> 24fps MP4 Engine (V5.1 PRO)
 * Zero npm dependencies (uses Node v22 built-in fetch + WebSocket + /usr/bin/google-chrome CDP + FFmpeg)
 *
 * Usage:
 *   node render_chrome_24fps.mjs --html scene.html --audio sfx.wav --out video.mp4 --dur 49.6 --fps 24 --w 1080 --h 1920
 *
 * The HTML page must expose:
 *   window.renderFrame(tSeconds)  // updates DOM/SVG/CSS transforms deterministically for time t
 */
import { spawn } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, rmSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import os from 'node:os';
import path from 'node:path';

const args = process.argv.slice(2);
const getArg = (k, def) => {
  const i = args.indexOf(k);
  return i >= 0 && args[i + 1] ? args[i + 1] : def;
};

const htmlPath = getArg('--html', '');
const audioPath = getArg('--audio', '');
const outPath = getArg('--out', '');
const dur = parseFloat(getArg('--dur', '10'));
const fps = parseInt(getArg('--fps', '24'), 10);
const width = parseInt(getArg('--w', '1080'), 10);
const height = parseInt(getArg('--h', '1920'), 10);
const chromeBin = getArg('--chrome', '/usr/bin/google-chrome');

if (!htmlPath || !outPath || !existsSync(htmlPath)) {
  console.error('Usage: node render_chrome_24fps.mjs --html <file.html> --out <out.mp4> [--audio <sfx.wav>] [--dur 45] [--fps 24] [--w 1080] [--h 1920]');
  process.exit(1);
}

const userDataDir = mkdtempSync(path.join(os.tmpdir(), 'chrome-render-'));
const port = 9222 + Math.floor(Math.random() * 500);
const chrome = spawn(chromeBin, [
  '--headless=new',
  '--no-sandbox',
  '--disable-gpu',
  '--disable-dev-shm-usage',
  '--hide-scrollbars',
  `--user-data-dir=${userDataDir}`,
  `--remote-debugging-port=${port}`,
  `--window-size=${width},${height}`,
  'about:blank'
], { stdio: ['ignore', 'ignore', 'pipe'] });

let chromeExited = false;
let chromeErr = '';
chrome.stderr.on('data', d => { chromeErr += d.toString(); });
chrome.on('exit', () => { chromeExited = true; });

function cleanup() {
  try { chrome.kill('SIGKILL'); } catch {}
  try {
    if (existsSync(userDataDir)) {
      rmSync(userDataDir, { recursive: true, force: true });
    }
  } catch {}
}

process.on('SIGINT', () => { cleanup(); process.exit(130); });
process.on('SIGTERM', () => { cleanup(); process.exit(143); });

async function waitForCDP() {
  for (let i = 0; i < 60; i++) {
    if (chromeExited) {
      throw new Error(`Chrome exited prematurely before CDP was ready: ${chromeErr.slice(-400)}`);
    }
    try {
      const r = await fetch(`http://127.0.0.1:${port}/json/list`);
      if (r.ok) {
        const list = await r.json();
        const page = list.find(t => t.type === 'page');
        if (page && page.webSocketDebuggerUrl) return page.webSocketDebuggerUrl;
      }
    } catch {}
    await new Promise(r => setTimeout(r, 150));
  }
  throw new Error('Timed out waiting for Chrome DevTools Protocol');
}

class CDP {
  constructor(wsUrl) {
    this.ws = new WebSocket(wsUrl);
    this.id = 0;
    this.pending = new Map();
    this.ready = new Promise((res, rej) => {
      this.ws.addEventListener('open', res);
      this.ws.addEventListener('error', rej);
    });
    this.ws.addEventListener('message', (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && this.pending.has(msg.id)) {
        const { res, rej } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) rej(new Error(msg.error.message));
        else res(msg.result);
      }
    });
  }
  send(method, params = {}) {
    const id = ++this.id;
    return new Promise((res, rej) => {
      this.pending.set(id, { res, rej });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  close() { this.ws.close(); }
}

async function main() {
  try {
    const wsUrl = await waitForCDP();
    const cdp = new CDP(wsUrl);
    await cdp.ready;

    await cdp.send('Emulation.setDeviceMetricsOverride', {
      width, height, deviceScaleFactor: 1, mobile: false
    });
    await cdp.send('Page.enable');
    const url = pathToFileURL(htmlPath).href;
    await cdp.send('Page.navigate', { url });
    await new Promise(r => setTimeout(r, 500));
    const readyRes = await cdp.send('Runtime.evaluate', {
      expression: 'Promise.all([document.fonts ? document.fonts.ready : Promise.resolve(), window.__V10_READY || Promise.resolve()]).then(() => true)',
      awaitPromise: true,
    });
    if (readyRes?.exceptionDetails) {
      const ex = readyRes.exceptionDetails;
      throw new Error(`Page init/ready JS exception: ${ex.exception?.description || ex.text || JSON.stringify(ex)}`);
    }

    const ffArgs = [
      '-y', '-loglevel', 'error',
      '-f', 'image2pipe', '-vcodec', 'mjpeg', '-framerate', String(fps), '-i', '-',
    ];
    if (audioPath && existsSync(audioPath)) {
      ffArgs.push('-i', audioPath, '-c:a', 'aac', '-b:a', '192k', '-shortest');
    }
    mkdirSync(path.dirname(path.resolve(outPath)), { recursive: true });
    ffArgs.push(
      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
      '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
      '-movflags', '+faststart', outPath
    );
    const ff = spawn('ffmpeg', ffArgs, { stdio: ['pipe', 'ignore', 'pipe'] });
    let ffErr = '';
    ff.stderr.on('data', d => { ffErr += d.toString(); });

    const totalFrames = Math.round(dur * fps);
    for (let f = 0; f < totalFrames; f++) {
      const t = f / fps;
      const evalRes = await cdp.send('Runtime.evaluate', {
        expression: `window.renderFrame && window.renderFrame(${t.toFixed(4)})`,
      });
      if (evalRes?.exceptionDetails) {
        const ex = evalRes.exceptionDetails;
        ff.stdin.end();
        throw new Error(`JS exception in renderFrame(${t.toFixed(4)}) at frame ${f}/${totalFrames}: ${ex.exception?.description || ex.text || JSON.stringify(ex)}`);
      }
      const { data } = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 94 });
      const buf = Buffer.from(data, 'base64');
      if (!ff.stdin.write(buf)) {
        await new Promise(r => ff.stdin.once('drain', r));
      }
    }
    ff.stdin.end();
    const code = await new Promise(r => ff.on('close', r));
    try { cdp.close(); } catch {}
    cleanup();
    if (code !== 0) {
      throw new Error(`FFmpeg exited with code ${code}: ${ffErr.slice(-500)}`);
    }
    console.log(`[CHROME-24FPS] Rendered ${totalFrames} frames -> ${outPath}`);
  } catch (err) {
    cleanup();
    console.error(err);
    process.exit(1);
  }
}

main();
