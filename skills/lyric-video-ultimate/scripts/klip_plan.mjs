// Planlæg klip/overgange FØR scenerne bygges: viser pausen mellem hver linjes sidste nøgleord og næste linjes første
// og foreslår et overgangsvindue, der ligger helt i pausen (samme regel som overgang_check.mjs tjekker bagefter).
// Siden skal have LINES ([[{w,t,key}], …]); timing.js alene er nok.
// brug: node klip_plan.mjs side.html|timing.js [--len 0.55] [--min 0.32] [--lead 0.12] [--tail 0.22]
//   --len  ønsket overgangslængde · --min korteste brugbare · --lead afstand til næste nøgleord · --tail afstand efter sidste nøgleord
import { createRequire } from 'module'; const require = createRequire(import.meta.url);
import path from 'path'; import fs from 'fs';
const a = process.argv.slice(2), src = a[0], opt = (k, d) => { const i = a.indexOf(k); return i >= 0 ? +a[i + 1] : d; };
const LEN = opt('--len', .55), MIN = opt('--min', .32), LEAD = opt('--lead', .12), TAIL = opt('--tail', .22);
if (!src) { console.log('brug: node klip_plan.mjs side.html|timing.js [--len 0.55] [--min 0.32]'); process.exit(2); }
let LINES;
if (src.endsWith('.js')) { LINES = new Function(fs.readFileSync(src, 'utf8') + '\nreturn LINES;')(); }
else { const { chromium } = require('playwright'); const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }), p = await b.newPage();
  await p.goto('file://' + path.resolve(src) + '?scale=0.25'); await p.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
  LINES = await p.evaluate(() => LINES); await b.close(); }
const firstKey = L => (L.find(w => w.key) || L[0]).t, lastKey = L => { let t = L[0].t; for (const w of L) if (w.key) t = w.t; return t; };
const rows = [];
for (let i = 0; i < LINES.length - 1; i++) {
  const lk = lastKey(LINES[i]), fk = firstKey(LINES[i + 1]), e = fk - LEAD; let s = Math.max(lk + TAIL, e - LEN);
  const ok = e - s >= MIN - 1e-6; if (e - s < MIN) s = e - MIN;
  rows.push({ i, lk, fk, gap: fk - lk, s, e, ok });
}
for (const r of rows) console.log(`L${r.i}→L${r.i + 1}  pause ${r.gap.toFixed(2)} s  (${LINES[r.i].filter(w => w.key).map(w => w.w).pop() || '–'} ${r.lk.toFixed(2)} → ${(LINES[r.i + 1].find(w => w.key) || LINES[r.i + 1][0]).w} ${r.fk.toFixed(2)})  ${r.ok ? `overgang ${r.s.toFixed(2)}–${r.e.toFixed(2)} ✓` : 'for kort: læg ingen overgang her (eller lav hændelsen i skærmrum)'}`);
const good = rows.filter(r => r.ok).sort((x, y) => y.gap - x.gap);
console.log(`\n${good.length} brugbare klip-steder (længste pause først): ${good.map(r => 'L' + r.i).join(' ')}`);
console.log(`CUTS = [${good.map(r => r.i).sort((x, y) => x - y).join(', ')}]  // klip efter disse linjer`);
