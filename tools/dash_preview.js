// Local preview of the dashboard page (docs/intel/dashboard/index.html) with a small stand-in
// for the dashboard runtime, so the layout can be screenshot-tested before publishing.
// Usage: node tools/dash_preview.js <d3.min.js path> <out-dir>
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..');
const d3p = process.argv[2], out = process.argv[3] || '/tmp';
const page = fs.readFileSync(path.join(root, 'docs/intel/dashboard/index.html'), 'utf8');
const data = {};
for (const [id, f] of Object.entries({ items: 'items', topics: 'topics', insights: 'insights', niches: 'niches', edges: 'edges', calendar: 'calendar', facts: 'facts', competitors: 'competitors', memes: 'memes-engagement', checklist: 'checklist', itemideas: 'item-ideas', products: 'products', channels: 'channels', suppliers: 'suppliers', dyes: 'dyes', steps: 'steps', links: 'links' })) {
  const p = path.join(root, 'docs/intel/data', f + '.json');
  if (fs.existsSync(p)) data[id] = JSON.parse(fs.readFileSync(p, 'utf8'));
}
data.mynums = process.env.DEMO ? [{ week: '2026-11-22', waitlist: 120, tiktok: 300, instagram: 210, posts: 5, cash: 8200 }, { week: '2026-11-29', waitlist: 185, tiktok: 420, instagram: 260, posts: 7, cash: 7900 }] : [];
data.launchdone = process.env.DEMO ? [{ id: 'name', done: true }, { id: 'llc', done: true }] : [];
const shim = `
window.__data = ${JSON.stringify(data)};
window.claude = { use: async (n) => n === 'user' ? { id: async () => 'u_test' } : { doc: () => ({ set: async () => {} }) } };
window.dash = { _draws: {}, _calcs: {},
  data(id) { if (this._calcs[id]) { const o = this._calcs[id]; return { status: 'ok', data: o.fn(...o.inputs.map((i) => window.__data[i] || [])) }; }
    const d = window.__data[id]; return d ? { status: 'ok', data: d } : { status: 'missing', data: [] }; },
  calc(id, o) { this._calcs[id] = o; },
  draw(name, fn) { if (fn) { this._draws[name] = fn; return; } document.querySelectorAll('[data-draw="' + name + '"]').forEach((el) => this._draws[name](el)); },
  colors: ['#7c5cd6', '#d08a2b', '#2f9e8f', '#c0504d', '#4a7fd6', '#8a8a8a', '#b04fb0', '#5aa05a', '#d6b02b'],
  setLink() {}, onData(f) { f(); }, params() { return {}; } };`;
const css = `:root{--font-anthropic-sans:system-ui,sans-serif;--font-anthropic-serif:Georgia,serif;--color-fg:#1f1e1d;--color-fg-muted:#6b6863;--color-bg:#faf9f7;--color-panel:#fff;--color-border-line:#e4e1dc;--color-ok:#2e7d4f;--color-warn:#b7791f;--color-bad:#b23b3b;--cds-font-size-caption:12px;--cds-font-size-body:15px;--cds-font-size-heading:18px;--cds-font-size-title:30px;--cds-font-weight-medium:600;--cds-gap-xs:4px;--cds-gap-sm:8px;--cds-gap-md:14px;--cds-gap-lg:22px;--cds-gap-xl:32px;--cds-pad-sm:6px;--cds-pad-md:12px;--cds-pad-lg:16px;--cds-radius:10px;--cds-chart-muted:#c9c5bf;--cds-chart-axis:#bbb;--cds-text-secondary:#6b6863;--cds-surface-popover:#fff;--cds-border:#ddd;--cds-shadow-popover:0 2px 8px rgba(0,0,0,.15)}body{margin:0;background:var(--color-bg)}#dash-root{padding:20px}`;
const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style><script src="file://${d3p}"></script><script>${shim}</script></head><body><div id="dash-root">${page}</div><script>Object.keys(dash._draws).forEach((n) => dash.draw(n));</script></body></html>`;
const f = path.join(out, 'dash-preview.html'); fs.writeFileSync(f, html);
(async () => {
  const b = await chromium.launch(); const errs = [];
  for (const [name, vp] of [['desktop', { width: 1280, height: 900 }], ['phone', { width: 390, height: 844 }]]) {
    const p = await b.newPage({ viewport: vp }); p.on('pageerror', (e) => errs.push(name + ': ' + e.message)); p.on('console', (m) => { if (m.type() === 'error') errs.push(name + ': ' + m.text()); });
    await p.goto('file://' + f); await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(out, 'dash-' + name + '.png'), fullPage: true });
    const over = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
    if (over) errs.push(name + ': page scrolls sideways');
    await p.close();
  }
  await b.close(); console.log(errs.length ? errs.join('\n') : 'no errors');
})();
