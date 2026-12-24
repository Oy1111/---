// Tekst i seddel-typografi: Cinzel-versaler i blæk, nøgleord i guldfolie (CinzelDeco), småord i Cormorant kursiv.
import { CHUNKS, Word } from "../data/timing";
import { clamp, easeOut } from "../lib";

const LEAD = 0.04;
const measure = (w: Word) => {
  const s = w.key ? 140 : w.it ? 84 : 74;
  const k = w.key ? 0.86 : w.it ? 0.46 : 0.76;
  const narrow = (w.w.match(/[iIl'’,.!?()]/g) || []).length;
  return { s, wd: (w.w.length - narrow * 0.6) * s * k };
};

export const Lyrics: React.FC<{ t: number; ink: string }> = ({ t, ink }) => {
  const c = CHUNKS.find((c) => t >= c.t0 - 0.12 && t < c.t1);
  if (!c) return null;
  const out = clamp((c.t1 - t) / 0.15);
  const inn = clamp((t - c.t0 + 0.12) / 0.12);
  // layout: ord i rækker (nøgleord får egen række)
  const rows: { w: Word; s: number; wd: number }[][] = [[]];
  let rw = 0;
  for (const w of c.words) {
    const m = measure(w);
    const cur = rows[rows.length - 1];
    if (w.key && cur.length) { rows.push([]); rw = 0; }
    else if (rw + m.wd > 920 && cur.length) { rows.push([]); rw = 0; }
    rows[rows.length - 1].push({ w, ...m });
    rw += m.wd + 36;
    if (w.key) { rows.push([]); rw = 0; }
  }
  const R = rows.filter((r) => r.length);
  const hs = R.map((r) => Math.max(...r.map((x) => x.s)) * 1.02);
  const total = hs.reduce((a, b) => a + b, 0);
  let y = 420 - total / 2;
  return (
    <g opacity={Math.min(out, inn)}>
      {R.map((r, ri) => {
        const rowW0 = r.reduce((a, x) => a + x.wd, 0) + (r.length - 1) * 36;
        const fit = Math.min(1, 940 / rowW0);
        const rowW = rowW0 * fit;
        let x = 540 - rowW / 2;
        y += hs[ri];
        const by = y - hs[ri] * 0.2;
        return r.map(({ w, s, wd }, i) => {
          const p = clamp((t - (w.t - LEAD)) / 0.12);
          const sung = t >= w.t - LEAD;
          const sc = (sung ? 1 + 0.15 * (1 - easeOut(p)) : 1) * fit;
          const cx = x + (wd * fit) / 2;
          x += (wd + 36) * fit;
          const op = sung ? 1 : 0.16;
          const fam = w.key ? "CinzelDeco" : w.it ? "CormItalic" : "Cinzel";
          const txt = w.it ? w.w.toLowerCase() : w.w.toUpperCase();
          return (
            <g key={ri + "_" + i} transform={`translate(${cx} ${by}) scale(${sc})`} opacity={op}>
              {w.key ? (
                <>
                  <text x={3} y={5} textAnchor="middle" fontFamily={fam} fontSize={s} fill="#000" opacity={0.25}>{txt}</text>
                  <text x={0} y={0} textAnchor="middle" fontFamily={fam} fontSize={s} fill="url(#goldText)" stroke={ink} strokeWidth={2.5} paintOrder="stroke">{txt}</text>
                </>
              ) : (
                <text x={0} y={0} textAnchor="middle" fontFamily={fam} fontSize={s} fill={ink} stroke="#fff" strokeWidth={w.it ? 0 : 1} paintOrder="stroke" letterSpacing={w.it ? 0 : 2}>{txt}</text>
              )}
            </g>
          );
        });
      })}
    </g>
  );
};
