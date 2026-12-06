// Render SVG files to JPG, 900 px wide (keeps aspect). Usage: node tools/render_jpgs.js jobs.json  (jobs = [[svgPath, jpgPath], ...])
const {chromium} = require('playwright'); const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 900, height: 900}});
  for (const [src, out] of jobs) {
    const svg = fs.readFileSync(src, 'utf8');
    const m = svg.match(/viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+) ([\d.]+)"/);
    const w = m ? +m[1] : 600, h = m ? +m[2] : 720, W = 900, H = Math.round(W * h / w);
    await p.setViewportSize({width: W, height: H});
    const fitted = svg.replace(/<svg([^>]*?)\swidth="[^"]*"/, '<svg$1').replace(/<svg([^>]*?)\sheight="[^"]*"/, '<svg$1')
      .replace('<svg', `<svg width="${W}" height="${H}"`);
    await p.setContent(`<body style="margin:0;background:#181615">${fitted}</body>`);
    await p.screenshot({path: out, type: 'jpeg', quality: 82, clip: {x: 0, y: 0, width: W, height: H}});
  }
  await b.close(); console.log('rendered', jobs.length);
})();
