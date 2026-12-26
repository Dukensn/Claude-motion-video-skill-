const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'plan.svg')); const s = await p.$('svg'); await s.screenshot({ path: path.join(__dirname, 'plan.png') }); await b.close(); })();
