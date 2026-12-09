// Larry – 16 (v2): seddel-gravure i ægte 2,5D/3D (CSS-perspektiv, dybdelag) + vilde overgange.
import React from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/fonts";
import { EngraveDefs } from "./Engrave";
import { LarryDefs } from "./world/Larry";
import { PropDefs, MiniNote, Coin } from "./world/Props";
import { NoteMarks } from "./world/Note";
import { SCENE_FNS, Ctx } from "./world/Scenes";
import { Lyrics } from "./components/Lyrics";
import { SCENES, LINES, HITS, BEATS, TOTAL, OUTRO, UV } from "./data/timing";
import { clamp, ease, easeOut, env, lerp, rnd, rosette } from "./lib";

loadFont({ family: "Cinzel", url: staticFile("Cinzel.woff2") });
loadFont({ family: "CinzelDeco", url: staticFile("CinzelDeco.woff2") });
loadFont({ family: "CormItalic", url: staticFile("CormItalic.woff2") });
loadFont({ family: "Mono", url: staticFile("Mono.woff2") });

export const DURATION2 = Math.round(TOTAL * 30);
const P = 1600; // perspektiv (px)
const INKS = ["#1d3566", "#8f1d2c", "#1c4f9c", "#a8501a", "#20653f", "#5b2a7c", "#6b4a1c", "#2f2f2f"];
const TINT: Record<string, string> = {
  "#1d3566": "#ece6d4", "#8f1d2c": "#f1e2d6", "#1c4f9c": "#e4e8e6", "#a8501a": "#f3e4cc", "#20653f": "#e3eadb", "#5b2a7c": "#ebe2e8", "#6b4a1c": "#efe5cf", "#2f2f2f": "#e9e6df",
};
const SCENE_T = "translate(540 1200) scale(1.32) translate(-540 -1250)";
const toScreen = (x: number, y: number) => [540 + (x - 540) * 1.32, 1200 + (y - 1250) * 1.32];
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9'-]/g, "");

// ---------- overgange: type + "portal" (det objekt kameraet dykker ind i, i scene-koordinater) ----------
type TT = "portal" | "flip" | "curl" | "strips" | "stamp" | "dolly";
const TRANS: [TT, number, number][] = [
  ["dolly", 540, 1100],   // 16 → læner
  ["portal", 760, 1325],  // ind i tællemaskinens display
  ["strips", 0, 0],       // studie → taske
  ["portal", 540, 1260],  // IND I TASKEN → euros
  ["stamp", 0, 0],        // euros → carties
  ["portal", 360, 1380],  // ind i det hvide brilleglas → yaris
  ["curl", 0, 0],         // yaris → gris
  ["portal", 540, 1140],  // ind i sparegrisens sprække → paradis
  ["flip", 0, 0],         // paradis → short
  ["strips", 0, 0],       // short → øre
  ["portal", 378, 1266],  // ind i øregangen → dør
  ["dolly", 540, 1250],   // dør → måne
  ["flip", 0, 0],         // hook → efter-hook
  ["portal", 654, 1480],  // ind i en pose → hænder
  ["strips", 0, 0],       // tælle-strimler → profil
  ["portal", 860, 860],   // ind i kameraets linse → S63
  ["curl", 0, 0],         // S63 → dag/nat
  ["dolly", 540, 1250],   // dag/nat → hælervarer
  ["stamp", 0, 0],        // → lyskontakt
  ["portal", 540, 970],   // ind i pæren → podcast
  ["flip", 0, 0],         // two-face = møntflip
  ["portal", 540, 1250],  // ind i mønten → sidste linje
];
const TB = 0.32, TA = 0.36; // overgangen varer fra b-TB til b+TA

const sceneAt = (t: number) => { let i = 0; for (let k = 0; k < SCENES.length; k++) if (t >= SCENES[k][0]) i = k; return i; };
const makeCtx = (si: number, t: number): Ctx => {
  const [st, , , li] = SCENES[si];
  const nx = si + 1 < SCENES.length ? SCENES[si + 1][0] : OUTRO;
  const words = LINES[li] || [];
  const W = (w: string, k = 0) => { const m = words.filter((x) => norm(x.w) === w); return m.length ? m[Math.min(k, m.length - 1)].t : 1e9; };
  const on = (w: string, d = 0.3, k = 0) => clamp((t - W(w, k)) / d);
  let talk = 0;
  for (const x of words) { const dt = t - x.t; if (dt > -0.02 && dt < 0.25) talk = Math.max(talk, Math.sin((dt / 0.25) * Math.PI)); }
  return { t, lt: t - st, dur: nx - st, W, on, talk };
};

const Defs: React.FC<{ id: string; ink: string; paper?: string }> = ({ id, ink, paper }) => (
  <defs>
    <EngraveDefs id={id} ink={ink} paper={paper} />
    <LarryDefs />
    <PropDefs />
    <linearGradient id="goldText" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#fff4cf" /><stop offset="0.45" stopColor="#e6b85a" /><stop offset="0.55" stopColor="#b9822c" /><stop offset="1" stopColor="#f2d488" />
    </linearGradient>
    <linearGradient id="goldFoil" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#fff1c0" /><stop offset="0.5" stopColor="#d7a33f" /><stop offset="1" stopColor="#8a5a14" />
    </linearGradient>
  </defs>
);

const abs: React.CSSProperties = { position: "absolute", left: 0, top: 0, width: 1080, height: 1920, transformStyle: "preserve-3d" };
// et lag i dybden z – skaleret så det stadig fylder billedet
const Layer: React.FC<{ z: number; children: React.ReactNode; extra?: string }> = ({ z, children, extra = "" }) => (
  <div style={{ ...abs, transform: `translateZ(${z}px) scale(${((P - z) / P) * 1.14}) ${extra}` }}>{children}</div>
);

const bgRos = Array.from({ length: 22 }, (_, i) => rosette(0, 0, 260 + i * 34, 40 + i * 2, 12, i * 0.5, 500));

// Én scene som 3 dybdelag: papir+baggrund (z −500), motiv (0), farve/guld (+60)
const SceneStack: React.FC<{ si: number; t: number; key2: string; strip?: [number, number] }> = ({ si, t, key2, strip }) => {
  const [, name, inkI] = SCENES[si];
  const ink0 = INKS[inkI];
  const uv = UV.some(([a, b]) => t >= a && t < b) && name === "sParadise";
  const ink = uv ? "#e070ff" : ink0;
  const paper = uv ? "#120a24" : TINT[ink0];
  const out = SCENE_FNS[name](makeCtx(si, t));
  const id = "eg" + key2;
  const clip = strip ? `inset(0 ${1080 - strip[1]}px 0 ${strip[0]}px)` : undefined;
  return (
    <div style={{ ...abs, clipPath: clip }}>
      <Layer z={-520}>
        <svg width={1080} height={1920} style={{ position: "absolute" }}>
          <Defs id={id + "b"} ink={ink} paper={paper} />
          <rect x={-300} y={-300} width={1680} height={2520} fill={paper} />
          <image href={staticFile("paperNoise.png")} x={0} y={0} width={1080} height={1920} opacity={0.13} style={{ mixBlendMode: "multiply" }} />
          <g filter={`url(#${id}b)`} opacity={0.85}>
            <g transform={SCENE_T}>{out.bg}</g>
            <g transform={`translate(540 900) rotate(${t * 6})`} fill="none" stroke="#9a9a9a" strokeWidth={3}>
              {bgRos.map((d, i) => <path key={i} d={d} />)}
            </g>
          </g>
        </svg>
      </Layer>
      <Layer z={0}>
        <svg width={1080} height={1920} style={{ position: "absolute" }}>
          <Defs id={id + "m"} ink={ink} paper={paper} />
          <g filter={`url(#${id}m)`}><g transform={SCENE_T}>{out.eng}</g></g>
        </svg>
      </Layer>
      <Layer z={70}>
        <svg width={1080} height={1920} style={{ position: "absolute" }}>
          <g transform={SCENE_T}>{out.over}</g>
          {uv && <rect x={0} y={0} width={1080} height={1920} fill="#7a2cff" opacity={0.18} style={{ mixBlendMode: "screen" }} />}
          {uv && <UVFibers t={t} />}
        </svg>
      </Layer>
    </div>
  );
};

// Forgrund: graverede sedler og mønter der svæver og drejer i 3D tæt på kameraet
const Floaters: React.FC<{ t: number; ink: string }> = ({ t, ink }) => (
  <>
    {Array.from({ length: 6 }, (_, i) => {
      const side = i % 2 ? 1 : -1;
      const x = 540 + side * (430 + rnd(i) * 160), y = ((rnd(i + 3) * 1920 - t * (40 + rnd(i) * 50)) % 2200 + 2200) % 2200 - 140;
      const z = 260 + rnd(i + 7) * 260;
      const ry = t * (60 + rnd(i) * 80) + i * 40, rx = Math.sin(t + i) * 30;
      return (
        <div key={i} style={{ position: "absolute", left: x - 170, top: y - 90, width: 340, height: 180, transform: `translateZ(${z}px) rotateY(${ry}deg) rotateX(${rx}deg) rotateZ(${side * 20}deg)` }}>
          <svg width={340} height={180}>
            <defs><EngraveDefs id={"fl" + i} ink={ink} w={340} h={180} paper="#efe7d3" /><PropDefs /></defs>
            <g filter={`url(#fl${i})`}>{i % 3 === 2 ? <Coin x={170} y={90} s={2} /> : <MiniNote x={170} y={90} s={1.05} tone={0.8} />}</g>
          </svg>
        </div>
      );
    })}
  </>
);

const UVFibers: React.FC<{ t: number }> = ({ t }) => (
  <g>
    {Array.from({ length: 90 }, (_, i) => {
      const x = rnd(i) * 1080, y = rnd(i + 50) * 1920, a = rnd(i + 99) * 6.28;
      const c = ["#c9ff4a", "#ff4ad8", "#4af0ff", "#fff04a"][i % 4];
      return <path key={i} d={`M${x} ${y} q${Math.cos(a) * 20} ${Math.sin(a) * 20} ${Math.cos(a + 1) * 40} ${Math.sin(a + 1) * 40}`} stroke={c} strokeWidth={3} fill="none" opacity={0.6 + 0.4 * Math.sin(t * 10 + i)} />;
    })}
  </g>
);

// Guld-segl med 16 (stamp-overgangen)
const Seal: React.FC<{ r: number; ink: string; t: number }> = ({ r, ink, t }) => (
  <svg width={1080} height={1920} style={{ position: "absolute" }}>
    <defs>
      <radialGradient id="sealG" cx="0.4" cy="0.35" r="0.8"><stop offset="0" stopColor="#fff3c4" /><stop offset="0.5" stopColor="#d9a441" /><stop offset="1" stopColor="#6e4610" /></radialGradient>
    </defs>
    <g transform={`translate(540 960) rotate(${t * 40})`}>
      {Array.from({ length: 48 }, (_, i) => <path key={i} d={`M0 ${-r} L${r * 0.07} ${-r * 0.9} L${-r * 0.07} ${-r * 0.9} Z`} fill="#b8862e" transform={`rotate(${i * 7.5})`} />)}
      <circle r={r * 0.9} fill="url(#sealG)" stroke="#5a3a10" strokeWidth={r * 0.02} />
      {Array.from({ length: 6 }, (_, i) => <path key={"g" + i} d={rosette(0, 0, r * (0.55 + i * 0.05), r * 0.03, 16, i, 300)} fill="none" stroke="#7a5218" strokeWidth={2} />)}
    </g>
    <text x={540} y={960 + r * 0.22} textAnchor="middle" fontFamily="CinzelDeco" fontSize={r * 0.62} fill={ink} stroke="#fff1c0" strokeWidth={3}>16</text>
  </svg>
);

export const LarryVideo2: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const si = sceneAt(t);
  const ink = INKS[SCENES[si][2]];
  const uvNow = UV.some(([a, b]) => t >= a && t < b);

  // ---- 3D-kamera: drej/glid hele tiden + punch på nøgleord + beat ----
  let punch = 0, shake = 0;
  for (const [ht, s] of HITS) { const e = env(t, ht, 0.03, 0.22); punch += e * s; shake += e * s; }
  let beat = 0;
  for (const b of BEATS) beat = Math.max(beat, env(t, b, 0.02, 0.12));
  const lt = t - SCENES[si][0];
  const yaw = Math.sin(t * 0.55 + si) * 7 + Math.sin(lt * 1.1) * 2;
  const pitch = Math.sin(t * 0.43 + si * 2) * 4 - 2;
  const push = clamp(lt / 3) * 110 + punch * 60 + beat * 12;
  const sx = Math.sin(t * 53) * shake * 9, sy = Math.cos(t * 47) * shake * 9;
  const cam = `translate(${sx}px, ${sy}px) translateZ(${push}px) rotateX(${pitch}deg) rotateY(${yaw}deg)`;

  // ---- overgang? ----
  let k = -1;
  for (let j = 0; j < SCENES.length - 1; j++) { const b = SCENES[j + 1][0]; if (t >= b - TB && t < b + TA) k = j; }
  let stage: React.ReactNode;
  let overlay: React.ReactNode = null;
  if (k < 0) {
    stage = <SceneStack si={si} t={t} key2="c" />;
  } else {
    const b = SCENES[k + 1][0];
    const p = clamp((t - (b - TB)) / (TB + TA));
    const [type, px0, py0] = TRANS[k];
    const [px, py] = toScreen(px0, py0);
    const tOut = Math.min(t, b - 0.001), tIn = Math.max(t, b);
    const outEl = (extra: React.CSSProperties) => <div style={{ ...abs, ...extra }}><SceneStack si={k} t={tOut} key2="o" /></div>;
    const inEl = (extra: React.CSSProperties) => <div style={{ ...abs, ...extra }}><SceneStack si={k + 1} t={tIn} key2="i" /></div>;
    const inkOut = INKS[SCENES[k][2]];
    if (type === "portal") {
      // kameraet dykker ind i et objekt; den nye scene folder sig ud fra midten af det
      const a = clamp(p / 0.55);
      const sc = 1 + Math.pow(a, 2.6) * 22;
      const bIn = easeOut(clamp((p - 0.5) / 0.5));
      stage = p < 0.55
        ? outEl({ transformOrigin: `${px}px ${py}px`, transform: `scale(${sc}) rotateZ(${a * a * 25}deg)` })
        : inEl({ transformOrigin: "540px 960px", transform: `translateZ(${lerp(-1400, 0, bIn)}px) rotateZ(${lerp(-18, 0, bIn)}deg)` });
      const dark = p < 0.55 ? clamp((p - 0.42) / 0.13) : 1 - clamp((p - 0.55) / 0.2);
      overlay = <div style={{ ...abs, background: `radial-gradient(circle at 50% 50%, ${inkOut}00 ${lerp(70, 0, dark)}%, ${inkOut} ${lerp(100, 10, dark)}%)`, opacity: dark }} />;
    } else if (type === "flip") {
      // hele sedlen vendes i 3D
      const r = p < 0.5 ? ease(p / 0.5) * 90 : -90 + ease((p - 0.5) / 0.5) * 90;
      const s = 1 - Math.sin(p * Math.PI) * 0.22;
      stage = (p < 0.5 ? outEl : inEl)({ transformOrigin: "540px 960px", transform: `scale(${s}) rotateY(${r}deg)` });
      overlay = <div style={{ ...abs, background: "#0b0b0b", zIndex: -1 }} />;
    } else if (type === "curl") {
      // siden løftes op og væk (hængslet i toppen)
      const a = ease(p);
      stage = (
        <>
          {inEl({ transform: `translateZ(${lerp(-300, 0, a)}px)` })}
          {a < 0.98 && outEl({ transformOrigin: "540px 0px", transform: `rotateX(${a * 105}deg)`, boxShadow: `0 ${40 + a * 80}px 80px rgba(0,0,0,${0.5 * (1 - a)})` })}
        </>
      );
    } else if (type === "strips") {
      // tællemaskine: billedet bladres væk i 6 lodrette strimler
      const N = 6, w = 1080 / N;
      stage = (
        <>
          {inEl({})}
          {Array.from({ length: N }, (_, i) => {
            const q = clamp((p - i * 0.07) / 0.5);
            if (q >= 1) return null;
            return (
              <div key={i} style={{ ...abs, transformOrigin: `${i * w + w / 2}px 960px`, transform: `translateY(${-ease(q) * 300}px) translateZ(${ease(q) * 500}px) rotateY(${-ease(q) * 95}deg) rotateZ(${(i - 2.5) * q * 6}deg)` }}>
                <SceneStack si={k} t={tOut} key2={"s" + i} strip={[i * w, (i + 1) * w + 1]} />
              </div>
            );
          })}
        </>
      );
    } else if (type === "stamp") {
      // guld-segl slår ned i billedet, scenen skiftes under det, seglet flyver væk
      const hit = p < 0.42 ? ease(p / 0.42) : 1;
      const away = clamp((p - 0.55) / 0.45);
      stage = (p < 0.45 ? outEl : inEl)({ transform: `scale(${1 + env(t, b - TB + 0.42 * (TB + TA), 0.02, 0.15) * 0.06})` });
      overlay = (
        <div style={{ ...abs, transform: `translateZ(${lerp(1300, 0, hit) - away * 2200}px) rotateY(${away * 70}deg)`, opacity: 1 - away }}>
          <Seal r={430} ink={inkOut} t={t} />
        </div>
      );
    } else {
      // dolly: kameraet flyver gennem den gamle scene, den nye kommer langt inde fra
      const a = Math.pow(p, 1.6);
      stage = (
        <>
          {inEl({ transform: `translateZ(${lerp(-2600, 0, easeOut(p))}px)` })}
          {p < 0.8 && outEl({ transformOrigin: `${px}px ${py}px`, transform: `translateZ(${a * 1450}px)`, opacity: 1 - clamp((p - 0.55) / 0.25) })}
        </>
      );
    }
  }

  const serial = 15 + LINES.flat().filter((w) => w.t <= t).length;
  const outro = clamp((t - OUTRO) / 0.6);
  const paper = uvNow ? "#120a24" : TINT[ink];

  return (
    <AbsoluteFill style={{ background: "#0b0b0b", perspective: P, perspectiveOrigin: "540px 900px", overflow: "hidden" }}>
      <Audio src={staticFile("larry.mp3")} />
      <div style={{ ...abs, transform: cam }}>
        {stage}
        <Floaters t={t} ink={ink} />
      </div>
      {overlay}
      {/* tekst + seddel-detaljer følger kameraet lidt (let parallakse) */}
      <div style={{ ...abs, transform: `rotateX(${pitch * 0.4}deg) rotateY(${yaw * 0.4}deg) translate(${sx * 0.5}px, ${sy * 0.5}px)` }}>
        <svg width={1080} height={1920} style={{ position: "absolute" }}>
          <defs>
            <linearGradient id="goldText" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#fff4cf" /><stop offset="0.45" stopColor="#e6b85a" /><stop offset="0.55" stopColor="#b9822c" /><stop offset="1" stopColor="#f2d488" />
            </linearGradient>
            <linearGradient id="textFog2" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor={paper} stopOpacity="0.9" /><stop offset="0.55" stopColor={paper} stopOpacity="0.65" /><stop offset="1" stopColor={paper} stopOpacity="0" />
            </linearGradient>
          </defs>
          <rect x={0} y={0} width={1080} height={860} fill="url(#textFog2)" />
          <NoteMarks ink={uvNow ? "#e070ff" : ink} serial={serial} t={t} />
          <Lyrics t={t} ink={uvNow ? "#c9ff4a" : ink} />
        </svg>
      </div>
      {outro > 0 && <Outro2 t={t - OUTRO} />}
    </AbsoluteFill>
  );
};

// Outro: sedlen vender – bagsiden viser LARRY 16 i 3D
const Outro2: React.FC<{ t: number }> = ({ t }) => {
  const a = easeOut(clamp(t / 0.7));
  const b = clamp((t - 0.6) / 0.4);
  return (
    <div style={{ ...abs, transformOrigin: "540px 960px", transform: `rotateY(${lerp(-100, 0, a)}deg)`, opacity: clamp(t / 0.15) }}>
      <svg width={1080} height={1920}>
        <defs>
          <linearGradient id="goldOut" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#fff4cf" /><stop offset="0.45" stopColor="#e6b85a" /><stop offset="0.55" stopColor="#b9822c" /><stop offset="1" stopColor="#f2d488" />
          </linearGradient>
        </defs>
        <rect x={0} y={0} width={1080} height={1920} fill="#0e0d0b" />
        {Array.from({ length: 16 }, (_, i) => <path key={i} d={rosette(540, 860, 300 + i * 22, 26, 14, i * 0.4 + t, 400)} fill="none" stroke="#5a4520" strokeWidth={1.2} />)}
        <text x={540} y={680} textAnchor="middle" fontFamily="Cinzel" fontSize={44} letterSpacing={18} fill="#e6c27a">LARRY</text>
        <text x={540} y={1030} textAnchor="middle" fontFamily="CinzelDeco" fontSize={420} fill="url(#goldOut)" stroke="#5a3a10" strokeWidth={3}>16</text>
        <text x={540} y={1130} textAnchor="middle" fontFamily="CormItalic" fontSize={56} fill="#f2e2b8">hvorfor ta' seksten?</text>
        <g opacity={b} transform="translate(0 1380)">
          {[["♥", "LIKE", "hvis den ramte"], ["✓", "FØLG", "for mere"], ["✎", "SKRIV", "hvad du synes"]].map(([ic, w, s], i) => (
            <g key={i} transform={`translate(${200 + i * 340} 0)`}>
              <text x={0} y={0} textAnchor="middle" fontSize={64} fill="#e6c27a">{ic}</text>
              <text x={0} y={80} textAnchor="middle" fontFamily="CinzelDeco" fontSize={52} fill="#fff">{w}</text>
              <text x={0} y={124} textAnchor="middle" fontFamily="CormItalic" fontSize={32} fill="#cdbb90">{s}</text>
            </g>
          ))}
          <text x={540} y={210} textAnchor="middle" fontFamily="CormItalic" fontSize={36} fill="#cdbb90">og ønsk det næste nummer</text>
        </g>
      </svg>
    </div>
  );
};
