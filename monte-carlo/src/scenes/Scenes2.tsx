import React from "react";
import { AbsoluteFill, Img } from "remotion";
import { Card, Chip, Coin, Cutout, LogoFoil, Roulette, Sparkles } from "../c/Props";
import { C, GOLD, at, back, beatPulse, clamp, easeIn, easeOut, foil, img, lerp, rnd, smooth, wf, wt } from "../lib";
import { SP, abs, centered } from "./Scenes1";

/** 10 · "Kommer lig' fra bunden, brormand, de ved ikk', hva' der' i det" — elevatoren kører fra betonen (B) op til kasinoet (MC) */
export const S_Lift: React.FC<SP> = ({ t }) => {
  const t0 = wt(10, 0), t1 = wt(10, -1) + 0.3;
  const rise = smooth((t - wf(10, "bund") + 0.1) / (t1 - wf(10, "bund")));
  const camY = lerp(0, 2200, rise);
  const floors = ["B", "1", "2", "3", "4", "MC"];
  const fl = Math.min(5, Math.floor(rise * 5.99));
  return (
    <AbsoluteFill>
      {/* skakten: beton forneden, guld foroven */}
      <div style={{ position: "absolute", left: 0, width: 1080, top: -2200 + camY, height: 4200 }}>
        <div style={{ position: "absolute", left: 0, right: 0, top: 2200, height: 2000, background: "linear-gradient(180deg,#4a4d50,#2b2d30)" }}>
          {Array.from({ length: 30 }).map((_, i) => <div key={i} style={abs(0, i * 70, { width: 1080, height: 2, background: "#00000030" })} />)}
          <div style={abs(110, 1300, { fontFamily: "Cinzel900", fontSize: 120, color: "#ffffff18", transform: "rotate(-8deg)" })}>BLOKKEN</div>
        </div>
        <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 2200, background: "linear-gradient(180deg,#0d5a3c,#063524)" }}>
          {Array.from({ length: 9 }).map((_, i) => <div key={i} style={abs(80 + i * 115, 0, { width: 6, height: 2200, background: GOLD, opacity: 0.35 })} />)}
          <div style={abs(540, 1480, { transform: "translateX(-50%)", fontFamily: "Cinzel900", fontSize: 90, letterSpacing: 10, backgroundImage: GOLD, WebkitBackgroundClip: "text", color: "transparent" })}>CASINO</div>
        </div>
      </div>
      {/* etage-viser (art deco) */}
      <div style={centered(540, 760, { width: 420, height: 210, borderRadius: "210px 210px 0 0", background: "linear-gradient(180deg,#2a1a06,#120a02)", border: "8px solid #c99434", overflow: "hidden" })}>
        {floors.map((f, i) => {
          const a = Math.PI + (i / 5) * Math.PI;
          return <div key={i} style={centered(210 + Math.cos(a) * 160, 200 + Math.sin(a) * 160, { fontFamily: "Cinzel900", fontSize: 34, color: i === fl ? "#fff3b0" : "#7a5a20", textShadow: i === fl ? "0 0 14px #ffd75a" : undefined })}>{f}</div>;
        })}
        <div style={{ position: "absolute", left: 207, top: 70, width: 6, height: 130, background: C.red, transformOrigin: "3px 130px", transform: `rotate(${-90 + rise * 180}deg)` }} />
      </div>
      {/* elevatoren med dem i */}
      <div style={centered(540, 1380, { width: 760, height: 900, border: "10px solid #c99434", borderRadius: 16, background: "linear-gradient(180deg,rgba(255,220,140,.12),rgba(255,220,140,.03))", overflow: "hidden", boxShadow: "0 0 60px rgba(255,200,100,.25)" })}>
        {Array.from({ length: 7 }).map((_, i) => <div key={i} style={abs(i * 120 + 20, 0, { width: 4, height: 900, background: "#c9943466" })} />)}
        <div style={abs(-20, 900 - 760)}><Cutout who="jim" h={760} gold={1 - rise} /></div>
        <div style={abs(380, 900 - 800)}><Cutout who="fouli" h={800} gold={1 - rise} /></div>
      </div>
    </AbsoluteFill>
  );
};

/** 11 · "Så vi træder ind på klubben fuldt klædt, Valentino" — rød løber, fløjlsreb, dørene går op, Valentino-logoet i guld */
export const S_Club: React.FC<SP> = ({ t }) => {
  const t0 = wt(11, 0), tTr = wf(11, "træd"), tVa = wf(11, "valent");
  const walk = smooth((t - tTr) / (tVa - tTr + 0.4));
  const doors = easeOut((t - tTr) / 0.8);
  const bp = beatPulse(t);
  return (
    <AbsoluteFill>
      {/* facade + døre */}
      <div style={centered(540, 1000, { width: 760, height: 760, background: "linear-gradient(180deg,#f3e7c8,#d8c7a0)", borderRadius: "380px 380px 0 0", boxShadow: "0 30px 50px rgba(0,0,0,.5)" })}>
        <div style={{ position: "absolute", left: 150, right: 150, bottom: 0, top: 150, borderRadius: "230px 230px 0 0", background: "radial-gradient(circle at 50% 70%,#fff3c4,#e9b85a 40%,#6b3a0a)", overflow: "hidden" }}>
          <div style={{ position: "absolute", left: 0, top: 0, bottom: 0, width: "50%", background: "linear-gradient(90deg,#5a0a16,#8c1424)", transform: `translateX(${-doors * 100}%)`, borderRight: "4px solid #c99434" }} />
          <div style={{ position: "absolute", right: 0, top: 0, bottom: 0, width: "50%", background: "linear-gradient(270deg,#5a0a16,#8c1424)", transform: `translateX(${doors * 100}%)`, borderLeft: "4px solid #c99434" }} />
        </div>
        <LogoFoil src="valentino.svg" w={440} h={210} sweep={((t - tVa) * 0.9) % 1.6} style={{ position: "absolute", left: 160, top: -10, transform: `scale(${t > tVa - 0.05 ? back((t - tVa + 0.05) / 0.35) : 0})` }} />
      </div>
      {/* rød løber i perspektiv */}
      <div style={{ position: "absolute", left: 0, right: 0, top: 1380, height: 540, background: "#2a0d08" }}>
        <div style={{ position: "absolute", left: 0, right: 0, top: 0, bottom: 0, background: `linear-gradient(180deg,${C.redD},${C.red})`, clipPath: "polygon(40% 0,60% 0,95% 100%,5% 100%)" }} />
      </div>
      {/* fløjlsreb */}
      {[-1, 1].map((s) => (
        <svg key={s} width={1080} height={600} style={{ position: "absolute", left: 0, top: 1320 }}>
          {[0, 1, 2].map((i) => {
            const x0 = 540 + s * (150 + i * 120), x1 = 540 + s * (150 + (i + 1) * 120), y0 = 120 + i * 140, y1 = 120 + (i + 1) * 140;
            return <path key={i} d={`M ${x0} ${y0} Q ${(x0 + x1) / 2} ${(y0 + y1) / 2 + 70} ${x1} ${y1}`} stroke="#8c1424" strokeWidth={14} fill="none" />;
          })}
          {[0, 1, 2, 3].map((i) => <rect key={i} x={540 + s * (150 + i * 120) - 8} y={120 + i * 140 - 100} width={16} height={110} fill="url(#none)" style={{ fill: "#d9ae55" }} />)}
        </svg>
      ))}
      {/* de to går ind mod døren (set bagfra = mindre og mindre) */}
      <div style={abs(lerp(60, 300, walk), lerp(1920 - 900, 1100, walk), { transform: `scale(${lerp(1, 0.5, walk)})`, transformOrigin: "top left" })}><Cutout who="jim" h={900} /></div>
      <div style={abs(lerp(560, 520, walk), lerp(1920 - 960, 1080, walk), { transform: `scale(${lerp(1, 0.5, walk)})`, transformOrigin: "top left" })}><Cutout who="fouli" h={960} /></div>
      {/* paparazzi-blitz */}
      {Array.from({ length: 6 }).map((_, i) => {
        const ft = tTr + i * 0.27, d = t - ft;
        if (d < 0 || d > 0.2) return null;
        return <div key={i} style={centered(rnd("px" + i) > 0.5 ? 100 : 980, 1200 + rnd("py" + i) * 500, { width: 300, height: 300, borderRadius: "50%", background: "radial-gradient(circle,#fff,rgba(255,255,255,0))", opacity: 1 - d / 0.2 })} />;
      })}
      <AbsoluteFill style={{ background: `rgba(255,240,200,${bp * 0.06})` }} />
    </AbsoluteFill>
  );
};

/** 12-14 · "Eh-eh-eh-ey / Stadig på den blok, for de ved, vi går all in / Eh-eh-eh-ey" — kort-ekko, så skubbes alle jetoner ind: ALL IN */
export const S_AllIn: React.FC<SP> = ({ t }) => {
  const tE1 = wt(12, 0), tBl = wt(13, 0), tAll = wf(13, "all"), tE2 = wt(14, 0);
  const eh = (t0: number) => Math.min(4, Math.floor((t - t0) / 0.22) + 1);
  const n1 = t < tBl ? eh(tE1) : 4;
  const push = easeIn((t - tAll + 0.15) / 0.45);
  const bp = beatPulse(t);
  const stacks = Array.from({ length: 8 }).map((_, i) => {
    const a = (i / 8) * Math.PI * 2 + 0.3;
    const sx = 540 + Math.cos(a) * 430, sy = 1300 + Math.sin(a) * 380;
    return [lerp(sx, 540 + Math.cos(a) * 90, push), lerp(sy, 1300 + Math.sin(a) * 70, push)];
  });
  return (
    <AbsoluteFill>
      {t < tBl + 0.3 && Array.from({ length: n1 }).map((_, i) => (
        <div key={i} style={centered(540 + (i - (n1 - 1) / 2) * 190, 1220, { transform: `translate(-50%,-50%) rotate(${(i - 1.5) * 8}deg)`, opacity: 1 - clamp((t - tBl) / 0.3) })}>
          <Card who={i % 2 ? "jim" : "fouli"} w={260} suit={(["♠", "♥", "♣", "♦"] as const)[i]} flip={clamp((t - tE1 - i * 0.22) / 0.15) * 2 - 1} sweep={0.5} />
        </div>
      ))}
      {t > tBl && (
        <>
          {/* bordets felt-markering */}
          <div style={centered(540, 1300, { width: 300, height: 300, borderRadius: "50%", border: "4px solid #e3b55288", opacity: clamp((t - tBl) / 0.3) })} />
          {stacks.map(([x, y], i) => (
            <div key={i} style={centered(x, y)}>
              {Array.from({ length: 6 + (i % 3) }).map((_, j) => (
                <div key={j} style={{ position: "absolute", left: -70, top: -j * 20 - (t > tE2 ? bp * (j * 6) : 0) }}>
                  <Chip d={140} tilt={0.45} col={[C.red, "#141414", "#0f6b42", "#1d4ed8"][i % 4]} label={j === 5 + (i % 3) ? "1K" : ""} />
                </div>
              ))}
            </div>
          ))}
          {push > 0.9 && (
            <div style={centered(540, 860, { transform: `translate(-50%,-50%) scale(${back((t - tAll - 0.3) / 0.3) * (1 + bp * 0.06)})`, padding: "18px 60px", borderRadius: 16, background: `linear-gradient(180deg,${C.red},${C.redD})`, border: "6px solid #e3b552", boxShadow: "0 0 60px rgba(200,16,46,.6)" })}>
              <div style={{ fontFamily: "Cinzel900", fontSize: 120, letterSpacing: 8, backgroundImage: foil((t * 0.8) % 1.4), WebkitBackgroundClip: "text", color: "transparent", whiteSpace: "nowrap" }}>ALL IN</div>
            </div>
          )}
          <div style={abs(-80, 1920 - 520 * easeOut((t - tBl) / 0.4))}><Cutout who="fouli" h={520} /></div>
        </>
      )}
      <Sparkles t={t} n={20} seed="ai" o={clamp((t - tAll - 0.3) * 3)} />
    </AbsoluteFill>
  );
};

/** 15 · "Stopper ikk', før vi har fucking overtaget det (Ha)" — de to konger får kroner på "overtaget" */
export const S_Crown: React.FC<SP> = ({ t }) => {
  const t0 = wt(15, 0), tOv = wf(15, "overt");
  const crown = easeOut((t - tOv) / 0.35);
  const bp = beatPulse(t);
  return (
    <AbsoluteFill>
      {Array.from({ length: 14 }).map((_, i) => (
        <div key={i} style={{ position: "absolute", left: 540, top: 1200, width: 1600, height: 60, transformOrigin: "0 50%", transform: `rotate(${i * (360 / 14) + t * 12}deg)`, background: "linear-gradient(90deg,rgba(255,220,140,.22),transparent 70%)", opacity: crown }} />
      ))}
      <div style={centered(330, 1230 - bp * 10, { transform: `translate(-50%,-50%) rotate(-7deg) scale(${back((t - t0) / 0.4)})` })}>
        <Card who="fouli" w={400} suit="♠" name="FOULI" crown={crown} sweep={(t * 0.7) % 1.4} />
      </div>
      <div style={centered(750, 1250 - bp * 10, { transform: `translate(-50%,-50%) rotate(7deg) scale(${back((t - t0 - 0.15) / 0.4)})` })}>
        <Card who="jim" w={400} suit="♥" name="JIMILIAN" crown={clamp(crown * 1.2 - 0.1)} sweep={(t * 0.7 + 0.4) % 1.4} />
      </div>
      <Sparkles t={t} n={30} seed="cr" o={crown} />
    </AbsoluteFill>
  );
};

/** 16 · "YSL, Salvatore Ferragamo" — YSL-monogrammet i guld, Ferragamo-signaturen skrives på et skolåg, indkøbsposer falder */
export const S_Brands: React.FC<SP> = ({ t }) => {
  const tY = wt(16, 0), tSa = wf(16, "salv");
  const y = back((t - tY + 0.05) / 0.35);
  const write = clamp((t - tSa) / 1.1);
  return (
    <AbsoluteFill>
      {/* indkøbsposer */}
      {[0, 1, 2].map((i) => {
        const d = t - tY - 0.3 - i * 0.2;
        const yy = Math.min(1640, 700 + Math.max(0, d) * 1600 + 600 * Math.max(0, d) ** 2);
        if (d < 0) return null;
        return (
          <div key={i} style={centered([200, 880, 540][i], yy, { width: 230, height: 270, background: i === 1 ? "#111" : C.cream, borderRadius: 6, transform: `translate(-50%,-50%) rotate(${[-10, 9, 0][i]}deg)`, boxShadow: "0 20px 30px rgba(0,0,0,.5)" })}>
            <div style={{ position: "absolute", left: 60, top: -60, width: 110, height: 90, border: `8px solid ${i === 1 ? "#333" : "#cdbf9c"}`, borderBottom: "none", borderRadius: "60px 60px 0 0" }} />
            <LogoFoil src={i === 1 ? "ysl.svg" : "rolex.svg"} w={150} h={150} sweep={0.5} color={i === 1 ? GOLD : "#0b5d3b"} style={{ margin: "60px auto 0" }} />
          </div>
        );
      })}
      {/* YSL monogram */}
      <div style={centered(540, 900, { transform: `translate(-50%,-50%) scale(${y * (1 - 0.35 * smooth((t - tSa) / 0.4))}) translateY(${-smooth((t - tSa) / 0.4) * 160}px)` })}>
        <LogoFoil src="ysl.svg" w={360} h={540} sweep={((t - tY) * 0.9) % 1.6} />
      </div>
      {/* Ferragamo-skolåg med signaturen */}
      <div style={centered(540, 1230, { width: 860, height: 300, background: "linear-gradient(180deg,#f7efdc,#e6d7b3)", borderRadius: 10, transform: `translate(-50%,-50%) scale(${back((t - tSa + 0.1) / 0.3)}) rotate(-2deg)`, boxShadow: "0 30px 40px rgba(0,0,0,.55)", overflow: "hidden" })}>
        <div style={{ position: "absolute", inset: 0, clipPath: `inset(0 ${100 - write * 100}% 0 0)` }}>
          <Img src={img("ferragamo.svg")} style={{ position: "absolute", left: -60, top: -330, width: 960 }} />
        </div>
        <div style={{ position: "absolute", left: `${write * 100}%`, top: 120, width: 14, height: 14, borderRadius: 7, background: "#fff", boxShadow: "0 0 20px 8px #ffd75a", opacity: write < 1 ? 1 : 0 }} />
      </div>
    </AbsoluteFill>
  );
};

/** 17 · "Kommer direkte fra Milano" — tricolore-wipe + boardingkort MXP → MCM */
export const S_Milano: React.FC<SP> = ({ t }) => {
  const t0 = wt(17, 0), tMi = wf(17, "milan");
  const wipe = easeOut((t - t0) / 0.5);
  const pass = back((t - tMi + 0.15) / 0.4);
  const plane = clamp((t - tMi) / 1.4);
  return (
    <AbsoluteFill>
      {["#009246", "#f1f2f1", "#ce2b37"].map((c, i) => (
        <div key={i} style={{ position: "absolute", top: 640, height: 1240, left: 60 + i * 320, width: 320, background: c, opacity: 0.9, transform: `translateY(${(1 - easeOut((t - t0 - i * 0.08) / 0.4)) * 1300}px)` }} />
      ))}
      {/* Duomo-silhuet */}
      <svg width={1080} height={600} style={{ position: "absolute", left: 0, top: 1300, opacity: wipe * 0.85 }}>
        <path d={"M140 600 L140 330 " + Array.from({ length: 16 }).map((_, i) => `L${160 + i * 50} ${i % 2 ? 330 : 230 - (i === 8 ? 140 : 0)} L${180 + i * 50} 330`).join(" ") + " L940 330 L940 600 Z"} fill="#1b1410" />
        {Array.from({ length: 7 }).map((_, i) => <path key={i} d={`M${220 + i * 105} 600 L${220 + i * 105} 450 Q${262 + i * 105} 390 ${305 + i * 105} 450 L${305 + i * 105} 600 Z`} fill="#3a2a1a" />)}
      </svg>
      {/* fly */}
      <div style={centered(lerp(-200, 1300, plane), lerp(1100, 700, plane), { fontSize: 140, transform: `translate(-50%,-50%) rotate(-18deg)`, filter: "drop-shadow(0 10px 10px rgba(0,0,0,.4))" })}>✈</div>
      {/* boardingkort */}
      <div style={centered(540, 1080, { width: 860, height: 380, background: C.cream, borderRadius: 26, transform: `translate(-50%,-50%) scale(${pass}) rotate(-4deg)`, boxShadow: "0 30px 50px rgba(0,0,0,.5)", overflow: "hidden" })}>
        <div style={{ height: 80, background: `linear-gradient(90deg,${C.redD},${C.red})`, color: C.cream, fontFamily: "Cinzel900", fontSize: 38, letterSpacing: 6, display: "flex", alignItems: "center", paddingLeft: 36 }}>BOARDING PASS · FIRST</div>
        <div style={{ display: "flex", justifyContent: "space-around", alignItems: "center", marginTop: 30, fontFamily: "Cinzel900", color: "#1a1a1a" }}>
          <div style={{ textAlign: "center" }}><div style={{ fontSize: 96 }}>MXP</div><div style={{ fontSize: 26 }}>MILANO</div></div>
          <div style={{ fontSize: 70, color: C.goldD }}>→</div>
          <div style={{ textAlign: "center" }}><div style={{ fontSize: 96 }}>MCM</div><div style={{ fontSize: 26 }}>MONTE CARLO</div></div>
        </div>
        <div style={{ position: "absolute", left: 36, bottom: 20, fontFamily: "Cinzel700", fontSize: 24, color: "#5a4a2a" }}>PASSAGER: JIMILIAN × FOULI · SÆDE 1A</div>
      </div>
    </AbsoluteFill>
  );
};

/** 18 · "Lamborghini Murciélago" — skjoldet smækker ind, flagermus (murciélago = flagermus) sværmer ud, bilen flyver forbi */
export const S_Lambo: React.FC<SP> = ({ t }) => {
  const tL = wt(18, 0), tM = wf(18, "murc");
  const sh = back((t - tL + 0.05) / 0.35);
  const car = clamp((t - tM - 0.2) / 0.8);
  const bp = beatPulse(t);
  return (
    <AbsoluteFill>
      {/* fartstriber */}
      {Array.from({ length: 30 }).map((_, i) => {
        const y = 650 + rnd("ly" + i) * 1200, sp = 1500 + rnd("ls" + i) * 1500;
        const x = ((t * sp + rnd("lx" + i) * 2000) % 2400) - 600;
        return <div key={i} style={abs(1080 - x, y, { width: 260, height: 4, background: "linear-gradient(90deg,transparent,#f3d27a)", opacity: 0.5 })} />;
      })}
      <div style={centered(540, 1000, { transform: `translate(-50%,-50%) scale(${sh * (1 + bp * 0.03)})` })}>
        <Img src={img("lambo_shield.svg")} style={{ width: 430, filter: "drop-shadow(0 30px 30px rgba(0,0,0,.6))" }} />
        <div style={{ position: "absolute", inset: 0, background: foil((t * 0.9) % 1.6), mixBlendMode: "overlay", WebkitMaskImage: `url(${img("lambo_shield.svg")})`, WebkitMaskSize: "contain", WebkitMaskRepeat: "no-repeat" }} />
      </div>
      {/* flagermus */}
      {Array.from({ length: 24 }).map((_, i) => {
        const d = t - tM - i * 0.03;
        if (d < 0) return null;
        const a = rnd("ba" + i) * Math.PI * 2, v = 500 + rnd("bv" + i) * 700;
        const x = 540 + Math.cos(a) * v * d + Math.sin(d * 9 + i) * 30, y = 1000 + Math.sin(a) * v * d * 0.8;
        const fl = Math.sin(t * 40 + i) * 0.5 + 0.5;
        return (
          <svg key={i} width={120} height={60} viewBox="-60 -30 120 60" style={centered(x, y, { opacity: clamp(2 - d) })}>
            <path d={`M0 0 L-12 -8 L-30 ${-20 * fl} L-58 ${-6 * fl} L-40 4 L-30 0 L-20 10 L-8 4 Z M0 0 L12 -8 L30 ${-20 * fl} L58 ${-6 * fl} L40 4 L30 0 L20 10 L8 4 Z`} fill="#0a0a0a" />
            <circle r={7} fill="#0a0a0a" />
          </svg>
        );
      })}
      {/* kileformet superbil i profil */}
      <svg width={900} height={260} viewBox="0 0 900 260" style={abs(lerp(-1100, 1200, car), 1480, { transform: "scale(1.3)", filter: "drop-shadow(0 20px 14px rgba(0,0,0,.6))" })}>
        <path d="M20 190 L120 150 L330 92 L470 70 L600 92 L820 150 L880 175 L880 205 L20 210 Z" fill="#e8b21b" />
        <path d="M350 98 L470 76 L560 98 L500 130 L360 130 Z" fill="#1b2430" />
        <path d="M120 150 L880 175" stroke="#fff6c8" strokeWidth={3} opacity={0.7} />
        {[200, 700].map((x) => <g key={x}><circle cx={x} cy={205} r={50} fill="#111" /><circle cx={x} cy={205} r={28} fill="#c9c9c9" /></g>)}
        {Array.from({ length: 6 }).map((_, i) => <line key={i} x1={-20 - i * 30} y1={120 + i * 18} x2={-260 - i * 30} y2={120 + i * 18} stroke="#f3d27a" strokeWidth={4} opacity={0.6} />)}
      </svg>
    </AbsoluteFill>
  );
};

/** 19 · "Spiller fin, drikker vin i Monte Carlo" — to glas skåler på "vin", kasinoets facade tænder */
export const S_Wine: React.FC<SP> = ({ t }) => {
  const t0 = wt(19, 0), tVi = wf(19, "vin"), tMC = wf(19, "monte");
  const clink = easeOut((t - tVi + 0.35) / 0.35);
  const fac = easeOut((t - tMC + 0.1) / 0.5);
  const Glass: React.FC<{ s: number }> = ({ s }) => (
    <svg width={240} height={460} viewBox="0 0 240 460" style={{ overflow: "visible" }}>
      <path d="M40 20 Q30 200 120 230 Q210 200 200 20 Z" fill="rgba(255,255,255,.18)" stroke="#fff" strokeWidth={3} />
      <path d={`M${44 + 0} 110 Q 120 ${120 + Math.sin(t * 8 * s) * 6} 196 110 Q205 200 120 228 Q35 200 44 110 Z`} fill="#7a0a1c" />
      <rect x={114} y={228} width={12} height={190} fill="rgba(255,255,255,.5)" />
      <ellipse cx={120} cy={420} rx={80} ry={16} fill="rgba(255,255,255,.4)" />
      <path d="M60 40 Q55 140 80 190" stroke="#fff" strokeWidth={8} opacity={0.5} fill="none" />
    </svg>
  );
  return (
    <AbsoluteFill>
      {/* kasinoets facade (Belle Époque) */}
      <svg width={1080} height={900} style={{ position: "absolute", left: 0, top: 650, opacity: 0.35 + fac * 0.65 }}>
        <rect x={140} y={320} width={800} height={500} fill="#e9dcc0" />
        <path d="M120 330 L540 230 L960 330 Z" fill="#d8c7a0" />
        {[180, 860].map((x) => <g key={x}><rect x={x - 50} y={140} width={100} height={200} fill="#e9dcc0" /><path d={`M${x - 60} 150 Q${x} 40 ${x + 60} 150 Z`} fill="#4f7a6a" /></g>)}
        {Array.from({ length: 6 }).map((_, i) => <path key={i} d={`M${220 + i * 110} 820 L${220 + i * 110} 470 Q${265 + i * 110} 420 ${310 + i * 110} 470 L${310 + i * 110} 820 Z`} fill={fac > 0.3 ? "#ffd27a" : "#6b5a3a"} opacity={0.4 + fac * 0.6} />)}
        <text x={540} y={300} textAnchor="middle" fontFamily="Cinzel900" fontSize={46} fill="#8c5c16" letterSpacing={8}>CASINO</text>
        {Array.from({ length: 26 }).map((_, i) => <circle key={i} cx={150 + i * 31} cy={325} r={6} fill="#fff3b0" opacity={fac * (0.5 + 0.5 * Math.sin(t * 6 + i))} />)}
      </svg>
      <div style={abs(lerp(-120, 230, clink), 1020, { transform: `rotate(${lerp(-25, 14, clink)}deg)`, transformOrigin: "120px 420px" })}><Glass s={1} /></div>
      <div style={abs(lerp(960, 610, clink), 1020, { transform: `rotate(${lerp(25, -14, clink)}deg)`, transformOrigin: "120px 420px" })}><Glass s={1.3} /></div>
      {t > tVi && t < tVi + 0.5 && <Sparkles t={t * 4} n={14} seed="clink" area={[440, 980, 640, 1140]} />}
      <div style={abs(20, 1920 - 480 * easeOut((t - t0) / 0.4))}><Cutout who="jim" h={480} /></div>
      <div style={abs(720, 1920 - 500 * easeOut((t - t0 - 0.15) / 0.4))}><Cutout who="fouli" h={500} /></div>
    </AbsoluteFill>
  );
};

/** 20-22 · "Åh-åh, Monte Carlo …" — kuglen lander, de to mønter fra coveret snurrer og lander, MONTE CARLO i guld */
export const S_Finale: React.FC<SP> = ({ t }) => {
  const t0 = wt(20, 0), tA = wf(20, "monte"), tB = wf(20, "carlo"), tC = wf(21, "monte");
  const d = t - t0;
  const land = clamp((t - tA) / 0.6);
  const coins = easeOut((t - tB) / 0.6);
  const bp = beatPulse(t);
  return (
    <AbsoluteFill>
      <div style={centered(540, 1450, { transform: `translate(-50%,-50%) scale(${1 + bp * 0.02})` })}>
        <Roulette d={1000} rot={d * lerp(160, 30, land)} ball={-d * lerp(7, 0.5, land)} ballR={lerp(0.8, 0, land)} label={land >= 1 ? "MONTE CARLO" : undefined} />
      </div>
      {[0, 1].map((i) => (
        <div key={i} style={centered(i ? 760 : 320, lerp(-300, 900 + i * 60, coins), { transform: `translate(-50%,-50%) rotate(${(i ? 8 : -8) * coins}deg)` })}>
          <Coin who={i ? "fouli" : "jim"} d={380} spin={(1 - coins) * 14 + (t > tC ? Math.sin((t - tC) * 3) * 0.2 : 0)} sweep={(t * 0.6 + i * 0.5) % 1.4} />
        </div>
      ))}
      <Sparkles t={t} n={36} seed="fin" o={coins} />
    </AbsoluteFill>
  );
};
export { Chip, at, C };
