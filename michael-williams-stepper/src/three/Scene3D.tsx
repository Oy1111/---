import React, { useMemo } from "react";
import * as THREE from "three";
import { useThree } from "@react-three/fiber";
import { random } from "remotion";
import { Willy, WillyPose } from "./Willy";
import { Bike } from "./Bike";
import { WilloAve, SpotT } from "./WilloAve";
import { agendaTex, billTex, bubbleTex, canvasTex, dialTex, glowTex, paperTex, portraitTex, posterTex, textTex } from "./tex";
import { LINES, wordTimes, H2 } from "../data/timing";
import { clamp, easeOut, lerp, smooth, beatPulse, hitAmt } from "../lib";

/* ---------------- tidshjælpere ---------------- */
const w0 = (l: number, w: string, i = 0) => wordTimes(l, w)[i] ?? 999;
const st = (l: number) => LINES[l][0].t;
const en = (l: number) => LINES[l][LINES[l].length - 1].t + 0.5;
const ap = (t: number, a: number, d = 0.3) => easeOut((t - a) / d);
const win = (t: number, a: number, b: number, fi = 0.3, fo = 0.4) => clamp((t - a) / fi) * (1 - clamp((t - b) / fo));
/** stomp-kurve: foden løftes ~0.35 s før ordet og slås ned på ordet */
const stompAt = (t: number, w: number) => {
  const d = t - w;
  if (d < -0.38 || d > 0.02) return 0;
  return d < -0.1 ? smooth((d + 0.38) / 0.22) : clamp(-d / 0.1);
};

export const SIGN_FLIP = () => w0(31, "os");
export const FREEZE = () => [w0(15, "vent") - 0.02, w0(16, "samme") + 0.05] as const;

/* ---------------- kamera ---------------- */
type Key = { t: number; p: [number, number, number]; l: [number, number, number]; f: number; r?: number };
const K = (t: number, p: [number, number, number], l: [number, number, number], f = 42, r = 0): Key => ({ t, p, l, f, r });

const buildKeys = (): Key[] => {
  const hook = (o: number, h2: boolean): Key[] => {
    const m = h2 ? -1 : 1; // hook 2 spejler nogle vinkler
    return [
      K(o + 0.0, [0.0, 5.2, 9.5], [0, 1.9, -1.5], 50),
      K(o + 0.95, [0.35 * m, 1.75, 4.3], [0, 1.42, 0], 40),
      K(o + 1.75, [0.2 * m, 1.66, 2.5], [0, 1.52, 0], 40),
      K(o + 2.95, [-0.7, 1.75, 5.8], [-0.45, 1.15, -0.4], 44),
      K(o + 3.3, [-0.55, 1.7, 5.4], [-0.4, 1.15, -0.4], 44),
      K(o + 3.95, [0.42, 1.64, 1.45], [0.12, 1.5, 0.38], 40),
      K(o + 4.6, [0.38, 1.62, 1.35], [0.12, 1.5, 0.38], 40),
      K(o + 5.05, [0.95 * m, 0.32, 1.7], [0.15, 0.28, 0.1], 50, 0.06 * m),
      K(o + 5.75, [0.85 * m, 0.42, 1.95], [0.15, 0.42, 0.1], 50),
      K(o + 6.35, [0.0, 0.95, 6.2], [0, 1.45, 0], 46),
      K(o + 8.3, [2.3 * m, 1.3, 5.0], [0, 1.35, 0], 46),
      K(o + 8.85, [0.25, 1.55, 3.4], [0, 1.4, 0], 42),
      K(o + 9.6, [0.0, 1.5, 3.7], [0, 1.4, 0], 42),
      K(o + 10.05, [0.12, 1.64, 1.4], [0.11, 1.52, 0.37], 40),
      K(o + 11.3, [0.06, 1.62, 1.3], [0.11, 1.52, 0.37], 40),
      K(o + 11.75, [0.0, 0.85, 5.4], [0, 1.35, 0], 48),
      K(o + 13.2, [-1.3 * m, 1.05, 5.6], [0, 1.35, 0], 48),
    ];
  };
  const v: Key[] = [
    K(14.0, [2.3, 1.62, 2.4], [2.9, 1.55, 0.45], 42),
    K(15.0, [2.05, 1.62, 2.7], [2.5, 1.65, 0.3], 42),
    K(15.3, [-1.3, 1.75, 1.1], [-0.9, 1.05, -0.85], 40),
    K(15.55, [-0.48, 1.34, -0.78], [-0.91, 1.05, -0.85], 38),
    K(16.9, [-0.5, 1.31, -0.8], [-0.91, 1.05, -0.85], 38),
    K(17.55, [0.3, 0.5, 2.0], [0.6, 0.16, 0.9], 42),
    K(18.5, [0.9, 0.45, 1.95], [1.4, 0.14, 0.95], 40),
    K(18.95, [0.0, 1.58, 3.1], [0, 1.55, 0], 42),
    K(20.3, [0.3, 1.6, 3.3], [0, 1.55, 0], 42),
    K(20.95, [-2.4, 1.2, 3.7], [0, 1.3, -0.3], 44),
    K(21.95, [1.7, 0.95, 1.5], [0.48, 0.62, -0.67], 40),
    K(23.1, [1.35, 1.05, 1.7], [0.48, 0.8, -0.67], 40),
    K(23.65, [-1.7, 0.45, 2.5], [0, 1.4, 0], 46, 0.18),
    K(25.55, [-0.9, 0.7, 2.9], [0, 1.4, 0], 46, -0.1),
    K(25.9, [0.0, 1.52, 2.4], [0, 1.45, 0], 40),
    K(26.4, [0.0, 1.52, 2.3], [0, 1.45, 0], 40),
    K(26.66, [0.06, 1.7, 0.8], [0.02, 1.64, 0], 30),
    K(27.0, [-0.6, 1.6, 2.7], [-3.0, 0.8, -0.8], 48),
    K(28.0, [-1.4, 1.6, 2.8], [-3.6, 0.8, -0.8], 48),
    K(28.4, [-0.6, 2.95, -0.5], [-0.72, 2.55, -7.5], 40),
    K(29.75, [-0.7, 2.85, -1.7], [-0.72, 2.55, -7.5], 34),
    K(30.05, [-2.6, 1.7, 2.4], [-1.9, 1.2, -1.2], 50),
    K(31.25, [-2.3, 1.6, 2.6], [-1.9, 0.5, -1.0], 50),
    K(31.45, [0.3, 1.6, 2.3], [0, 1.6, 0], 42),
    K(33.0, [0.2, 1.55, 2.5], [0, 1.5, 0], 42),
    K(33.5, [1.2, 1.6, 3.8], [1.4, 1.3, 0], 44),
    K(34.9, [3.5, 1.65, 2.2], [3.5, 1.3, -3], 44),
    K(36.25, [3.5, 1.62, 0.5], [3.5, 1.4, -3.5], 42),
    K(37.3, [2.45, 1.75, -2.75], [3.5, 1.5, -4.15], 44),
    K(37.95, [2.5, 1.7, -2.6], [3.6, 1.35, -3.9], 46),
    K(39.4, [3.5, 1.5, 0.9], [3.5, 1.15, -2.5], 44),
    K(39.85, [2.4, 1.55, 2.2], [3.3, 1.1, -1], 44),
  ];
  const keys = [...hook(0, false), ...v, ...hook(H2, true).filter((k) => k.t > 40.05)];
  keys.push(K(53.15, [0.2, 1.1, 5.0], [0, 1.4, 0], 46), K(54.0, [0, 4.8, 10.5], [-0.6, 2.1, -1], 50), K(56, [0, 5.4, 11.5], [-0.6, 2.2, -1], 50));
  keys.sort((a, b) => a.t - b.t);
  return keys;
};
const KEYS = buildKeys();
const camAt = (t: number) => {
  let i = 0;
  while (i < KEYS.length - 2 && KEYS[i + 1].t <= t) i++;
  const a = KEYS[i], b = KEYS[i + 1];
  const u = smooth((t - a.t) / (b.t - a.t));
  const L3 = (x: number[], y: number[]) => new THREE.Vector3(lerp(x[0], y[0], u), lerp(x[1], y[1], u), lerp(x[2], y[2], u));
  return { p: L3(a.p, b.p), l: L3(a.l, b.l), f: lerp(a.f, b.f, u), r: lerp(a.r ?? 0, b.r ?? 0, u) };
};

const CameraRig: React.FC<{ t: number }> = ({ t }) => {
  const { camera } = useThree();
  const c = camAt(t);
  const h = hitAmt(t);
  const sh = h * 0.025;
  c.p.x += Math.sin(t * 0.9) * 0.02 + Math.sin(t * 41) * sh;
  c.p.y += Math.sin(t * 1.3) * 0.012 + Math.cos(t * 37) * sh;
  camera.position.copy(c.p);
  const cam = camera as THREE.PerspectiveCamera;
  cam.fov = c.f * (1 - beatPulse(t) * 0.006 - h * 0.02);
  camera.lookAt(c.l);
  camera.rotateZ(c.r);
  cam.updateProjectionMatrix();
  return null;
};

/* ---------------- små komponenter ---------------- */
const Glow: React.FC<{ pos: [number, number, number]; s: number; tex: THREE.Texture; op: number }> = ({ pos, s, tex, op }) =>
  op <= 0 ? null : (
    <sprite position={pos} scale={[s, s, s]}>
      <spriteMaterial map={tex} transparent opacity={op} depthWrite={false} blending={THREE.AdditiveBlending} toneMapped={false} />
    </sprite>
  );
const Panel: React.FC<{ pos: [number, number, number]; w: number; h: number; tex: THREE.Texture; op?: number; rot?: [number, number, number]; lit?: boolean; scale?: number }> = ({ pos, w, h, tex, op = 1, rot = [0, 0, 0], lit = true, scale = 1 }) =>
  op <= 0 ? null : (
    <mesh position={pos} rotation={rot} scale={scale}>
      <planeGeometry args={[w, h]} />
      {lit ? <meshBasicMaterial map={tex} transparent opacity={op} toneMapped={false} side={THREE.DoubleSide} depthWrite={false} /> : <meshStandardMaterial map={tex} transparent opacity={op} side={THREE.DoubleSide} roughness={0.7} />}
    </mesh>
  );

const Rain: React.FC<{ t: number; amount: number }> = ({ t, amount }) => {
  const N = 520;
  const ref = useMemo(() => new THREE.InstancedMesh(new THREE.BoxGeometry(0.005, 0.3, 0.005), new THREE.MeshBasicMaterial({ color: "#a8c8e8", transparent: true, opacity: 0.4 }), N), []);
  const m = new THREE.Matrix4();
  for (let i = 0; i < N; i++) {
    const x = (random(`rx${i}`) - 0.5) * 12;
    const z = (random(`rz${i}`) - 0.5) * 12 + 1;
    const y = 7 - ((random(`ry${i}`) * 7 + t * (9 + random(`rs${i}`) * 4)) % 7);
    m.makeTranslation(x, i < N * amount ? y : -50, z);
    ref.setMatrixAt(i, m);
  }
  ref.instanceMatrix.needsUpdate = true;
  return <primitive object={ref} />;
};

/** fyrrenåle/blade der driver ned (fryser på "vent lige") */
const Leaves: React.FC<{ ta: number }> = ({ ta }) => {
  const N = 90;
  const ref = useMemo(() => {
    const im = new THREE.InstancedMesh(new THREE.PlaneGeometry(0.05, 0.016), new THREE.MeshStandardMaterial({ color: "#6a8a3a", side: THREE.DoubleSide, roughness: 0.8 }), N);
    return im;
  }, []);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), p = new THREE.Vector3(), s = new THREE.Vector3(1, 1, 1);
  for (let i = 0; i < N; i++) {
    const sp = 0.25 + random(`fs${i}`) * 0.3;
    const y = 6 - ((random(`fy${i}`) * 6 + ta * sp) % 6);
    p.set((random(`fx${i}`) - 0.5) * 9 + Math.sin(ta * 0.8 + i) * 0.3, y, (random(`fz${i}`) - 0.5) * 6 + 0.5);
    q.setFromEuler(new THREE.Euler(ta * 2 + i, ta * 1.3 + i * 2, ta + i));
    m.compose(p, q, s); ref.setMatrixAt(i, m);
  }
  ref.instanceMatrix.needsUpdate = true;
  return <primitive object={ref} />;
};

/** chokoladebar (4 fingre) der knækkes */
const Choc: React.FC<{ snap: number }> = ({ snap }) => {
  const mat = useMemo(() => new THREE.MeshPhysicalMaterial({ color: "#4a2412", roughness: 0.35, clearcoat: 0.6 }), []);
  const wrap = useMemo(() => new THREE.MeshPhysicalMaterial({ color: "#c8102a", roughness: 0.3, clearcoat: 1, metalness: 0.2 }), []);
  const half = (s: number) => (
    <group position={[s * (0.002 + snap * 0.03), snap * 0.02, 0]} rotation={[0, 0, -s * snap * 0.55]}>
      {[0, 1].map((i) => (
        <mesh key={i} position={[s * (0.0135 + i * 0.027), 0, 0]} material={mat}><boxGeometry args={[0.024, 0.11, 0.016]} /></mesh>
      ))}
      <mesh position={[s * 0.027, -0.045, -0.002]} material={wrap}><boxGeometry args={[0.056, 0.05, 0.02]} /></mesh>
    </group>
  );
  return (
    <group>
      {half(-1)}
      {half(1)}
      {snap > 0 &&
        Array.from({ length: 14 }).map((_, i) => {
          const k = snap;
          return (
            <mesh key={i} position={[(random(`cx${i}`) - 0.5) * 0.08 * k * 3, -k * k * 0.5 * random(`cy${i}`) + 0.02, (random(`cz${i}`) - 0.5) * 0.06 * k * 3]} material={mat}>
              <boxGeometry args={[0.006, 0.006, 0.006]} />
            </mesh>
          );
        })}
    </group>
  );
};

const Rat: React.FC<{ x: number; z: number; ph: number; look?: number; s?: number }> = ({ x, z, ph, look = 0, s = 1 }) => {
  const fur = useMemo(() => new THREE.MeshStandardMaterial({ color: "#6a625a", roughness: 0.9 }), []);
  return (
    <group position={[x, 0.035 * s + Math.abs(Math.sin(ph)) * 0.012, z]} rotation={[0, -Math.PI / 2 + look, 0]} scale={s}>
      <mesh scale={[0.045, 0.035, 0.08]} material={fur}><sphereGeometry args={[1, 14, 10]} /></mesh>
      <mesh position={[0, 0.01, 0.085]} rotation={[Math.PI / 2, 0, 0]} scale={[1, 1, 0.8]} material={fur}><coneGeometry args={[0.026, 0.06, 12]} /></mesh>
      {[-1, 1].map((e) => (
        <group key={e}>
          <mesh position={[e * 0.018, 0.035, 0.07]} material={fur}><sphereGeometry args={[0.011, 8, 6]} /></mesh>
          <mesh position={[e * 0.012, 0.022, 0.1]}><sphereGeometry args={[0.004, 6, 4]} /><meshBasicMaterial color="#ff4a3a" toneMapped={false} /></mesh>
        </group>
      ))}
      <mesh position={[0, -0.01, -0.15]} rotation={[Math.PI / 2 + 0.3, Math.sin(ph * 2) * 0.3, 0]} material={fur}><cylinderGeometry args={[0.003, 0.006, 0.16, 6]} /></mesh>
    </group>
  );
};

/* ---------------- hovedscene ---------------- */
export const Scene3D: React.FC<{ t: number }> = ({ t }) => {
  const tx = useMemo(
    () => ({
      agenda: agendaTex(), poster: posterTex(), dial: dialTex(), paper: paperTex("VERS?"), portrait: portraitTex(), bill: billTex(),
      warm: glowTex("#ffb867"), white: glowTex("#ffffff"), red: glowTex("#ff2a3a"), smoke: glowTex("#8a96a8"), cyan: glowTex("#6ad8ff"), moon: glowTex("#d8e8ff"),
      bubbles: ["bla bla", "snak snak", "hva så?", "…", "tal tal"].map((b) => bubbleTex(b)),
      z: textTex("Z", "#cfe0ff", 128, 128, "bold 110px Anton, sans-serif"),
      stepper: canvasTex(512, 112, (g) => {
        g.fillStyle = "#1e4a5a"; g.beginPath(); g.roundRect(0, 0, 512, 112, 10); g.fill();
        g.strokeStyle = "#e8eef0"; g.lineWidth = 5; g.beginPath(); g.roundRect(8, 8, 496, 96, 8); g.stroke();
        g.fillStyle = "#fff6d8"; g.font = "bold 70px Anton, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("STEPPER AVE.", 256, 60);
      }),
      ring: (() => {
        const c = canvasTex(256, 256, (g) => {
          const gr = g.createRadialGradient(128, 128, 80, 128, 128, 128);
          gr.addColorStop(0, "rgba(255,255,255,0)"); gr.addColorStop(0.75, "rgba(255,220,160,0.9)"); gr.addColorStop(1, "rgba(255,220,160,0)");
          g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
        });
        return c;
      })(),
    }),
    [],
  );

  const [fz0, fz1] = FREEZE();
  const ta = t < fz0 ? t : t < fz1 ? fz0 : t - (fz1 - fz0); // animationstid (fryser)
  const frozen = t >= fz0 && t < fz1 ? 1 : 0;
  const h2 = t >= 40.0;
  const o = h2 ? 24 : 0;

  // ---------- hook-hændelser (begge hooks) ----------
  const dum = w0(o, "dum");
  const back = w0(o + 1, "back");
  const kit = w0(o + 2, "kitkat");
  const step1 = w0(o + 3, "stepper");
  const os1 = w0(o + 3, "os");
  const gider = w0(o + 5, "gider");
  const gent = w0(o + 5, "gentage");
  const guap = w0(o + 6, "guap");
  const step2 = w0(o + 7, "stepper");
  const os2 = w0(o + 7, "os");
  const uhs = [...LINES[o + 4], ...(h2 ? [] : LINES[12]), ...(h2 ? [] : LINES[20])].map((w) => w.t);

  const lamp = h2 ? 1 : t < dum - 0.25 ? 0.05 : t < dum + 0.05 ? (Math.floor(t * 22) % 2 ? 0.9 : 0.1) : 1;
  let pulse = 0;
  for (const u of uhs) { const d = t - u; if (d >= 0 && d < 0.25) pulse = Math.max(pulse, 1 - d / 0.25); }
  const head = h2 ? 1 : t < back - 0.08 ? 0 : t < back + 0.05 ? (Math.floor(t * 30) % 2) : 1;
  const yaw = h2 ? (t < dum - 0.2 ? 0.5 : 0) : t < dum - 0.2 ? -0.75 * (1 - ap(t, dum - 0.5, 0.3)) : 0;

  // ---------- vers-hændelser ----------
  const ferie = w0(8, "ferie");
  const topf = w0(9, "topfart");
  const rotter = w0(10, "rotter");
  const jerry = w0(10, "jerry");
  const toms = w0(11, "tomsnak");
  const kompakt = w0(13, "kompakt");
  const vision = w0(16, "vision");
  const fam = w0(17, "familieportræt");
  const sover = w0(18, "sover");
  const madras = w0(18, "madras");
  const interess = w0(19, "interess");
  const willyW = w0(21, "willy");
  const booth = w0(22, "booth");
  const tj = w0(23, "tj");
  const ud = w0(23, "ud");

  // ---------- Willys position / pose ----------
  let pos = new THREE.Vector3(0, 0, 0), rotY = 0, walk: number | undefined = undefined;
  const wa = 33.3, wb = 35.2, wc = 36.5;
  if (t >= wa && t < 40.15) {
    if (t < wb) { const u = smooth((t - wa) / (wb - wa)); pos.set(lerp(0, 3.5, u), 0, lerp(0, -0.1, u)); rotY = Math.PI / 2 * clamp((t - wa) / 0.3); walk = (t - wa) * 9; }
    else if (t < wc) { const u = smooth((t - wb) / (wc - wb)); pos.set(3.5, 0, lerp(-0.1, -3.55, u)); rotY = lerp(Math.PI / 2, Math.PI, clamp((t - wb) / 0.3)); walk = (t - wa) * 9; }
    else if (t < ud - 0.02) { pos.set(3.5, 0, -3.55); rotY = Math.PI - (t > tj ? 0.5 * ap(t, tj, 0.3) : 0); }
    else { const u = easeOut((t - ud) / 0.45); pos.set(3.5, 0, lerp(-3.55, -0.2, u)); rotY = Math.PI - 0.5; }
  }
  if (t >= 40.15) { pos.set(0, 0, 0); rotY = 0; }
  let arms: WillyPose["arms"] = "zip";
  if (t > st(o + 2) - 0.2 && t < en(o + 2) + 0.4) arms = "hold";
  if (t > st(o + 6) - 0.2 && t < en(o + 6) + 0.3) arms = "hold";
  if (!h2 && t > st(8) - 0.2 && t < ferie + 0.2) arms = "watch";
  if (!h2 && t >= fz0 - 0.1 && t < fz1 + 0.3) arms = "point";
  if (walk !== undefined) arms = "down";
  if (!h2 && t > ud - 0.05 && t < ud + 0.6) arms = "up";
  const step = stompAt(t, step1) + stompAt(t, step2) + stompAt(t, os1) * 0.6 + stompAt(t, os2) * 0.6;
  const blink = (ta % 3.7) < 0.12 ? 1 : 0;

  // ---------- crew ----------
  const crewOn = h2 ? clamp((t - (os1 - 0.25)) / 0.35) : win(t, os1 - 0.25, 13.6, 0.35, 0.4);
  const crew: [number, number, string][] = [[-1.55, 0.3, "#16181e"], [1.25, 0.32, "#1a1a20"], [-2.25, 0.1, "#14161c"], [2.05, 0.12, "#181a1f"]];
  if (h2) crew.push([-0.95, 0.55, "#121418"], [0.75, 0.6, "#15171c"]);

  // ---------- ekko-kopier ("gentage") ----------
  const echo = win(t, gider - 0.05, gent + 0.25, 0.15, 0.25);

  // ---------- lys/vejr ----------
  const wet = h2 ? 1 : 0.35;
  const portraitOn = !h2 ? win(t, st(17) - 0.2, en(17) + 0.4, 0.3, 0.4) : 0;
  const sleep = !h2 ? win(t, sover - 0.05, 33.4, 0.4, 0.8) : 0;
  const windows = 1 - sleep * 0.95;
  const garage = !h2 ? (t < willyW - 0.15 ? 0 : t < ud ? ap(t, willyW - 0.15, 0.7) : 1 - ap(t, ud + 0.05, 0.18)) : 0;
  const studio = !h2 ? win(t, willyW, ud + 0.1, 0.3, 0.2) : 0;
  const rec = !h2 && t > booth - 0.05 && t < ud ? (Math.floor(t * 3) % 2 ? 1 : 0.55) : 0;
  const beam = !h2 ? win(t, vision - 0.1, en(16), 0.2, 0.5) : 0;
  const rpm = !h2 ? (t < topf - 0.6 ? 0 : t < topf ? ap(t, topf - 0.6, 0.6) * 0.48 : 0.48 + Math.sin(t * 30) * 0.02) * (1 - clamp((t - 17.2) / 0.3)) : 0;
  const bikeLight = Math.min(1, head + beam * 1.5 + (rpm > 0 ? 0.3 : 0));
  const flip = SIGN_FLIP();

  return (
    <group>
      <CameraRig t={t} />
      <color attach="background" args={[h2 ? "#050d16" : "#06121a"]} />
      <fog attach="fog" args={[h2 ? "#0c1a26" : "#0a1e22", 7, h2 ? 30 : 38]} />
      <hemisphereLight args={["#3a6a7a", "#1a1410", h2 ? 0.55 : 0.7]} />
      <ambientLight intensity={0.12} />
      {/* måne + kantlys */}
      <Glow pos={[-14, 16, -30]} s={9} tex={tx.moon} op={0.85} />
      <SpotT pos={[-3, 6, -6]} target={[0, 1.2, 0]} color={h2 ? "#8ab0ff" : "#7ad8e8"} intensity={h2 ? 70 : 45} angle={0.4} penumbra={0.8} distance={20} />
      <SpotT pos={[1.6, 2.6, -1.2]} target={[0, 1.5, 0]} color="#7ad0ff" intensity={9} angle={0.6} />
      <SpotT pos={[-1.2, 2.2, 3.4]} target={[0, 1.5, 0]} color="#ffd8b0" intensity={5} angle={0.45} />
      <WilloAve t={ta} lamp={lamp} windows={windows} garage={garage} studio={studio} rec={rec} wet={wet} pulse={pulse} />
      {h2 && <Rain t={ta} amount={clamp((t - 40.0) / 0.8)} />}
      <Leaves ta={ta} />

      {/* motorcykel */}
      <group position={[-0.35, 0, -0.85]}>
        <Bike light={bikeLight} rpm={rpm} dial={tx.dial} />
      </group>
      {/* lyskegle fra forlygten ("vision") */}
      {beam > 0 && (
        <mesh position={[-1.15 - 3.5, 0.85, -0.85]} rotation={[0, 0, Math.PI / 2]}>
          <coneGeometry args={[1.4, 7, 32, 1, true]} />
          <meshBasicMaterial color="#fff2d0" transparent opacity={0.09 * beam} blending={THREE.AdditiveBlending} depthWrite={false} side={THREE.DoubleSide} toneMapped={false} />
        </mesh>
      )}
      <Glow pos={[-1.12, 0.9, -0.85]} s={0.9 + beam * 1.5} tex={tx.warm} op={bikeLight * 0.55} />
      {/* udstødningsrøg + "kompakt" */}
      {!h2 && t > kompakt - 1.0 && t < kompakt + 0.9 &&
        Array.from({ length: 26 }).map((_, i) => {
          const a = i * 2.4 + ta * 3;
          const c = clamp((t - kompakt + 0.15) / 0.2);
          const r = (0.25 + random(`sm${i}`) * 0.35) * (1 - c);
          const base: [number, number, number] = [0.48 + 0.25, 0.75, -0.67];
          const p: [number, number, number] = [base[0] + Math.cos(a) * r, base[1] + Math.sin(a * 0.7) * r * 0.7, base[2] + Math.sin(a) * r];
          return <Glow key={i} pos={p} s={0.35 * (1 - c * 0.6)} tex={tx.smoke} op={0.35 * clamp((t - kompakt + 1.0) / 0.3) * (1 - clamp((t - kompakt - 0.5) / 0.4))} />;
        })}
      {!h2 && <Glow pos={[0.73, 0.75, -0.67]} s={0.35} tex={tx.cyan} op={win(t, kompakt - 0.05, kompakt + 0.5, 0.1, 0.35)} />}
      {!h2 && t > topf - 0.7 && t < 17.4 && Array.from({ length: 8 }).map((_, i) => {
        const k = ((ta * 1.6 + i / 8) % 1);
        return <Glow key={i} pos={[0.55 + k * 0.8, 0.58 + k * 0.3, -0.67 + Math.sin(i) * 0.1]} s={0.2 + k * 0.5} tex={tx.smoke} op={0.3 * (1 - k)} />;
      })}

      {/* ---------- hovedpersonen ---------- */}
      <group position={pos} rotation={[0, rotY, 0]}>
        <Willy t={ta} arms={arms} yaw={yaw} step={step} nod={beatPulse(t) * 0.25} blink={blink} walk={walk} lean={t < 0.9 ? 0.3 : 0} />
        {/* chokolade i højre hånd */}
        {arms === "hold" && t < en(o + 2) + 0.4 && (
          <group position={[0.12, 1.38, 0.38]} rotation={[0.3, 0, 0]}>
            <Choc snap={clamp((t - kit) / 0.35)} />
          </group>
        )}
        {/* telefon med agenda */}
        {arms === "hold" && t > st(o + 6) - 0.3 && (
          <group position={[0.11, 1.39, 0.37]} rotation={[-0.35, 0, 0]}>
            <mesh><boxGeometry args={[0.074, 0.152, 0.009]} /><meshPhysicalMaterial color="#121216" metalness={0.7} roughness={0.2} clearcoat={1} /></mesh>
            <mesh position={[0, 0, 0.0047]}><planeGeometry args={[0.068, 0.145]} /><meshBasicMaterial map={tx.agenda} toneMapped={false} /></mesh>
            <pointLight position={[0, 0, 0.1]} intensity={0.5} distance={0.6} color="#9ff0d0" />
          </group>
        )}
      </group>
      {/* urets glimt */}
      {!h2 && <Glow pos={[-0.06, 1.33, 0.32]} s={0.12} tex={tx.white} op={win(t, ferie - 0.5, ferie + 0.1, 0.1, 0.2) * (0.6 + Math.sin(t * 20) * 0.4)} />}
      {/* ekko-kopier */}
      {echo > 0 && [-1.0, -0.5, 0.5, 1.0].map((x, i) => (
        <group key={x} position={[x * echo, 0, -0.15 - Math.abs(x) * 0.1]}>
          <Willy t={ta + i} arms="zip" ghost={0.45 + (1 - echo) * 0.5 + (t > gent ? clamp((t - gent) / 0.2) * 0.5 : 0)} />
        </group>
      ))}
      {/* crew */}
      {crewOn > 0 && crew.map(([x, z, c], i) => (
        <group key={i} position={[x, -0.4 * (1 - crewOn), z]}>
          <Willy t={ta + i * 1.7} arms={i % 2 ? "zip" : "down"} tint={c} anon ghost={1 - crewOn > 0.01 ? (1 - crewOn) : 0} step={stompAt(t, step2) + (h2 ? stompAt(t, w0(31, "stepper")) : 0)} nod={beatPulse(t + i * 0.05) * 0.35 + pulse * 0.4} />
        </group>
      ))}
      {/* stomp-ringe */}
      {[step1, step2, ...(h2 ? [] : [])].map((s, i) => {
        const k = t - s;
        if (k < 0 || k > 0.7) return null;
        return (
          <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[0.12, 0.14, 0.05]} scale={0.3 + k * 6}>
            <planeGeometry args={[1, 1]} />
            <meshBasicMaterial map={tx.ring} transparent opacity={1 - k / 0.7} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} />
          </mesh>
        );
      })}
      {/* sedler på "guap" */}
      {t > guap - 0.2 && t < en(o + 6) + 0.8 && Array.from({ length: 34 }).map((_, i) => {
        const k = t - guap + 0.2 - random(`bd${i}`) * 0.6;
        if (k < 0) return null;
        return (
          <mesh key={i} position={[(random(`bx${i}`) - 0.5) * 2.4 + Math.sin(k * 2 + i) * 0.15, 2.8 - k * (0.9 + random(`bs${i}`) * 0.5), 0.6 - random(`bz${i}`) * 1.6]} rotation={[k * 3 + i, k * 2 + i, k * 1.5]}>
            <planeGeometry args={[0.16, 0.08]} />
            <meshStandardMaterial map={tx.bill} side={THREE.DoubleSide} />
          </mesh>
        );
      })}

      {/* ---------- VERS ---------- */}
      {/* ferieplakat på lygtepælen, rives af på "ferie" */}
      {!h2 && t < ferie + 2 && (() => {
        const k = Math.max(0, t - ferie);
        return <Panel pos={[2.9 + k * 1.6, 1.6 + k * 1.8 + k * k * 0.3, 0.52 + k * 0.6]} w={0.36} h={0.5} tex={tx.poster} rot={[k * 2, k * 3, k * 4]} lit={false} />;
      })()}
      {/* rotter løber ned i risten */}
      {!h2 && t > rotter - 0.7 && t < jerry + 0.6 && [0, 1, 2].map((i) => {
        const t0 = rotter - 0.65 + i * 0.18;
        const u = clamp((t - t0) / 0.75);
        const x = lerp(-1.6, 1.5, u);
        const isJ = i === 2;
        let xx = x, look = 0, y = 0;
        if (isJ) {
          const u2 = clamp((t - t0) / 0.6);
          xx = lerp(-1.6, 1.0, easeOut(u2));
          if (t > jerry - 0.1) { look = Math.PI / 2 * (1 - clamp((t - jerry - 0.15) / 0.1)); xx = 1.0 + clamp((t - jerry - 0.2) / 0.25) * 0.5; }
          y = t > jerry + 0.4 ? -(t - jerry - 0.4) * 1.5 : 0;
        } else if (u >= 1) y = -(t - t0 - 0.75) * 2;
        if (y < -0.2) return null;
        return <group key={i} position={[0, y, 0]}><Rat x={xx} z={0.92 + i * 0.03} ph={ta * 30 + i} look={look} s={isJ ? 1.3 : 1.7} /></group>;
      })}
      {/* talebobler der skrumper på "tomsnak" */}
      {!h2 && t > st(11) - 0.1 && t < toms + 0.5 && tx.bubbles.map((b, i) => {
        const a = st(11) + i * 0.2;
        const k = clamp((t - a) / 0.15);
        const pop = t > toms + i * 0.04 ? 1 - clamp((t - toms - i * 0.04) / 0.18) : 1;
        if (k <= 0 || pop <= 0) return null;
        const p: [number, number, number] = [(i % 2 ? 1 : -1) * (0.5 + (i % 3) * 0.12), 1.4 + (i % 3) * 0.2 + Math.sin(ta * 2 + i) * 0.02, -0.2 - (i % 2) * 0.3];
        return <Panel key={i} pos={p} w={0.46} h={0.18} tex={b} scale={k * pop * (1 + (1 - pop) * 0.4)} />;
      })}
      {/* familieportræt i vinduet */}
      {portraitOn > 0 && <Panel pos={[-0.72, 2.55, -7.46]} w={0.9} h={1.05} tex={tx.portrait} op={portraitOn} />}
      <pointLight position={[-0.72, 2.6, -6.6]} intensity={4 * portraitOn * (1 + (t > fam && t < fam + 0.4 ? 2 * (1 - (t - fam) / 0.4) : 0))} distance={5} color="#ffc070" />
      {/* Zzz fra villaerne */}
      {sleep > 0 && Array.from({ length: 6 }).map((_, i) => {
        const k = ((ta * 0.5 + i / 6) % 1);
        return <Panel key={i} pos={[-0.7 + (i % 3 - 1) * 4 + Math.sin(k * 6) * 0.2, 3.6 + k * 2.2, -7.3]} w={0.5} h={0.5} tex={tx.z} op={sleep * (1 - k) * 0.9} scale={0.6 + k} />;
      })}
      {/* madras falder ned */}
      {!h2 && t > madras - 0.5 && t < 34.5 && (() => {
        const k = clamp((t - (madras - 0.45)) / 0.45);
        const y = lerp(3.2, 0.21, k * k) + (t > madras ? Math.abs(Math.sin((t - madras) * 14)) * 0.06 * Math.exp(-(t - madras) * 6) : 0);
        return (
          <group position={[-1.95, y, -0.95]} rotation={[0, 0.25, 0]}>
            <mesh><boxGeometry args={[1.9, 0.2, 0.9]} /><meshStandardMaterial color="#d8dce8" roughness={0.9} /></mesh>
            {Array.from({ length: 5 }).map((_, i) => <mesh key={i} position={[-0.76 + i * 0.38, 0.101, 0]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[0.02, 0.86]} /><meshStandardMaterial color="#8a94b0" /></mesh>)}
            <mesh position={[0, 0, 0]}><boxGeometry args={[1.92, 0.04, 0.92]} /><meshStandardMaterial color="#5a6a9a" roughness={0.9} /></mesh>
          </group>
        );
      })()}
      {!h2 && t > madras && t < madras + 0.6 && (
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[-1.95, 0.14, -0.95]} scale={1.5 + (t - madras) * 5}>
          <planeGeometry args={[1, 1]} />
          <meshBasicMaterial map={tx.ring} transparent opacity={0.6 * (1 - (t - madras) / 0.6)} depthWrite={false} toneMapped={false} />
        </mesh>
      )}
      {/* "VERS?" papir der krølles og falder */}
      {!h2 && t > st(19) - 0.2 && t < interess + 0.8 && (() => {
        const k = Math.max(0, t - interess);
        return <Panel pos={[0.02 + k * 0.4, 1.58 - k * k * 3, 0.55]} w={0.36} h={0.45} tex={tx.paper} rot={[k * 4, k * 5, -0.1 + k * 3]} scale={ap(t, st(19) - 0.2, 0.25) * (1 - clamp(k / 0.4) * 0.6)} lit={false} />;
      })()}
      {/* TJ i studiet */}
      {!h2 && t > willyW - 0.2 && t < 40.1 && (
        <group position={[4.3, 0, -4.05]} rotation={[0, -0.9, 0]}>
          <Willy t={ta + 3} arms={t > tj - 0.1 ? "point" : "zip"} tint="#2a1a14" anon />
        </group>
      )}
      {/* gadeskiltet bliver til "STEPPER AVE." til sidst */}
      {t > flip - 0.05 && (
        <group position={[-2.7, 0, 0.45]}>
          <mesh position={[0.62, 2.62, 0.03]} rotation={[0, Math.PI * (1 - ap(t, flip - 0.05, 0.4)), 0]}>
            <planeGeometry args={[1.25, 0.27]} />
            <meshBasicMaterial map={tx.stepper} toneMapped={false} side={THREE.DoubleSide} />
          </mesh>
          <Glow pos={[0.62, 2.62, 0.2]} s={2.2} tex={tx.warm} op={0.5 * ap(t, flip, 0.3)} />
        </group>
      )}
      {/* frys-tone: lille blåligt lys */}
      {!h2 && <pointLight position={[0.1, 1.75, 0.6]} intensity={1.5 * win(t, vision - 0.4, vision + 0.3, 0.2, 0.2)} distance={1.2} color="#ffe0c0" />}
      {frozen > 0 && <pointLight position={[0, 2, 1.5]} intensity={3} distance={5} color="#9ac8ff" />}
    </group>
  );
};
