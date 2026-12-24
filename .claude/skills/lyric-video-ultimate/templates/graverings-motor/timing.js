// DEMO-timing (erstat med timing/gen.py-output): videotid i sekunder
const TOTAL = 8.0;
const LINES = [[{ w: 'Started', t: .6, key: false }, { w: 'with', t: 1.0, key: false }, { w: 'a', t: 1.2, key: false }, { w: 'dollar', t: 1.5, key: true }],
  [{ w: 'then', t: 3.4, key: false }, { w: 'I', t: 3.6, key: false }, { w: 'turned', t: 3.8, key: false }, { w: 'it', t: 4.0, key: false }, { w: 'to', t: 4.2, key: false }, { w: 'eight', t: 4.5, key: true }]];
const CHUNKS = LINES.map((l, li) => ({ li, words: l, t0: l[0].t, t1: l[l.length - 1].t + 1.5 }));
const BEATS = [], BARS = [];
const normW = s => s.toLowerCase().replace(/[^a-z]/g, '');
function at(li, word, n = 0) { const m = LINES[li].filter(w => normW(w.w) === word); if (!m.length) throw new Error('mangler ' + li + ' ' + word); return m[Math.min(n, m.length - 1)].t; }
