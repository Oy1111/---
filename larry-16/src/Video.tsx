import { AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/fonts";
import { EngraveDefs } from "./Engrave";
import { LarryDefs } from "./world/Larry";
import { PropDefs } from "./world/Props";
import { Paper, NoteMarks } from "./world/Note";
import { SCENE_FNS, Ctx } from "./world/Scenes";
import { Lyrics } from "./components/Lyrics";
import { SCENES, LINES, HITS, BEATS, TOTAL, OUTRO, UV } from "./data/timing";
import { clamp, ease, easeOut, env, lerp, rnd } from "./lib";

loadFont({ family: "Cinzel", url: staticFile("Cinzel.woff2") });
loadFont({ family: "CinzelDeco", url: staticFile("CinzelDeco.woff2") });
loadFont({ family: "CormItalic", url: staticFile("CormItalic.woff2") });
loadFont({ family: "Mono", url: staticFile("Mono.woff2") });

const SCENE_T = "translate(540 1200) scale(1.32) translate(-540 -1250)";
export const DURATION = Math.round(TOTAL * 30);
const INKS = ["#1d3566", "#8f1d2c", "#1c4f9c", "#a8501a", "#20653f", "#5b2a7c", "#6b4a1c", "#2f2f2f"];
const TINT: Record<string, string> = {
  "#1d3566": "#ece6d4", "#8f1d2c": "#f1e2d6", "#1c4f9c": "#e4e8e6", "#a8501a": "#f3e4cc", "#20653f": "#e3eadb", "#5b2a7c": "#ebe2e8", "#6b4a1c": "#efe5cf", "#2f2f2f": "#e9e6df",
};
const norm = (s: string) => s.toLowerCase().replace(/[^a-zæøå0-9'-]/g, "");

const sceneAt = (t: number) => {
  let i = 0;
  for (let k = 0; k < SCENES.length; k++) if (t >= SCENES[k][0]) i = k;
  return i;
};

const makeCtx = (si: number, t: number): Ctx => {
  const [st, , , li] = SCENES[si];
  const nx = si + 1 < SCENES.length ? SCENES[si + 1][0] : OUTRO;
  const words = LINES[li] || [];
  const W = (w: string, k = 0) => {
    const m = words.filter((x) => norm(x.w) === w);
    return m.length ? m[Math.min(k, m.length - 1)].t : 1e9;
  };
  const on = (w: string, d = 0.3, k = 0) => clamp((t - W(w, k)) / d);
  // mund: åben kort efter hvert ord
  let talk = 0;
  for (const x of words) { const dt = t - x.t; if (dt > -0.02 && dt < 0.25) talk = Math.max(talk, Math.sin((dt / 0.25) * Math.PI)); }
  return { t, lt: t - st, dur: nx - st, W, on, talk };
};

export const LarryVideo: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const si = sceneAt(t);
  const [st, name, inkI] = SCENES[si];
  const ink = INKS[inkI];
  const uv = UV.some(([a, b]) => t >= a && t < b);
  const inkNow = uv ? "#e070ff" : ink;
  const paper = uv ? "#120a24" : TINT[ink];

  // kamera: blid push-in pr. scene + punch på hits + beat-puls
  let punch = 0, shake = 0;
  for (const [ht, s] of HITS) { const e = env(t, ht, 0.03, 0.22); punch += e * 0.035 * s; shake += e * s; }
  let beat = 0;
  for (const b of BEATS) beat = Math.max(beat, env(t, b, 0.02, 0.12));
  const zoom = 1 + clamp((t - st) / 3) * 0.035 + punch + beat * 0.006;
  const sx = Math.sin(t * 53) * shake * 7, sy = Math.cos(t * 47) * shake * 7;
  const camY = 1100;

  // overgang: den forrige vignet flyves af som en seddel fra bunken
  const tr = clamp((t - st) / 0.3);
  const prev = si > 0 && tr < 1 ? si - 1 : -1;

  const cur = SCENE_FNS[name](makeCtx(si, t));
  const prv = prev >= 0 ? SCENE_FNS[SCENES[prev][1]](makeCtx(prev, t)) : null;
  const prevInk = prev >= 0 ? INKS[SCENES[prev][2]] : ink;

  const serial = 15 + LINES.flat().filter((w) => w.t <= t).length;
  const outro = clamp((t - OUTRO) / 0.6);

  return (
    <AbsoluteFill style={{ background: "#0b0b0b" }}>
      <Audio src={staticFile("larry.mp3")} />
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <defs>
          <EngraveDefs id="eg" ink={inkNow} />
          <EngraveDefs id="egp" ink={prevInk} />
          <LarryDefs />
          <PropDefs />
          <linearGradient id="goldText" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#fff4cf" /><stop offset="0.45" stopColor="#e6b85a" /><stop offset="0.55" stopColor="#b9822c" /><stop offset="1" stopColor="#f2d488" />
          </linearGradient>
          <linearGradient id="goldFoil" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#fff1c0" /><stop offset="0.5" stopColor="#d7a33f" /><stop offset="1" stopColor="#8a5a14" />
          </linearGradient>
          <linearGradient id="textFog" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={paper} stopOpacity="0.92" /><stop offset="0.55" stopColor={paper} stopOpacity="0.7" /><stop offset="1" stopColor={paper} stopOpacity="0" />
          </linearGradient>
          <linearGradient id="edgeShadow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#000" stopOpacity="0.35" /><stop offset="1" stopColor="#000" stopOpacity="0" /></linearGradient>
        </defs>
        <g transform={`translate(${sx} ${sy}) translate(540 ${camY}) scale(${zoom}) translate(-540 ${-camY})`}>
          <Paper tint={paper} />
          {uv && <UVFibers t={t} />}
          {/* FULDSKÆRM: scenen fylder hele billedet (ingen ramme/vindue). Scenerne er tegnet om (540,1240) og skaleres op. */}
          <g filter="url(#eg)" opacity={uv ? 0.9 : 1}><g transform={SCENE_T}>{cur.eng}</g></g>
          <g transform={SCENE_T}>{cur.over}</g>
          {uv && <rect x={0} y={0} width={1080} height={1920} fill="#7a2cff" opacity={0.18} style={{ mixBlendMode: "screen" }} />}
          {prv && (
            <g transform={`translate(${ease(tr) * 120} ${-ease(tr) * 2100}) rotate(${-ease(tr) * 8} 540 960)`}>
              <rect x={-40} y={1900} width={1160} height={60} fill="url(#edgeShadow)" />
              <rect x={0} y={0} width={1080} height={1920} fill={TINT[prevInk]} />
              <g filter="url(#egp)"><g transform={SCENE_T}>{prv.eng}</g></g>
              <g transform={SCENE_T}>{prv.over}</g>
            </g>
          )}
          {/* lys "papir-dis" øverst, så teksten altid kan læses oven på scenen */}
          <rect x={0} y={0} width={1080} height={900} fill="url(#textFog)" />
          <NoteMarks ink={inkNow} serial={serial} t={t} />
          <Lyrics t={t} ink={uv ? "#c9ff4a" : inkNow} />
          <rect x={0} y={0} width={1080} height={1920} fill="url(#pv)" />
        </g>
        {outro > 0 && <Outro t={t - OUTRO} />}
      </svg>
    </AbsoluteFill>
  );
};

// UV-lys: fluorescerende fibre i papiret (som på ægte sedler)
const UVFibers: React.FC<{ t: number }> = ({ t }) => (
  <g>
    {Array.from({ length: 90 }, (_, i) => {
      const x = rnd(i) * 1080, y = rnd(i + 50) * 1920, a = rnd(i + 99) * 6.28;
      const c = ["#c9ff4a", "#ff4ad8", "#4af0ff", "#fff04a"][i % 4];
      return <path key={i} d={`M${x} ${y} q${Math.cos(a) * 20} ${Math.sin(a) * 20} ${Math.cos(a + 1) * 40} ${Math.sin(a + 1) * 40}`} stroke={c} strokeWidth={3} fill="none" opacity={0.6 + 0.4 * Math.sin(t * 10 + i)} />;
    })}
  </g>
);

// Outro: sedlens bagside – LARRY + 16
const Outro: React.FC<{ t: number }> = ({ t }) => {
  const a = easeOut(clamp(t / 0.5));
  const b = clamp((t - 0.5) / 0.4);
  return (
    <g opacity={a}>
      <rect x={0} y={0} width={1080} height={1920} fill="#0e0d0b" />
      <g transform={`translate(540 860) scale(${lerp(1.3, 1, a)})`}>
        <text x={0} y={-180} textAnchor="middle" fontFamily="Cinzel" fontSize={40} letterSpacing={18} fill="#e6c27a">LARRY</text>
        <path d="M-60 -140 L60 -140" stroke="#e6c27a" strokeWidth={3} />
        <text x={0} y={170} textAnchor="middle" fontFamily="CinzelDeco" fontSize={420} fill="url(#goldText)" stroke="#5a3a10" strokeWidth={3}>16</text>
        <text x={0} y={270} textAnchor="middle" fontFamily="CormItalic" fontSize={56} fill="#f2e2b8">hvorfor ta' seksten?</text>
      </g>
      <g opacity={b} transform="translate(0 1340)">
        {[["♥", "LIKE", "hvis du tæller med"], ["+", "FØLG", "for mere Larry"], ["✎", "SKRIV", "dit yndlingsbar"]].map(([ic, w, s], i) => (
          <g key={i} transform={`translate(${200 + i * 340} 0)`}>
            <text x={0} y={0} textAnchor="middle" fontSize={64} fill="#e6c27a">{ic}</text>
            <text x={0} y={80} textAnchor="middle" fontFamily="CinzelDeco" fontSize={52} fill="#fff">{w}</text>
            <text x={0} y={124} textAnchor="middle" fontFamily="CormItalic" fontSize={32} fill="#cdbb90">{s}</text>
          </g>
        ))}
      </g>
    </g>
  );
};
