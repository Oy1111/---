// Tjek: ligger et nøgleord oven i en overgang (spin, wipe, klip)? Så ser man aldrig ord-hændelsen.
// Siden skal have LINES ([[{w,t,key}], …]) og TRANSITIONS (array af [start, slut] eller en funktion, der giver det).
// brug: node overgang_check.mjs side.html [--pad 0.1]   → exit 1 hvis et nøgleord rammer en overgang
import { createRequire } from 'module'; const require = createRequire(import.meta.url); const { chromium } = require('playwright');
import path from 'path';
const args = process.argv.slice(2), page0 = args[0], pi = args.indexOf('--pad'), pad = pi >= 0 ? +args[pi + 1] : .1;
if (!page0) { console.log('brug: node overgang_check.mjs side.html [--pad 0.1]'); process.exit(2); }
const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }), p = await b.newPage();
await p.goto('file://' + path.resolve(page0) + '?scale=0.25');
await p.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
const r = await p.evaluate(pad => {
  const tr = typeof TRANSITIONS === 'function' ? TRANSITIONS() : (typeof TRANSITIONS !== 'undefined' ? TRANSITIONS : null);
  if (!tr) return { err: 'siden har ingen TRANSITIONS' };
  return { rows: tr.map(([s, e], i) => { const hit = []; LINES.forEach((L, li) => L.forEach(w => { if (w.t > s - pad && w.t < e + .05) hit.push({ li, w: w.w, t: +w.t.toFixed(2), key: !!w.key }); })); return { i, s: +s.toFixed(2), e: +e.toFixed(2), hit }; }) };
}, pad);
await b.close();
if (r.err) { console.log(r.err); process.exit(2); }
let bad = 0;
for (const row of r.rows) { const keys = row.hit.filter(h => h.key); bad += keys.length;
  console.log(`overgang ${row.i + 1}: ${row.s}–${row.e}  ${row.hit.map(h => (h.key ? '*' : '') + h.w + '@' + h.t).join(' ') || '–'}${keys.length ? '   <-- NØGLEORD I OVERGANGEN' : ''}`); }
console.log(bad ? `${bad} nøgleord ligger i en overgang: flyt overgangen ind i pausen, eller læg hændelsen i skærmrum (fx på glasset), så den overlever.` : 'ingen nøgleord i overgangene ✓');
process.exit(bad ? 1 : 0);
