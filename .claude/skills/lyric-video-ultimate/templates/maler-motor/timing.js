// Eksempel. I et projekt genereres denne fil (se scripts/ord/fw_multi.py + fw_median.py + gen-skabelonen i README).
const TOTAL = 6;
const LINES = [
  [{ w: 'Rain', t: .5, key: true }, { w: 'on', t: 1.0, key: false }, { w: 'the', t: 1.15, key: false }, { w: 'window', t: 1.3, key: true }],
  [{ w: 'I', t: 3.2, key: false }, { w: 'love', t: 3.5, key: true }, { w: 'you', t: 4.1, key: true }]];
const CHUNKS = [{ li: 0, words: LINES[0], t0: .5, t1: 2.9 }, { li: 1, words: LINES[1], t0: 3.2, t1: 5.8 }];
const BEATS = [];
const normW = s => s.toLowerCase().replace(/[^a-z]/g, '');
function at(li, word, n = 0) { const m = LINES[li].filter(w => normW(w.w) === word); if (!m.length) throw new Error('mangler ' + li + ' ' + word); return m[Math.min(n, m.length - 1)].t; }
