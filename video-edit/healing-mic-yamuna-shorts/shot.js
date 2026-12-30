// node shot.js page.html out.png  -> transparent 1080x1920 screenshot; prints the #tt box as JSON
const { chromium } = require('playwright');
(async () => {
  const [html, out] = process.argv.slice(2);
  const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await pg.goto('file://' + html); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(200);
  const r = await pg.evaluate(() => { const b = document.getElementById('tt').getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom]; });
  await pg.screenshot({ path: out, omitBackground: true });
  console.log(JSON.stringify(r)); await br.close();
})();
