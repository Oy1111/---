import React from "react";
import { at } from "../data/timing";
import { clamp, easeIn, easeOut, lin, pulseAt, rng } from "../lib";
import { Boot } from "../world/Boot";
import { Cam, camKeys, CK, Dust, Par, Snow } from "../world/fx";
import { Bird, Spool } from "../world/props";

/** Vinduet set indefra: gaden i sne udenfor, spejlvendt U·S·L i bladguld, rullegardin. */
export type WinState = {
  t: number;
  cam: Cam;
  blind?: number; // 0 = oppe, 1 = nede
  figX?: number; // hættefigur udenfor (x i sæt-rum), undefined = ingen
  figTilt?: number;
  figEyes?: number;
  fog?: number; // dug på ruden
  birds?: { sit: number; fly: number }; // fugle på karmen udenfor; fly 0..1 letter
  inside?: React.ReactNode;
  dawn?: number;
};

const WX = 110,
  WY = 640,
  WW = 860,
  WH = 900;

export const WindowSet: React.FC<WinState> = (st) => {
  const { t, cam } = st;
  const blind = st.blind ?? 0;
  const r = rng(4);
  return (
    <g>
      <defs>
        <clipPath id="winGlass">
          <rect x={WX} y={WY} width={WW} height={WH} />
        </clipPath>
        <linearGradient id="winSky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#070c1a" />
          <stop offset="1" stopColor="#1e2c4c" />
        </linearGradient>
        <linearGradient id="blindG" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#5a3a1c" />
          <stop offset="0.5" stopColor="#8a5a2c" />
          <stop offset="1" stopColor="#4a2c14" />
        </linearGradient>
      </defs>
      {/* ---- udenfor (bag glasset) ---- */}
      <g clipPath="url(#winGlass)">
        <Par c={cam} p={0.55}>
          <rect x={-400} y={0} width={1900} height={1900} fill="url(#winSky)" />
          {/* huse overfor */}
          {Array.from({ length: 6 }).map((_, i) => {
            const x = -200 + i * 260,
              h = 700 + (i % 3) * 120;
            return (
              <g key={i}>
                <rect x={x} y={1400 - h} width={240} height={h + 300} fill={i % 2 ? "#0d1324" : "#111a30"} />
                {Array.from({ length: 8 }).map((_, j) => (
                  <rect key={j} x={x + 30 + (j % 3) * 70} y={1400 - h + 60 + Math.floor(j / 3) * 150} width={40} height={70} fill={r() > 0.6 ? "#ffcf7a" : "#1a2440"} opacity={0.9} />
                ))}
              </g>
            );
          })}
          <circle cx={820} cy={760} r={60} fill="#f6f2e0" opacity={0.9} />
          <circle cx={820} cy={760} r={180} fill="url(#gGlow)" opacity={0.35} />
          {/* gadelygte */}
          <rect x={860} y={900} width={14} height={700} fill="#05070c" />
          <circle cx={867} cy={890} r={260} fill="url(#gGlow)" opacity={0.75} />
          <rect x={846} y={860} width={42} height={56} fill="#ffe2a0" />
          <ellipse cx={700} cy={1420} rx={420} ry={90} fill="#ffcf8a" opacity={0.35} filter="url(#b20)" />
          <rect x={-400} y={1400} width={1900} height={500} fill="#5a6684" />
          <rect x={-400} y={1400} width={1900} height={500} fill="url(#gCool)" opacity={0.5} />
        </Par>
        <Par c={cam} p={0.7}>
          <Snow t={t} n={60} seed={31} size={3} speed={90} />
        </Par>
        {/* hættefigur udenfor */}
        {st.figX !== undefined && (
          <Par c={cam} p={0.85}>
            <g transform={`translate(${st.figX},1180) rotate(${st.figTilt ?? 0})`}>
              <path d="M-170 600 C-170 300 -120 170 0 160 C120 170 170 300 170 600 Z" fill="#05060a" />
              <path d="M-110 40 C-110 -90 110 -90 110 40 C110 150 60 200 0 205 C-60 200 -110 150 -110 40 Z" fill="#070910" />
              <path d="M-80 60 C-70 -20 70 -20 80 60 C80 140 40 175 0 178 C-40 175 -80 140 -80 60 Z" fill="#000" />
              {(st.figEyes ?? 0) > 0 && (
                <g opacity={st.figEyes}>
                  <ellipse cx={-30} cy={70} rx={14} ry={6} fill="#ffe9b0" filter="url(#glow)" />
                  <ellipse cx={30} cy={70} rx={14} ry={6} fill="#ffe9b0" filter="url(#glow)" />
                </g>
              )}
              <path d="M-110 40 C-110 -90 110 -90 110 40" stroke="#ffcf7a" strokeOpacity={0.7} strokeWidth={8} fill="none" />
              <path d="M-170 600 C-170 300 -120 170 0 160 C120 170 170 300 170 600" stroke="#9cc0ff" strokeOpacity={0.6} strokeWidth={8} fill="none" />
              <path d="M-40 120 C-20 150 20 150 40 120" stroke="#ffcf7a" strokeOpacity={0.4} strokeWidth={5} fill="none" />
            </g>
          </Par>
        )}
        {/* fugle på karmen udenfor */}
        {st.birds && (
          <Par c={cam} p={0.95}>
            {[0, 1, 2, 3, 4].map((i) => {
              const fly = Math.max(0, st.birds!.fly * 1.4 - i * 0.1);
              const sit = clamp(st.birds!.sit * 5 - i);
              if (sit <= 0) return null;
              const bx = 210 + i * 160 + fly * (300 + i * 120) * (i % 2 ? 1 : 0.6);
              const by = 1488 - sit * 0 - fly * (700 + i * 90) - (1 - sit) * 200;
              return <Bird key={i} x={bx} y={by} s={Math.max(0.3, 0.95 - fly * 0.3)} fly={fly > 0.02} flap={t * 3.2 + i * 0.3} flip={i === 3} boots color="#565d74" />;
            })}
          </Par>
        )}
      </g>

      {/* ---- væg og vindueskarm (sæt-rum) ---- */}
      <Par c={cam} p={1}>
        <path d={`M-400 -400 L1480 -400 L1480 2400 L-400 2400 Z M${WX} ${WY} L${WX} ${WY + WH} L${WX + WW} ${WY + WH} L${WX + WW} ${WY} Z`} fill="url(#tPanel)" fillRule="evenodd" />
        <path d={`M-400 -400 L1480 -400 L1480 2400 L-400 2400 Z M${WX} ${WY} L${WX} ${WY + WH} L${WX + WW} ${WY + WH} L${WX + WW} ${WY} Z`} fill="#120a05" opacity={0.55} fillRule="evenodd" />
        {/* varmt lys fra værkstedet på væggen */}
        <ellipse cx={540} cy={1900} rx={900} ry={600} fill="url(#gLampPool)" opacity={0.8} style={{ mixBlendMode: "screen" }} />
        {/* glasrefleks + spejlvendt bladguld */}
        <g clipPath="url(#winGlass)">
          <path d={`M${WX} ${WY} L${WX + 260} ${WY} L${WX + 60} ${WY + WH} L${WX} ${WY + WH} Z`} fill="#fff" opacity={0.05} />
          <g transform="translate(540,900) scale(-1,1)" opacity={0.75}>
            {["U", "S", "L"].map((ch, i) => (
              <text key={ch} x={-210 + i * 210} y={0} textAnchor="middle" fontFamily="Anton" fontSize={150} fill="#b8862e" stroke="#3a2a10" strokeWidth={3}>
                {ch}
              </text>
            ))}
          </g>
          {/* dug */}
          {(st.fog ?? 0) > 0 && <ellipse cx={(st.figX ?? 600) + 0} cy={1270} rx={160 * (st.fog ?? 0)} ry={120 * (st.fog ?? 0)} fill="#dfe6f2" opacity={0.35} filter="url(#b20)" />}
          <path d={`M${WX} ${WY + WH} C300 ${WY + WH - 70} 500 ${WY + WH - 30} 700 ${WY + WH - 60} C820 ${WY + WH - 40} 900 ${WY + WH - 80} ${WX + WW} ${WY + WH - 50} L${WX + WW} ${WY + WH} Z`} fill="#e6eef8" opacity={0.28} />
        </g>
        {/* sprosser og karm */}
        <rect x={WX - 30} y={WY - 30} width={WW + 60} height={30} fill="#3a2414" />
        <rect x={WX - 30} y={WY} width={30} height={WH} fill="#3a2414" />
        <rect x={WX + WW} y={WY} width={30} height={WH} fill="#2a180c" />
        <rect x={WX + WW / 2 - 12} y={WY} width={24} height={WH} fill="#3a2414" />
        <rect x={WX} y={WY + 430} width={WW} height={22} fill="#3a2414" />
        {/* rullegardin */}
        <g>
          <rect x={WX - 20} y={WY - 70} width={WW + 40} height={50} rx={24} fill="url(#blindG)" />
          <rect x={WX - 10} y={WY - 24} width={WW + 20} height={blind * (WH + 20)} fill="url(#blindG)" />
          {blind > 0.02 && (
            <g>
              {Array.from({ length: 6 }).map((_, i) => (
                <line key={i} x1={WX - 10} x2={WX + WW + 10} y1={WY - 24 + ((i + 1) * blind * (WH + 20)) / 7} y2={WY - 24 + ((i + 1) * blind * (WH + 20)) / 7} stroke="#000" strokeOpacity={0.18} strokeWidth={3} />
              ))}
              <rect x={WX - 10} y={WY - 24 + blind * (WH + 20) - 26} width={WW + 20} height={26} fill="#2a180c" />
              <circle cx={540} cy={WY + blind * (WH + 20) + 20} r={18} fill="#c99536" />
              <text x={540} y={WY - 24 + blind * (WH + 20) - 300} textAnchor="middle" fontFamily="Anton" fontSize={130} letterSpacing={16} fill="#f2c14e" opacity={clamp(blind * 2 - 1)}>
                LUKKET
              </text>
            </g>
          )}
        </g>
        {/* karm (hylde) med ting */}
        <rect x={WX - 80} y={WY + WH} width={WW + 160} height={50} fill="#5a3418" />
        <rect x={WX - 80} y={WY + WH} width={WW + 160} height={10} fill="#d9a466" opacity={0.5} />
        <rect x={WX - 80} y={WY + WH + 50} width={WW + 160} height={20} fill="#000" opacity={0.45} />
        {st.inside}
      </Par>
      <Par c={cam} p={0.95}>
        <Dust t={t} x={100} y={900} w={880} h={800} n={24} seed={12} k={0.6} />
      </Par>
      {/* forgrund */}
      <Par c={cam} p={1.3} filter="url(#b8)">
        <Spool x={980} y={1820} s={2} color="#e8b23a" />
        <rect x={-300} y={1700} width={500} height={600} fill="#1a0e06" />
      </Par>
      {st.dawn ? <rect width={1080} height={1920} fill="#3a5a9a" opacity={st.dawn * 0.2} style={{ mixBlendMode: "screen" }} /> : null}
    </g>
  );
};

/** S2: "Hvis du kigger skævt på os, bror, du så væk" */
export const S2Window: React.FC<{ t: number }> = ({ t }) => {
  const tH = at(2, "Hvis");
  const tSk = at(2, "skævt");
  const tBror = at(2, "bror");
  const tV = at(2, "væk");
  const tDu2 = at(2, "du", 1);
  const keys: CK[] = [
    [9.99, 540, 1080, 1.0],
    [tH, 540, 1090, 1.02],
    [tSk, 640, 1180, 1.32],
    [tBror + 0.2, 650, 1190, 1.42],
    [tDu2, 600, 1150, 1.25],
    [tV, 540, 1110, 1.05],
    [14.3, 540, 1100, 1.12],
  ];
  const c = camKeys(t, keys, 0.8);
  const vd = t - tV;
  const shake = vd > 0 && vd < 0.45 ? Math.exp(-vd * 9) * 22 : 0;
  c.sx = Math.sin(t * 90) * shake;
  c.sy = Math.cos(t * 77) * shake;
  const walkIn = easeOut(lin(t, tH - 0.4, tSk - 0.1));
  const figX = 1250 - walkIn * 520;
  const tilt = easeOut(lin(t, tSk - 0.05, tSk + 0.25)) * -22;
  const blind = easeIn(lin(t, tV - 0.16, tV));
  const bounce = vd > 0 ? Math.sin(vd * 22) * Math.exp(-vd * 6) * 0.03 : 0;
  return (
    <WindowSet
      t={t}
      cam={c}
      blind={clamp(blind - bounce)}
      figX={vd > 0.05 ? undefined : figX}
      figTilt={tilt}
      figEyes={easeOut(lin(t, tSk, tSk + 0.2)) * (1 - pulseAt(t, tBror, 30) * 0)}
      fog={easeOut(lin(t, tBror - 0.3, tBror + 0.6))}
      inside={
        <g>
          <g transform="translate(150,1166) scale(0.58)">
            <Boot id="winBoot" tone={1} tag />
          </g>
          <ellipse cx={330} cy={1560} rx={200} ry={16} fill="#000" opacity={0.5} filter="url(#b5)" />
        </g>
      }
    />
  );
};
