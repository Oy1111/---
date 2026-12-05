import React, { useMemo } from "react";
import * as THREE from "three";
import { useThree } from "@react-three/fiber";
import { random } from "remotion";
import { Person, Look, Pose } from "./Person";
import { Estate, BLOCK_A } from "./Estate";
import { Roundabout, Swings, Bench, BillRing, Snake, Sprout, Club, PoliceCar, EstateSign, Panel, Glow } from "./Props";
import { estateSignTex, clubSignTex, noticeTex, plateTex, chalkTex, callTex, bubbleTex, glowTex, textTex } from "./tex";
import { wordTimes, lineStart } from "../data/timing";
import { clamp, easeOut, lerp, smooth, beatPulse, hitAmt } from "../lib";

const w0 = (l: number, w: string, i = 0) => wordTimes(l, w)[i] ?? 999;
const ap = (t: number, a: number, d = 0.3) => easeOut((t - a) / d);
const win = (t: number, a: number, b: number, fi = 0.3, fo = 0.4) => clamp((t - a) / fi) * (1 - clamp((t - b) / fo));

/* ---------------- kamera (keyframes: t, pos, look, fov) ---------------- */
type K = [number, number, number, number, number, number, number, number];
const KEYS: K[] = [
  [0.0, 2.2, 1.9, 18.6, 2.2, 2.3, 10.5, 40],
  [1.5, 2.2, 1.95, 17.9, 2.2, 2.2, 10.5, 40],
  [3.1, 0.4, 2.7, 7.4, 0, 1.1, 0.5, 44],
  [4.8, 0.0, 1.9, 5.4, 0, 1.0, 0.6, 42],
  [5.35, -1.0, 3.3, 1.6, -5, 0.7, -4, 50],
  [6.8, -1.6, 3.0, 0.9, -5, 0.7, -4, 48],
  [7.25, 2.0, 2.1, -1.0, 5, 0.9, -5.2, 44],
  [7.75, 2.3, 1.9, -0.6, 4.6, 0.9, -5.0, 44],
  [8.15, 2.5, 1.7, 0.9, 2.5, 0.9, -4.5, 42],
  [8.95, 3.25, 0.7, -0.4, 2.75, 0.2, -2.0, 40],
  [9.75, 3.3, 0.6, -0.8, 2.8, 0.2, -2.0, 38],
  [10.35, 4.6, 1.7, 0.9, 3.0, 1.1, -2.6, 42],
  [12.0, 4.3, 1.6, 0.1, 3.0, 1.1, -2.6, 40],
  [12.9, 7.25, 1.5, -7.0, 7.0, 1.2, -10, 40],
  [14.3, 7.2, 1.45, -7.7, 7.0, 1.2, -10, 38],
  [14.95, 7.0, 2.3, -1.6, 7.0, 1.8, -10, 50],
  [16.3, 7.0, 2.2, -2.2, 7.0, 1.7, -10, 50],
  [16.75, 9.0, 1.9, -3.4, 6.6, 1.3, -9.6, 50],
  [18.2, 8.7, 1.8, -3.9, 6.6, 1.3, -9.6, 48],
  [20.1, 8.5, 1.8, -4.3, 6.6, 1.3, -9.6, 46],
  [20.45, -4.5, 1.9, 9.6, 4, 0.9, 14.4, 50],
  [21.4, -3.8, 1.8, 10.2, 3, 0.9, 14.4, 48],
  [22.45, -2.4, 1.6, 10.9, 3, 1.0, 14.3, 44],
  [23.95, -2.0, 1.55, 11.3, 3, 1.0, 14.3, 42],
  [24.3, 2.9, 1.8, -1.6, 5.2, 0.8, -5.4, 44],
  [25.55, 3.2, 1.8, -2.0, 5.2, 0.8, -5.4, 42],
  [26.6, 0.8, 3.6, 1.6, 3, 0.6, -6, 48],
  [27.35, -4.4, 1.7, -4.6, -8, 1.0, -9.3, 44],
  [28.9, -4.9, 1.6, -5.2, -8, 1.0, -9.3, 42],
  [29.35, -10.4, 1.5, -7.4, -13.9, 1.0, -9, 44],
  [31.45, -10.8, 1.4, -7.9, -13.9, 1.0, -9, 42],
  [31.95, 0.0, 1.6, 2.7, 0, 1.25, -1, 40],
  [33.4, 0.0, 1.6, 2.2, 0, 1.25, -1, 38],
  [35.1, 0.9, 2.0, 2.8, 0, 3.0, -16, 46],
  [38.7, 0.0, 10.5, 17.5, 0, 4.0, -8, 50],
  [39.55, -10.5, 4.2, 19.5, -19, 5.0, 6, 46],
  [40.85, -11.2, 4.0, 18.8, -19, 5.0, 6, 44],
  [41.45, 10.5, 4.2, 19.5, 19, 5.0, 6, 46],
  [42.65, 11.2, 4.0, 18.8, 19, 5.0, 6, 44],
  [43.25, 0.0, 2.6, 8.0, 0, 5.2, -16, 52],
  [45.1, 0.0, 2.4, 6.8, 0, 5.8, -16, 54],
  [47.0, 4.6, 2.3, 5.6, 0, 5.4, -16, 54],
  [48.9, -3.8, 2.7, 6.0, 0, 5.8, -16, 54],
  [53.6, 0.0, 15.5, 15.5, 0, 4.5, -12, 50],
];
const camAt = (t: number) => {
  let i = 0;
  while (i < KEYS.length - 2 && t > KEYS[i + 1][0]) i++;
  const a = KEYS[i], b = KEYS[i + 1];
  const u = smooth((t - a[0]) / (b[0] - a[0]));
  const L = (k: number) => lerp(a[k], b[k], u);
  return { pos: new THREE.Vector3(L(1), L(2), L(3)), look: new THREE.Vector3(L(4), L(5), L(6)), fov: L(7) };
};

const CameraRig: React.FC<{ pos: THREE.Vector3; look: THREE.Vector3; fov: number }> = ({ pos, look, fov }) => {
  const { camera } = useThree();
  camera.position.copy(pos);
  (camera as THREE.PerspectiveCamera).fov = fov;
  camera.lookAt(look);
  (camera as THREE.PerspectiveCamera).updateProjectionMatrix();
  return null;
};

/* ---------------- A-mønster i blok A's vinduer (18 kolonner x 6 etager, række 0 = nederst) ---------------- */
const A_SHAPE: Record<number, number[]> = { 5: [8, 9], 4: [7, 10], 3: [6, 11], 2: [5, 6, 7, 8, 9, 10, 11, 12], 1: [4, 13], 0: [3, 14] };
const inA = (r: number, c: number) => (A_SHAPE[r] ?? []).includes(c);

/* ---------------- looks ---------------- */
const HERO: Look = { jacket: "#16171c", stripe: "#e9e6de", pants: "#1a1b20", skin: "#8a5a3c", cap: true, gaiter: true, chain: true, shoes: "#f1efe9" };
const FRIENDS: Look[] = [
  { jacket: "#2a3a2a", stripe: "#c9c4b4", skin: "#6a4430", hood: true, quilt: true, shoes: "#1a1a1a" },
  { jacket: "#3a2a22", stripe: "#e0b070", skin: "#c49274", hair: "short", quilt: true },
  { jacket: "#1e2a44", stripe: "#e9e6de", skin: "#5a3a28", cap: true },
  { jacket: "#4a1a22", stripe: "#e9e6de", skin: "#a06a4a", hair: "long" },
  { jacket: "#22262e", stripe: "#7aa8ff", skin: "#7a4e34", hood: true },
  { jacket: "#3a3a3e", stripe: "#ffcc33", skin: "#d8a888", hair: "short" },
];
const KID: Look = { jacket: "#c9341f", stripe: "#f4f1ea", skin: "#8a5a3c", hair: "short", shoes: "#f1efe9" };
const KID2: Look = { jacket: "#2f6fd0", stripe: "#f4f1ea", skin: "#c49274", hair: "long", shoes: "#f1efe9" };

const P: React.FC<{ at: [number, number, number]; turn?: number; t: number; look: Look; pose?: Pose; s?: number; phone?: THREE.Texture | null }> = ({ at, turn = 0, t, look, pose = {}, s = 1, phone = null }) => (
  <group position={at} scale={s}>
    <Person t={t} look={look} pose={{ ...pose, turn }} phone={phone} />
  </group>
);

/* ---------------- hovedscene ---------------- */
export const Scene3D: React.FC<{ t: number }> = ({ t }) => {
  const tx = useMemo(
    () => ({
      sign: estateSignTex(),
      clubOn: clubSignTex(true), clubOff: clubSignTex(false),
      notice: noticeTex(),
      closed: plateTex("LUKKET", "#c9b48a", "#8a1a1a", 512, 160),
      knock: plateTex("BANK BANK", "rgba(0,0,0,0)", "#f4f1ea", 768, 200, "bold 140px Anton, sans-serif"),
      chalk: chalkTex(),
      call: callTex(),
      bubbles: ["bla bla", "snak snak", "hva så?"].map((b) => bubbleTex(b)),
      zzz: bubbleTex("zzz…"),
      police: textTex("POLITI", "#123a9a", 512, 96, "bold 72px Anton, sans-serif"),
      roof: textTex("AFDELING A", "#ffd27a", 1024, 200, "bold 170px Anton, sans-serif"),
      warm: glowTex("#ffb867"), blue: glowTex("#3a7aff"), smoke: glowTex("#8a8e9a"), white: glowTex("#ffffff"), gold: glowTex("#ffd27a"), moon: glowTex("#dfe6ff"),
    }),
    [],
  );

  const { pos, look, fov } = camAt(t);
  // lille håndholdt drift + punch på hits
  const h = hitAmt(t);
  pos.x += Math.sin(t * 0.9) * 0.03 + Math.sin(t * 37) * h * 0.04;
  pos.y += Math.sin(t * 1.3) * 0.02 + Math.cos(t * 41) * h * 0.03;
  const fovP = fov * (1 - h * 0.06 - beatPulse(t) * (t > 39 ? 0.012 : 0.005));

  /* ---- ordtider ---- */
  const tA = w0(0, "a"), tVel = lineStart(0);
  const tSl = w0(1, "slanger"), tLoy = w0(1, "loyal");
  const tPenge = wordTimes(2, "penge"), tRundt = w0(2, "rundt");
  const tSnak = w0(3, "snakker"), tGaar = w0(3, "går"), tSag = w0(3, "sagen");
  const tOver = w0(4, "overlever");
  const tBror = w0(5, "bror"), tNorm = w0(5, "normalt");
  const tNaer = w0(6, "nærige");
  const tSpon = w0(7, "sponsorere"), tUnge = w0(7, "unge");
  const tDoor = w0(8, "døren");
  const tFor = w0(9, "for"), tBank = w0(9, "banke");
  const tPan = w0(10, "panser"), tStand = w0(10, "standser");
  const tKed = w0(11, "keder"), tMeget = w0(11, "meget");
  const tVaek = w0(12, "væk"), tFare = w0(13, "fare");
  const tYng = w0(14, "yngre"), tHab = w0(14, "habez");
  const tTid = w0(15, "tidlig");
  const tAltid = w0(16, "altid");
  const tHorer = w0(17, "hører"), tKald = wordTimes(17, "kalder");
  const tB = w0(18, "afdeling", 0), tC = w0(18, "afdeling", 1);
  const tVores = w0(19, "afdeling", 0), tBigA = w0(19, "a");
  const aHits = [...wordTimes(20, "a"), ...wordTimes(21, "a")];

  /* ---- vinduer ---- */
  const callK = clamp((t - (tKald[0] - 0.1)) / 1.0); // kaskade nedefra
  const hook = t > tBigA - 0.05;
  let aPulse = 0;
  for (const x of [tBigA, ...aHits]) { const d = t - x; if (d >= 0 && d < 0.6) aPulse = Math.max(aPulse, Math.exp(-d * 5)); }
  const winA = (r: number, c: number) => {
    const base = random(`la${r}_${c}`) < 0.34 ? 0.45 : 0;
    const casc = callK > (r * 18 + ((c * 7) % 18)) / 108 ? 0.75 : 0;
    if (hook) return inA(r, c) ? 1.25 + aPulse * 0.8 : 0.08 * (random(`lb${r}${c}`) < 0.3 ? 1 : 0);
    if (t > 35.8 && t < 43.2) return Math.max(base, 0.6);
    return Math.max(base, casc);
  };
  const winB = (r: number, c: number) => (random(`lbb${r}_${c}`) < 0.4 ? 0.45 : 0) + (t > tB - 0.1 && t < tVores ? 0.4 : 0);
  const winC = (r: number, c: number) => (random(`lcc${r}_${c}`) < 0.4 ? 0.45 : 0) + (t > tC - 0.1 && t < tVores ? 0.4 : 0);
  const glowB = win(t, tB - 0.05, tVores - 0.4, 0.15, 0.5) * 0.9 + (t > tVores ? 0.12 : 0);
  const glowC = win(t, tC - 0.05, tVores - 0.4, 0.15, 0.5) * 0.9 + (t > tVores ? 0.12 : 0);
  // gadelygter tænder i kæde på "Velkommen", blusser på "kalder"
  const lampOn = (i: number) => {
    const on = clamp((t - (tVel - 0.3 + i * 0.12)) / 0.08);
    const flick = t > tVel - 0.3 + i * 0.12 && t < tVel + i * 0.12 + 0.2 ? (Math.floor(t * 30 + i) % 3 ? 1 : 0.2) : 1;
    const fare = t > tStand && t < tFare ? 0.55 : 1;
    return Math.max(0.12, on * flick * fare) * (1 + win(t, tKald[1] - 0.05, tKald[1] + 0.3, 0.05, 0.6) * 0.6);
  };

  /* ---- karakterer ---- */
  const walkK = clamp((t - (tGaar - 0.15)) / (tSag - tGaar + 0.4));
  let hero: { at: [number, number, number]; turn: number; pose: Pose };
  if (t < 6.9) hero = { at: [0, 0, 1], turn: 0, pose: { nod: beatPulse(t) * 0.2 } };
  else if (t < 9.95) hero = { at: [2.5, 0, lerp(-6.8, -2.6, walkK)], turn: 0, pose: { walk: walkK > 0 && walkK < 1 ? 1 : 0, phase: t * 7 } };
  else if (t < 12.9) hero = { at: [2.5, 0, -2.6], turn: lerp(0, Math.PI / 2, ap(t, tBror - 0.3, 0.4)), pose: { rArm: t > tNorm - 0.35 && t < tNorm + 0.8 ? 1 : 0 } };
  else if (t < 31) hero = { at: [6.2, 0, -8.3], turn: Math.PI, pose: {} };
  else hero = { at: [0, 0, -1], turn: 0, pose: { rArm: t > tHorer - 0.25 && t < 36.5 ? 4 : t > tAltid - 0.2 && t < 33.4 ? 3 : t > tBigA && aPulse > 0.4 ? 2 : 0, nod: beatPulse(t) * 0.3 } };
  const loyal = ap(t, tLoy - 0.15, 0.35) * (t < 5.2 ? 1 : 0);
  const broIn = ap(t, tBror - 0.6, 0.6);
  const bench = t > 6.5 && t < 27;
  const vanish = clamp((t - tVaek) / 0.25);
  const crowdK = (i: number) => ap(t, tBigA - 0.2 + i * 0.07, 0.35);

  /* ---- politi ---- */
  const polIn = clamp((t - (tPan - 0.6)) / (tStand - tPan + 0.6));
  const polOut = clamp((t - (tFare - 0.8)) / 1.6);
  const polX = t < tFare - 0.8 ? lerp(34, 4, easeOut(polIn)) : lerp(4, -40, polOut * polOut);
  const polOn = t > tPan - 0.7 && t < tFare + 1.0;
  const barK = polOn ? (t > tMeget ? 0.5 : 1) : 0;
  const blueF = polOn ? (Math.floor(t * 8) % 2 ? 1 : 0.2) * (1 - polOut) : 0;

  /* ---- klub ---- */
  const signFlicker = t < tSpon - 0.2 ? 0 : t < tUnge ? (Math.sin(t * 43) > 0.2 ? 1 : 0.15) : 0;
  const door = t < tDoor - 0.05 ? 0 : easeOut((t - tDoor + 0.05) / 0.18) * (1 - Math.max(0, Math.sin((t - tDoor) * 14)) * 0.08 * Math.exp(-(t - tDoor) * 3));
  const inside = t > tDoor ? 1 : 0;

  // vores-flash / A-lys
  const aGlow = hook ? 0.55 + aPulse * 0.9 : 0;

  return (
    <group>
      <CameraRig pos={pos} look={look} fov={fovP} />
      <color attach="background" args={["#060918"]} />
      <fog attach="fog" args={["#0c1230", 14, 85]} />
      <hemisphereLight args={["#4a5a9a", "#2a2018", 0.75]} />
      <ambientLight intensity={0.16} />
      <directionalLight position={[-20, 30, 10]} intensity={0.35} color="#9ab0ff" />
      <directionalLight position={[6, 9, -30]} intensity={1.1} color="#ffb070" />
      <pointLight position={[pos.x + 0.6, pos.y + 0.8, pos.z + 0.4]} intensity={5} distance={9} decay={1.5} color="#c8d4ff" />
      <Glow pos={[-26, 34, -60]} s={14} tex={tx.moon} op={0.9} />
      <mesh position={[-26, 34, -60.5]}><circleGeometry args={[2.2, 32]} /><meshBasicMaterial color="#eef2ff" toneMapped={false} fog={false} /></mesh>

      <Estate t={t} winA={winA} winB={winB} winC={winC} glowB={glowB} glowC={glowC} lampOn={lampOn} />

      {/* tag-skilt på blok A */}
      <Panel pos={[0, 19.5, BLOCK_A.z + 0.2]} w={14} h={2.7} tex={tx.roof} op={clamp(aGlow) * (t > tBigA ? 1 : 0)} add />
      <Glow pos={[0, 8, BLOCK_A.z + 2]} s={22} tex={tx.gold} op={aGlow * 0.12} />
      <pointLight position={[0, 8, BLOCK_A.z + 6]} intensity={14 * aGlow} distance={30} decay={1.4} color="#ffcf7a" />

      {/* indgangsskilt */}
      <EstateSign pos={[2.2, 0, 10.5]} tex={tx.sign} glow={ap(t, tVel - 0.2, 0.3) * (0.7 + 0.5 * win(t, tA - 0.05, tA + 0.2, 0.05, 0.5))} />

      {/* legeplads */}
      <Roundabout pos={[-5, 0, -4]} angle={t > tRundt - 0.1 ? Math.pow(Math.max(0, t - tRundt + 0.1), 1.4) * 2.4 : 0} />
      {t > tPenge[0] - 0.2 && t < 12 && <BillRing center={[-5, 1.4, -4]} t={t} r={1.6} speed={t > tRundt ? 2.4 : 0.6} n={t < tPenge[1] ? 0.34 : t < tPenge[2] ? 0.67 : 1} fall={clamp((t - 7.5) / 1.5)} />}
      <Swings pos={[-8, 0, -10]} t={t} amp={[t > 26 ? 0.45 : 0.08, t > 26 ? 0.3 : 0.05]} />
      {t > 26.5 && t < 32 && (
        <>
          <group position={[-8.65, 2.4, -10]} rotation={[Math.sin(t * 2.3) * 0.45, 0, 0]}>
            <P at={[0, -1.72, 0]} t={t} look={KID} s={0.62} pose={{ lArm: 2, rArm: 2 }} />
          </group>
          <P at={[-12.8, 0, -8.6]} turn={-Math.PI / 2 + 0.4} t={t} look={KID2} s={0.66 + clamp((t - tTid) / 0.6) * 0.14} />
        </>
      )}
      {/* røg der driver hen over gyngerne */}
      {t > tYng - 0.5 && t < 31 &&
        Array.from({ length: 10 }).map((_, i) => {
          const k = t - (tYng - 0.4) - i * 0.18;
          if (k < 0) return null;
          return <Glow key={i} pos={[-6.2 - k * 0.5 + Math.sin(k * 2 + i) * 0.3, 1.3 + k * 0.45, -8.4 - i * 0.12]} s={0.9 + k * 0.5} tex={tx.smoke} op={0.28 * clamp(k * 2) * (1 - clamp((k - 2.2) / 1.2)) * (t > tHab - 0.1 ? 1.4 : 0.6)} />;
        })}
      {/* kridt-højdemærker på blok B */}
      <Panel pos={[-13.93, 1.3, -9]} w={1.2} h={2.4} tex={tx.chalk} op={clamp((t - (tTid - 0.6)) / 0.5) * (t < 32 ? 1 : 0.5)} rot={[0, Math.PI / 2, 0]} />

      {/* bænk + gruppen der snakker */}
      <Bench pos={[5.6, 0, -5.2]} rotY={-Math.PI / 2} />
      {bench && (
        <group>
          {[[5.1, -4.3], [5.5, -5.6], [4.6, -6.3]].map(([x, z], i) => (
            <P key={i} at={[x, 0, z]} turn={-Math.PI / 2 + (i - 1) * 0.5} t={t + i} look={FRIENDS[i + 3]} pose={{ nod: Math.sin(t * 3 + i) * 0.3, rArm: t > tSnak && t < tSag && i === 1 ? 1 : 0 }} />
          ))}
          {/* ting på bænken der forsvinder */}
          {[[5.7, 0.55, -4.6, 0.35, 0.25, 0.25, "#16161a"], [5.7, 0.55, -5.7, 0.4, 0.3, 0.3, "#2a1a3a"], [5.6, 0.5, -5.15, 0.3, 0.06, 0.2, "#c9341f"]].map(([x, y, z, a, b, c, col], i) =>
            vanish < 1 ? (
              <mesh key={i} position={[+x, +y, +z]} scale={1 - vanish}>
                <boxGeometry args={[+a, +b, +c]} />
                <meshStandardMaterial color={String(col)} roughness={0.5} />
              </mesh>
            ) : null,
          )}
          {t > tVaek - 0.05 && t < tVaek + 0.5 && [[5.7, 0.6, -4.6], [5.7, 0.6, -5.7], [5.6, 0.55, -5.15]].map((p, i) => <Glow key={i} pos={p as [number, number, number]} s={0.9 * (1 + (t - tVaek) * 2)} tex={tx.white} op={0.7 * (1 - (t - tVaek) / 0.5)} />)}
          {tx.bubbles.map((b, i) => (
            <Panel key={i} pos={[4.9 + (i - 1) * 0.55, 2.35 + (i % 2) * 0.3, -5.2 + (i - 1) * 0.9]} w={0.8} h={0.31} tex={b} rot={[0, -Math.PI / 2 + 0.9, 0]} op={win(t, tSnak - 0.1 + i * 0.12, tSag - 0.2, 0.12, 0.3)} />
          ))}
        </group>
      )}
      {/* "går lige til sagen": lige lysende linje på fliserne */}
      <mesh position={[2.5, 0.02, lerp(-6.8, -2.6, walkK / 2)]} rotation={[-Math.PI / 2, 0, 0]} scale={[1, Math.max(0.001, walkK), 1]}>
        <planeGeometry args={[0.08, 4.2]} />
        <meshBasicMaterial color="#ffd27a" transparent opacity={0.8 * win(t, tGaar - 0.2, tOver, 0.1, 0.6)} toneMapped={false} />
      </mesh>
      <Sprout pos={[2.95, 0, -1.95]} g={t > 12.9 ? 0 : easeOut((t - tOver + 0.15) / 0.45)} />
      {t > tOver - 0.2 && t < 10.4 && <Glow pos={[2.95, 0.25, -1.95]} s={0.6} tex={tx.gold} op={0.6 * win(t, tOver - 0.1, 10.2, 0.2, 0.3)} />}

      {/* ungdomsklubben */}
      <Club pos={[7, 0, -10]} door={door} inside={inside} signOn={tx.clubOn} signOff={tx.clubOff} sign={signFlicker} notice={tx.notice} closed={tx.closed} closedOp={t > tUnge - 0.05 && t < tDoor ? ap(t, tUnge - 0.05, 0.12) : 0} lock={t > tDoor ? 0 : ap(t, tNaer - 0.05, 0.15)} />
      {t > tFor - 0.2 && t < 20.4 && (
        <group position={[7, 2.55, -9.7]}>
          <Panel pos={[0, 0, 0]} w={2.6} h={0.68} tex={tx.knock} op={ap(t, tFor - 0.2, 0.15)} rot={[0, 0, Math.sin(t * 30) * 0.02]} />
          {[-1, 1].map((s) => (
            <mesh key={s} position={[0, 0, 0.02]} rotation={[0, 0, s * 0.32]} scale={[ap(t, tBank, 0.12), 1, 1]}>
              <planeGeometry args={[2.9, 0.12]} />
              <meshBasicMaterial color="#ff2a3a" toneMapped={false} />
            </mesh>
          ))}
        </group>
      )}
      {/* splinter/støv når døren sparkes op */}
      {t > tDoor && t < tDoor + 1.2 &&
        Array.from({ length: 14 }).map((_, i) => {
          const k = t - tDoor;
          return (
            <mesh key={i} position={[6.6 + (random(`dx${i}`) - 0.3) * k * 2.2, 1.2 + k * (random(`dy${i}`) * 2) - k * k * 3, -9.8 + k * (1 + random(`dz${i}`) * 2)]} rotation={[k * 9 * random(`r${i}`), k * 7, 0]}>
              <boxGeometry args={[0.06, 0.02, 0.1]} />
              <meshStandardMaterial color="#d8c8a8" emissive="#ffcf8a" emissiveIntensity={1 - k / 1.2} />
            </mesh>
          );
        })}

      {/* politi */}
      <PoliceCar pos={[polOn ? polX : -200, 0, 14.2]} rotY={-Math.PI / 2} t={t} bar={barK} text={tx.police} />
      <pointLight position={[polX, 2.2, 13]} intensity={polOn ? 26 * blueF : 0} distance={30} decay={1.3} color="#2a5aff" />
      <pointLight position={[polX - 1, 2.0, 12]} intensity={polOn ? 18 * (1 - blueF) * (1 - polOut) : 0} distance={22} decay={1.4} color="#5a8aff" />
      {polOn && <Glow pos={[polX, 1.6, 14.2]} s={3.5} tex={tx.blue} op={blueF * 0.9} />}
      {polOn && <Panel pos={[polX + 0.3, 2.4, 14.0]} w={1.0} h={0.4} tex={tx.zzz} op={win(t, tKed - 0.1, tVaek - 0.3, 0.2, 0.2)} rot={[0, -0.4, 0]} />}
      {/* betjentenes silhuetter i bilen */}
      {polOn && [-0.4, 0.4].map((dz, i) => (
        <mesh key={i} position={[polX + dz, 1.18, 14.2 + (i ? 0.4 : -0.4)]} scale={[0.11, 0.13 + (i === 0 && t > tKed && t < tMeget + 0.5 ? Math.max(0, Math.sin((t - tKed) * 4)) * 0.02 : 0), 0.11]}>
          <sphereGeometry args={[1, 14, 10]} />
          <meshStandardMaterial color="#0a0a10" />
        </mesh>
      ))}

      {/* hovedpersonen */}
      <P at={hero.at} turn={hero.turn} t={t} look={HERO} pose={hero.pose} phone={hero.pose.rArm === 4 ? tx.call : null} />
      {/* de loyale */}
      {loyal > 0 && [-1, 1].map((s, i) => (
        <P key={s} at={[s * 0.95, 0, lerp(-1.5, 0.3, loyal)]} turn={-s * 0.2} t={t + i * 2} look={FRIENDS[i]} pose={{ nod: beatPulse(t) * 0.2 }} />
      ))}
      {loyal > 0 && [-1, 1].map((s) => <Glow key={s} pos={[s * 0.95, 1.5, 0.0]} s={1.6} tex={tx.warm} op={0.25 * loyal} />)}
      {/* slangerne */}
      <Snake t={t} t0={tSl - 0.25} from={[-4.5, 2.6]} to={[3.5, -0.8]} color="#2aff6a" op={win(t, tSl - 0.25, 5.4, 0.1, 0.4)} />
      <Snake t={t} t0={tSl - 0.05} from={[4.5, 3.2]} to={[-3.5, -1.0]} color="#7aff3a" op={win(t, tSl - 0.05, 5.4, 0.1, 0.4)} />
      {/* broren (dap) */}
      {t > 9.3 && t < 12.9 && <P at={[lerp(5.5, 3.45, broIn), 0, -2.6]} turn={-Math.PI / 2} t={t + 3} look={FRIENDS[2]} pose={{ walk: broIn < 1 ? 1 : 0, phase: t * 7, rArm: t > tNorm - 0.35 && t < tNorm + 0.8 ? 1 : 0 }} />}
      {t > tNorm - 0.1 && t < tNorm + 0.6 && <Glow pos={[2.98, 1.22, -2.58]} s={0.9} tex={tx.gold} op={1 - (t - tNorm + 0.1) / 0.7} />}
      {/* broren ved klubdøren */}
      {t > 16 && t < 21 && <P at={[5.0, 0, -7.5]} turn={Math.PI - 0.3} t={t + 5} look={FRIENDS[2]} />}

      {/* hook: hele afdelingen samles i en ring om ham */}
      {hook &&
        Array.from({ length: 12 }).map((_, i) => {
          const a = (i / 12) * Math.PI * 2 + 0.26;
          const r = 1.9 + (i % 2) * 0.8;
          const k = crowdK(i);
          if (k <= 0) return null;
          const x = Math.sin(a) * r, z = -1 + Math.cos(a) * r * 0.8;
          return <P key={i} at={[x * (0.6 + 0.4 * k), 0, z - (1 - k) * 2]} turn={Math.atan2(-x, 1 - z) * 0.4} t={t + i} look={FRIENDS[i % 6]} pose={{ rArm: aPulse > 0.35 && i % 3 !== 2 ? 2 : 0, lArm: aPulse > 0.5 && i % 2 ? 2 : 0, nod: beatPulse(t) * 0.4 }} />;
        })}
    </group>
  );
};
