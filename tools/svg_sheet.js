// Render designs/items/<kind>/*.svg to PNG cards + overview-<kind>.png contact sheets (4 x 5).
// Usage: node tools/svg_sheet.js designs/items [kind]
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const root = path.resolve(process.argv[2] || 'designs/items'); const only = process.argv[3];
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1160, height: 760}});
  for (const kind of fs.readdirSync(root).filter(d => fs.statSync(path.join(root, d)).isDirectory())) {
    if (only && kind !== only) continue;
    const dir = path.join(root, kind); const files = fs.readdirSync(dir).filter(f => f.endsWith('.svg')).sort();
    const pngd = path.join(dir, 'png'); fs.mkdirSync(pngd, {recursive: true});
    for (const f of files) {
      await p.setContent(`<body style="margin:0">${fs.readFileSync(path.join(dir, f), 'utf8')}</body>`);
      await p.screenshot({path: path.join(pngd, f.replace('.svg', '.png')), clip: {x: 0, y: 0, width: 1160, height: 760}});
    }
    const cells = files.map(f => `<img src="data:image/png;base64,${fs.readFileSync(path.join(pngd, f.replace('.svg', '.png'))).toString('base64')}" style="width:580px;height:380px">`).join('');
    const rows = Math.ceil(files.length / 4);
    await p.setViewportSize({width: 2320, height: rows * 380});
    await p.setContent(`<body style="margin:0;display:flex;flex-wrap:wrap;width:2320px;background:#ccc">${cells}</body>`);
    await p.waitForTimeout(200);
    await p.screenshot({path: path.join(root, `overview-${kind}.png`)});
    await p.setViewportSize({width: 1160, height: 760});
    console.log(kind, files.length);
  }
  await b.close();
})();
