import React from "react";
import { PAL, back, clamp, easeIn, easeInOut, easeOut, lerp, pulse, rnd, win } from "../lib";
import { wt } from "../data/timing";
import { Benz, Block, Phone, Puff, Room, Sky, Snow } from "../world/Env";
import { Bro, Face, Guest, Noah } from "../world/Noah";
import { SP, cam } from "./A";

/** Sko (side) – Prada-agtig sort læder med sølv-trekant */
const Shoe: React.FC<{ flip?: boolean }> = ({ flip }) => (
  <g transform={flip ? "scale(-1,1)" : ""}>
    <path d="M-260,0 C-270,-90 -200,-150 -110,-160 L60,-170 C120,-170 160,-120 230,-90 C290,-70 300,-30 290,0 Z" fill="url(#shoeG)" />
    <path d="M-110,-160 L60,-170 C90,-170 110,-150 120,-130 L-100,-120Z" fill="#26272e" />
    {[-60, -20, 20, 60].map((x) => (
      <line key={x} x1={x - 30} y1={-150} x2={x + 30} y2={-138} stroke="#d9d9de" strokeWidth="5" />
    ))}
    <rect x={-270} y={-10} width={570} height={34} rx={14} fill="#e9e6df" />
    <rect x={-270} y={14} width={570} height={10} rx={5} fill="#b9b4aa" />
    <path d="M-150,-90 L-90,-90 L-120,-40Z" fill="#cfd3dc" stroke="#fff" strokeWidth="3" />
    <path d="M-180,-120 C-100,-150 100,-150 220,-100" stroke="#fff" strokeWidth="4" opacity=".25" fill="none" />
  </g>
);

/** S10: Prada på min' fødder, som en tæmning – skoene træder i takt */
export const S10: React.FC<SP> = ({ t, lt, d }) => {
  const p = wt(10, "prada");
  const step = (i: number) => {
    const ph = (t - p + i * 0.33) % 0.66;
    return ph < 0.2 ? Math.sin((ph / 0.2) * Math.PI) * 60 : 0;
  };
  const z = lerp(1.15, 1, easeOut(lt / 0.5)) + pulse(t, p, 7) * 0.08;
  return (
    <g>
      <rect x={0} y={0} width={1080} height={1920} fill="#120f18" />
      <g transform={`translate(540,1300) scale(${z}) translate(-540,-1300)`}>
        {/* gulv */}
        <path d="M-200,1350 L1280,1350 L1280,2200 L-200,2200Z" fill="url(#floorG)" />
        {Array.from({ length: 9 }).map((_, i) => (
          <line key={i} x1={i * 140 - 40} y1={1350} x2={i * 260 - 500} y2={2200} stroke="#000" strokeWidth="4" opacity=".4" />
        ))}
        <ellipse cx={540} cy={1500} rx={520} ry={60} fill={PAL.amber} opacity=".12" filter="url(#soft30)" />
        {/* bukseben */}
        <rect x={160} y={400} width={300} height={step(0) > 0 ? 920 - step(0) : 920} fill="url(#pantsG)" transform={`translate(0,${-step(0)})`} />
        <rect x={620} y={400} width={300} height={920} fill="url(#pantsG)" transform={`translate(0,${-step(1)})`} />
        <g transform={`translate(300,${1440 - step(0)}) scale(.85)`}>
          <Shoe flip />
        </g>
        <g transform={`translate(780,${1440 - step(1)}) scale(.85)`}>
          <Shoe />
        </g>
        {/* refleks i gulvet */}
        <g transform="translate(0,2900) scale(1,-1)" opacity=".15">
          <g transform="translate(300,1440) scale(.85)"><Shoe flip /></g>
          <g transform="translate(780,1440) scale(.85)"><Shoe /></g>
        </g>
      </g>
      {/* tæmnings-pisk-spor */}
      {t > wt(10, "tæmning") - 0.1 && (
        <path d={`M100,1100 C300,${900 - (t - 28.8) * 400} 700,${1300 + (t - 28.8) * 300} 1000,950`} stroke={PAL.amber} strokeWidth="8" fill="none" opacity={clamp(1 - (t - wt(10, "tæmning")) * 1.5)} strokeDasharray="1200" strokeDashoffset={1200 - clamp((t - wt(10, "tæmning") + 0.1) * 5) * 1200} />
      )}
    </g>
  );
};

/** S11: 02:30, hvor giz'ne? Kun drenge her – flip-ur + værelse fyldt med fyre */
export const S11: React.FC<SP> = ({ t, lt, d }) => {
  const c0 = wt(11, "0230");
  const gz = wt(11, "gizne");
  const z = lerp(1.6, 0.72, easeInOut(win(t, gz - 0.6, gz)));
  const cy = lerp(700, 1160, easeInOut(win(t, gz - 0.6, gz)));
  const n = 9;
  return (
    <g>
      <g transform={cam(540, cy, z)}>
        <Room t={t} wall="#1e2132" dull={0.6} />
        {/* ur på væggen */}
        <g transform="translate(540,560)">
          <rect x={-250} y={-110} width={500} height={220} rx={24} fill="#0a0b10" stroke="#3a3f55" strokeWidth="8" />
          {["0", "2", ":", "3", "0"].map((ch, i) => {
            const fl = i === 3 || i === 4 ? easeOut(win(t, c0 - 0.1 + i * 0.05, c0 + 0.15 + i * 0.05)) : 1;
            return (
              <g key={i} transform={`translate(${-180 + i * 90},0) scale(1,${ch === ":" ? 1 : Math.max(0.05, Math.abs(Math.cos(fl * Math.PI)))})`}>
                {ch !== ":" && <rect x={-38} y={-80} width={76} height={160} rx={8} fill="#16181f" />}
                <text x={0} y={50} textAnchor="middle" fontFamily="SpaceMonoB" fontSize="130" fill={PAL.white}>
                  {fl < 0.5 && i === 3 ? "2" : fl < 0.5 && i === 4 ? "9" : ch}
                </text>
              </g>
            );
          })}
        </g>
        {Array.from({ length: n }).map((_, i) => (
          <Guest key={i} x={-60 + (i % 5) * 300 + (i > 4 ? 150 : 0)} y={i > 4 ? 1880 : 1660} s={i > 4 ? 1.15 : 0.9} t={t} seed={i + 9} cap={i % 2 === 0} col={i > 4 ? "#06070c" : "#10131e"} />
        ))}
      </g>
      {/* spørgsmålstegn */}
      {t > gz - 0.2 &&
        [0, 1, 2].map((i) => {
          const a = back(win(t, gz - 0.2 + i * 0.12, gz + 0.15 + i * 0.12));
          return (
            <text key={i} x={240 + i * 300} y={900 + (i % 2) * 120} textAnchor="middle" fontFamily="Anton" fontSize={170 * a} fill={PAL.pink} style={{ filter: "drop-shadow(0 0 16px #ff4f9a)" }}>
              ?
            </text>
          );
        })}
    </g>
  );
};

/** S12: Partytricks ude i køkkenet – flaske-flip, cups, alle kigger */
export const S12: React.FC<SP> = ({ t, lt, d }) => {
  const pt = wt(12, "partytricks");
  const kk = wt(12, "køkkenet");
  const se = wt(12, "se");
  const whip = easeInOut(win(t, pt - 0.1, pt + 0.25));
  const flipT = Math.max(0, t - se + 0.4);
  const by = flipT < 0.8 ? -Math.sin((flipT / 0.8) * Math.PI) * 420 : 0;
  const br = flipT < 0.8 ? (flipT / 0.8) * 720 : 720;
  const z = lerp(0.8, 0.95, easeInOut(lt / d));
  return (
    <g>
      <g transform={`translate(${(1 - whip) * -900},0)`}>
        <g transform={cam(540, 1180, z)}>
          {/* køkken */}
          <rect x={-800} y={-600} width={2700} height={2800} fill="#2c3a3c" />
          {Array.from({ length: 16 }).map((_, i) =>
            Array.from({ length: 8 }).map((_, j) => <rect key={`${i}${j}`} x={-200 + i * 90} y={600 + j * 90} width={84} height={84} fill="#dfe8e6" opacity=".09" />),
          )}
          <rect x={-200} y={380} width={1480} height={200} fill="#1c2628" />
          <rect x={-200} y={1300} width={1480} height={60} fill="#cfc8bb" />
          <rect x={-200} y={1360} width={1480} height={700} fill="#1a2224" />
          {[0, 1, 2, 3, 4].map((i) => (
            <rect key={i} x={-160 + i * 300} y={1400} width={270} height={600} rx={8} fill="#223033" stroke="#0e1415" strokeWidth="6" />
          ))}
          <rect x={420} y={250} width={240} height={120} fill={PAL.sodium} opacity=".6" filter="url(#soft14)" />
          {/* cups pyramide */}
          {[0, 1, 2].map((r) =>
            Array.from({ length: 3 - r }).map((_, c) => (
              <path key={`${r}${c}`} d="M-40,0 L40,0 L32,-90 L-32,-90Z" fill="#e8343f" transform={`translate(${780 + c * 90 + r * 45},${1300 - r * 92})`} />
            )),
          )}
          {/* flaske-flip */}
          <g transform={`translate(330,${1300 + by}) rotate(${br})`}>
            <path d="M-30,0 L-30,-120 C-30,-150 -12,-160 -12,-190 L-12,-230 L12,-230 L12,-190 C12,-160 30,-150 30,-120 L30,0Z" fill="#9fd0ff" opacity=".7" stroke="#e8f4ff" strokeWidth="4" />
            <rect x={-28} y={-60} width={56} height={60} fill="#5fa8ff" opacity=".6" />
          </g>
          {flipT > 0.8 && flipT < 1.4 && (
            <text x={330} y={1080} textAnchor="middle" fontFamily="Anton" fontSize="90" fill={PAL.amber}>
              HAHA
            </text>
          )}
          <Guest x={-20} y={1900} s={1.2} t={t} seed={21} cap col="#07080d" dance={flipT > 0.8 ? 0.6 : 0} />
          <g transform="translate(1000,1960) scale(.92)">
            <Noah t={t} hood={1} armL={{ a: 10, b: 5 }} armR={{ a: 10, b: 5 }} look={-0.7} mouth={flipT > 0.8 ? "smirk" : "closed"} />
          </g>
        </g>
      </g>
      {whip < 1 && whip > 0 && <rect x={0} y={0} width={1080} height={1920} fill="#fff" opacity={0.15 * Math.sin(whip * Math.PI)} />}
      {t > kk - 0.1 && t < kk + 0.5 && <rect x={0} y={0} width={1080} height={1920} fill={PAL.amber} opacity={0.08} />}
    </g>
  );
};

/** S13: Yeah, wait, du må være bindegal – spiral-hypnose */
export const S13: React.FC<SP> = ({ t, lt, d }) => {
  const bg = wt(13, "bindegal");
  const sp = easeOut(win(t, bg - 0.3, bg + 0.2));
  const z = lerp(1.5, 1.8, easeInOut(lt / d));
  return (
    <g>
      <rect x={0} y={0} width={1080} height={1920} fill="#100a1c" />
      <g transform={`translate(540,1180) rotate(${t * 220})`} opacity={0.25 + sp * 0.75}>
        {Array.from({ length: 14 }).map((_, i) => (
          <path key={i} d={`M0,0 ${Array.from({ length: 40 }).map((_, k) => `L${Math.cos(k * 0.3 + i * 0.449) * k * 34},${Math.sin(k * 0.3 + i * 0.449) * k * 34}`).join(" ")}`} stroke={i % 2 ? PAL.violet : PAL.pink} strokeWidth={26} fill="none" opacity=".75" />
        ))}
      </g>
      <g transform={`translate(540,1260) scale(${z}) rotate(${Math.sin(t * 5) * 4 * sp})`}>
        <circle r={230} fill="#000" opacity=".4" filter="url(#soft30)" />
        <Face t={t} look={0} eyes={sp > 0.5 ? "wide" : "normal"} mouth={t < 36.5 ? "talk" : "o"} />
        {sp > 0.4 &&
          [-31, 31].map((ex) => (
            <g key={ex} transform={`translate(${ex},-6) rotate(${t * 700})`}>
              <path d="M0,0 m-1,0 a1,1 0 1,1 2,0 a3,3 0 1,1 -6,0 a6,6 0 1,1 12,0 a9,9 0 1,1 -18,0" stroke={PAL.violet} strokeWidth="3" fill="none" />
            </g>
          ))}
      </g>
      {t > bg && (
        <g opacity={clamp(1 - (t - bg) * 0.6)}>
          {[0, 1, 2, 3, 4, 5].map((i) => {
            const a = i * 1.05 + t * 1.6;
            return <text key={i} x={540 + Math.cos(a) * 380} y={1260 + Math.sin(a) * 280} textAnchor="middle" fontFamily="Anton" fontSize="70" fill={PAL.amber}>★</text>;
          })}
        </g>
      )}
    </g>
  );
};

/** S14: DING, Snapchat fra min mest' loyal' – telefonen popper op (WOW) */
export const S14: React.FC<SP> = ({ t }) => {
  const dg = wt(14, "ding");
  const pop = back(win(t, dg - 0.08, dg + 0.25));
  const sh = pulse(t, dg, 6);
  return (
    <g>
      <rect x={0} y={0} width={1080} height={1920} fill="#0b0d16" />
      <circle cx={540} cy={1240} r={900 * pop} fill="#fffc00" opacity={0.18 * pop} filter="url(#soft30)" />
      {/* ringe */}
      {[0, 1, 2].map((i) => {
        const k = (t - dg - i * 0.15) * 1.6;
        if (k < 0 || k > 1) return null;
        return <circle key={i} cx={540} cy={1240} r={300 + k * 600} stroke="#fffc00" strokeWidth={14 * (1 - k)} fill="none" opacity={1 - k} />;
      })}
      <g transform={`translate(${540 + Math.sin(t * 80) * 14 * sh},${1260}) scale(${0.3 + pop * 0.62}) rotate(${(1 - pop) * -20 + Math.sin(t * 60) * 3 * sh})`}>
        <Phone>
          <rect x={-246} y={-506} width={492} height={1012} fill="#1b1e2b" />
          <text x={0} y={-330} textAnchor="middle" fontFamily="SpaceMonoB" fontSize="96" fill="#fff">02:47</text>
          <text x={0} y={-270} textAnchor="middle" fontFamily="Playfair" fontStyle="italic" fontSize="34" fill="#c9cde0">lørdag 17. januar</text>
          <g transform={`translate(0,${-80 + (1 - easeOut(win(t, dg, dg + 0.25))) * -200})`} opacity={easeOut(win(t, dg, dg + 0.2))}>
            <rect x={-220} y={-80} width={440} height={170} rx={30} fill="#fffc00" />
            <circle cx={-150} cy={5} r={44} fill="#fff" />
            <path d="M-150,-24 C-174,-24 -180,0 -178,20 L-190,30 L-170,30 C-160,40 -140,40 -130,30 L-110,30 L-122,20 C-120,0 -126,-24 -150,-24Z" fill="#111" />
            <text x={-86} y={-12} fontFamily="Anton" fontSize="40" fill="#111">NY SNAP</text>
            <text x={-86} y={40} fontFamily="Playfair" fontStyle="italic" fontSize="32" fill="#333">fra ♥ mest loyal</text>
          </g>
        </Phone>
      </g>
      {/* DING-stjerner */}
      {t > dg &&
        Array.from({ length: 16 }).map((_, i) => {
          const a = (i / 16) * Math.PI * 2;
          const r = (t - dg) * 1400;
          return <circle key={i} cx={540 + Math.cos(a) * r} cy={1240 + Math.sin(a) * r} r={10} fill="#fffc00" opacity={clamp(1 - (t - dg) * 1.4)} />;
        })}
    </g>
  );
};

/** S15: Okay ×3, jeg har ogs' tænkt på dig hel' dagen – Noah skriver tilbage */
export const S15: React.FC<SP> = ({ t, lt, d }) => {
  const jg = wt(15, "jeg");
  const dg = wt(15, "dagen");
  const typed = "har også tænkt på dig hele dagen";
  const n = Math.floor(clamp((t - jg) / (dg - jg + 0.2)) * typed.length);
  const ok = [wt(15, "okay", 0), wt(15, "okay", 1), wt(15, "okay", 2)];
  const z = lerp(0.95, 1.05, easeInOut(lt / d));
  return (
    <g>
      <rect x={0} y={0} width={1080} height={1920} fill="#0d0f18" />
      <g transform={`translate(540,1230) scale(${z})`}>
        <Phone>
          <rect x={-246} y={-506} width={492} height={1012} fill="#f4f2ee" />
          <rect x={-246} y={-506} width={492} height={120} fill="#fffc00" />
          <text x={0} y={-420} textAnchor="middle" fontFamily="Anton" fontSize="40" fill="#111">♥ mest loyal</text>
          {/* hendes billede/besked */}
          <rect x={-220} y={-360} width={250} height={70} rx={20} fill="#e3e1ec" />
          <text x={-200} y={-314} fontFamily="Playfair" fontStyle="italic" fontSize="30" fill="#333">hvor er du 👀</text>
          {/* OKAY-bobler */}
          {ok.map((o, i) =>
            t > o ? (
              <g key={i} transform={`translate(${210},${-250 + i * 80}) scale(${back(win(t, o, o + 0.2))})`}>
                <rect x={-160} y={-30} width={160} height={60} rx={20} fill="#3aa0ff" />
                <text x={-80} y={12} textAnchor="middle" fontFamily="Anton" fontSize="32" fill="#fff">okay</text>
              </g>
            ) : null,
          )}
          {n > 0 && (
            <g transform="translate(220,50)">
              <rect x={-420} y={-50} width={420} height={Math.ceil(n / 17) * 48 + 40} rx={24} fill="#3aa0ff" />
              {[0, 1].map((r) => (
                <text key={r} x={-396} y={0 + r * 48} fontFamily="Playfair" fontStyle="italic" fontSize="34" fill="#fff">
                  {typed.slice(r * 17, Math.min(n, (r + 1) * 17))}
                </text>
              ))}
            </g>
          )}
          {/* tastatur */}
          <rect x={-246} y={220} width={492} height={290} fill="#d6d4de" />
          {Array.from({ length: 3 }).map((_, r) =>
            Array.from({ length: 10 - r }).map((_, c) => {
              const hit = Math.floor(t * 12) % 23 === (r * 10 + c) % 23 && t > jg && t < dg + 0.2;
              return <rect key={`${r}${c}`} x={-236 + c * 48 + r * 24} y={240 + r * 76} width={42} height={64} rx={8} fill={hit ? "#9fa3b5" : "#fff"} />;
            }),
          )}
        </Phone>
      </g>
      {/* hjerter */}
      {t > dg - 0.1 &&
        Array.from({ length: 10 }).map((_, i) => {
          const k = t - dg + 0.1 - i * 0.06;
          if (k < 0) return null;
          return (
            <text key={i} x={200 + rnd(`hx${i}`) * 680 + Math.sin(k * 4 + i) * 30} y={1500 - k * 600} textAnchor="middle" fontSize={50 + rnd(`hs${i}`) * 50} fill={PAL.pink} opacity={clamp(1 - k * 0.8)}>
              ♥
            </text>
          );
        })}
    </g>
  );
};

/** S16: Du ved, de ting hun sender, bror – hun er insane (Noahs reaktion) */
export const S16: React.FC<SP> = ({ t, lt, d }) => {
  const ins = wt(16, "insane");
  const sh = pulse(t, ins, 4);
  const z = lerp(0.9, 1.05, easeInOut(lt / d)) + pulse(t, ins, 6) * 0.15;
  return (
    <g>
      <rect x={0} y={0} width={1080} height={1920} fill="#120a14" />
      <circle cx={540} cy={1100} r={700} fill={PAL.pink} opacity={0.1 + sh * 0.3} filter="url(#soft30)" />
      <g transform={`translate(${540 + Math.sin(t * 70) * sh * 18},${1960}) scale(${z})`}>
        <g transform="translate(-380,0) scale(.8)">
          <Bro t={t} armUp={easeOut(win(t, ins - 0.2, ins + 0.2)) * 0.5} />
        </g>
        <g transform="translate(120,0) scale(1.05)">
          <Noah t={t} hood={1} armR={{ a: -22, b: -112, item: "phone" }} armL={{ a: 10, b: 5 }} phoneGlow={1} look={-0.5} eyes={t > ins - 0.1 ? "wide" : "normal"} mouth={t > ins ? "o" : t > wt(16, "du") ? "talk" : "closed"} />
        </g>
      </g>
      {t > ins - 0.05 &&
        ["🔥", "🔥", "😳", "🔥", "💀"].map((e, i) => {
          const k = easeOut(win(t, ins - 0.05 + i * 0.07, ins + 0.3 + i * 0.07));
          const pos = [[150, 820], [930, 760], [960, 1080], [110, 1150], [880, 1400]][i];
          return (
            <text key={i} x={540 + (pos[0] - 540) * k} y={1000 + (pos[1] - 1000) * k} textAnchor="middle" fontSize={120 * k}>
              {e}
            </text>
          );
        })}
    </g>
  );
};

/** S17: Jeg tror de' et par stykker ved… lige der ved stjernen – kort med rute + stjerne */
export const S17: React.FC<SP> = ({ t, lt, d }) => {
  const st = wt(18, "stjernen");
  const pr = wt(17, "par");
  const zoomOut = easeInOut(win(t, 46.6, 48.2));
  const z = lerp(1.6, 1, zoomOut) + pulse(t, st, 6) * 0.12;
  const star = back(win(t, st - 0.1, st + 0.3));
  const route = easeInOut(win(t, 49.3, 51.2));
  const roads = [
    "M-200,300 C200,360 500,240 1300,320",
    "M-200,900 C300,820 700,980 1300,880",
    "M120,-200 C200,600 80,1400 180,2300",
    "M760,-200 C700,700 860,1500 780,2300",
    "M-200,1500 C400,1420 800,1600 1300,1480",
    "M-100,2000 C500,1100 600,700 1300,-100",
  ];
  return (
    <g>
      <rect x={0} y={0} width={1080} height={1920} fill="#0a1020" />
      <g transform={`translate(540,1200) scale(${z}) translate(-540,-1100)`}>
        {/* kort */}
        <rect x={-400} y={-400} width={1900} height={2900} fill="#111a2e" />
        {[
          [80, 380, 260, 380],
          [420, 1000, 320, 320],
          [820, 420, 280, 380],
          [240, 1580, 420, 260],
          [860, 1000, 260, 380],
        ].map(([x, y, w, h], i) => (
          <rect key={i} x={x} y={y} width={w} height={h} rx={20} fill={i === 3 ? "#163323" : "#16213a"} />
        ))}
        <path d="M-200,1250 C200,1200 300,1300 700,1240 S1100,1180 1300,1220" stroke="#173a6a" strokeWidth="70" fill="none" />
        {roads.map((r, i) => (
          <path key={i} d={r} stroke="#2a3a5c" strokeWidth={i === 5 ? 34 : 22} fill="none" />
        ))}
        <text x={270} y={1720} fontFamily="Anton" fontSize="44" fill="#4f6a96" opacity=".8">FRB</text>
        <text x={830} y={640} fontFamily="Anton" fontSize="44" fill="#4f6a96" opacity=".8">KBH N</text>
        {/* rute */}
        <path d="M900,700 C760,900 600,1100 380,1640" stroke={PAL.ice} strokeWidth="16" fill="none" strokeLinecap="round" strokeDasharray="1300" strokeDashoffset={1300 * (1 - route)} style={{ filter: `drop-shadow(0 0 10px ${PAL.ice})` }} />
        <circle cx={900} cy={700} r={22} fill={PAL.ice} />
        {/* par stykker = prikker ved stjernen */}
        {Array.from({ length: 5 }).map((_, i) => {
          const a = back(win(t, pr - 0.1 + i * 0.08, pr + 0.2 + i * 0.08));
          return <circle key={i} cx={380 + Math.cos(i * 1.3) * 90} cy={1640 + Math.sin(i * 1.3) * 70} r={18 * a} fill={PAL.pink} stroke="#fff" strokeWidth="4" />;
        })}
        {/* stjernen */}
        <g transform={`translate(380,1600) scale(${star}) rotate(${(1 - star) * 90})`}>
          <circle r={140} fill={PAL.amber} opacity=".25" filter="url(#soft14)" />
          <path d="M0,-90 L24,-28 L90,-28 L36,12 L56,78 L0,38 L-56,78 L-36,12 L-90,-28 L-24,-28Z" fill={PAL.amber} stroke="#fff" strokeWidth="6" />
        </g>
      </g>
    </g>
  );
};

/** S18: Yeah? Jamen bror, la' os beek – la' os hop' – de hopper i Benz'en og kører mod Frb */
export const S18: React.FC<SP> = ({ t, lt, d }) => {
  const hp = wt(20, "hop");
  const hp2 = wt(21, "hop");
  const walk = easeInOut(win(t, 51.5, hp - 0.1));
  const inCar = t > hp - 0.05;
  const drive = easeIn(win(t, hp2 - 0.25, 55));
  const z = lerp(0.6, 0.5, easeInOut(lt / d)) + pulse(t, hp, 6) * 0.06 + pulse(t, hp2, 6) * 0.08;
  const carX = 380 - drive * 1800;
  return (
    <g>
      <Sky />
      <g transform={cam(lerp(560, 300, drive), 1260, z)}>
        <Block x={-900} y={1500} w={700} h={1500} t={t} seed="e" col="#161b2e" />
        <Block x={-180} y={1500} w={760} h={1750} t={t} seed="b" col="#1d2238" party={1} partyWin={[3, 3]} />
        <Block x={600} y={1500} w={700} h={1400} t={t} seed="f" col="#151a2b" />
        <rect x={-1600} y={1500} width={3600} height={120} fill="#c9d4e8" />
        <rect x={-1600} y={1620} width={3600} height={1200} fill="#0c0f18" />
        {/* vejskilt mod Frb */}
        <g transform="translate(-380,1240)">
          <rect x={-8} y={0} width={16} height={270} fill="#0a0c12" />
          <path d="M-210,-110 L170,-110 L230,-60 L170,-10 L-210,-10Z" fill="#1f5fbf" stroke="#fff" strokeWidth="6" transform="scale(-1,1)" />
          <text x={0} y={-42} textAnchor="middle" fontFamily="Anton" fontSize="54" fill="#fff">← FRB</text>
        </g>
        <g transform={`translate(${carX},1800) scale(.75)`}>
          <Benz t={t} door={inCar ? 0 : walk} wheelRot={drive * -3000} />
        </g>
        {!inCar && (
          <>
            <g transform={`translate(${lerp(1000, 450, walk)},1840) scale(.62)`}>
              <Noah t={t} hood={1} walk={walk < 1 ? t * 9 : undefined} armL={{ a: 10, b: 5 }} armR={t > wt(19, "yeah") ? { a: 150, b: 10 } : { a: 10, b: 5 }} look={-0.6} mouth="talk" />
            </g>
            <g transform={`translate(${lerp(1300, 700, walk)},1840) scale(.6)`}>
              <Bro t={t} walk={walk < 1 ? t * 9 + 1 : undefined} />
            </g>
          </>
        )}
        {/* udstødning */}
        {inCar && [0, 1, 2, 3].map((i) => <Puff key={i} x={carX + 420} y={1760} t={t} t0={hp + i * 0.25} s={1.5} col="#9aa4b8" />)}
      </g>
      <Snow t={t} wind={drive * 400} />
    </g>
  );
};
