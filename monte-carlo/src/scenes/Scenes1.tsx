import React from "react";
import { AbsoluteFill, Img } from "remotion";
import { Bill, Bubble, Card, Chip, Coin, Cutout, Roulette, Sparkles } from "../c/Props";
import { C, at, back, beatPulse, clamp, easeOut, foil, img, lerp, rnd, smooth, wf, wt } from "../lib";

export type SP = { t: number };
const abs = (x: number, y: number, extra?: React.CSSProperties): React.CSSProperties => ({ position: "absolute", left: x, top: y, ...extra });
const centered = (x: number, y: number, extra?: React.CSSProperties): React.CSSProperties => ({ position: "absolute", left: x, top: y, transform: "translate(-50%,-50%)", ...extra });

/** 0 · "For vi spenderer lapper, bror, de kender godt til det" — Fouli-kortet deles ud, sedlerne eksploderer ud bag det, Jimilian-kortet glider ind */
export const S_Bills: React.FC<SP> = ({ t }) => {
  const t0 = wt(0, 0), tSp = wf(0, "spend"), tLa = wf(0, "lapp"), tKe = wf(0, "kend");
  const deal = easeOut((t - t0 + 0.4) / 0.6);
  const flip = clamp((t - t0) / 0.35) * 2 - 1;
  const k2 = back((t - tKe) / 0.45);
  const bills = Array.from({ length: 22 }).map((_, i) => {
    const st = (i < 11 ? tSp : tLa) + (i % 11) * 0.03;
    const d = t - st;
    if (d < 0) return null;
    const a = -Math.PI / 2 + (rnd("ba" + i) - 0.5) * 2.6;
    const v = 900 + rnd("bv" + i) * 700;
    const x = 540 + Math.cos(a) * v * d;
    const y = 1150 + Math.sin(a) * v * d + 900 * d * d;
    return <Bill key={i} w={260} seed={i} style={centered(x, y, { transform: `translate(-50%,-50%) rotate(${(rnd("br" + i) - 0.5) * 720 * d + i * 20}deg) rotateX(${d * 300}deg)` })} />;
  });
  return (
    <AbsoluteFill>
      {bills}
      <div style={centered(lerp(1300, 540 - k2 * 170, deal), lerp(500, 1180, deal), { transform: `translate(-50%,-50%) rotate(${lerp(40, -6 * k2, deal)}deg)` })}>
        <Card who="fouli" w={480} suit="♠" name="FOULI" flip={flip} sweep={(t * 0.6) % 1.4} />
      </div>
      {t > tKe - 0.1 && (
        <div style={centered(lerp(1400, 720, k2), 1220, { transform: `translate(-50%,-50%) rotate(${lerp(30, 8, k2)}deg)` })}>
          <Card who="jim" w={480} suit="♥" name="JIMILIAN" sweep={(t * 0.6 + 0.5) % 1.4} />
        </div>
      )}
    </AbsoluteFill>
  );
};

/** 1 · "For det' fucking ligemeget, for vi' spændt op til det" — en bunke VIP-kort blandes og springer op i en vifte på "spændt op" */
export const S_Shuffle: React.FC<SP> = ({ t }) => {
  const tSp = wf(1, "spænd"), t0 = wt(1, 0);
  const riffle = clamp((t - t0) / (tSp - t0));
  const fan = back((t - tSp) / 0.5);
  const kings: ["jim" | "fouli", "♥" | "♠" | "♦" | "♣"][] = [["fouli", "♠"], ["jim", "♥"], ["fouli", "♣"], ["jim", "♦"]];
  return (
    <AbsoluteFill>
      {t < tSp + 0.05 && Array.from({ length: 10 }).map((_, i) => {
        const side = i % 2 ? 1 : -1;
        const ph = (riffle * 4 + i * 0.1) % 1;
        const lift = Math.sin(ph * Math.PI) * 120;
        return (
          <div key={i} style={centered(540 + side * (170 - ph * 170), 1200 - lift - i * 3, { transform: `translate(-50%,-50%) rotate(${side * (10 - ph * 10)}deg)` })}>
            <Card who="jim" w={300} flip={-1} />
          </div>
        );
      })}
      {t >= tSp && kings.map(([who, s], i) => {
        const a = (i - 1.5) * 16 * fan;
        return (
          <div key={i} style={{ position: "absolute", left: 540 - 170, top: 1000, transformOrigin: "170px 700px", transform: `rotate(${a}deg) translateY(${-fan * 40}px)` }}>
            <Card who={who} w={340} suit={s} flip={clamp((t - tSp - i * 0.06) / 0.25) * 2 - 1} sweep={(t * 0.7 + i * 0.2) % 1.4} />
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

/** 2 · "Aji aji, kom og hæng med os, det' stadig bar' litty" — begge rappere popper ind som klistermærker, konfetti på "litty" */
export const S_Party: React.FC<SP> = ({ t }) => {
  const t0 = wt(2, 0), tA2 = wt(2, 1), tLi = wf(2, "litt");
  const a = back((t - t0) / 0.4), b = back((t - tA2) / 0.4);
  const bp = beatPulse(t);
  const boom = t - tLi;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 60%, rgba(255,215,120,${0.15 + bp * 0.15}), transparent 60%)` }} />
      {/* lyskegler */}
      {[0, 1, 2].map((i) => (
        <div key={i} style={{ position: "absolute", left: 540, top: 640, width: 260, height: 1500, transformOrigin: "50% 0", transform: `translateX(-50%) rotate(${Math.sin(t * 1.3 + i * 2) * 35}deg)`, background: `linear-gradient(180deg, rgba(255,230,160,.35), transparent 80%)`, clipPath: "polygon(45% 0,55% 0,100% 100%,0 100%)", mixBlendMode: "screen" }} />
      ))}
      <div style={abs(-40, 1920 - 1000 * a, { transform: `rotate(${-6 + bp * 2}deg) scale(${1 + bp * 0.02})`, transformOrigin: "bottom center" })}>
        <Cutout who="jim" h={1000} />
      </div>
      <div style={abs(560, 1920 - 1080 * b, { transform: `rotate(${5 - bp * 2}deg) scale(${1 + bp * 0.02})`, transformOrigin: "bottom center" })}>
        <Cutout who="fouli" h={1080} />
      </div>
      {boom > 0 && Array.from({ length: 70 }).map((_, i) => {
        const ang = rnd("ca" + i) * Math.PI * 2;
        const v = 500 + rnd("cv" + i) * 900;
        const x = 540 + Math.cos(ang) * v * boom;
        const y = 1100 + Math.sin(ang) * v * boom + 700 * boom * boom;
        const col = [C.gold, C.red, C.cream, "#f3d27a"][i % 4];
        return <div key={i} style={abs(x, y, { width: 18, height: 30, background: col, transform: `rotate(${boom * 600 + i * 30}deg) scaleX(${Math.cos(boom * 12 + i)})`, opacity: clamp(2.2 - boom) })} />;
      })}
      <Sparkles t={t} n={26} seed="party" o={clamp(boom * 3)} />
    </AbsoluteFill>
  );
};

/** 3 · "Når de snakker til os, så kender vi ikk' til det, næ-æh" — snak-bobler omkring en telefon, "ukendt nummer" afvises på "næ-æh" */
export const S_Talk: React.FC<SP> = ({ t }) => {
  const t0 = wt(3, 0), tKe = wf(3, "kend"), tNae = wf(3, "næ");
  const bub = ["bla bla", "hvem er de?", "hva' så?!", "bla bla bla", "de tror de er noget", "hørt det?"];
  const decline = clamp((t - tNae) / 0.35);
  const ring = t < tNae ? Math.sin(t * 50) * 4 : 0;
  return (
    <AbsoluteFill>
      {bub.map((s, i) => {
        const st = t0 + i * ((tKe - t0) / bub.length);
        const k = back((t - st) / 0.3);
        if (t < st) return null;
        const pop = clamp((t - tNae - i * 0.04) / 0.18);
        const x = [90, 600, 60, 640, 120, 620][i], y = [760, 820, 1130, 1180, 1520, 1560][i];
        return (
          <div key={i} style={{ position: "absolute", left: x, top: y, transform: `scale(${k * (1 + pop * 0.4)})`, opacity: 1 - pop, transformOrigin: "left bottom" }}>
            <Bubble text={s} w={380} style={{ position: "relative" }} dark={i % 2 === 1} />
            {t > tKe && <div style={{ position: "absolute", left: 60, top: 20, transform: `rotate(-14deg) scale(${back((t - tKe - i * 0.05) / 0.2)})`, border: `6px solid ${C.red}`, color: C.red, fontFamily: "Cinzel900", fontSize: 44, padding: "2px 14px", borderRadius: 8, background: "rgba(246,236,210,.85)" }}>UKENDT</div>}
          </div>
        );
      })}
      <div style={centered(540 + ring, 1250, { width: 380, height: 760, borderRadius: 60, background: "#0b0b0d", border: "10px solid #2a2a2e", boxShadow: "0 40px 60px rgba(0,0,0,.6), 0 0 0 3px #e3b552" })}>
        <div style={{ position: "absolute", inset: 14, borderRadius: 46, background: "linear-gradient(180deg,#1d2b24,#0b1410)", overflow: "hidden" }}>
          <div style={{ position: "absolute", top: 70, width: "100%", textAlign: "center", color: "#cfc6b0", fontFamily: "Cinzel700", fontSize: 22, letterSpacing: 3 }}>INDGÅENDE OPKALD</div>
          <div style={{ position: "absolute", top: 130, width: "100%", textAlign: "center", color: C.cream, fontFamily: "Cinzel900", fontSize: 40 }}>Ukendt nr.</div>
          <div style={{ position: "absolute", top: 230, left: "50%", width: 150, height: 150, marginLeft: -75, borderRadius: "50%", background: "#2c3a33", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: "Cinzel900", fontSize: 80, color: "#6b7d72" }}>?</div>
          <div style={{ position: "absolute", bottom: 90, left: 50, width: 110, height: 110, borderRadius: "50%", background: C.red, transform: `scale(${1 + Math.sin(decline * Math.PI) * 0.35})`, boxShadow: decline > 0 ? `0 0 ${40 * decline}px ${C.red}` : undefined, display: "flex", alignItems: "center", justifyContent: "center", color: "#fff", fontSize: 54, fontWeight: 900 }}>✕</div>
          <div style={{ position: "absolute", bottom: 90, right: 50, width: 110, height: 110, borderRadius: "50%", background: "#1f9a52", opacity: 1 - decline, display: "flex", alignItems: "center", justifyContent: "center", color: "#fff", fontSize: 50 }}>✆</div>
          {decline > 0.6 && <div style={{ position: "absolute", inset: 0, background: "#000", opacity: (decline - 0.6) * 2.2, display: "flex", alignItems: "center", justifyContent: "center", color: C.red, fontFamily: "Cinzel900", fontSize: 40 }}>AFVIST</div>}
        </div>
      </div>
    </AbsoluteFill>
  );
};

/** 4+5 · "For vi' stadig bar' på … Fucking ligemeget om de hader se os vågn'" — art-deco-uret drøner gennem natten, solen står op over Monacos havn */
export const S_Dawn: React.FC<SP> = ({ t }) => {
  const t0 = wt(4, 0), tV = wf(5, "vågn");
  const night = clamp((t - t0) / (tV - t0));
  const sun = easeOut((t - tV + 0.6) / 1.2);
  const hrs = 22 + night * 8;
  const sky = `linear-gradient(180deg, ${night < 1 ? `rgb(${lerp(8, 70, sun)},${lerp(12, 40, sun)},${lerp(40, 90, sun)})` : "#463a68"} 0%, rgb(${lerp(30, 255, sun)},${lerp(30, 140, sun)},${lerp(70, 90, sun)}) 55%, rgb(${lerp(20, 255, sun)},${lerp(30, 210, sun)},${lerp(60, 140, sun)}) 75%)`;
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: 60, right: 60, top: 660, height: 1180, borderRadius: 24, overflow: "hidden", border: "6px solid #e3b552", boxShadow: "0 30px 50px rgba(0,0,0,.6)" }}>
        <div style={{ position: "absolute", inset: 0, background: sky }} />
        {/* stjerner */}
        {Array.from({ length: 40 }).map((_, i) => <div key={i} style={abs(rnd("st" + i) * 960, rnd("sy" + i) * 500, { width: 4, height: 4, borderRadius: 2, background: "#fff", opacity: (1 - sun) * (0.4 + 0.6 * Math.abs(Math.sin(t * 2 + i))) })} />)}
        {/* sol */}
        <div style={abs(480 - 130, lerp(900, 520, sun), { width: 260, height: 260, borderRadius: "50%", background: "radial-gradient(circle,#fff8d8,#ffd46a 50%,#ff9a3c 75%,transparent 76%)", boxShadow: `0 0 ${160 * sun}px ${60 * sun}px rgba(255,190,90,.6)` })} />
        {/* bjerg + by (Monaco-klippen) */}
        <svg width={960} height={1180} style={{ position: "absolute", inset: 0 }}>
          <path d="M0 640 L120 560 L210 600 L330 480 L420 540 L520 430 L640 520 L760 470 L860 540 L960 500 L960 820 L0 820 Z" fill={`rgb(${lerp(10, 60, sun)},${lerp(14, 40, sun)},${lerp(30, 60, sun)})`} />
          {Array.from({ length: 26 }).map((_, i) => {
            const x = i * 38, h = 60 + rnd("bh" + i) * 150;
            return (
              <g key={i}>
                <rect x={x} y={760 - h} width={34} height={h} fill={`rgb(${lerp(16, 90, sun)},${lerp(18, 60, sun)},${lerp(36, 80, sun)})`} />
                {Array.from({ length: Math.floor(h / 26) }).map((_, j) => <rect key={j} x={x + 6} y={760 - h + 10 + j * 26} width={8} height={10} fill="#ffd27a" opacity={(1 - sun) * (rnd("w" + i + j) > 0.4 ? 0.9 : 0)} />)}
                {i % 2 === 0 && <rect x={x + 20} y={760 - h} width={8} height={h} fill="#ffffff10" />}
              </g>
            );
          })}
          <rect x={0} y={760} width={960} height={420} fill={`rgb(${lerp(6, 40, sun)},${lerp(14, 60, sun)},${lerp(40, 110, sun)})`} />
          {/* solens striber i vandet */}
          {Array.from({ length: 12 }).map((_, i) => <rect key={i} x={480 - 120 + Math.sin(t * 3 + i) * 30 - i * 6} y={790 + i * 28} width={240 + i * 12} height={6} fill="#ffd27a" opacity={sun * 0.5} />)}
          {/* yachts */}
          {[[140, 840], [560, 880], [760, 820]].map(([x, y], i) => (
            <g key={i} transform={`translate(${x + Math.sin(t + i) * 6},${y})`}>
              <path d="M0 0 L180 0 L160 26 L16 26 Z" fill="#f4f1ea" />
              <rect x={40} y={-26} width={90} height={26} fill="#e8e4da" />
              <rect x={60} y={-20} width={50} height={8} fill="#2a3340" />
              <line x1={90} y1={-26} x2={90} y2={-120} stroke="#ddd" strokeWidth={3} />
            </g>
          ))}
        </svg>
        {/* uret */}
        <div style={centered(480, lerp(300, 180, sun), { width: 300, height: 300, borderRadius: "50%", background: "radial-gradient(circle,#fffaf0,#efe3c4)", border: "12px solid #c99434", boxShadow: "0 16px 30px rgba(0,0,0,.5)", transform: `translate(-50%,-50%) scale(${1 - sun * 0.45})` })}>
          {Array.from({ length: 12 }).map((_, i) => <div key={i} style={{ position: "absolute", left: 138, top: 8, width: 6, height: 24, background: "#3a2a10", transformOrigin: "3px 130px", transform: `rotate(${i * 30}deg)` }} />)}
          <div style={{ position: "absolute", left: 136, top: 58, width: 10, height: 86, background: "#111", transformOrigin: "5px 84px", transform: `rotate(${(hrs % 12) * 30}deg)`, borderRadius: 5 }} />
          <div style={{ position: "absolute", left: 138, top: 26, width: 6, height: 118, background: C.red, transformOrigin: "3px 116px", transform: `rotate(${hrs * 360}deg)`, borderRadius: 3 }} />
          <div style={{ position: "absolute", left: 130, top: 130, width: 22, height: 22, borderRadius: 11, background: "#c99434" }} />
          <div style={{ position: "absolute", bottom: 50, width: "100%", textAlign: "center", fontFamily: "Cinzel900", fontSize: 30, color: "#3a2a10" }}>{String(Math.floor(hrs) % 24).padStart(2, "0")}:{String(Math.floor((hrs % 1) * 60)).padStart(2, "0")}</div>
        </div>
      </div>
      {/* rapperne i modlys */}
      <div style={abs(80, 1920 - 760 * easeOut((t - t0) / 0.5), { filter: `brightness(${lerp(0.25, 1, sun)})` })}><Cutout who="jim" h={720} edge={sun > 0.5 ? "#ffd27a" : "#fff"} /></div>
      <div style={abs(560, 1920 - 820 * easeOut((t - t0 - 0.2) / 0.5), { filter: `brightness(${lerp(0.25, 1, sun)})` })}><Cutout who="fouli" h={800} edge={sun > 0.5 ? "#ffd27a" : "#fff"} /></div>
    </AbsoluteFill>
  );
};

/** 6 · "For det' Monaco, ved, de hader se os vinde, ey" — Monaco-flaget vajer, ternet målflag, guldpokalen løftes og mønter med deres ansigter regner */
export const S_Jackpot: React.FC<SP> = ({ t }) => {
  const t0 = wt(6, 0), tMo = wf(6, "monaco"), tVi = wf(6, "vind");
  const flag = back((t - tMo) / 0.4);
  const win = clamp((t - tVi + 0.1) / 0.5);
  const lift = back((t - tVi + 0.1) / 0.5);
  return (
    <AbsoluteFill>
      <div style={centered(540, 960, { width: 900, height: 520, transform: `translate(-50%,-50%) scale(${flag}) rotate(${Math.sin(t * 2) * 1.5}deg)`, overflow: "hidden", borderRadius: 10, boxShadow: "0 30px 40px rgba(0,0,0,.5)" })}>
        {Array.from({ length: 30 }).map((_, i) => (
          <div key={i} style={{ position: "absolute", left: i * 30, width: 31, top: Math.sin(t * 4 + i * 0.4) * 14, height: 560 }}>
            <Img src={img("monaco.svg")} style={{ position: "absolute", left: -i * 30, width: 900, height: 520, filter: `brightness(${0.85 + Math.sin(t * 4 + i * 0.4) * 0.15})` }} />
          </div>
        ))}
      </div>
      {/* ternede målflag der svinges */}
      {[-1, 1].map((sd) => (
        <div key={sd} style={{ position: "absolute", left: 540 + sd * 330 - 150, top: 1180, width: 300, height: 200, transformOrigin: sd < 0 ? "100% 100%" : "0% 100%", transform: `rotate(${sd * (20 + Math.sin(t * 9) * 14) * clamp((t - t0) / 0.3)}deg)` }}>
          <div style={{ position: "absolute", inset: 0, backgroundImage: "repeating-conic-gradient(#111 0 25%, #f4f1ea 0 50%)", backgroundSize: "50px 50px", borderRadius: 4, boxShadow: "0 14px 20px rgba(0,0,0,.5)" }} />
          <div style={{ position: "absolute", [sd < 0 ? "right" : "left"]: -10, top: 0, width: 12, height: 420, background: "linear-gradient(90deg,#888,#eee,#888)" } as React.CSSProperties} />
        </div>
      ))}
      {/* guldpokal */}
      <div style={centered(540, lerp(1900, 1420, lift), { transform: `translate(-50%,-50%) scale(${0.7 + win * 0.3}) rotate(${Math.sin(t * 6) * 3 * win}deg)` })}>
        <svg width={420} height={560} viewBox="0 0 420 560" style={{ overflow: "visible", filter: "drop-shadow(0 30px 30px rgba(0,0,0,.6))" }}>
          <defs><linearGradient id="trG" x1="0" x2="1"><stop offset="0" stopColor="#8c5c16" /><stop offset=".35" stopColor="#fff2b8" /><stop offset=".6" stopColor="#e3b552" /><stop offset="1" stopColor="#7a4e10" /></linearGradient></defs>
          <path d="M80 40 L340 40 Q340 250 210 290 Q80 250 80 40 Z" fill="url(#trG)" />
          <path d="M80 70 Q10 70 20 150 Q30 220 110 220" stroke="url(#trG)" strokeWidth={22} fill="none" />
          <path d="M340 70 Q410 70 400 150 Q390 220 310 220" stroke="url(#trG)" strokeWidth={22} fill="none" />
          <rect x={185} y={285} width={50} height={120} fill="url(#trG)" />
          <path d="M120 470 L150 400 L270 400 L300 470 Z" fill="url(#trG)" />
          <rect x={90} y={470} width={240} height={70} rx={8} fill="#1a1208" stroke="#e3b552" strokeWidth={4} />
          <text x={210} y={516} textAnchor="middle" fontFamily="Cinzel900" fontSize={34} fill="#e9c46a" letterSpacing={4}>MONACO</text>
          <path d="M140 60 Q130 180 190 250" stroke="#fffbe8" strokeWidth={10} opacity={0.6} fill="none" />
        </svg>
      </div>
      {win > 0 && Array.from({ length: 16 }).map((_, i) => {
        const d = t - tVi - 0.1 - i * 0.06;
        if (d < 0) return null;
        const x = 540 + (rnd("cx" + i) - 0.5) * 900;
        const y = 620 + d * 900 + 300 * d * d;
        return <Coin key={i} who={i % 2 ? "jim" : "fouli"} d={150} spin={d * 9 + i} sweep={0.6} style={centered(x, y)} />;
      })}
      <Sparkles t={t} n={30} seed="jp" o={win} />
    </AbsoluteFill>
  );
};

/** 7 · "Started' det hele op selv" — én enkelt mønt i mørket, der bygger sit eget tårn */
export const S_Stack: React.FC<SP> = ({ t }) => {
  const t0 = wt(7, 0), tOp = wf(7, "op");
  const n = Math.floor(clamp((t - tOp + 0.1) / 0.9) * 18) + 1;
  const spot = smooth((t - t0 + 0.2) / 0.4);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 70%, transparent ${lerp(5, 30, spot)}%, rgba(0,0,0,.85) ${lerp(15, 55, spot)}%)` }} />
      {Array.from({ length: n }).map((_, i) => {
        const land = clamp((t - tOp - i * 0.05) / 0.12);
        return (
          <div key={i} style={centered(540 + (rnd("sx" + i) - 0.5) * 14, 1620 - i * 48 - (1 - land) * 200, { opacity: i === 0 ? 1 : land })}>
            <Chip d={400} tilt={0.42} col={i % 3 === 0 ? C.red : i % 3 === 1 ? "#141414" : "#0f6b42"} label={i === 0 ? "1" : ""} />
          </div>
        );
      })}
      <div style={centered(540, 1800, { fontFamily: "Cinzel700", fontSize: 34, color: C.cream, opacity: 0.6, letterSpacing: 8 })}>FRA 0</div>
    </AbsoluteFill>
  );
};

/** 8 · "På det beat, de ved, vi ruller op stilet" — en guldfælg på en luksusbil snurrer på beatet */
export const S_Wheel: React.FC<SP> = ({ t }) => {
  const t0 = wt(8, 0), tRu = wf(8, "rull");
  const z = 1 + clamp((t - tRu) / 1.2) * 0.25;
  const bp = beatPulse(t);
  return (
    <AbsoluteFill>
      {Array.from({ length: 16 }).map((_, i) => {
        const a = (i / 16) * Math.PI * 2 + t * 0.4;
        return <div key={i} style={centered(540 + Math.cos(a) * 470, 1250 + Math.sin(a) * 300, { width: 20, height: 20, borderRadius: 10, background: "#fff3b0", boxShadow: `0 0 ${10 + bp * 30}px #ffd75a`, opacity: 0.4 + bp * 0.6 })} />;
      })}
      <div style={centered(540, 1260, { transform: `translate(-50%,-50%) scale(${z * (1 + bp * 0.02)})` })}>
        <Roulette2 t={t} t0={t0} />
      </div>
      <div style={abs(-60, 1920 - 560 * easeOut((t - tRu) / 0.4))}><Cutout who="jim" h={560} /></div>
      <div style={abs(700, 1920 - 600 * easeOut((t - tRu - 0.15) / 0.4))}><Cutout who="fouli" h={600} /></div>
    </AbsoluteFill>
  );
};
const Roulette2: React.FC<{ t: number; t0: number }> = ({ t, t0 }) => {
  const d = t - t0;
  return <Roulette d={940} rot={d * 140} ball={-d * 7.5} ballR={clamp(1 - d / 3)} />;
};

/** 9 · "Bagateller snakker til mig, som om folk de ved" — små 1-kr.-mønter snakker op til den store guldmønt og bliver knipset væk */
export const S_Small: React.FC<SP> = ({ t }) => {
  const t0 = wt(9, 0), tSo = wf(9, "som");
  const coinIn = back((t - t0) / 0.5);
  return (
    <AbsoluteFill>
      <div style={centered(540, 1080, { transform: `translate(-50%,-50%) scale(${coinIn})` })}>
        <Coin who="jim" d={520} spin={0} sweep={(t * 0.5) % 1.4} />
      </div>
      {Array.from({ length: 9 }).map((_, i) => {
        const x = 130 + (i % 5) * 205 + (i >= 5 ? 100 : 0), y = i >= 5 ? 1640 : 1480;
        const hop = Math.abs(Math.sin(t * 9 + i)) * 26;
        const flick = clamp((t - tSo - i * 0.05) / 0.5);
        return (
          <div key={i} style={centered(x + flick * (x < 540 ? -700 : 700), y - hop - flick * 500, { transform: `translate(-50%,-50%) rotate(${flick * 720}deg)` })}>
            <Chip d={150} tilt={0.55} col={["#4b5563", "#6b7280", "#7c2d12"][i % 3]} label="1" />
            {t > t0 + i * 0.08 && flick < 0.2 && <div style={{ position: "absolute", left: 60, top: -70, padding: "4px 14px", borderRadius: 20, background: C.cream, fontFamily: "Cinzel700", fontSize: 26, whiteSpace: "nowrap" }}>{["bla", "ey!", "hør her", "bla bla", "jeg ved", "psst", "hey", "bla", "ok?"][i]}</div>}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
export { abs, centered, foil };
