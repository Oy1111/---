import React from "react";
import { at } from "../data/timing";
import { backOut, clamp, easeOut, pulseAt, rng } from "../lib";
import { Boot } from "../world/Boot";
import { camKeys, CK, Dust, LightCone, Par } from "../world/fx";
import { Lamp } from "../world/props";

/** én skoæske på hylden; lid 0..1 åbner, boot 0..1 hopper op */
const Box: React.FC<{ x: number; y: number; k: number; lid: number; jump: number; label: string; id: string }> = ({ x, y, k, lid, jump, label, id }) => {
  if (k <= 0) return null;
  const slide = (1 - backOut(k, 1.4)) * 700;
  return (
    <g transform={`translate(${x + slide},${y})`}>
      <ellipse cx={100} cy={4} rx={110} ry={10} fill="#000" opacity={0.5} filter="url(#b5)" />
      {/* støvle der titter op */}
      {lid > 0.2 && (
        <g transform={`translate(16,${-110 - lid * 150 - jump * 120}) scale(0.28)`}>
          <Boot id={id} lod={1} tone={1} />
        </g>
      )}
      <rect x={0} y={-170} width={210} height={170} fill="url(#tCard)" />
      <rect x={0} y={-170} width={210} height={170} fill="#5a2e10" opacity={0.25} />
      <rect x={0} y={-170} width={8} height={170} fill="#fff" opacity={0.15} />
      {/* endelabel */}
      <rect x={40} y={-118} width={130} height={70} fill="#f2ead8" />
      <rect x={40} y={-118} width={130} height={16} fill="#2a1a0c" />
      <text x={105} y={-72} textAnchor="middle" fontFamily="Anton" fontSize={30} fill="#3a2414">
        {label}
      </text>
      <text x={105} y={-55} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={11} fill="#6a4a2a">
        WHEAT · NUBUCK
      </text>
      {/* låg */}
      <g transform={`translate(${lid * 60},${-170 - lid * 330}) rotate(${-lid * 50},0,0)`} opacity={1 - lid * 0.6}>
        <rect x={-6} y={-26} width={222} height={30} fill="url(#tCard)" />
        <rect x={-6} y={-26} width={222} height={30} fill="#000" opacity={0.15} />
        <rect x={-6} y={-26} width={222} height={6} fill="#fff" opacity={0.2} />
      </g>
    </g>
  );
};

/** én seddelbundt med elastik; fly 0..1 = sedler blæser ud */
const Bundle: React.FC<{ x: number; y: number; w?: number; i: number }> = ({ x, y, w = 220, i }) => (
  <g transform={`translate(${x + ((i * 37) % 11) - 5},${y})`}>
    <rect x={0} y={-36} width={w} height={36} rx={3} fill="#a9b889" />
    <rect x={0} y={-36} width={w} height={8} rx={3} fill="#dfe9c1" />
    {[6, 14, 22].map((yy) => (
      <rect key={yy} x={2} y={-36 + yy} width={w - 4} height={1.5} fill="#7d8c60" opacity={0.6} />
    ))}
    <rect x={w * 0.42} y={-37} width={20} height={38} fill="#c8402a" />
    <rect x={w * 0.42} y={-37} width={20} height={6} fill="#f0715a" />
  </g>
);

/** en stak "racks" der lander og vokser */
const Stack: React.FC<{ t: number; x: number; base: number; t0: number; grow0: number; n0: number; n1: number; seed: number; fly: number }> = ({ t, x, base, t0, grow0, n0, n1, seed, fly }) => {
  if (t < t0) return null;
  const land = backOut(clamp((t - t0) / 0.22), 2.2);
  const drop = (1 - land) * -700;
  const g = clamp((t - grow0) / 0.45);
  const n = Math.floor(n0 + (n1 - n0) * easeOut(g) + 0.0001);
  const items = [];
  for (let i = 0; i < n; i++) {
    // nyeste bundt hopper lidt ned på plads
    const tIn = i < n0 ? t0 : grow0 + (i - n0) * (0.45 / (n1 - n0));
    const k = clamp((t - tIn) / 0.12);
    items.push(<Bundle key={i} i={i + seed} x={0} y={-i * 36 - (1 - k) * 60} />);
  }
  return (
    <g transform={`translate(${x},${base + drop})`}>
      <ellipse cx={110} cy={6} rx={140} ry={16} fill="#000" opacity={0.55} filter="url(#b8)" />
      {fly < 0.02 && items}
      {fly >= 0.02 &&
        Array.from({ length: n * 2 }).map((_, i) => {
          const r = rng(seed * 100 + i);
          const a = r() * Math.PI * 2;
          const dist = 300 + r() * 900;
          const f = easeOut(fly);
          const bx = Math.cos(a) * dist * f * 0.8 + 110;
          const by = -i * 18 - (800 + r() * 900) * f + Math.sin(a) * 120 * f;
          return (
            <g key={i} transform={`translate(${bx},${by}) rotate(${(r() - 0.5) * 720 * f}) scale(${1 + f * 0.6})`}>
              <rect x={-70} y={-34} width={140} height={68} rx={4} fill="#cddbb0" />
              <rect x={-62} y={-26} width={124} height={52} rx={3} fill="none" stroke="#7d8c60" strokeWidth={3} />
              <circle cx={0} cy={0} r={16} fill="#9fb37f" />
            </g>
          );
        })}
    </g>
  );
};

/** S4: "Hele holdet fik deres racks op, nu det tid til at bruge dem" */
export const S4Rack: React.FC<{ t: number }> = ({ t }) => {
  const tHele = at(4, "Hele");
  const tR = at(4, "racks");
  const tOp = at(4, "op,");
  const tNu = at(4, "nu");
  const tBruge = at(4, "bruge");
  const keys: CK[] = [
    [18.2, 540, 1420, 1.22],
    [tR - 0.05, 540, 1380, 1.18],
    [tOp + 0.45, 540, 1080, 1.02],
    [tNu + 0.35, 520, 1000, 1.18],
    [tBruge, 520, 980, 1.38],
    [21.45, 520, 900, 1.7, -2],
  ];
  const c = camKeys(t, keys, 0.8);
  const rd = t - tR;
  const shake = rd > 0 && rd < 0.4 ? Math.exp(-rd * 9) * 22 : 0;
  c.sx = Math.sin(t * 85) * shake;
  c.sy = Math.cos(t * 66) * shake;
  const shelves = [760, 1000, 1240, 1480];
  const xs = [70, 300, 530, 760];
  const order: [number, number][] = [];
  for (let r = shelves.length - 1; r >= 0; r--) for (let i = 0; i < 4; i++) order.push([r, i]);
  const words = [tHele, at(4, "holdet"), at(4, "fik"), at(4, "deres")];
  const fly = clamp((t - tBruge - 0.02) / 0.8);
  const COUNTER = 1640;
  return (
    <g>
      <Par c={c} p={0.5} filter="url(#b3)">
        <rect x={-600} y={-600} width={2400} height={3000} fill="url(#tPlaster)" />
        <rect x={-600} y={-600} width={2400} height={3000} fill="#140a05" opacity={0.72} />
      </Par>
      <Par c={c} p={0.9}>
        <Lamp x={540} y={330} s={0.8} on={1} cord={900} />
        <LightCone x={540} y={380} w0={200} y1={1900} w1={1300} k={0.75} />
      </Par>
      <Par c={c} p={1}>
        {/* reolen */}
        <rect x={30} y={480} width={1020} height={1300} fill="#2a170b" />
        <rect x={30} y={480} width={1020} height={1300} fill="url(#tPanel)" opacity={0.5} />
        <ellipse cx={540} cy={1000} rx={700} ry={700} fill="url(#gLampPool)" opacity={0.85} style={{ mixBlendMode: "screen" }} />
        <rect x={30} y={480} width={40} height={1300} fill="#5a3418" />
        <rect x={1010} y={480} width={40} height={1300} fill="#4a2a12" />
        <text x={540} y={560} textAnchor="middle" fontFamily="Anton" fontSize={48} letterSpacing={20} fill="#f2c14e" opacity={0.75}>
          LAGER · USL
        </text>
        {shelves.map((sy, r) => (
          <g key={r}>
            <rect x={30} y={sy} width={1020} height={26} fill="#7a4a24" />
            <rect x={30} y={sy} width={1020} height={6} fill="#d9a466" opacity={0.5} />
            <rect x={30} y={sy + 26} width={1020} height={18} fill="#000" opacity={0.45} />
          </g>
        ))}
        {order.map(([r, i], n) => {
          const tIn = n < 8 ? words[Math.floor(n / 2)] - 0.08 + (n % 2) * 0.06 : tR - 0.12 + (n - 8) * 0.03;
          const k = clamp((t - tIn) / 0.22);
          const lidT = tNu + ((r * 4 + i) % 9) * 0.07;
          const lid = easeOut(clamp((t - lidT) / 0.25));
          const jump = Math.max(0, Math.sin(clamp((t - (tBruge - 0.15 + ((i + r) % 4) * 0.05)) / 0.55) * Math.PI));
          return <Box key={`${r}-${i}`} id={`rb${r}${i}`} x={xs[i]} y={shelves[r]} k={k} lid={lid} jump={jump} label={`STR. ${40 + ((r * 4 + i) % 7)}`} />;
        })}
      </Par>
      <Par c={c} p={0.95}>
        <Dust t={t} x={150} y={500} w={800} h={1200} n={30} seed={16} />
      </Par>
      {/* forgrunds-disk med racks */}
      <Par c={c} p={1.12}>
        <rect x={-400} y={COUNTER} width={1880} height={900} fill="url(#tBench)" />
        <rect x={-400} y={COUNTER} width={1880} height={900} fill="#2a1608" opacity={0.45} />
        <rect x={-400} y={COUNTER} width={1880} height={10} fill="#f0b866" opacity={0.45} />
        <rect x={-400} y={COUNTER + 10} width={1880} height={60} fill="#000" opacity={0.25} filter="url(#b8)" />
        {[
          [70, 0, 3, 11],
          [420, 0.06, 4, 14],
          [770, 0.12, 3, 12],
        ].map(([x, d, n0, n1], i) => (
          <Stack key={i} t={t} x={x} base={COUNTER + 30} t0={tR - 0.04 + d} grow0={tOp - 0.05 + d} n0={n0} n1={n1} seed={i + 3} fly={fly} />
        ))}
      </Par>
      {pulseAt(t, tR, 5) > 0.01 && <rect width={1080} height={1920} fill="#ffd890" opacity={pulseAt(t, tR, 5) * 0.25} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};
