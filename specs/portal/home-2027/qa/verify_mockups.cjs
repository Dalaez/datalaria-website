// specs/portal/home-2027/qa/verify_mockups.cjs
// Gate E2E headless (Microsoft Edge + CDP, 0 dependencias) para los prototipos Home 2027.
// Uso: node specs/portal/home-2027/qa/verify_mockups.cjs [outDir] [--full]
// Comprueba por mockup y viewport (1440x900, 390x844):
//   - 0 errores de consola / excepciones JS
//   - 0 respuestas HTTP >= 400 / recursos locales fallidos
//   - 0 desbordamiento horizontal (scrollWidth <= clientWidth)
// y guarda capturas PNG. Exit code 0 solo si todo está en verde.
const fs = require('fs');
const path = require('path');
const os = require('os');
const { spawn } = require('child_process');

const MOCK_DIR = path.resolve(__dirname, '..', 'mockups');
const OUT = path.resolve(process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : path.join(os.tmpdir(), 'dl_home2027_qa'));
const FULL = process.argv.includes('--full');
const PAGES = [
  { spec: 'index.html', name: 'index' },
  { spec: 'a-neural-core.html', name: 'a-neural-core' },
  { spec: 'b-executive-bento.html', name: 'b-executive-bento' },
  { spec: 'c-orbit-navigator.html', name: 'c-orbit-navigator' },
  { spec: 'd-executive-bento-v2.html?lang=en&theme=dark&strict=1', name: 'd-en-dark', strict: true },
  { spec: 'd-executive-bento-v2.html?lang=es&theme=light&strict=1', name: 'd-es-light', strict: true },
  { spec: 'd-executive-bento-v2.html?sim=2026-11-26&lang=en&theme=dark&strict=1', name: 'd-sim-nov26', strict: true },
  { spec: 'e-executive-minimal.html?lang=en&theme=dark&strict=1', name: 'e-en-dark', strict: true },
  { spec: 'e-executive-minimal.html?lang=es&theme=light&strict=1', name: 'e-es-light', strict: true },
  { spec: 'e-executive-minimal.html?sim=2026-11-26&lang=en&theme=dark&strict=1', name: 'e-sim-nov26', strict: true }
].filter(p => fs.existsSync(path.join(MOCK_DIR, p.spec.split('?')[0])));
const VIEWPORTS = [{ w: 1440, h: 900, mobile: false }, { w: 390, h: 844, mobile: true }];
const EDGE = ['C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe', 'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe'].find(p => fs.existsSync(p));
const sleep = ms => new Promise(r => setTimeout(r, ms));

class Cdp {
  constructor(url) { this.ws = new WebSocket(url); this.id = 0; this.cb = new Map(); this.listeners = []; this.ready = new Promise(r => this.ws.addEventListener('open', r)); this.ws.addEventListener('message', ev => { const m = JSON.parse(ev.data); if (m.id && this.cb.has(m.id)) { this.cb.get(m.id)(m); this.cb.delete(m.id); } else if (m.method) { this.listeners.forEach(l => l(m)); } }); }
  send(method, params = {}) { const id = ++this.id; this.ws.send(JSON.stringify({ id, method, params })); return new Promise((res, rej) => this.cb.set(id, m => m.error ? rej(new Error(m.error.message)) : res(m.result))); }
  on(fn) { this.listeners.push(fn); }
}

(async () => {
  if (!EDGE) { console.error('Edge no encontrado'); process.exit(2); }
  fs.mkdirSync(OUT, { recursive: true });
  const port = 9300 + Math.floor(Math.random() * 400);
  const udd = fs.mkdtempSync(path.join(os.tmpdir(), 'dl-edge-'));
  const proc = spawn(EDGE, [`--remote-debugging-port=${port}`, `--user-data-dir=${udd}`, '--headless=new', '--no-first-run', '--no-default-browser-check', '--hide-scrollbars', '--allow-file-access-from-files', 'about:blank'], { stdio: 'ignore' });
  let target;
  for (let i = 0; i < 60 && !target; i++) { await sleep(250); try { const list = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); target = list.find(t => t.type === 'page'); } catch { /* arrancando */ } }
  if (!target) { console.error('No se pudo conectar con Edge CDP'); proc.kill(); process.exit(2); }
  const cdp = new Cdp(target.webSocketDebuggerUrl); await cdp.ready;
  await Promise.all([cdp.send('Page.enable'), cdp.send('Runtime.enable'), cdp.send('Log.enable'), cdp.send('Network.enable')]);
  let issues = [];
  let strictMode = false;
  cdp.on(m => {
    if (m.method === 'Runtime.exceptionThrown') issues.push('JS exception: ' + (m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text));
    if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') issues.push('console.error: ' + m.params.args.map(a => a.value || a.description).join(' '));
    if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error' && !/fonts\.(googleapis|gstatic)/.test(m.params.entry.url || '')) issues.push('log: ' + m.params.entry.text + ' ' + (m.params.entry.url || ''));
    if (m.method === 'Network.requestWillBeSent' && strictMode && /^https?:\/\//i.test(m.params.request.url || '')) issues.push(`strict external request: ${m.params.request.url}`);
    if (m.method === 'Network.responseReceived' && m.params.response.status >= 400) issues.push(`HTTP ${m.params.response.status}: ${m.params.response.url}`);
    if (m.method === 'Network.loadingFailed' && !m.params.canceled && !/fonts\./.test(m.params.errorText)) issues.push('loadingFailed: ' + m.params.errorText + ' (' + m.params.type + ')');
  });
  const rows = []; let fail = 0;
  for (const vp of VIEWPORTS) {
    await cdp.send('Emulation.setDeviceMetricsOverride', { width: vp.w, height: vp.h, deviceScaleFactor: 1, mobile: vp.mobile });
    for (const page of PAGES) {
      issues = [];
      strictMode = !!page.strict;
      const [filePart, qsPart] = page.spec.split('?');
      const url = 'file:///' + path.join(MOCK_DIR, filePart).replace(/\\/g, '/') + (qsPart ? `?${qsPart}` : '');
      await cdp.send('Page.navigate', { url });
      await sleep(3500);
      if (FULL) {
        await cdp.send('Runtime.evaluate', { expression: 'Promise.all([...document.images].map(i => i.decode().catch(() => {})))', awaitPromise: true });
      }
      const { result } = await cdp.send('Runtime.evaluate', { expression: 'JSON.stringify({sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, h: document.documentElement.scrollHeight, title: document.title, broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute("src")), qa: typeof window.__QA__ === "function" ? window.__QA__() : []})', returnByValue: true });
      const dims = JSON.parse(result.value);
      if (dims.sw > dims.cw) issues.push(`overflow-x: scrollWidth ${dims.sw} > clientWidth ${dims.cw}`);
      if (dims.broken.length) issues.push(`broken images: ${dims.broken.join(', ')}`);
      if (Array.isArray(dims.qa) && dims.qa.length) dims.qa.forEach(q => issues.push(`__QA__: ${q}`));
      const shotOpts = { format: 'png' };
      if (FULL) { shotOpts.captureBeyondViewport = true; shotOpts.clip = { x: 0, y: 0, width: vp.w, height: Math.min(dims.h, 9000), scale: vp.mobile ? 1 : 0.6 }; }
      const shot = await cdp.send('Page.captureScreenshot', shotOpts);
      const file = path.join(OUT, `${page.name}-${vp.w}${FULL ? '-full' : ''}.png`);
      fs.writeFileSync(file, Buffer.from(shot.data, 'base64'));
      const ok = issues.length === 0; if (!ok) fail++;
      rows.push({ page: page.name, viewport: `${vp.w}x${vp.h}`, height: dims.h, overflow: dims.sw > dims.cw ? 'YES' : 'no', issues: issues.length, status: ok ? 'PASS' : 'FAIL' });
      if (!ok) issues.forEach(i => console.log(`  [${page.name} @${vp.w}] ${i}`));
    }
  }
  console.table(rows);
  console.log(`Capturas en: ${OUT}`);
  proc.kill();
  try { fs.rmSync(udd, { recursive: true, force: true }); } catch { /* lock de Edge */ }
  console.log(fail === 0 ? 'GATE: PASS' : `GATE: FAIL (${fail})`);
  process.exit(fail === 0 ? 0 : 1);
})();
