// Screenshot an HTML file at an exact size. usage: node shot.js page.html out.png W H [transparent]
const { chromium } = require('playwright');
(async () => {
  const [, , page, out, w, h, transparent] = process.argv;
  const browser = await chromium.launch();
  const p = await browser.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
  await p.goto('file://' + require('path').resolve(page));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  await p.screenshot({ path: out, omitBackground: transparent === 'transparent' });
  await browser.close();
})();
