const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[2];
  const b = await chromium.launch();
  for (const [cls, h, out] of [['r916', 1920, 'cover_916.jpg'], ['r34', 1440, 'cover_34.jpg']]) {
    const p = await b.newPage({ viewport: { width: 1080, height: h } });
    await p.goto('file://' + dir + '/thumb.html');
    await p.evaluate((c) => document.body.className = c, cls);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(500);
    await p.evaluate(() => window.fitText && window.fitText());
    await p.waitForTimeout(200);
    const fams = await p.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + f.weight).join(','));
    console.log(cls, 'fonts:', fams.slice(0, 120));
    await p.screenshot({ path: dir + '/' + out, type: 'jpeg', quality: 95 });
    await p.close();
  }
  await b.close();
})();
