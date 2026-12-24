import React from "react";
import { at } from "../data/timing";
import { backOut, clamp, easeOut, pulseAt, rng } from "../lib";
import { camKeys, CK, Par } from "../world/fx";
import { BirdPhoto, Bubble, HEART, Phone, Post, SX, SY } from "../world/phone";

/** sløret værksted bag telefonen: bokeh i varmt og koldt lys */
export const Bokeh: React.FC<{ seed?: number; warm?: number }> = ({ seed = 3, warm = 1 }) => {
  const r = rng(seed);
  return (
    <g>
      <rect x={-1400} y={-1600} width={3900} height={5200} fill="#0c0806" />
      <ellipse cx={540} cy={900} rx={900} ry={1100} fill="url(#gLampPool)" opacity={0.55 * warm} />
      {Array.from({ length: 26 }).map((_, i) => {
        const cool = i % 4 === 0;
        return (
          <circle
            key={i}
            cx={-600 + r() * 2300}
            cy={-500 + r() * 3000}
            r={30 + r() * 90}
            fill={cool ? "#7fa6ff" : "#ffb85c"}
            opacity={(cool ? 0.18 : 0.22 * warm) * (0.5 + r())}
            filter="url(#b12)"
          />
        );
      })}
    </g>
  );
};

const PX = 320;
const PY = 690;

/** skærm med feed: statuslinje + opslag */
export const Feed: React.FC<{ t: number; scroll: number; liked?: number; likes?: string; pop?: number; focus?: number; id: string }> = ({ t, scroll, liked = 0, likes = "1.204", pop = 0, focus = 3, id }) => (
  <g>
    <g transform={`translate(0,${60 - scroll})`}>
      {Array.from({ length: 12 }).map((_, i) => {
        const y = i * 600;
        if (y - scroll > 900 || y - scroll < -700) return null;
        return (
          <Post
            key={i}
            id={`${id}p${i}`}
            y={y}
            v={(i * 3) % 5}
            t={t}
            likes={i === focus ? likes : `${(i * 7919) % 900 + 100}`}
            liked={i === focus ? liked : 0}
            pop={i === focus ? pop : 0}
            text={["drip fra næb til tå", "nye fjer, nye støvler", "karmen er vores", "wheat season", "flyver i sne"][i % 5]}
          />
        );
      })}
    </g>
    <rect width={400} height={58} fill="#0e0f14" />
    <text x={32} y={40} fontFamily="SpaceMonoB" fontSize={20} fill="#f2ead8">
      23:47
    </text>
    <rect x={330} y={24} width={40} height={18} rx={4} fill="none" stroke="#f2ead8" strokeWidth={2} />
    <rect x={333} y={27} width={26} height={12} rx={2} fill="#f2ead8" />
  </g>
);

/** S6: "Folk så de der fugle på sociale medier, nu vil de gerne klone dem" */
export const S6Phone: React.FC<{ t: number }> = ({ t }) => {
  const tF = at(7, "fugle");
  const tSoc = at(7, "sociale");
  const tMed = at(7, "medier");
  const tKl = at(7, "klone");
  const tDem = at(7, "dem");
  const keys: CK[] = [
    [26.25, 540, 1120, 1.08],
    [tF - 0.1, 540, 1090, 1.18],
    [tF + 0.25, 540, 1060, 1.34],
    [tMed, 540, 1110, 1.12],
    [tKl - 0.05, 540, 1060, 1.3],
    [tDem + 0.02, 540, 1080, 1.26],
    [30.32, 540, 1150, 0.4],
    [30.4, 540, 1150, 0.39],
  ];
  const c = camKeys(t, keys, 0.6);
  const kd = t - tKl;
  const shake = kd > 0 && kd < 0.35 ? Math.exp(-kd * 10) * 16 : 0;
  c.sx = Math.sin(t * 80) * shake;
  c.sy = Math.cos(t * 70) * shake;
  const scroll = easeOut(clamp((t - 26.25) / (tF - 0.1 - 26.25))) * 1740;
  const thumb = Math.max(0, Math.sin(clamp((t - 26.3) / 0.35) * Math.PI)) + Math.max(0, Math.sin(clamp((t - 26.7) / 0.35) * Math.PI));
  const pop = clamp((t - tF) / 0.6);
  const liked = t > tSoc - 0.1 ? backOut(clamp((t - tSoc + 0.1) / 0.2)) : 0;
  const nl = Math.floor(1204 + Math.pow(clamp((t - tSoc) / 1.1), 2) * 97500);
  const likes = nl > 9999 ? `${(nl / 1000).toFixed(1).replace(".", ",")}K` : `${Math.floor(nl / 1000)}.${String(nl % 1000).padStart(3, "0")}`;
  const grid = t >= tKl - 0.03;
  const out = clamp((t - tDem) / 0.85);
  // hjerter der stiger fra like-knappen
  const hearts: React.ReactNode[] = [];
  if (t > tSoc - 0.1) {
    const r = rng(12);
    for (let i = 0; i < 26; i++) {
      const t0 = tSoc - 0.1 + i * 0.045;
      const d = t - t0;
      if (d < 0 || d > 1.3) continue;
      const x = SX + 36 + Math.sin(d * 6 + i) * 30 + (r() - 0.3) * 200 * d;
      const y = SY + 60 + 510 - d * (500 + r() * 400);
      hearts.push(<path key={i} d={HEART} transform={`translate(${x},${y}) scale(${(1 + r()) * Math.min(1, d * 6)})`} fill={i % 3 ? "#ff4a5a" : "#ff8a6a"} opacity={1 - d / 1.3} />);
    }
  }
  // kloner: telefoner i mørket hos "folk"
  const clones: [number, number, number][] = [
    [-640, 520, 0.9],
    [1140, 470, 0.95],
    [-380, 1650, 1.0],
    [960, 1700, 0.92],
    [-1150, 1150, 0.8],
    [1640, 1120, 0.82],
    [260, -420, 0.8],
    [-900, -260, 0.75],
    [1420, -320, 0.78],
    [280, 2500, 0.95],
    [-1200, 2300, 0.8],
    [1700, 2300, 0.8],
  ];
  return (
    <g>
      <Par c={c} p={0.35} filter="url(#b8)">
        <Bokeh seed={5} />
      </Par>
      {out > 0 && (
        <Par c={c} p={0.97}>
          {clones.map(([x, y, s], i) => {
            const k = backOut(clamp(out * 2.2 - i * 0.09));
            if (k <= 0) return null;
            return (
              <g key={i} transform={`translate(${x + 220},${y + 450}) scale(${s * k}) translate(-220,-450)`} opacity={0.92}>
                <ellipse cx={220} cy={-260} rx={170} ry={210} fill="#0a0b10" />
                <ellipse cx={220} cy={-150} rx={130} ry={90} fill="#9cc0ff" opacity={0.18} filter="url(#b20)" />
                <path d="M60 -330 C80 -470 360 -470 380 -330 C340 -380 100 -380 60 -330 Z" fill="#14161c" />
                <Phone id={`cl${i}`} glow={0.7}>
                  <rect width={400} height={860} fill="#0e0f14" />
                  <g transform="translate(0,200)">
                    <BirdPhoto v={0} t={t} id={`clp${i}`} />
                  </g>
                  <g transform="translate(200,690) rotate(-8)">
                    <rect x={-120} y={-44} width={240} height={88} rx={10} fill="none" stroke="#e8343e" strokeWidth={8} />
                    <text x={0} y={26} textAnchor="middle" fontFamily="Anton" fontSize={64} fill="#e8343e">
                      KOPI
                    </text>
                  </g>
                </Phone>
              </g>
            );
          })}
        </Par>
      )}
      <Par c={c} p={1}>
        <g transform={`translate(${PX},${PY})`}>
          <Phone id="main6" thumb={thumb} glare={grid ? clamp(kd / 0.4) * 1.2 - 0.1 : -1}>
            {!grid ? (
              <Feed t={t} scroll={scroll} liked={liked} likes={likes} pop={pop} id="f6" />
            ) : (
              <g>
                <rect width={400} height={860} fill="#0e0f14" />
                <text x={200} y={110} textAnchor="middle" fontFamily="Anton" fontSize={40} fill="#f2ead8">
                  @usl.fuglene × 9
                </text>
                {Array.from({ length: 9 }).map((_, i) => {
                  const k = backOut(clamp((kd - i * 0.03) / 0.14));
                  const gx = 6 + (i % 3) * 132;
                  const gy = 170 + Math.floor(i / 3) * 132;
                  return (
                    <g key={i} transform={`translate(${gx + 64},${gy + 64}) scale(${k}) translate(-64,-64)`}>
                      <BirdPhoto v={0} t={t} w={128} id={`g${i}`} />
                      <text x={64} y={120} textAnchor="middle" fontFamily="Anton" fontSize={22} fill="#e8343e" transform="rotate(-10,64,110)">
                        KOPI
                      </text>
                    </g>
                  );
                })}
                <text x={200} y={640} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={20} fill="#b8ab90">
                  9 nye konti følger dig
                </text>
              </g>
            )}
          </Phone>
          {hearts}
        </g>
        <Bubble x={230} y={800} k={(t - tSoc) / 1.4} text="hvor er de fra??" />
        <Bubble x={850} y={960} k={(t - tSoc - 0.25) / 1.4} text="LINK???" flip />
        <Bubble x={230} y={1180} k={(t - tMed) / 1.3} text="jeg vil ha' dem" />
        <Bubble x={850} y={1320} k={(t - tMed - 0.2) / 1.2} text="næste niveau" flip />
      </Par>
      {pulseAt(t, tF, 7) > 0.01 && <rect width={1080} height={1920} fill="#fff1c8" opacity={pulseAt(t, tF, 7) * 0.3} style={{ mixBlendMode: "screen" }} />}
      {pulseAt(t, tKl, 8) > 0.01 && <rect width={1080} height={1920} fill="#ffffff" opacity={pulseAt(t, tKl, 8) * 0.35} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};
