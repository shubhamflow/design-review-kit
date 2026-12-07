// Builds checklist.pdf (one A4 page) from CHECKLIST.md, so the printout never disagrees with the skill.
// node tools/make_pdf.js   (needs: npm install playwright && npx playwright install chromium)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const root = path.join(__dirname, '..');
const md = fs.readFileSync(path.join(root, 'CHECKLIST.md'), 'utf8');
const items = [...md.matchAll(/^- \[ \] \*\*(\d+)\. (.+?)\*\*\s*\n\s+(.+)$/gm)].map(m => ({ n: m[1], title: m[2], rule: m[3] }));
if (items.length !== 12) { console.log(`FAIL: read ${items.length} checks from CHECKLIST.md, expected 12`); process.exit(1); }
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/`([^`]+)`/g, '$1');
const html = `<!doctype html><meta charset="utf-8"><style>
@page { size: A4; margin: 14mm 15mm 12mm; }
body { margin: 0; font: 9.1pt/1.34 -apple-system, "Helvetica Neue", Arial, sans-serif; color: #1C1B19; }
h1 { font-size: 21pt; margin: 0 0 2pt; letter-spacing: -0.01em; }
.sub { color: #5A574F; margin: 0 0 4pt; font-size: 10.5pt; }
.how { margin: 0 0 9pt; padding-bottom: 7pt; border-bottom: 1.5pt solid #1C1B19; font-size: 9.2pt; }
.how b { color: #C94F2F; }
.item { display: grid; grid-template-columns: 13pt 1fr; gap: 7pt; padding: 4.2pt 0; border-bottom: 0.6pt solid #CFC8BB; break-inside: avoid; }
.box { width: 10pt; height: 10pt; border: 1.2pt solid #1C1B19; margin-top: 1.5pt; }
.t { font-weight: 700; font-size: 9.8pt; }
.t span { color: #C94F2F; margin-right: 3pt; }
.r { margin-top: 1pt; }
.foot { margin-top: 7pt; font-size: 8pt; color: #5A574F; }
</style>
<h1>Design review checklist</h1>
<p class="sub">Twelve checks, most common mistake first.</p>
<p class="how">Answer each one: <b>pass</b>, <b>fail</b> (say where), or <b>not checked</b> (say what was missing). For 6, the taste step: <b>done</b> or <b>not done</b>. Never pass what you couldn't look at.</p>
${items.map(i => `<div class="item"><div class="box"></div><div><div class="t"><span>${i.n}</span>${esc(i.title)}</div><div class="r">${esc(i.rule)}</div></div></div>`).join('')}
<p class="foot">design-review-kit · MIT licence · The order comes from five months of one design system's record. Count your own.</p>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.setContent(html); await p.pdf({ path: path.join(root, 'checklist.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  await p.setViewportSize({ width: 794, height: 1123 }); await p.screenshot({ path: path.join(__dirname, 'checklist-preview.png'), fullPage: true });
  await b.close();
  const pages = (fs.readFileSync(path.join(root, 'checklist.pdf'), 'latin1').match(/\/Type\s*\/Page[^s]/g) || []).length;
  console.log(`checklist.pdf: ${items.length} checks, ${pages} page(s)`); process.exit(pages === 1 ? 0 : 1);
})();
