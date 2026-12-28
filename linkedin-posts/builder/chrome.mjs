// One muted, throwaway headless Chrome driven over CDP with Node's own WebSocket. No npm install.
import { spawn } from 'node:child_process';
import { existsSync, mkdtempSync, readFileSync, readdirSync, rmSync } from 'node:fs';
import { homedir, tmpdir } from 'node:os';
import { join } from 'node:path';

// This machine cannot make the picture at all. Different from a picture that was refused.
export class NotBuilt extends Error {}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function findChrome() {
  const found = process.env.CHROME ? [process.env.CHROME] : [];
  if (!found.length) for (const base of [join(homedir(), 'Library/Caches/ms-playwright'), join(homedir(), '.cache/ms-playwright')]) {
    if (!existsSync(base)) continue;
    for (const d of readdirSync(base).filter((n) => n.startsWith('chromium_headless_shell')).sort().reverse()) {
      for (const sub of readdirSync(join(base, d))) {
        for (const bin of ['chrome-headless-shell', 'headless_shell']) found.push(join(base, d, sub, bin));
      }
    }
  }
  if (!process.env.CHROME) found.push('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome', '/usr/bin/chromium');
  const hit = found.find((p) => existsSync(p));
  if (!hit) throw new NotBuilt('no Chrome found (CHROME can name one)');
  return hit;
}

export async function openChrome() {
  const binary = findChrome();
  const profile = mkdtempSync(join(tmpdir(), 'post-builder-'));
  const proc = spawn(binary, ['--headless', '--mute-audio', '--hide-scrollbars', '--no-first-run',
    '--allow-file-access-from-files', '--remote-debugging-port=0', `--user-data-dir=${profile}`, 'about:blank'], { stdio: 'ignore' });
  const close = async () => {
    const gone = new Promise((r) => proc.once('exit', r));
    proc.kill('SIGKILL');
    await Promise.race([gone, sleep(2000)]);
    rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 100 });
  };
  try {
    let port;
    for (let i = 0; i < 150 && !port; i++) {
      await sleep(100);
      try { port = readFileSync(join(profile, 'DevToolsActivePort'), 'utf8').split('\n')[0]; } catch { /* starting */ }
    }
    if (!port) throw new Error('Chrome did not start');
    const tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((t) => t.type === 'page');
    const ws = new WebSocket(tab.webSocketDebuggerUrl);
    await new Promise((ok, no) => { ws.onopen = ok; ws.onerror = no; });
    let id = 0;
    const waiting = new Map();
    const events = new Map();
    ws.onmessage = (m) => {
      const d = JSON.parse(m.data);
      if (d.id) {
        const w = waiting.get(d.id); waiting.delete(d.id);
        if (d.error) w.no(new Error(d.error.message)); else w.ok(d.result);
      } else if (events.has(d.method)) { events.get(d.method)(); events.delete(d.method); }
    };
    const send = (method, params = {}) => new Promise((ok, no) => {
      waiting.set(++id, { ok, no }); ws.send(JSON.stringify({ id, method, params }));
    });
    await send('Page.enable');
    return {
      close,
      async load(url, width, height) {
        await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: false });
        const loaded = new Promise((r) => events.set('Page.loadEventFired', r));
        await send('Page.navigate', { url });
        await loaded;
      },
      async run(expression) {
        const r = await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true });
        if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text);
        return r.result.value;
      },
      async png(clip, scale = 1) {
        const r = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { ...clip, scale } });
        return Buffer.from(r.data, 'base64');
      },
      async pdf() {
        const r = await send('Page.printToPDF', { printBackground: true, preferCSSPageSize: true });
        return Buffer.from(r.data, 'base64');
      },
    };
  } catch (e) { await close(); throw e; }
}
