// Renders the logo master (logo-source.svg, 160 by 40) to the raster the page uses: clean/logo.png at 320 by 80.
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 320, height: 80 } });
  await p.goto('file://' + path.resolve(__dirname, 'logo-source.svg'));
  await p.screenshot({ path: path.resolve(__dirname, 'clean/logo.png'), clip: { x: 0, y: 0, width: 320, height: 80 } }); await b.close(); })();
