// Renders each sample folder for the reviewer: page.html at the six widths the skill names, states.html at 1280.
// node proof/render.js proof/clean proof/faults/*   (needs: npm install playwright && npx playwright install chromium)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  for (const dir of process.argv.slice(2)) {
    fs.mkdirSync(path.join(dir, 'screens'), { recursive: true });
    for (const [file, w, h, win] of [['page.html', 320, 640], ['page.html', 390, 844], ['page.html', 768, 1024], ['page.html', 1280, 520, true], ['page.html', 1280, 800], ['page.html', 1440, 900], ['page.html', 1920, 1080], ['states.html', 1280, 300]]) {
      const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
      const p = await ctx.newPage();
      await p.goto('file://' + path.resolve(dir, file)); await p.waitForTimeout(150);
      const name = path.join(dir, 'screens', `${file.replace('.html', '')}-${w}${win ? 'x' + h : ''}.png`);
      if (win) { await p.screenshot({ path: name }); await ctx.close(); continue; }   // the first screen of a short window, as it opens
      // the whole page at that width in one picture: the window is made as tall as the page (this sample uses no
      // window-height units or sticky parts, so that changes nothing); anything past the right edge is cut off, as a reader sees it
      const tall = await p.evaluate(() => document.documentElement.scrollHeight);
      await p.setViewportSize({ width: w, height: tall });
      await p.screenshot({ path: name, clip: { x: 0, y: 0, width: w, height: tall } });
      await ctx.close();
    }
  }
  await b.close(); console.log('rendered', process.argv.length - 2, 'folders');
})();
