import React, { useMemo } from "react";
import * as THREE from "three";
import { useThree } from "@react-three/fiber";
import { random } from "remotion";
import { Character } from "./Hero";
import { Deck, Tower, Skyline, Sedan, Feathers, Markers, Jenga, Rack } from "./World";
import { canvasTex, markerTex, keypadTex, levelTex, graffitiTex, paperTex, tapeTex, floorTitleTex, distTex, polaroidTex, glowTex, bubbleTex } from "./tex";
import { wordTimes, LINES } from "../data/timing";
import { clamp, easeOut, lerp, beatPulse, smooth } from "../lib";

/* Hjælpere til ordtider */
const w0 = (l: number, w: string, i = 0) => wordTimes(l, w)[i] ?? 999;
const st = (l: number) => (LINES[l] ? LINES[l][0].t : 999);
const en = (l: number) => (LINES[l] ? LINES[l][LINES[l].length - 1].t + 0.45 : 999);
const ap = (t: number, a: number, d = 0.3) => easeOut((t - a) / d);
const win = (t: number, a: number, b: number, fi = 0.3, fo = 0.4) => clamp((t - a) / fi) * (1 - clamp((t - b) / fo));

type V3 = [number, number, number];
type Key = { t: number; p: V3; l: V3; fov?: number };

const CameraRig: React.FC<{ pos: THREE.Vector3; look: THREE.Vector3; fov: number; roll: number }> = ({ pos, look, fov, roll }) => {
  const { camera } = useThree();
  const cam = camera as THREE.PerspectiveCamera;
  cam.position.copy(pos);
  cam.fov = fov;
  cam.up.set(Math.sin(roll), Math.cos(roll), 0);
  cam.lookAt(look);
  cam.updateProjectionMatrix();
  return null;
};

/** Kamera-bane: liste af nøgler; mellem to nøgler glider kameraet med smoothstep. */
const camAt = (keys: Key[], t: number) => {
  let i = 0;
  while (i < keys.length - 1 && keys[i + 1].t <= t) i++;
  const a = keys[i], b = keys[Math.min(i + 1, keys.length - 1)];
  const u = b.t > a.t ? smooth((t - a.t) / (b.t - a.t)) : 0;
  const L = (x: V3, y: V3) => new THREE.Vector3(lerp(x[0], y[0], u), lerp(x[1], y[1], u), lerp(x[2], y[2], u));
  return { p: L(a.p, b.p), l: L(a.l, b.l), fov: lerp(a.fov ?? 42, b.fov ?? 42, u) };
};

const Glow: React.FC<{ pos: V3; s: number; tex: THREE.Texture; op: number }> = ({ pos, s, tex, op }) => (
  <sprite position={pos} scale={[s, s, s]}>
    <spriteMaterial map={tex} transparent opacity={op} depthWrite={false} blending={THREE.AdditiveBlending} toneMapped={false} />
  </sprite>
);
const Panel: React.FC<{ pos: V3; w: number; h: number; tex: THREE.Texture; op?: number; rot?: V3; lit?: boolean }> = ({ pos, w, h, tex, op = 1, rot = [0, 0, 0], lit = true }) => (
  <mesh position={pos} rotation={rot}>
    <planeGeometry args={[w, h]} />
    {lit ? <meshBasicMaterial map={tex} transparent opacity={op} toneMapped={false} side={THREE.DoubleSide} depthWrite={false} /> : <meshStandardMaterial map={tex} transparent opacity={op} side={THREE.DoubleSide} roughness={0.6} />}
  </mesh>
);

/* Hovedpersonens position: går fra +2 mod døren, vender sig om ved døren. */
const HERO_X = -2.6;
const HERO_Z = -7.3;

export const Scene3D: React.FC<{ t: number; end: number }> = ({ t, end }) => {
  const tx = useMemo(
    () => ({
      markers: Array.from({ length: 16 }).map((_, i) => markerTex(i + 1)),
      keypads: [0, 1, 2, 3, 4].map((n) => keypadTex(n, false)).concat([keypadTex(4, true)]),
      levels: ["P1", "P2", "P3", "P4", "TAG"].map((s) => levelTex(s)),
      graffiti: graffitiTex(),
      papers: Array.from({ length: 12 }).map((_, i) => paperTex(i)),
      tape: tapeTex(),
      title: floorTitleTex(),
      dist: [12, 140, 999].map((m) => distTex(m)),
      polaroid: polaroidTex(),
      white: glowTex("#ffffff"), cold: glowTex("#9cd8ff"), warm: glowTex("#ffb867"), pink: glowTex("#ff4fb8"), red: glowTex("#ff2a3a"), blue: glowTex("#2a6aff"),
      bubble: bubbleTex("· · ·"),
      board: canvasTex(128, 64, (g) => { g.fillStyle = "#d8b07a"; g.fillRect(0, 0, 128, 64); g.strokeStyle = "#a07a4a"; for (let i = 0; i < 9; i++) { g.beginPath(); g.moveTo(0, 6 + i * 7); g.bezierCurveTo(40, 2 + i * 7, 80, 10 + i * 7, 128, 6 + i * 7); g.stroke(); } }),
      target: canvasTex(256, 256, (g) => { ["#f4f1ea", "#c8202a", "#f4f1ea", "#c8202a", "#f4f1ea"].forEach((c, i) => { g.fillStyle = c; g.beginPath(); g.arc(128, 128, 120 - i * 24, 0, 7); g.fill(); }); }),
    }),
    [],
  );

  /* ---------- tider ---------- */
  const T = {
    fod: w0(0, "fod"), imod: w0(1, "imod"), loft: w0(2, "løfter"), niv: w0(2, "niveauet"), stod: w0(2, "stod"),
    molo: w0(3, "molo"), kbh: w0(3, "københavn"), knaek: w0(3, "knæk"), kode: w0(3, "kode"),
    hud: w0(4, "hud"), ind: w0(5, "ind"), morkt: w0(5, "mørkt"),
    fjer1: w0(6, "fjer"), fjer2: w0(7, "fjer"), beregn: w0(8, "beregnet"), overblik: w0(8, "overblik"),
    dist: w0(9, "distancen"), vaek: w0(9, "væk"), melodi: w0(10, "melodien"), anlaeg: w0(10, "anlæg"),
    skud: w0(11, "skud"), lee: w0(11, "lee"), vaeg: w0(11, "væg"), klodser: w0(12, "klodser"), pinde: w0(12, "pinde"),
    hopper: w0(13, "hopper"), ene: w0(13, "ene"), anden: w0(13, "anden"), venlig: w0(14, "venlig"), koldt: w0(14, "koldt"), blik: w0(14, "blik"),
    munden: w0(15, "munden"), sensei: w0(15, "sensei"),
  };
  const C1 = 16, C2 = 20, S = 24; // omkvæd 1, omkvæd 2, Suus
  const chorus = (o: number) => ({
    vers: wordTimes(o, "vers"), seksten: w0(o + 1, "16"), kryds: w0(o + 1, "krydser"), tvaers: w0(o + 1, "tværs"),
    blaer: w0(o + 2, "blær"), mercer: w0(o + 2, "mercer"), klaer: w0(o + 3, "klær"), bev: w0(o + 3, "bevæger"),
  });
  const A = chorus(C1), B = chorus(C2);
  const U = { tom: w0(S, "tom"), ram: w0(S + 1, "ram"), sam: w0(S + 2, "sam"), frem: w0(S + 3, "frem"), dengang: w0(S + 3, "dengang") };
  const TITLE = end - 4.0;

  /* ---------- kamera ---------- */
  const keys: Key[] = [
    { t: -1, p: [HERO_X + 0.9, 0.22, 1.4], l: [HERO_X, 0.15, -0.6], fov: 38 },
    { t: st(0) + 0.3, p: [HERO_X + 0.9, 0.24, 0.6], l: [HERO_X, 0.2, -1.6], fov: 38 },
    { t: st(1), p: [HERO_X + 0.5, 1.0, -0.6], l: [HERO_X, 1.2, -5], fov: 44 },
    { t: st(2), p: [HERO_X + 0.4, 1.5, -3.4], l: [HERO_X, 2.2, -9], fov: 44 },
    { t: T.stod - 0.1, p: [HERO_X + 0.2, 1.9, -5.6], l: [HERO_X, 2.55, -9], fov: 40 },
    { t: st(3) - 0.05, p: [HERO_X + 1.1, 1.5, -7.6], l: [HERO_X + 1.05, 1.3, -9], fov: 36 },
    { t: T.kode + 0.15, p: [HERO_X + 1.05, 1.42, -8.15], l: [HERO_X + 1.05, 1.34, -9], fov: 34 },
    { t: st(4), p: [HERO_X + 0.3, 1.6, -5.3], l: [HERO_X, 1.45, HERO_Z], fov: 40 },
    { t: T.hud + 0.2, p: [HERO_X + 0.15, 1.62, -5.9], l: [HERO_X, 1.5, HERO_Z], fov: 38 },
    { t: st(5), p: [HERO_X + 1.2, 1.5, -3.6], l: [HERO_X, 1.2, -8.4], fov: 44 },
    { t: st(6), p: [HERO_X + 0.6, 1.4, -3.2], l: [HERO_X, 1.6, HERO_Z], fov: 46 },
    { t: st(7) + 0.6, p: [HERO_X - 0.4, 1.1, -4.4], l: [HERO_X, 1.9, HERO_Z], fov: 46 },
    { t: st(8), p: [0.6, 6, -1.0], l: [0.4, 0, -7.2], fov: 50 },
    { t: T.overblik + 0.2, p: [0.6, 12, -6.0], l: [0.5, 0, -8.2], fov: 52 },
    { t: st(9) + 0.2, p: [1.2, 2.6, -3.6], l: [1.6, 1.6, -40], fov: 46 },
    { t: en(9), p: [1.4, 2.3, -5.4], l: [1.6, 0.6, -40], fov: 40 },
    { t: st(10), p: [5.2, 1.9, -3.4], l: [3.2, 0.7, -8.4], fov: 44 },
    { t: en(10) - 0.15, p: [4.6, 1.6, -4.4], l: [3.2, 0.8, -8.4], fov: 42 },
    { t: st(11) - 0.05, p: [0.6, 1.7, -10.4], l: [7.4, 1.7, -11.2], fov: 46 },
    { t: en(11), p: [1.3, 1.65, -11.0], l: [7.4, 1.7, -11.2], fov: 44 },
    { t: st(12), p: [4.0, 1.5, -5.0], l: [5.6, 1.1, -6.6], fov: 40 },
    { t: en(12), p: [4.3, 1.3, -5.4], l: [5.6, 0.9, -6.6], fov: 40 },
    { t: st(13), p: [3.4, 1.2, -0.6], l: [5.4, 0.6, -3.4], fov: 44 },
    { t: en(13), p: [3.0, 1.2, -0.9], l: [5.4, 0.6, -3.4], fov: 44 },
    { t: st(14), p: [HERO_X + 0.12, 1.72, HERO_Z + 0.9], l: [HERO_X, 1.68, HERO_Z], fov: 34 },
    { t: T.blik + 0.3, p: [HERO_X + 0.06, 1.7, HERO_Z + 0.65], l: [HERO_X, 1.68, HERO_Z], fov: 32 },
    { t: st(15), p: [HERO_X + 1.6, 1.6, HERO_Z + 2.6], l: [HERO_X + 0.8, 1.5, HERO_Z + 0.6], fov: 42 },
    { t: en(15), p: [HERO_X + 1.8, 1.6, HERO_Z + 2.9], l: [HERO_X + 0.8, 1.5, HERO_Z + 0.6], fov: 42 },
    // omkvæd 1: bred, lav, kraftig
    { t: st(C1), p: [0.2, 1.4, 2.6], l: [-0.6, 1.4, -6], fov: 50 },
    { t: st(C1 + 1), p: [0.4, 3.2, 2.4], l: [0.2, 0, -4.4], fov: 52 },
    { t: st(C1 + 2), p: [1.0, 1.0, -4.8], l: [3.2, 0.9, -10], fov: 46 },
    { t: st(C1 + 3), p: [-3.2, 1.5, -3.2], l: [-4.0, 1.2, -5.6], fov: 46 },
    { t: en(C1 + 3), p: [-1.2, 1.7, -2.0], l: [-2.8, 1.3, -6], fov: 50 },
    // omkvæd 2: politilys, kameraet cirkler
    { t: st(C2), p: [-4.6, 2.0, 0.4], l: [-1.0, 1.0, -6], fov: 50 },
    { t: st(C2 + 1), p: [2.8, 4.2, 1.8], l: [0.0, 0, -4.6], fov: 52 },
    { t: st(C2 + 2), p: [5.8, 1.2, -5.2], l: [3.2, 0.9, -10], fov: 46 },
    { t: st(C2 + 3), p: [0.4, 2.0, -1.0], l: [-2.2, 1.3, -7], fov: 48 },
    { t: en(C2 + 3), p: [-0.6, 1.8, -3.4], l: [-2.2, 1.4, -7.3], fov: 46 },
    // Suus
    { t: st(S), p: [-1.3, 1.65, -4.6], l: [-2.0, 1.45, -7.3], fov: 44 },
    { t: en(S) - 0.3, p: [-0.9, 1.6, -4.3], l: [-2.0, 1.45, -7.3], fov: 44 },
    { t: TITLE, p: [0.4, 9.5, 0.2], l: [0.4, 0, -4.4], fov: 46 },
    { t: TITLE + 2, p: [0.4, 10.5, -0.4], l: [0.4, 0, -4.4], fov: 44 },
  ];
  const cam = camAt(keys, t);
  /* ---------- hovedperson (bruges af kameraet i starten) ---------- */
  const walkU = clamp((t - (st(0) - 0.5)) / (T.stod - (st(0) - 0.5)));
  const heroZ = lerp(0.6, HERO_Z, walkU);
  const walking = walkU < 1;
  if (t < st(2)) {
    const b = smooth((t - st(1) + 0.35) / 0.7);
    const A = { p: new THREE.Vector3(HERO_X + 1.5, 0.45, heroZ + 2.3), l: new THREE.Vector3(HERO_X, 0.3, heroZ - 0.2) };
    const Bc = { p: new THREE.Vector3(HERO_X + 0.7, 1.45, heroZ + 3.4), l: new THREE.Vector3(HERO_X, 1.35, heroZ - 2.5) };
    cam.p = A.p.lerp(Bc.p, b);
    cam.l = A.l.lerp(Bc.l, b);
    cam.fov = lerp(40, 46, b);
  }
  // motivet lidt under midten, så teksten i toppen har plads
  {
    const f = cam.l.clone().sub(cam.p);
    const d = f.length();
    f.normalize();
    const right = new THREE.Vector3().crossVectors(f, new THREE.Vector3(0, 1, 0));
    if (right.lengthSq() > 1e-4) {
      const up = new THREE.Vector3().crossVectors(right.normalize(), f);
      cam.l.add(up.multiplyScalar(d * 0.13));
    }
  }
  const hand = new THREE.Vector3(Math.sin(t * 0.9) * 0.02 + Math.sin(t * 2.3) * 0.006, Math.sin(t * 1.3) * 0.012, 0);
  const bp = beatPulse(t);
  const chorusOn = t >= st(C1) - 0.1 && t < st(S) - 0.1;
  cam.fov -= bp * (chorusOn ? 1.4 : 0.5);
  // koldt blik: lille ryk; pinde: rystelse
  const shake = Math.max(win(t, T.klodser, T.klodser + 0.4, 0.02, 0.3), win(t, T.sensei, T.sensei + 0.35, 0.02, 0.3), chorusOn ? bp * 0.5 : 0);
  cam.p.add(hand).add(new THREE.Vector3((random(`sx${Math.floor(t * 30)}`) - 0.5) * 0.04 * shake, (random(`sy${Math.floor(t * 30)}`) - 0.5) * 0.04 * shake, 0));

  /* ---------- hovedperson ---------- */
  const turnU = smooth((t - (st(4) - 0.5)) / 0.6);
  const heroRot = Math.PI * (1 - turnU);
  const frost = ap(t, T.koldt, 0.4) * (1 - clamp((t - en(15)) / 0.5));
  const phoneUp = win(t, st(S) - 0.2, en(S + 1), 0.3, 0.4);

  /* ---------- lys / stemning ---------- */
  const dark = win(t, T.morkt - 0.05, st(8) - 0.05, 0.15, 0.5);
  const lampOn = (i: number) => {
    // kæde der slukker på "mørkt", tænder igen før "beregnet"
    const off = clamp((t - (T.morkt + i * 0.06)) / 0.05) * (1 - clamp((t - (st(8) - 0.2 + i * 0.05)) / 0.05));
    const flick = t > st(C2) - 0.1 && t < st(S) && Math.sin(t * 23 + i * 3) > 0.85 ? 0.3 : 1;
    return (1 - off) * flick;
  };
  const police = win(t, st(C2) - 0.2, en(C2 + 3) + 0.2, 0.5, 0.6);
  const doorOpen = ap(t, T.kode + 0.1, 0.6);
  const doorLight = doorOpen * (1 - dark * 0.3);

  /* ---------- verdens-hændelser ---------- */
  const lv = [st(2) - 0.2, T.loft, T.niv, T.niv + 0.35, T.stod].reduce((n, x) => (t >= x ? n + 1 : n), 0);
  const level = tx.levels[Math.max(0, Math.min(4, lv - 1))];
  const typed = [T.molo, T.molo + 0.12, T.kbh, T.knaek].reduce((n, x) => (t >= x ? n + 1 : n), 0);
  const keypad = t >= T.kode ? tx.keypads[5] : tx.keypads[typed];
  const route = clamp((t - T.beregn + 0.1) / Math.max(0.4, T.overblik - T.beregn + 0.3)) * (1 - clamp((t - en(9)) / 0.4));
  const distOn = win(t, T.dist - 0.1, en(9) + 0.1, 0.2, 0.3);
  const distLen = easeOut((t - T.dist) / Math.max(0.5, T.vaek - T.dist));
  const distTx = tx.dist[t > T.vaek - 0.05 ? 2 : t > T.dist + 0.5 ? 1 : 0];
  const trunk = ap(t, T.melodi - 0.25, 0.5);
  const bass = t > T.melodi - 0.25 ? bp : 0;
  const graf = clamp((t - (T.skud - 0.25)) / Math.max(0.4, T.lee - T.skud + 0.4));
  const flashes = [T.skud, T.skud + 0.12, T.lee, T.lee + 0.1, T.vaeg];
  const jengaFall = clamp((t - T.klodser) / 0.9);
  const hopU = (t - (T.hopper - 0.1)) / Math.max(0.6, w0(13, "pk") - T.hopper + 0.3);
  const boardSplit = clamp((t - T.sensei) / 0.5);
  const beltOn = win(t, T.munden - 0.3, en(15) + 0.2, 0.25, 0.3);

  // omkvæd: papirer stables på "vers", 16 markører, tape krydser, Mercer, stativ
  const pileN = (() => {
    let n = 0;
    for (const v of [...A.vers, ...B.vers]) if (t >= v - 0.05) n += 3;
    return Math.min(12, n);
  })();
  const papersAway = clamp((t - (B.bev - 0.1)) / 1.2);
  const markerVis = (i: number) => {
    const a = A.seksten + i * 0.035; // popper frem i rækkefølge
    const appear = easeOut((t - a) / 0.18);
    // forsvinder ét for ét i omkvæd 2 (ingen beviser)
    const g0 = st(C2) + 0.2 + i * ((en(C2 + 3) - st(C2) - 0.4) / 16);
    const gone = clamp((t - g0) / 0.15);
    return appear * (1 - gone);
  };
  const tapeA = ap(t, A.kryds, 0.25) * (1 - clamp((t - B.kryds) / 0.3));
  const tapeB = ap(t, A.tvaers, 0.25) * (1 - clamp((t - B.tvaers) / 0.3));
  const tapeTear = t > B.kryds ? clamp((t - B.kryds) / 0.8) : 0;
  const carLights = Math.max(win(t, A.blaer - 0.1, en(C1 + 2) + 0.3, 0.1, 0.5), win(t, B.blaer - 0.1, en(C2 + 2) + 0.3, 0.1, 0.5));
  const sweep = Math.max(clamp((t - A.mercer + 0.05) / 0.7), 0) * (t < A.mercer + 0.7 ? 1 : 0) || (t > B.mercer - 0.05 && t < B.mercer + 0.7 ? (t - B.mercer + 0.05) / 0.75 : 0);
  const rackSwing = Math.max(win(t, A.klaer - 0.2, en(C1 + 3), 0.2, 0.5), win(t, B.klaer - 0.2, en(C2 + 3), 0.2, 0.5));
  const spin = Math.max(win(t, A.bev - 0.1, st(C2), 0.2, 0.4), 0);

  // Suus: anden figur går ind
  const suusIn = easeOut((t - (st(S) - 0.9)) / 0.9);
  const suusZ = lerp(-3.2, -7.1, suusIn);
  const bubble = win(t, U.tom - 0.15, en(S) + 0.1, 0.15, 0.25);
  const target = ap(t, U.ram - 0.05, 0.25);
  const echo = win(t, U.sam - 0.05, en(S + 2) + 0.1, 0.12, 0.3);
  const polaroid = win(t, U.dengang - 0.6, TITLE + 0.3, 0.4, 0.4);
  const titleOn = ap(t, TITLE - 0.2, 0.8);

  const bg = "#04060e";
  const fogC = police > 0 ? "#120a1c" : "#0a1022";

  return (
    <group>
      <CameraRig pos={cam.p} look={cam.l} fov={cam.fov} roll={walking ? Math.sin(t * 5.4) * 0.008 : 0} />
      <color attach="background" args={[bg]} />
      <fog attach="fog" args={[fogC, 12, 95]} />
      <hemisphereLight args={["#7a8ad0", "#4a3a2a", 2.2 * (1 - dark * 0.75)]} />
      <ambientLight intensity={0.35 * (1 - dark * 0.6)} />
      {/* nøglelys på helten + kantlys */}
      <spotLight position={[HERO_X - 1.4, 3.4, HERO_Z + 2.6]} target-position={[HERO_X, 1.3, HERO_Z]} angle={0.5} penumbra={0.8} intensity={(40 + dark * 20) * (turnU > 0.2 ? 1 : 0.5)} distance={10} decay={1.6} color={frost > 0 ? "#bfe6ff" : "#ffd2a0"} />
      <spotLight position={[HERO_X + 1.8, 2.6, HERO_Z - 1.6]} target-position={[HERO_X, 1.4, HERO_Z]} angle={0.6} penumbra={0.6} intensity={30} distance={7} decay={1.8} color={police > 0 ? (Math.sin(t * 18) > 0 ? "#3a6aff" : "#ff2a3a") : "#7af0ff"} />
      <spotLight position={[HERO_X - 1.8, 2.6, HERO_Z - 1.4]} target-position={[HERO_X, 1.4, HERO_Z]} angle={0.6} penumbra={0.6} intensity={26} distance={7} decay={1.8} color="#ff4fb8" />

      <Deck t={t} lampOn={lampOn} route={route} lampHue="#ffc078" />
      <Tower door={doorOpen} keypad={keypad} level={level} doorLight={doorLight} levelDim={t > st(4) ? 0.18 : 1} />
      <Skyline glow={1 - dark * 0.6} police={police} t={t} />
      <Glow pos={[14, 30, -90]} s={14} tex={tx.cold} op={0.85} />
      <spotLight position={[3.2, 5.2, -7.6]} target-position={[3.2, 0.6, -10.2]} angle={0.55} penumbra={0.7} intensity={70} distance={9} decay={1.4} color="#dfe8ff" />
      <spotLight position={[6.5, 1.8, -6.5]} target-position={[3.2, 0.8, -10.2]} angle={0.5} penumbra={0.8} intensity={40} distance={8} decay={1.6} color="#ff4fb8" />
      <spotLight position={[3.0, 4.5, -11.2]} target-position={[7.4, 1.6, -11.2]} angle={0.6} penumbra={0.8} intensity={60} distance={9} decay={1.5} color="#ffd2a0" />
      <Sedan pos={[3.2, 0, -10.2]} trunk={trunk} bass={bass} lights={carLights} sweep={sweep} brake={carLights} />
      <Rack t={t} swing={Math.max(rackSwing, 0.15)} pos={[-5.0, 0, -6.0]} />

      {/* fodspor-pytter + lille vind/papiraffald der blæser mod kameraet på "stå imod" */}
      {t > st(1) - 0.2 && t < en(1) + 0.6 &&
        Array.from({ length: 14 }).map((_, i) => {
          const k = t - st(1) - random(`wd${i}`) * 0.5;
          if (k < 0) return null;
          return (
            <mesh key={i} position={[HERO_X + (random(`wx${i}`) - 0.5) * 2.4, 0.2 + k * 1.2 * random(`wy${i}`) + Math.sin(k * 6 + i) * 0.1, -4.5 + k * 4]} rotation={[k * 5 + i, k * 3, k * 4]}>
              <planeGeometry args={[0.14, 0.18]} />
              <meshStandardMaterial color="#d8d2c0" side={THREE.DoubleSide} />
            </mesh>
          );
        })}

      {/* fjer i mørket + kold lyskegle */}
      {t > T.morkt && t < st(8) + 0.6 && (
        <>
          <Feathers t={t} t0={st(6) - 0.8} amount={t > st(7) - 0.1 ? 1 : 0.5} center={[HERO_X, 0, HERO_Z + 1.2]} />
          <spotLight position={[HERO_X, 6, HERO_Z + 1]} target-position={[HERO_X, 0, HERO_Z + 0.5]} angle={0.35} penumbra={0.5} intensity={40 * dark} distance={10} decay={1.4} color="#cfe6ff" />
          <Glow pos={[HERO_X, 5.6, HERO_Z + 1]} s={1.4} tex={tx.cold} op={dark} />
        </>
      )}

      {/* distance-måling ud mod byen */}
      {distOn > 0 && (
        <group>
          {Array.from({ length: 40 }).map((_, i) => {
            const u = i / 40;
            if (u > distLen) return null;
            const z = lerp(HERO_Z, -60, u), y = lerp(1.2, 4, u), x = lerp(HERO_X, 1.5, u);
            return (
              <mesh key={i} position={[x, y, z]}>
                <sphereGeometry args={[0.06 + u * 0.4, 8, 6]} />
                <meshBasicMaterial color="#7af0ff" transparent opacity={distOn} toneMapped={false} />
              </mesh>
            );
          })}
          <Panel pos={[1.5, 1.9, -9.5]} w={1.3} h={0.4} tex={distTx} op={distOn} />
        </group>
      )}

      {/* graffiti på den anden væg, sprayes frem fra venstre */}
      {graf > 0 && (
        <mesh position={[7.48, 1.75, -11.2 + 1.6 * (1 - graf)]} rotation={[0, -Math.PI / 2, 0]}>
          <planeGeometry args={[3.2 * graf, 1.2]} />
          <meshBasicMaterial map={(() => { tx.graffiti.repeat.set(graf, 1); tx.graffiti.offset.set(0, 0); return tx.graffiti; })()} transparent toneMapped={false} opacity={0.95} />
        </mesh>
      )}
      {/* skud ud = kamerablitz */}
      {flashes.map((f, i) => {
        const k = t - f;
        if (k < 0 || k > 0.25) return null;
        return <Glow key={i} pos={[6.6 + (i % 2) * 0.4, 1.3 + (i % 3) * 0.4, -10.0 - i * 0.45]} s={0.7} tex={tx.white} op={1 - k / 0.25} />;
      })}

      {/* klodser deres pinde: jenga på betonblok */}
      <mesh position={[5.6, 0.4, -6.6]}><boxGeometry args={[1.2, 0.8, 0.7]} /><meshStandardMaterial color="#6a6a6e" roughness={0.9} /></mesh>
      <Jenga fall={jengaFall} pos={[5.6, 0.8, -6.6]} />

      {/* pullerter + en kugle der hopper fra den ene til den anden */}
      {[4.4, 5.4, 6.4].map((x) => (
        <group key={x} position={[x, 0, -3.4]}>
          <mesh position={[0, 0.4, 0]}><cylinderGeometry args={[0.12, 0.14, 0.8, 20]} /><meshStandardMaterial color="#e8b41a" roughness={0.5} /></mesh>
          <mesh position={[0, 0.62, 0]}><cylinderGeometry args={[0.125, 0.125, 0.08, 20]} /><meshStandardMaterial color="#111" /></mesh>
        </group>
      ))}
      {hopU > 0 && hopU < 1.6 && (() => {
        const u = clamp(hopU);
        const seg = Math.min(1, Math.floor(u * 2));
        const lu = u * 2 - seg;
        const x = lerp(4.4 + seg, 5.4 + seg, lu);
        const y = 0.92 + Math.sin(lu * Math.PI) * 0.7;
        return (
          <group position={[x, y, -3.4]}>
            <mesh><sphereGeometry args={[0.1, 20, 14]} /><meshStandardMaterial color="#ff4fb8" emissive="#ff4fb8" emissiveIntensity={0.6} /></mesh>
            <pointLight intensity={2} distance={2} color="#ff4fb8" />
          </group>
        );
      })()}

      {/* sensei: bræt der flækker + sort bælte */}
      {beltOn > 0 && (
        <group position={[HERO_X + 0.75, 1.55, HERO_Z + 0.9]}>
          {[-1, 1].map((s) => (
            <mesh key={s} position={[s * (0.11 + boardSplit * 0.25), -boardSplit * boardSplit * 0.8, 0]} rotation={[0, 0, s * boardSplit * 1.2]}>
              <boxGeometry args={[0.22, 0.24, 0.025]} />
              <meshStandardMaterial map={tx.board} />
            </mesh>
          ))}
          {boardSplit > 0 && boardSplit < 1 && <Glow pos={[0, 0, 0.05]} s={0.8} tex={tx.white} op={1 - boardSplit} />}
          <mesh position={[0, -0.32, -0.02]} rotation={[0, 0, Math.sin(t * 3) * 0.1]}>
            <boxGeometry args={[0.6 * beltOn, 0.06, 0.01]} />
            <meshStandardMaterial color="#0a0a0a" roughness={0.6} />
          </mesh>
        </group>
      )}

      {/* vers oven på vers: papirstak ved siden af ham */}
      {pileN > 0 &&
        tx.papers.slice(0, pileN).map((p, i) => {
          const a = papersAway * (0.6 + random(`pa${i}`));
          return (
            <Panel key={i} pos={[HERO_X + 1.15 + Math.sin(i * 1.7) * 0.04 + a * (random(`px${i}`) - 0.3) * 6, 0.02 + i * 0.012 + a * (2 + i * 0.3), HERO_Z + 0.6 + a * 4]} w={0.32} h={0.42} tex={p} rot={[-Math.PI / 2 + a * 3, 0, i * 0.35 + a * 4]} op={1 - clamp(papersAway * 1.6 - 0.5)} lit={false} />
          );
        })}
      {/* paper-tårn svæver op over ham (vers på vers) */}
      {pileN > 0 && papersAway < 1 &&
        tx.papers.slice(0, pileN).map((p, i) => (
          <Panel key={`f${i}`} pos={[HERO_X - 0.9 + (i % 2) * 0.18, 0.4 + i * 0.22 + Math.sin(t * 2 + i) * 0.03, HERO_Z + 0.2]} w={0.34} h={0.44} tex={p} rot={[-0.15, 0.4 + Math.sin(t + i) * 0.2, 0.05 * Math.sin(i)]} op={1 - papersAway} lit={false} />
        ))}

      <Markers texes={tx.markers} vis={markerVis} spin={spin} t={t} />
      {/* afspærringstape der krydser på tværs */}
      {[tapeA, tapeB].map((v, i) =>
        v > 0 ? (
          <mesh key={i} position={[0.4, 0.95 - tapeTear * (i ? 0.6 : 0.8), -4.0]} rotation={[0, i ? 0.62 : -0.62, (i ? 1 : -1) * tapeTear * 0.4]} scale={[v, 1, 1]}>
            <planeGeometry args={[7.5, 0.16]} />
            <meshStandardMaterial map={tx.tape} side={THREE.DoubleSide} roughness={0.5} emissive="#3a2a00" />
          </mesh>
        ) : null,
      )}

      {/* Suus: talebobbel, skive, ekko, polaroid */}
      {bubble > 0 && <Panel pos={[-1.7, 2.25, -7.0]} w={0.6 * bubble} h={0.24 * bubble} tex={tx.bubble} />}
      {target > 0 && (
        <group position={[-0.55, 2.1, -8.97]}>
          <Panel pos={[0, 0, 0]} w={0.9} h={0.9} tex={tx.target} op={target} lit={false} />
          <Glow pos={[0, 0, 0.05]} s={0.5 + Math.sin(t * 10) * 0.05} tex={tx.red} op={target} />
        </group>
      )}
      {polaroid > 0 && <Panel pos={[-2.25, 1.6 + polaroid * 0.35, -6.55]} w={0.34} h={0.41} tex={tx.polaroid} op={polaroid} rot={[-0.2, 0.2, Math.sin(t * 1.5) * 0.08]} lit={false} />}

      {/* titlen malet på gulvet */}
      {titleOn > 0 && (
        <>
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0.4, 0.015, -4.6]}>
            <planeGeometry args={[6.4, 3.2]} />
            <meshBasicMaterial map={tx.title} transparent opacity={titleOn} toneMapped={false} color="#ffd27a" />
          </mesh>
          <pointLight position={[0.4, 1.2, -4.6]} intensity={8 * titleOn} distance={6} color="#ffb867" />
        </>
      )}

      {/* hovedpersonen */}
      <group position={[HERO_X, 0, heroZ]} rotation={[0, heroRot, 0]}>
        <Character t={t} walk={walking ? (t - st(0)) * 7.2 : 0} stride={walking ? 1 : 0} frost={frost} look={{ jacket: "#5a1620", inner: "#14141a", lens: "#ffb35a", glow: 1, accent: "#c8202a", screen: null }} phoneUp={phoneUp} nod={bp * 0.25} lights />
      </group>
      {/* Suus: hvid dynejakke, blå briller */}
      {suusIn > 0 && (
        <group position={[-1.55, 0, suusZ]} rotation={[0, Math.PI + (Math.PI - 0.35) * smooth((suusIn - 0.75) / 0.25), 0]}>
          <Character t={t + 3} walk={suusIn < 1 ? t * 7.2 : 0} stride={suusIn < 1 ? 1 : 0} look={{ jacket: "#d8d6d0", inner: "#1a1a22", lens: "#7ac8ff", glow: 0.5, accent: "#2a6aff" }} nod={bp * 0.25} chain={false} />
        </group>
      )}
      {echo > 0 &&
        [-0.5, 0.5].map((dx) => (
          <group key={dx} position={[HERO_X + dx * 1.4, 0, HERO_Z - 0.6]} rotation={[0, 0, 0]} scale={0.98}>
            <Character t={t + dx} look={{ jacket: dx < 0 ? "#2a3a8a" : "#8a2a5a", inner: "#111", lens: "#ffb35a", glow: 0 }} chain={false} />
          </group>
        ))}
    </group>
  );
};
