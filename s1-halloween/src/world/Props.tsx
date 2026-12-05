import React from "react";
import { random } from "remotion";
import { clamp, easeOut } from "../lib";
import { BAR, CT } from "./Room";
import { Bottle } from "./Room";

/* ---------- B: Jack D + cola skænkes i dobbeltkoppen ---------- */
export const DRINK = { jack: 1330, cola: 1470, cup: 1610 };
export const BarDrinks: React.FC<{ t: number; pourJ: number; pourC: number; mix: number; dbl: number; extra: number; overflow: number }> = ({ t, pourJ, pourC, mix, dbl, extra, overflow }) => {
  const top = BAR.top;
  // flasken vipper mod koppen og skænker
  const jRot = pourJ * 62;
  const cRot = pourC * -58;
  const cupX = DRINK.cup, cupY = top;
  const fill = clamp(pourJ * 0.45 + pourC * 0.5 + 0.05);
  // flaskehals efter rotation (lokal (0,-h))
  const neck = (bx: number, by: number, h: number, rotDeg: number): [number, number] => {
    const r = (rotDeg * Math.PI) / 180;
    return [bx + Math.sin(r) * h, by - Math.cos(r) * h];
  };
  const jh = 300, ch = 260;
  const jBase: [number, number] = [DRINK.jack + pourJ * 140, top - pourJ * 160];
  const cBase: [number, number] = [DRINK.cola + 300 * 0 + pourC * -0, top - pourC * 0];
  const cCol: [number, number] = [DRINK.cola + 0, top];
  const jn = neck(jBase[0], jBase[1], jh, jRot);
  void cBase;
  const cn = neck(cCol[0] + pourC * 330, top - pourC * 170, ch, cRot);
  return (
    <g>
      {/* ekstra flasker med stjernekastere (én pr. beat) */}
      {[0, 1, 2, 3, 4].map((i) => {
        const k = clamp(extra * 5 - i);
        if (k <= 0) return null;
        const bx = 1760 + i * 70;
        const pop = easeOut(k);
        return (
          <g key={i} transform={`translate(0,${(1 - pop) * 60})`} opacity={pop}>
            <Bottle x={bx} y={top} h={230} c={["#0e3a1a", "#3a0a14", "#2a2a08", "#0a1a3a", "#3a1a08"][i]} label="BRUT" lc="#d8c07a" />
            <Sparkler x={bx} y={top - 248} t={t} seed={i} />
          </g>
        );
      })}
      {/* overløb: skum der vælter ud af koppen */}
      {/* kop (dobbelt) */}
      <g transform={`translate(${cupX},${cupY})`}>
        <ellipse cx={0} cy={2} rx={70} ry={10} fill="#000" opacity={0.5} />
        {dbl > 0 && (
          <g transform={`translate(${(1 - easeOut(dbl)) * 120},${-(1 - easeOut(dbl)) * 40})`}>
            <path d="M-56,-150 L56,-150 L44,0 L-44,0Z" fill="#a8141e" />
          </g>
        )}
        <g transform={`translate(0,${dbl > 0 ? -16 * easeOut(dbl) : 0})`}>
          <path d="M-58,-160 L58,-160 L46,0 L-46,0Z" fill="#d0202c" />
          <path d="M-58,-160 L58,-160 L57,-142 L-57,-142Z" fill="#f4f0e8" />
          {[0, 1, 2].map((i) => <path key={i} d={`M-52,${-118 + i * 30} L52,${-118 + i * 30}`} stroke="#8a0a14" strokeWidth={3} opacity={0.5} />)}
          <path d="M-40,-138 L-32,-8" stroke="#ff9a9a" strokeWidth={8} opacity={0.5} />
          {/* væske */}
          <ellipse cx={0} cy={-142} rx={56} ry={10} fill={fill > 0.5 ? "#3a1a0a" : "#8a4a12"} opacity={fill > 0.08 ? 1 : 0} />
          {mix > 0 && (
            <g opacity={mix}>
              <path d={`M${-40},-142 A40 7 0 0 1 40,-142`} stroke="#d88a3a" strokeWidth={4} fill="none" transform={`rotate(${t * 400},0,-142)`} />
              <path d={`M${-24},-142 A24 4 0 0 1 24,-142`} stroke="#ffcf8a" strokeWidth={3} fill="none" transform={`rotate(${-t * 520},0,-142)`} />
            </g>
          )}
          {overflow > 0 && (
            <g>
              <path d={`M-62,-150 C-50,${-196 - overflow * 30} 50,${-196 - overflow * 30} 62,-150Z`} fill="#c08a52" />
              {[0, 1, 2].map((i) => (
                <path key={i} d={`M${-50 + i * 50},-150 C${-54 + i * 50},${-120 + overflow * 40} ${-48 + i * 50},${-60 + overflow * 60} ${-52 + i * 50},${-20 + overflow * 60}`} stroke="#c08a52" strokeWidth={12} strokeLinecap="round" opacity={clamp(overflow * 1.5 - i * 0.2)} fill="none" />
              ))}
            </g>
          )}
        </g>
      </g>
      {/* stråler fra flaskehalsen ned i koppen */}
      {pourJ > 0.6 && <path d={`M${jn[0]},${jn[1]} Q${(jn[0] + cupX) / 2},${jn[1] - 10} ${cupX - 6},${cupY - 140}`} stroke="#c8781a" strokeWidth={9} fill="none" opacity={0.9} />}
      {pourC > 0.6 && <path d={`M${cn[0]},${cn[1]} Q${(cn[0] + cupX) / 2},${cn[1] - 10} ${cupX + 8},${cupY - 140}`} stroke="#2a0e04" strokeWidth={9} fill="none" opacity={0.95} />}
      {/* Jack D (vipper) */}
      <g transform={`translate(${jBase[0]},${jBase[1]})`}>
        <Bottle x={0} y={0} h={jh} c="#5a2c0a" label="JACK D" sub="HONEY" lc="#f0e4c4" rot={jRot} />
      </g>
      {/* Cola */}
      <g transform={`translate(${cCol[0] + pourC * 330},${top - pourC * 170})`}>
        <Bottle x={0} y={0} h={ch} c="#1a0a06" label="COLA" lc="#c8101a" rot={cRot} />
      </g>
    </g>
  );
};

export const Sparkler: React.FC<{ x: number; y: number; t: number; seed: number }> = ({ x, y, t, seed }) => (
  <g>
    <line x1={x} y1={y + 20} x2={x} y2={y - 40} stroke="#888" strokeWidth={4} />
    <circle cx={x} cy={y - 44} r={60} fill="url(#rHot)" opacity={0.8} style={{ mixBlendMode: "screen" }} />
    {Array.from({ length: 16 }).map((_, i) => {
      const a = random(`sp${seed}${i}${Math.floor(t * 20)}`) * Math.PI * 2;
      const r = 20 + random(`sr${seed}${i}${Math.floor(t * 20)}`) * 70;
      return <line key={i} x1={x} y1={y - 44} x2={x + Math.cos(a) * r} y2={y - 44 + Math.sin(a) * r} stroke="#fff3c8" strokeWidth={2.5} opacity={0.85} />;
    })}
  </g>
);

/* ---------- D: telefon fladt på sofabordet ---------- */
const SQ = 0.5;
export const PHONE = { x: 3990, y: CT.y - 70 };
export type ChatMsg = { from: "me" | "her" | "pic"; txt: string; t: number; typeFrom?: number };
export const TablePhone: React.FC<{ t: number; mode: "profile" | "chat"; halo: number; msgs: ChatMsg[]; lit: number; zz: number; flash: number }> = ({ t, mode, halo, msgs, lit, zz, flash }) => {
  const W = 150, H = 300;
  const shown = msgs.filter((m) => t >= (m.typeFrom ?? m.t));
  return (
    <g>
      <ellipse cx={PHONE.x} cy={PHONE.y} rx={260} ry={260 * SQ} fill="url(#rBlue)" opacity={lit * 0.7} style={{ mixBlendMode: "screen" }} />
      <g transform={`translate(${PHONE.x + 6},${PHONE.y + 10}) scale(1,${SQ}) rotate(-8)`}>
        <rect x={-W / 2 - 6} y={-H / 2 - 6} width={W + 12} height={H + 12} rx={24} fill="#000" opacity={0.6} filter="url(#fBlur6)" />
      </g>
      <g transform={`translate(${PHONE.x},${PHONE.y + 7}) scale(1,${SQ}) rotate(-8)`}>
        <rect x={-W / 2} y={-H / 2} width={W} height={H} rx={22} fill="#2a2c34" />
      </g>
      <g transform={`translate(${PHONE.x},${PHONE.y}) scale(1,${SQ}) rotate(-8)`}>
        <rect x={-W / 2} y={-H / 2} width={W} height={H} rx={22} fill="#0b0b0e" stroke="#5a5e6a" strokeWidth={2} />
        <rect x={-W / 2 + 6} y={-H / 2 + 6} width={W - 12} height={H - 12} rx={17} fill="#0e1018" />
        <g opacity={lit}>
          {mode === "profile" ? (
            <g>
              <text x={0} y={-H / 2 + 34} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={13} fill="#fff">@hende.xo</text>
              <circle cx={0} cy={-40} r={44} fill="#c99272" />
              <path d="M-40,-46 C-44,-96 40,-100 42,-50 C30,-70 -20,-74 -40,-46Z" fill="#1a0f0a" />
              <path d="M-42,-48 C-50,0 -30,10 -40,40 L-20,40 C-30,10 -30,-20 -30,-40Z M42,-48 C50,0 30,10 40,40 L20,40 C30,10 30,-20 30,-40Z" fill="#1a0f0a" />
              <ellipse cx={-14} cy={-44} rx={5} ry={3} fill="#1a0a06" />
              <ellipse cx={14} cy={-44} rx={5} ry={3} fill="#1a0a06" />
              <path d="M-10,-20 Q0,-14 10,-20 Q0,-12 -10,-20Z" fill="#9a1824" />
              {/* glorie */}
              <g opacity={halo}>
                <ellipse cx={0} cy={-98} rx={38} ry={9} fill="none" stroke="#ffe9a0" strokeWidth={6} />
                <ellipse cx={0} cy={-98} rx={60} ry={30} fill="url(#rWarm)" opacity={0.8} style={{ mixBlendMode: "screen" }} />
                <path d="M-46,-30 C-90,-60 -96,-10 -70,10 C-84,-20 -70,-30 -46,-20Z M46,-30 C90,-60 96,-10 70,10 C84,-20 70,-30 46,-20Z" fill="#f6f2ff" opacity={0.9} />
              </g>
              <text x={0} y={40} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={11} fill="#cfd6e8">{halo > 0.5 ? "😇 god pige" : "hende ♡"}</text>
              {[0, 1, 2].map((i) => <rect key={i} x={-60 + i * 42} y={56} width={36} height={36} rx={4} fill={["#3a2a4a", "#4a2a2a", "#2a3a4a"][i]} />)}
              {[0, 1, 2].map((i) => <rect key={`b${i}`} x={-60 + i * 42} y={96} width={36} height={36} rx={4} fill={["#4a3a2a", "#2a2a4a", "#3a4a2a"][i]} />)}
            </g>
          ) : (
            <g>
              <rect x={-W / 2 + 6} y={-H / 2 + 6} width={W - 12} height={36} rx={17} fill="#171d30" />
              <circle cx={-48} cy={-H / 2 + 24} r={10} fill="#c99272" />
              <text x={-32} y={-H / 2 + 29} fontFamily="Anton" fontSize={14} fill="#fff">hende 🎃</text>
              {shown.slice(-5).map((m, i, arr) => {
                const yy = -H / 2 + 62 + i * 44 - (arr.length > 4 ? 0 : 0);
                const typing = m.typeFrom !== undefined && t < m.t;
                const n = typing ? Math.floor(clamp((t - (m.typeFrom ?? 0)) / Math.max(0.1, m.t - (m.typeFrom ?? 0))) * m.txt.length) : m.txt.length;
                const me = m.from !== "her";
                const w = Math.min(118, 16 + m.txt.length * 7.4);
                if (m.from === "pic")
                  return (
                    <g key={i} transform={`translate(${W / 2 - 14 - 70},${yy - 8})`}>
                      <rect width={70} height={52} rx={6} fill="#f2eee6" />
                      <ellipse cx={35} cy={34} rx={26} ry={10} fill="#cfc8e0" />
                      <text x={35} y={22} textAnchor="middle" fontFamily="SpaceMonoB" fontSize={9} fill="#3a3a48">😴 snap</text>
                    </g>
                  );
                return (
                  <g key={i}>
                    <rect x={me ? W / 2 - 14 - w : -W / 2 + 14} y={yy - 14} width={w} height={26} rx={12} fill={me ? "#2f7cf6" : "#2b2f3d"} opacity={typing ? 0.6 : 1} />
                    <text x={me ? W / 2 - 14 - w + 8 : -W / 2 + 22} y={yy + 4} fontFamily="SpaceMonoB" fontSize={11.5} fill="#fff">
                      {m.txt.slice(0, n)}{typing && Math.floor(t * 4) % 2 ? "|" : ""}
                    </text>
                  </g>
                );
              })}
              {zz > 0 && (
                <g opacity={zz}>
                  {[0, 1, 2].map((i) => (
                    <text key={i} x={10 + i * 18} y={110 - i * 22 - ((t * 30) % 20)} fontFamily="Anton" fontSize={18 + i * 6} fill="#9ab0ff">z</text>
                  ))}
                </g>
              )}
            </g>
          )}
        </g>
        <rect x={-W / 2} y={-H / 2} width={W} height={H} rx={22} fill="#fff" opacity={flash * 0.9} />
        <path d={`M${-W / 2 + 8},-20 L${-20},${-H / 2 + 8} L0,${-H / 2 + 8} L${-W / 2 + 8},20Z`} fill="#fff" opacity={0.06} />
      </g>
    </g>
  );
};

/* ---------- D: slikposer fulde af sedler ---------- */
export const BAGS = { x: 4330, y: CT.y - 70 };
export const MoneyBags: React.FC<{ t: number; pops: number[]; racks: number; echo: number }> = ({ t, pops, racks, echo }) => (
  <g>
    {[0, 1, 2].map((i) => {
      const k = easeOut(pops[i] ?? 0);
      if (k <= 0) return null;
      const bx = BAGS.x - 150 + i * 150;
      const sc = 0.4 + k * 0.6 + (k > 0.99 ? 0 : Math.sin(k * Math.PI) * 0.15);
      return (
        <g key={i} transform={`translate(${bx},${BAGS.y}) scale(${sc})`}>
          <ellipse cx={0} cy={6} rx={80} ry={14} fill="#000" opacity={0.5} />
          {i === 1 ? (
            <g>
              {/* græskar-spand */}
              <path d="M-74,-120 C-90,-60 -70,0 0,0 C70,0 90,-60 74,-120Z" fill="url(#gPumpkin)" />
              <path d="M-48,-80 L-30,-104 L-12,-80Z M12,-80 L30,-104 L48,-80Z M-40,-50 Q0,-20 40,-50 Q0,-36 -40,-50Z" fill="#2a0e02" />
              <path d="M-74,-120 Q0,-210 74,-120" stroke="#2a2a2a" strokeWidth={6} fill="none" />
            </g>
          ) : (
            <g>
              <path d="M-66,-150 L66,-150 L76,0 L-76,0Z" fill="#c8a878" />
              <path d="M-66,-150 L-50,-170 L50,-170 L66,-150Z" fill="#a8885a" />
              <text x={0} y={-60} textAnchor="middle" fontFamily="Anton" fontSize={34} fill="#5a3a1a">TRICK</text>
              <text x={0} y={-24} textAnchor="middle" fontFamily="Anton" fontSize={26} fill="#5a3a1a">OR TREAT</text>
            </g>
          )}
          {/* sedler der stikker op */}
          {[0, 1, 2, 3].map((j) => (
            <g key={j} transform={`translate(${-36 + j * 24},${-150 - k * 30}) rotate(${-20 + j * 13 + Math.sin(t * 3 + j) * 3})`}>
              <rect x={-22} y={-70} width={44} height={86} rx={3} fill="#7aa86a" stroke="#3a5a2a" strokeWidth={2} />
              <circle cx={0} cy={-28} r={11} fill="none" stroke="#3a5a2a" strokeWidth={2} />
            </g>
          ))}
        </g>
      );
    })}
    {/* bundter der flyver (racks) */}
    {racks > 0 &&
      Array.from({ length: 10 }).map((_, i) => {
        const a = random(`rk${i}`) * Math.PI - Math.PI;
        const d = easeOut(racks) * (160 + random(`rd${i}`) * 220);
        return (
          <g key={i} transform={`translate(${BAGS.x + Math.cos(a) * d},${BAGS.y - 160 + Math.sin(a) * d * 0.8 + racks * racks * 120}) rotate(${(random(`rr${i}`) - 0.5) * 200 * racks})`} opacity={1 - clamp((racks - 0.7) / 0.3)}>
            <rect x={-30} y={-14} width={60} height={28} rx={3} fill="#7aa86a" stroke="#3a5a2a" strokeWidth={2} />
            <rect x={-6} y={-14} width={12} height={28} fill="#e8dcc0" />
          </g>
        );
      })}
    {echo > 0 &&
      [1, 2].map((i) => (
        <g key={i} opacity={0.25 * echo} transform={`translate(${i * 40 * echo},${-i * 30 * echo})`}>
          <rect x={BAGS.x - 240} y={BAGS.y - 200} width={480} height={200} fill="#7aa86a" opacity={0.15} />
        </g>
      ))}
  </g>
);

/* ---------- røg der bliver til dæmoner ---------- */
export const Smoke: React.FC<{ x: number; y: number; t: number; t0: number; demons: number }> = ({ x, y, t, t0, demons }) => {
  if (t < t0) return null;
  const age = t - t0;
  return (
    <g>
      {Array.from({ length: 14 }).map((_, i) => {
        const a = age - i * 0.18;
        if (a < 0) return null;
        const yy = y - a * 140;
        const xx = x + Math.sin(a * 2 + i) * 40 + a * 20;
        const r = 20 + a * 40;
        return <circle key={i} cx={xx} cy={yy} r={r} fill="url(#rSmoke)" opacity={clamp(1 - a / 3.5) * 0.7} />;
      })}
      {/* dæmoner: røgskikkelser med røde øjne */}
      {demons > 0 &&
        [[-700, -40, 0.9], [380, -620, 0.9], [160, -900, 1.1], [560, -250, 0.85], [-560, 60, 0.8]].map(([dx, dy, s], i) => {
          const k = clamp(demons * 3 - i * 0.4);
          if (k <= 0) return null;
          const fx = x + dx, fy = y + dy + Math.sin(t * 1.5 + i) * 14;
          return (
            <g key={i} transform={`translate(${fx},${fy}) scale(${s * (0.7 + k * 0.3)})`} opacity={k * 0.85}>
              <path d="M-120,200 C-140,60 -110,-40 -60,-90 C-80,-150 -60,-200 -40,-220 C-30,-170 -10,-150 0,-150 C10,-150 30,-170 40,-220 C60,-200 80,-150 60,-90 C110,-40 140,60 120,200 C60,160 -60,160 -120,200Z" fill="#0a0408" opacity={0.75} />
              <path d="M-120,200 C-140,60 -110,-40 -60,-90 C-80,-150 -60,-200 -40,-220" stroke="#ff3a1a" strokeWidth={3} fill="none" opacity={0.35} />
              <circle cx={-26} cy={-80} r={26} fill="url(#rRedEye)" />
              <circle cx={26} cy={-80} r={26} fill="url(#rRedEye)" />
              <path d="M-30,-40 Q0,-20 30,-40" stroke="#ff3a1a" strokeWidth={4} fill="none" opacity={0.6} />
            </g>
          );
        })}
    </g>
  );
};

/* ---------- glimt (stjerne) ---------- */
export const Glint: React.FC<{ x: number; y: number; k: number; s?: number; col?: string }> = ({ x, y, k, s = 1, col = "#fff6d8" }) => {
  if (k <= 0) return null;
  const sc = s * Math.sin(clamp(k) * Math.PI);
  return (
    <g transform={`translate(${x},${y}) scale(${sc}) rotate(${k * 90})`}>
      <circle r={40} fill="url(#rWarm)" opacity={0.9} style={{ mixBlendMode: "screen" }} />
      <path d="M0,-60 L7,-7 L60,0 L7,7 L0,60 L-7,7 L-60,0 L-7,-7Z" fill={col} />
    </g>
  );
};

/* ---------- telefon-blitz fra publikum ---------- */
export const PhoneFlash: React.FC<{ x: number; y: number; k: number }> = ({ x, y, k }) =>
  k > 0 ? (
    <g>
      <rect x={x - 14} y={y - 26} width={28} height={52} rx={5} fill="#0b0b10" stroke="#555" strokeWidth={2} />
      <circle cx={x} cy={y - 12} r={160 * k} fill="url(#rWarm)" opacity={k} style={{ mixBlendMode: "screen" }} />
      <circle cx={x} cy={y - 12} r={14} fill="#fff" opacity={k} />
    </g>
  ) : null;
