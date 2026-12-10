import React from "react";
import { at } from "../data/timing";
import { backOut, clamp, easeOut, lin, pulseAt, rng } from "../lib";
import { Cam, camKeys, CK, Dust, LightCone, Par, Snow } from "../world/fx";
import { Bag, Lamp, Person, Register } from "../world/props";

/** Butikslokalet: døren med klokke til venstre, disken med kasseapparatet til højre. */
export const ShopSet: React.FC<{
  t: number;
  cam: Cam;
  door: number; // 0 lukket .. 1 åben
  crew: number; // 0..1 hvor langt holdet er kommet ind
  bags: number[]; // tidspunkter hvor poser popper op (pr. person)
  drawer: number;
  display: string;
  flip: number;
  bell: number;
  bills?: number; // tid for sedler der flyver
  extra?: React.ReactNode;
}> = (st) => {
  const { t, cam } = st;
  const crewX = [20, 250, 470, 290];
  const r = rng(6);
  return (
    <g>
      {/* bagvæg */}
      <Par c={cam} p={0.6} filter="url(#b2)">
        <rect x={-600} y={-400} width={2400} height={2400} fill="url(#tPlaster)" />
        <rect x={-600} y={-400} width={2400} height={2400} fill="#1a0e07" opacity={0.68} />
        <rect x={-600} y={1120} width={2400} height={500} fill="url(#tPanel)" />
        <rect x={-600} y={1120} width={2400} height={500} fill="#000" opacity={0.3} />
        {/* hylder med æsker */}
        {[700, 900].map((yy, k) => (
          <g key={yy}>
            <rect x={620} y={yy} width={900} height={16} fill="#6a4224" />
            {Array.from({ length: 6 }).map((_, i) => (
              <g key={i} transform={`translate(${640 + i * 140},${yy - 110})`}>
                <rect width={128} height={110} fill="url(#tCard)" />
                <rect width={128} height={110} fill="#000" opacity={0.15 + (i % 2) * 0.1} />
                <rect x={30} y={40} width={68} height={30} fill="#f2ead8" opacity={0.8} />
                <rect x={0} y={0} width={128} height={18} fill="#000" opacity={0.25} />
              </g>
            ))}
          </g>
        ))}
        <ellipse cx={600} cy={900} rx={700} ry={600} fill="url(#gLampPool)" opacity={0.7} style={{ mixBlendMode: "screen" }} />
      </Par>

      {/* døråbning med nat og sne */}
      <Par c={cam} p={0.85}>
        <rect x={80} y={560} width={360} height={960} fill="#3a2414" />
        <rect x={100} y={580} width={320} height={940} fill="#0c1428" />
        <rect x={100} y={580} width={320} height={940} fill="url(#gCool)" opacity={0.9} />
        <circle cx={330} cy={700} r={120} fill="url(#gGlow)" opacity={0.4} />
        <rect x={100} y={1380} width={320} height={140} fill="#8a96b4" />
        <g clipPath="url(#doorClip)">
          <Snow t={t} x={100} y={560} w={320} h={960} n={40} seed={41} size={4} speed={150} wind={-120} />
        </g>
        <defs>
          <clipPath id="doorClip">
            <rect x={100} y={580} width={320} height={940} />
          </clipPath>
        </defs>
        {/* holdet træder ind */}
        {[3, 0, 1, 2].map((i) => {
          const cx = crewX[i];
          const k = clamp(st.crew * 1.5 - i * 0.18);
          if (k <= 0) return null;
          const bagK = st.bags[i] !== undefined ? backOut(clamp((t - st.bags[i]) / 0.25)) : 0;
          const xx = 260 + (cx - 260) * easeOut(k);
          const yy = 1520 + easeOut(k) * (i === 3 ? 80 : 400);
          const sc = 0.55 + easeOut(k) * (i === 3 ? 0.2 : 0.55);
          const bag = (c: string, lab?: string) => (bagK > 0 ? <g transform={`scale(${bagK * 1.1})`}>{<Bag x={0} y={330} s={1.15} color={c} label={lab} />}</g> : null);
          return (
            <Person
              key={i}
              x={xx}
              y={yy}
              s={sc}
              hat={(["beanie", "hood", "cap", "beanie"] as const)[i]}
              jacket={["#14151b", "#1d1a16", "#101418", "#1a1418"][i]}
              step={Math.sin(t * 6.28 + i) * (k < 1 ? 1 : 0.15)}
              look={Math.sin(t * 0.7 + i) * 0.5}
              bagR={bag(["#111", "#e8e2d4", "#8a1a1a", "#111"][i], ["USL", "", "", "USL"][i] || undefined)}
            />
          );
        })}
        {/* dørblad der svinger ind mod os (hængsel i venstre side) */}
        {(() => {
          const th = st.door * 1.75;
          const ex = 100 + 320 * Math.cos(th);
          const dp = Math.sin(th);
          return (
            <g>
              <path d={`M100 580 L${ex} ${580 - 70 * dp} L${ex} ${1520 + 70 * dp} L100 1520 Z`} fill="#16301f" stroke="#0a1a10" strokeWidth={6} />
              <path d={`M100 620 L${100 + (ex - 100) * 0.92} ${620 - 64 * dp} L${100 + (ex - 100) * 0.92} ${1020} L100 1010 Z`} fill="url(#gCool)" opacity={0.7} />
              <text x={100 + (ex - 100) * 0.5} y={1110} textAnchor="middle" fontFamily="Anton" fontSize={52} fill="#f2c14e" transform={`translate(${(100 + (ex - 100) * 0.5) * (1 - Math.abs(Math.cos(th)))},0) scale(${Math.max(0.05, Math.abs(Math.cos(th)))},1)`} opacity={1 - st.door}>
                ÅBENT
              </text>
            </g>
          );
        })()}
        {/* klokke */}
        <g transform={`translate(260,560) rotate(${Math.sin(t * 40) * 26 * st.bell})`}>
          <line x1={0} y1={0} x2={0} y2={40} stroke="#2a1a0c" strokeWidth={4} />
          <path d="M-30 90 C-30 40 -18 34 0 34 C18 34 30 40 30 90 Z" fill="#d8a640" />
          <circle cx={0} cy={96} r={8} fill="#8a6420" />
          <path d="M-20 80 C-18 50 -10 44 0 42" stroke="#fff3c4" strokeWidth={4} fill="none" />
        </g>
        {st.bell > 0.05 &&
          [0, 1, 2].map((i) => <path key={i} d={`M${330 + i * 26} ${600 - i * 10} q 14 -14 0 -28`} stroke="#ffe9b0" strokeWidth={4} fill="none" opacity={st.bell} />)}
      </Par>

      <Par c={cam} p={0.95}>
        <Lamp x={760} y={560} s={0.85} on={1} swing={Math.sin(t * 0.8) * 1.5} cord={1200} />
        <LightCone x={760} y={610} w0={220} y1={1460} w1={900} k={0.8} />
        <Dust t={t} x={500} y={620} w={560} h={800} n={30} seed={13} />
      </Par>

      {/* disk + kasseapparat */}
      <Par c={cam} p={1}>
        <path d="M560 1420 L1500 1420 L1500 2400 L520 2400 Z" fill="url(#tPanel)" />
        <path d="M540 1380 L1520 1380 L1520 1440 L520 1440 Z" fill="url(#tBench)" />
        <path d="M520 1440 L1520 1440" stroke="#d9a466" strokeOpacity={0.5} strokeWidth={4} />
        <path d="M520 1440 L1520 1440 L1520 2400 L520 2400 Z" fill="#000" opacity={0.35} />
        <Register x={830} y={1150} s={0.82} drawer={st.drawer} display={st.display} flip={st.flip} />
        {st.bills !== undefined &&
          t > st.bills &&
          Array.from({ length: 16 }).map((_, i) => {
            const d = t - st.bills!;
            const vx = (r() - 0.5) * 900,
              vy = -900 - r() * 700;
            const px = 830 + vx * d,
              py = 1330 + vy * d + 1500 * d * d;
            const a = d * (r() - 0.5) * 900;
            if (d > 2) return null;
            return (
              <g key={i} transform={`translate(${px},${py}) rotate(${a}) scale(${0.9},${Math.cos(d * 8 + i)})`}>
                <rect x={-60} y={-32} width={120} height={64} rx={3} fill="#cfd8b0" stroke="#7a8a5a" strokeWidth={2} />
                <ellipse cx={0} cy={0} rx={18} ry={22} fill="none" stroke="#7a8a5a" strokeWidth={2} />
              </g>
            );
          })}
        {st.extra}
      </Par>
      {/* forgrund */}
      <Par c={cam} p={1.3} filter="url(#b8)">
        <rect x={-300} y={1850} width={800} height={400} fill="#120a05" />
      </Par>
      {pulseAt(t, st.bills ?? 99, 4) > 0 && <rect width={1080} height={1920} fill="#ffe9a0" opacity={pulseAt(t, st.bills ?? 99, 6) * 0.35} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};

/** S3: "Hele holdet ude og shop', for gang har fået en check" */
export const S3Counter: React.FC<{ t: number }> = ({ t }) => {
  const tHele = at(3, "Hele");
  const tShop = at(3, "shop'");
  const tFor = at(3, "for");
  const tCheck = at(3, "check");
  const keys: CK[] = [
    [14.3, 330, 1130, 1.12],
    [tShop, 300, 1180, 1.02],
    [tFor + 0.3, 760, 1160, 1.12],
    [tCheck - 0.05, 820, 1110, 1.3],
    [tCheck + 0.12, 820, 1100, 1.48],
    [18.2, 800, 1100, 1.4],
  ];
  const c = camKeys(t, keys, 0.8);
  const cd = t - tCheck;
  const shake = cd > 0 && cd < 0.4 ? Math.exp(-cd * 9) * 20 : 0;
  c.sx = Math.sin(t * 88) * shake;
  c.sy = Math.cos(t * 70) * shake;
  const door = easeOut(lin(t, tHele - 0.25, tHele + 0.2));
  const crew = lin(t, tHele - 0.1, tShop + 0.2);
  const bags = [tShop - 0.1, tShop, tShop + 0.1, tShop + 0.2];
  const drawer = cd > 0 ? backOut(clamp(cd / 0.18), 2.4) : 0;
  const display = t < tFor ? "0,00" : t < tCheck ? `${Math.floor(lin(t, tFor, tCheck) * 99999)},-` : "CHECK ✓";
  const flip = t > tCheck - 0.1 && t < tCheck + 0.1 ? lin(t, tCheck - 0.1, tCheck + 0.1) : 0;
  return <ShopSet t={t} cam={c} door={door} crew={crew} bags={bags} drawer={drawer} display={display} flip={flip} bell={pulseAt(t, tHele - 0.1, 2.5)} bills={tCheck} />;
};
