import React, { useMemo } from "react";
import * as THREE from "three";
import { useThree } from "@react-three/fiber";
import { random } from "remotion";
import { Gilli, Pose } from "./Gilli";
import { Street } from "./Street";
import { Bedroom, Bills, Birds, Glow, Harbor, MaskMan, PIER_END, Sky, Spot } from "./Sets";
import { envTex, flareTex, glowTex, phoneTex } from "./tex";
import { LINES, wordTimes } from "../data/timing";
import { beatPulse, clamp, easeOut, hitAmt, lerp, smooth } from "../lib";

/* ---------- tidsopslag ---------- */
const W = (l: number, w: string, i = 0) => wordTimes(l, w)[i] ?? 999;
const st = (l: number) => LINES[l][0].t;
const win = (t: number, a: number, b: number, fi = 0.3, fo = 0.4) => clamp((t - a) / fi) * (1 - clamp((t - b) / fo));

export const T = {
  streetEnd: W(5, "sent") ,
  roomEnd: W(7, "op") + 0.2,
};

/* ---------- kamera ---------- */
type Key = [number, THREE.Vector3, THREE.Vector3, number];
const v = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const along = (t: number, keys: Key[]) => {
  if (t <= keys[0][0]) return { pos: keys[0][1].clone(), look: keys[0][2].clone(), fov: keys[0][3] };
  for (let i = 0; i < keys.length - 1; i++) {
    const [t0, p0, l0, f0] = keys[i];
    const [t1, p1, l1, f1] = keys[i + 1];
    if (t <= t1) {
      const k = smooth((t - t0) / (t1 - t0));
      return { pos: p0.clone().lerp(p1, k), look: l0.clone().lerp(l1, k), fov: lerp(f0, f1, k) };
    }
  }
  const l = keys[keys.length - 1];
  return { pos: l[1].clone(), look: l[2].clone(), fov: l[3] };
};
const CameraRig: React.FC<{ pos: THREE.Vector3; look: THREE.Vector3; fov: number; roll?: number }> = ({ pos, look, fov, roll = 0 }) => {
  const { camera } = useThree();
  camera.position.copy(pos);
  camera.up.set(Math.sin(roll), Math.cos(roll), 0);
  (camera as THREE.PerspectiveCamera).fov = fov;
  (camera as THREE.PerspectiveCamera).near = 0.01;
  camera.lookAt(look);
  (camera as THREE.PerspectiveCamera).updateProjectionMatrix();
  return null;
};
const EnvSet: React.FC<{ tex: THREE.Texture | null }> = ({ tex }) => {
  const { scene } = useThree();
  scene.environment = tex;
  return null;
};

/* ---------- palet for daggry (0 nat → 1 solopgang) ---------- */
const PAL = [
  { top: "#04081a", hor: "#141c38", fog: "#0a1024", water: "#060c18", sun: "#ff8a5a" },
  { top: "#0a1638", hor: "#3a4a7a", fog: "#28345a", water: "#0c1830", sun: "#ff9a6a" },
  { top: "#1e2a5e", hor: "#c0706a", fog: "#5a5070", water: "#1a2440", sun: "#ff9a60" },
  { top: "#3e4e8a", hor: "#f2946a", fog: "#9a7478", water: "#2e3050", sun: "#ffc890" },
];
const palAt = (d: number) => {
  const x = clamp(d) * (PAL.length - 1);
  const i = Math.min(PAL.length - 2, Math.floor(x));
  const k = x - i;
  const m = (a: string, b: string) => "#" + new THREE.Color(a).lerp(new THREE.Color(b), k).getHexString();
  const A = PAL[i], B = PAL[i + 1];
  return { top: m(A.top, B.top), hor: m(A.hor, B.hor), fog: m(A.fog, B.fog), water: m(A.water, B.water), sun: m(A.sun, B.sun) };
};

/* ============================== HOVEDSCENE ============================== */
export const Scene3D: React.FC<{ t: number }> = ({ t }) => {
  const tx = useMemo(() => ({ warm: glowTex("#ffb35a"), white: glowTex("#ffffff"), sun: glowTex("#ffcf8a"), cyan: glowTex("#9ad8ff"), flare: flareTex(), typing: phoneTex("typing"), none: phoneTex("none"), dark: phoneTex("dark") }), []);
  const pulse = beatPulse(t, 7);
  const hit = hitAmt(t);
  if (t < T.streetEnd) return <StreetPart t={t} tx={tx} pulse={pulse} hit={hit} />;
  if (t < T.roomEnd) return <RoomPart t={t} tx={tx} pulse={pulse} />;
  return <HarborPart t={t} tx={tx} pulse={pulse} hit={hit} />;
};
type TX = { warm: THREE.Texture; white: THREE.Texture; sun: THREE.Texture; cyan: THREE.Texture; flare: THREE.Texture; typing: THREE.Texture; none: THREE.Texture; dark: THREE.Texture };

/* ------------------------------ 1. GADEN OM NATTEN ------------------------------ */
const zStreet = (t: number) => -12 + t * 1.1 - Math.max(0, Math.min(t, 7.9) - 6.1) * 0.75;
const WINDOW = v(5.96, 9.4, 2.1);
const StreetPart: React.FC<{ t: number; tx: TX; pulse: number; hit: number }> = ({ t, tx, pulse, hit }) => {
  const zg = zStreet(t);
  const G = v(0, 0, zg);
  const alen = W(0, "alen");
  const falske = W(1, "falske"), fuck2 = W(1, "fuck", 1), penge = W(1, "penge");
  const ing = st(2), fort = W(2, "fortæl"), nu3 = W(2, "nu");
  const falske2 = W(3, "falske"), genn = W(3, "gennemskuet");
  const vi = st(4);
  const keys: Key[] = [
    [0, G.clone().add(v(0, 7, 7.5)), G.clone().add(v(0, 1.3, 0)), 40],
    [1.15, G.clone().add(v(0.35, 1.55, 3.4)), G.clone().add(v(0, 1.38, 0)), 40],
    [ing - 0.3, G.clone().add(v(-0.45, 1.5, 3.0)), G.clone().add(v(0, 1.36, 0)), 40],
    [ing + 0.35, G.clone().add(v(0.5, 1.62, 1.75)), G.clone().add(v(0, 1.42, 0)), 38],
    [nu3, G.clone().add(v(0.42, 1.6, 1.6)), G.clone().add(v(0, 1.44, 0)), 36],
    [falske2 - 0.2, G.clone().add(v(0, 1.8, 4.6)), G.clone().add(v(0, 1.25, -0.8)), 44],
    [genn + 0.5, G.clone().add(v(0.4, 1.7, 3.9)), G.clone().add(v(0, 1.3, -0.8)), 44],
    [vi + 0.6, G.clone().add(v(2.2, 7, 6.5)), G.clone().add(v(0, 0.4, 0)), 42],
    [T.streetEnd - 0.75, v(2.2, 9.3, WINDOW.z + 1.2), WINDOW.clone(), 42],
    [T.streetEnd, WINDOW.clone().add(v(-0.25, 0, 0)), WINDOW.clone().add(v(2, 0, 0)), 50],
  ];
  const cam = along(t, keys);
  cam.pos.y += Math.sin(t * 1.1) * 0.015 + pulse * 0.01;
  // lys: lamper og vinduer slukker på "alen'"
  const lamps = t < alen ? 1 : 1 - clamp((t - alen) / 0.5);
  const off = t < alen ? 0 : clamp((t - alen) / 1.1);
  const spot = 0.25 + 0.75 * clamp((t - alen + 0.2) / 0.5);
  // falske mennesker
  const MASKS: [number, number][] = [[-1.0, -8.6], [1.1, -7.8], [-1.5, -10.2], [1.6, -9.6]];
  const appear = win(t, falske - 0.15, genn, 0.5, 0.01);
  const glass = clamp((t - falske2) / 0.3);
  const shat = t > genn ? (t - genn) / 1.0 : 0;
  // telefon
  const phoneMix = win(t, ing - 0.3, nu3 + 0.1, 0.35, 0.35);
  const screen = t < fort ? tx.typing : t < nu3 ? tx.none : tx.dark;
  const pose: Pose = { walk: zg * 5.2, walkAmt: 1 - phoneMix * 0.75, arms: "phone", armsMix: phoneMix, phoneTex: screen, pitch: phoneMix * 0.35 + 0.05, yaw: t > falske && t < falske + 1 ? Math.sin((t - falske) * 6) * 0.25 : 0, watchGlint: 0 };
  return (
    <group>
      <CameraRig {...cam} />
      <Sky top="#03060f" hor="#121a32" sunDir={v(0, 1, 0)} sunCol="#000000" sunAmt={0} />
      <fog attach="fog" args={["#0a0e1c", 6, 70]} />
      <EnvSet tex={null} />
      <hemisphereLight args={["#6a7ab8", "#2a1c12", 1.3]} />
      <ambientLight intensity={0.15} />
      <pointLight position={[0.8, 2.2, zg + 2.6]} intensity={5} distance={6} decay={1.5} color="#ffd8b0" />
      <Glow pos={[14, 30, -70]} s={16} tex={tx.cyan} op={0.7} />
      <Street t={0} speed={0} off={off} lamps={lamps} wet={1} glow={1} />
      {/* kold lyskegle der følger ham (han er alene) */}
      <Spot position={[0.4, 7, zg + 0.8]} target={[0, 0, zg]} angle={0.32} penumbra={0.7} intensity={90 * spot} distance={18} decay={1.3} color="#cfdcff" />
      <Glow pos={[0.4, 7, zg + 0.8]} s={1.6} tex={tx.cyan} op={spot * 0.6} />
      {/* varm kantlys bagfra */}
      <Spot position={[-1.5, 2.6, zg - 2.5]} target={[0, 1.4, zg]} angle={0.6} penumbra={0.8} intensity={14} distance={8} decay={2} color="#ff9a5a" />
      <Spot position={[1.8, 2.2, zg - 2]} target={[0, 1.4, zg]} angle={0.6} penumbra={0.8} intensity={10 * spot} distance={8} decay={2} color="#6a9aff" />
      {/* hans vindue (det eneste tændte) */}
      <group position={WINDOW}>
        <mesh rotation={[0, -Math.PI / 2, 0]}><planeGeometry args={[1.0, 1.4]} /><meshBasicMaterial color="#ffc27a" toneMapped={false} /></mesh>
        <Glow pos={[-0.3, 0, 0]} s={3 + clamp((t - vi) / 1.5) * 3} tex={tx.warm} op={0.5 + clamp((t - vi) / 1.5) * 0.4} />
        <pointLight position={[-1, 0, 0]} intensity={4} distance={6} color="#ffb870" />
      </group>
      {MASKS.map(([x, z], i) => {
        const face = Math.atan2(-x, zg - z);
        return <MaskMan key={i} t={t} seed={i} pos={[x, 0, z]} face={face} appear={clamp(appear * 1.4 - i * 0.12)} glass={glass} shatter={shat > 0 ? Math.min(shat, 2) : 0} />;
      })}
      {glass > 0 && t < genn && MASKS.map(([x, z], i) => <pointLight key={i} position={[x, 1.6, z + 0.4]} intensity={2 * glass} distance={3} color="#8ad0ff" />)}
      {t > fuck2 - 0.3 && t < penge + 1.6 && <Bills t={t} t0={fuck2 - 0.35} burn={penge} center={[0, 0, zStreet(fuck2)]} spread={2.2} />}
      {t > penge && t < penge + 1.2 && <pointLight position={[0, 1.8, zStreet(penge) + 0.5]} intensity={8 * (1 - (t - penge) / 1.2)} distance={5} color="#ff7a2a" />}
      <group position={[0, 0, zg]}>
        <Gilli t={t} pose={pose} />
      </group>
      {/* gnister ved "penge" */}
      {hit > 0.6 && <Glow pos={[0, 1.6, zg + 0.6]} s={2.2 * hit} tex={tx.warm} op={hit * 0.25} />}
    </group>
  );
};

/* ------------------------------ 2. SOVEVÆRELSET ------------------------------ */
const hhmm = (mins: number) => {
  const m = ((Math.floor(mins) % 1440) + 1440) % 1440;
  return `${String(Math.floor(m / 60)).padStart(2, "0")}:${String(m % 60).padStart(2, "0")}`;
};
const RoomPart: React.FC<{ t: number; tx: TX; pulse: number }> = ({ t, tx, pulse }) => {
  const seng = W(5, "seng"), tidl = W(5, "tidligt"), op = W(5, "op");
  const vi2 = st(6);
  const sent2 = st(7), seng2 = W(7, "seng"), tidl2 = W(7, "tidligt"), op2 = W(7, "op");
  const sit = clamp((t - op) / 0.55) - clamp((t - (seng2 - 0.25)) / 0.5) + clamp((t - tidl2) / 0.45);
  let clock = "02:47";
  let alarm = 0;
  if (t > tidl - 0.05) { clock = "05:00"; alarm = t < op + 0.5 ? 1 : 0; }
  if (t > sent2) {
    const k = clamp((t - sent2) / (tidl2 - 0.05 - sent2));
    clock = hhmm(lerp(23 * 60 + 59, 24 * 60 + 4 * 60 + 59, k * k));
    if (t > tidl2 - 0.05) { clock = "05:00"; alarm = 1; }
  }
  const night = win(t, sent2, tidl2, 0.3, 0.3);
  const blinds = clamp((t - op2) / 0.22);
  const dawn = clamp((t - op2) / 0.3);
  const lamp = clamp((t - op - 0.1) / 0.2) * (1 - night);
  const keys: Key[] = [
    [T.streetEnd, v(-2.25, 1.5, 0.6), v(1.8, 0.75, -0.2), 50],
    [seng + 0.2, v(0.55, 2.35, 1.05), v(1.95, 0.85, -0.25), 44],
    [op + 0.1, v(0.55, 1.55, 1.25), v(1.75, 0.95, -0.5), 42],
    [vi2 + 0.3, v(-0.7, 1.45, 1.1), v(1.1, 1.25, 0), 42],
    [sent2 + 0.1, v(-0.3, 1.4, -1.25), v(1.1, 1.2, 0), 42],
    [seng2 + 0.4, v(0.7, 2.3, 0.9), v(1.9, 0.85, -0.3), 44],
    [tidl2 + 0.2, v(0.6, 1.55, -0.5), v(0.4, 1.4, -2.5), 44],
    [T.roomEnd, v(0.2, 1.5, -2.25), v(0.2, 1.5, -4), 56],
  ];
  const cam = along(t, keys);
  const shake = Math.max(alarm * (t < op + 0.5 && t > tidl ? 1 : t > tidl2 ? 1 : 0), 0) * 0.008;
  cam.pos.x += Math.sin(t * 50) * shake;
  cam.pos.y += pulse * 0.006;
  const a = smooth(clamp(sit));
  const pose: Pose = { legs: false, eyes: t < op - 0.05 && t > T.streetEnd ? 0 : t > seng2 && t < tidl2 ? 0 : 1, pitch: 0.15 + (a > 0.9 ? 0.25 : 0), breathe: 1.5 };
  return (
    <group>
      <CameraRig {...cam} />
      <color attach="background" args={["#05060c"]} />
      <EnvSet tex={null} />
      <hemisphereLight args={["#7a8ac0", "#3a2a1a", 0.9 + dawn * 0.8]} />
      <directionalLight position={[-3, 2.5, 1.5]} intensity={0.7} color="#8aa4ff" />
      <pointLight position={[cam.pos.x, cam.pos.y + 0.3, cam.pos.z]} intensity={1.2} distance={4} decay={1.5} color="#ffd8c0" />
      <ambientLight intensity={0.06} />
      <Bedroom t={t} clock={clock} alarm={alarm} lamp={lamp} blinds={blinds} night={night} dawn={dawn} sweep={(t - sent2) * 2} />
      {/* ham i sengen: hofte-pivot */}
      <group position={[1.15, 0.8, 0.05]} rotation={[0, -Math.PI / 2, 0]}>
        <group rotation={[-(Math.PI / 2) * (1 - a), 0, 0]}>
          <group position={[0, -0.92, 0]}>
            <Gilli t={t} pose={pose} />
          </group>
        </group>
      </group>
      {dawn > 0 && <Glow pos={[0.2, 1.5, -2.4]} s={3 + dawn * 4} tex={tx.white} op={dawn} />}
    </group>
  );
};

/* ------------------------------ 3. HAVNEN VED DAGGRY ------------------------------ */
const zHarbor = (t: number) => {
  // går ud ad molen, stopper for at se på uret, går videre og stopper ved enden
  const s1 = T.roomEnd, e1 = W(13, "sent") - 0.2, s2 = W(13, "op") + 0.2, e2 = W(15, "tidligt");
  let z = 0.5;
  z -= Math.max(0, Math.min(t, e1) - s1) * 1.15;
  z -= Math.max(0, Math.min(t, e2) - s2) * 1.25;
  return Math.max(z, PIER_END + 1.2);
};
const HarborPart: React.FC<{ t: number; tx: TX; pulse: number; hit: number }> = ({ t, tx, pulse, hit }) => {
  const zg = zHarbor(t);
  const Gk = v(0, 1.28, zg);
  const falske = W(9, "falske"), fuck2 = W(9, "fuck", 1), penge = W(9, "penge");
  const ing = st(10), fort = W(10, "fortæl"), nu3 = W(10, "nu");
  const falske2 = W(11, "falske"), genn = W(11, "gennemskuet");
  const vi = st(12);
  const sent = st(13), seng = W(13, "seng"), tidl = W(13, "tidligt"), op = W(13, "op");
  const vi2 = st(14);
  const sent2 = st(15), op2 = W(15, "op");
  const b1 = st(16), wow = W(17, "tidligt"), b2 = st(18), wow2 = W(19, "tidligt");
  const bror = st(20), nok = wordTimes(20, "nok");
  const alt = st(21), tomt = W(21, "tomt");
  const ingen = st(22), lom = W(22, "lom");

  // daggry
  const dawn = lerp(0.12, 0.62, clamp((t - T.roomEnd) / (b1 - T.roomEnd))) + 0.3 * clamp((t - wow + 0.2) / 0.9) + 0.08 * clamp((t - wow2) / 6);
  const P = palAt(dawn);
  const sunElev = t < wow ? lerp(-0.12, -0.012, clamp((t - b1) / (wow - b1))) : lerp(-0.012, 0.05, easeOut((t - wow) / 0.9)) + (t - wow) * 0.004;
  const sunDir = v(-0.08, sunElev, -1).normalize();
  const sunPos = sunDir.clone().multiplyScalar(300);
  const sunUp = clamp((sunElev + 0.02) / 0.05);
  const lamps = 1 - clamp((t - vi) / 2.5);
  const env = useMemo(() => {
    const q = Math.round(dawn * 6) / 6;
    const p = palAt(q);
    return envTex(p.top, p.hor, p.water, q > 0.6 ? [256, 128, p.sun] : undefined);
  }, [Math.round(dawn * 6)]); // eslint-disable-line react-hooks/exhaustive-deps

  // falske mennesker på molen (i disen)
  const MASKS: [number, number][] = [[-0.95, -6.6], [1.0, -7.4], [-1.05, -8.6], [0.95, -9.4]];
  const appear = win(t, falske - 0.2, genn, 0.6, 0.01);
  const glass = clamp((t - falske2) / 0.3);
  const shat = t > genn ? (t - genn) / 1.0 : 0;
  // telefon
  const phoneMix = win(t, ing - 0.3, nu3 + 0.15, 0.35, 0.35);
  const screen = t < fort ? tx.typing : t < nu3 ? tx.none : tx.dark;
  // ur
  const watchMix = win(t, sent - 0.35, op + 0.15, 0.4, 0.45);
  const wt = t < seng ? 2 + 47 / 60 : t < tidl ? lerp(2 + 47 / 60, 5, easeOut((t - seng) / (tidl - seng))) : 5 + Math.max(0, t - tidl) / 600;
  const crossed = clamp((t - op2 + 0.2) / 0.5);
  const pockets = win(t, ingen - 0.4, lom - 0.05, 0.4, 0.35);
  const walking = (t > T.roomEnd && t < sent - 0.2) || (t > op + 0.2 && t < W(15, "tidligt"));
  const pose: Pose = {
    walk: -zg * 4.6, walkAmt: walking ? 1 - phoneMix * 0.7 : 0,
    arms: watchMix > 0 ? "watch" : phoneMix > 0 ? "phone" : pockets > 0 ? "pockets" : "crossed",
    armsMix: watchMix > 0 ? watchMix : phoneMix > 0 ? phoneMix : pockets > 0 ? pockets : crossed,
    phoneTex: screen, watchTime: wt, watchGlint: clamp(sunUp) * (0.5 + hit),
    pitch: phoneMix * 0.35 + watchMix * 0.3 + 0.02, yaw: t > b2 && t < bror ? -0.25 : t > bror + 1.2 && t < alt ? 0.35 : 0,
  };
  // brormand
  const broIn = clamp((t - bror + 0.3) / 1.4);
  const broGone = t > tomt ? clamp((t - tomt) / 0.5) : 0;
  const zb = zg + lerp(6, 0.1, easeOut(broIn));

  const keys: Key[] = [
    [T.roomEnd, Gk.clone().add(v(1.2, 7, 7)), Gk.clone().add(v(0, 0.6, -5)), 48],
    [st(8) + 0.5, Gk.clone().add(v(4.9, 0.55, 1.6)), Gk.clone().add(v(0, 0.4, 0.1)), 44],
    [falske - 0.6, Gk.clone().add(v(4.9, 0.55, 0.9)), Gk.clone().add(v(0, 0.4, 0.1)), 44],
    [falske - 0.1, Gk.clone().add(v(0.85, 1.2, 2.3)), Gk.clone().add(v(0, 0.6, -6)), 42],
    [ing - 0.3, Gk.clone().add(v(0.8, 1.2, 2.1)), Gk.clone().add(v(0, 0.6, -6)), 42],
    [ing + 0.3, Gk.clone().add(v(0.45, 1.05, -1.25)), Gk.clone().add(v(0, 0.9, 0)), 40],
    [nu3, Gk.clone().add(v(0.4, 1.05, -1.15)), Gk.clone().add(v(0, 0.9, 0)), 40],
    [falske2 - 0.2, Gk.clone().add(v(3.4, 1.3, -1.8)), Gk.clone().add(v(0, 0.6, -1.6)), 44],
    [genn + 0.6, Gk.clone().add(v(3.4, 1.3, -1.2)), Gk.clone().add(v(0, 0.6, -1.4)), 44],
    [vi + 0.4, Gk.clone().add(v(3.5, 2.5, 1)), Gk.clone().add(v(0, 0.2, -2)), 44],
    [sent - 0.3, Gk.clone().add(v(9, 17, 10)), Gk.clone().add(v(0, -0.6, -6)), 46],
    [sent + 0.35, Gk.clone().add(v(-0.05, 0.66, -0.7)), Gk.clone().add(v(-0.07, 0.56, -0.26)), 32],
    [op - 0.05, Gk.clone().add(v(-0.06, 0.65, -0.62)), Gk.clone().add(v(-0.07, 0.56, -0.26)), 30],
    [vi2 + 0.3, Gk.clone().add(v(-0.6, 0.85, -2.9)), Gk.clone().add(v(0, 0.85, 0)), 40],
    [sent2, Gk.clone().add(v(-0.8, 0.8, -2.6)), Gk.clone().add(v(0, 0.85, 0)), 40],
    [op2 + 0.2, Gk.clone().add(v(2.1, 1.0, -0.7)), Gk.clone().add(v(0, 0.85, -0.3)), 36],
    [b1 + 0.4, Gk.clone().add(v(2.3, 0.98, 0.25)), Gk.clone().add(v(0, 0.82, -0.25)), 32],
    [wow - 0.3, Gk.clone().add(v(2.0, 0.98, 0.2)), Gk.clone().add(v(0, 0.82, -0.25)), 30],
    [wow + 0.15, Gk.clone().add(v(-0.4, 0.5, 2.6)), Gk.clone().add(v(-0.1, 0.9, -10)), 38],
    [b2 + 0.4, Gk.clone().add(v(-0.45, 0.48, 2.3)), Gk.clone().add(v(-0.1, 0.9, -10)), 36],
    [wow2 - 0.2, Gk.clone().add(v(1.9, 0.95, 1.2)), Gk.clone().add(v(-0.3, 0.9, -1.6)), 36],
    [bror - 0.2, Gk.clone().add(v(0.5, 1.05, 3.6)), Gk.clone().add(v(0.4, 0.8, -8)), 40],
    [alt - 0.1, Gk.clone().add(v(0.3, 1.0, 3.4)), Gk.clone().add(v(0.4, 0.8, -8)), 40],
    [tomt + 0.3, Gk.clone().add(v(5, 12, 20)), Gk.clone().add(v(0, -0.6, -4)), 40],
    [ingen - 0.3, Gk.clone().add(v(5.5, 13, 21)), Gk.clone().add(v(0, -0.6, -4)), 40],
    [ingen + 0.5, Gk.clone().add(v(1.0, 0.85, -1.9)), Gk.clone().add(v(0, 0.6, 0)), 40],
    [56, Gk.clone().add(v(1.2, 0.95, -2.4)), Gk.clone().add(v(0, 0.65, 0)), 40],
  ];
  const cam = along(t, keys);
  // WOW-punch + rystelse
  const punch = t > wow ? Math.exp(-(t - wow) * 3) : 0;
  const punch2 = t > wow2 ? Math.exp(-(t - wow2) * 4) * 0.6 : 0;
  cam.fov *= 1 - 0.16 * punch - 0.1 * punch2 - pulse * 0.006;
  cam.pos.x += (Math.sin(t * 61) * 0.02 + Math.sin(t * 37) * 0.015) * (punch + punch2);
  cam.pos.y += Math.sin(t * 0.9) * 0.012;

  return (
    <group>
      <CameraRig {...cam} />
      <Sky top={P.top} hor={P.hor} sunDir={sunDir} sunCol={P.sun} sunAmt={0.2 + dawn * dawn * 0.7} />
      <fog attach="fog" args={[P.fog, 12 + dawn * 20, 140 + dawn * 160]} />
      <EnvSet tex={env} />
      <hemisphereLight args={[P.hor, "#2a1e14", 1.0 + dawn * 1.2]} />
      <pointLight position={[cam.pos.x, cam.pos.y + 0.4, cam.pos.z]} intensity={1.6} distance={5} decay={1.5} color="#c8d4ff" />
      <directionalLight position={sunPos.clone().setY(Math.max(4, sunPos.y + 12))} intensity={0.3 + sunUp * 2.2} color={P.sun} />
      {/* kold fyld forfra + varm kant bagfra (solen) */}
      <Spot position={[zg > -100 ? -2 : 0, 2.6, zg + 3]} target={[0, 1.4, zg]} angle={0.7} penumbra={0.8} intensity={6} distance={10} decay={2} color="#8aa8ff" />
      <Spot position={[0.6, 2.4, zg - 3]} target={[0, 1.5, zg]} angle={0.6} penumbra={0.7} intensity={10 + dawn * 30 + hit * 20} distance={8} decay={2} color={P.sun} />
      {/* sol + flare */}
      <Glow pos={sunPos} s={40 + dawn * 30} tex={tx.sun} op={0.15 + dawn * 0.45} />
      {sunUp > 0 && (
        <group>
          <mesh position={sunPos}><sphereGeometry args={[7, 32, 16]} /><meshBasicMaterial color="#fff3d8" toneMapped={false} fog={false} /></mesh>
          <Glow pos={sunPos.clone().multiplyScalar(0.9)} s={[420 * sunUp, 18]} tex={tx.flare} op={0.35 * sunUp + punch * 0.3} />
        </group>
      )}
      {/* glimt på vandet i solens retning */}
      {dawn > 0.4 && Array.from({ length: 40 }).map((_, i) => {
        const z = -20 - random(`gz${i}`) * 140;
        const x = sunDir.x / -sunDir.z * -z + (random(`gx${i}`) - 0.5) * (6 + -z * 0.12);
        const tw = Math.max(0, Math.sin(t * (3 + random(`gs${i}`) * 4) + i * 7));
        return <Glow key={i} pos={[x, 0.05, z]} s={[2 + -z * 0.04, 0.25]} tex={tx.sun} op={(dawn - 0.4) * 1.4 * tw} />;
      })}
      <Harbor t={t} lamps={lamps} env={env} waterCol={P.water} shoreLit={1 - clamp((dawn - 0.4) / 0.4)} />

      {/* falske mennesker */}
      {MASKS.map(([x, z], i) => (
        <MaskMan key={i} t={t} seed={i + 10} pos={[x, 0.64, z]} face={Math.atan2(-x, zg - z) + 0} appear={clamp(appear * 1.4 - i * 0.12)} glass={glass} shatter={shat > 0 ? Math.min(shat, 2) : 0} />
      ))}
      {glass > 0 && t < genn && MASKS.map(([x, z], i) => <pointLight key={i} position={[x, 2.2, z]} intensity={2 * glass} distance={3} color="#8ad0ff" />)}
      {t > fuck2 - 0.3 && t < penge + 2.5 && <Bills t={t} t0={fuck2 - 0.35} burn={penge + 0.15} center={[0, 0.64, zHarbor(fuck2) - 1]} spread={2.4} fallTo={-0.6} />}
      {t > penge && t < penge + 1.2 && <pointLight position={[0, 2.2, zHarbor(penge) - 0.5]} intensity={8 * (1 - (t - penge) / 1.2)} distance={5} color="#ff7a2a" />}

      {/* måger letter på "tidligt op" */}
      <Birds t={t} t0={op - 0.15} center={[0, 3, zg - 8]} col="#1a1a24" />
      <Birds t={t} t0={wow2 - 0.1} center={[-3, 4, zg - 26]} n={22} col="#120a08" />
      {/* bølgesprøjt på "nok" */}
      {nok.map((nt, i) => {
        const k = t - nt;
        if (k < 0 || k > 1.2) return null;
        return (
          <group key={i} position={[0, 0.4, PIER_END - 3.2]}>
            {Array.from({ length: 26 }).map((_, j) => {
              const a = (j / 26) * Math.PI + 0.1;
              const sp = 2 + random(`sp${i}${j}`) * 2;
              const x = Math.cos(a) * sp * k * 1.2;
              const y = Math.sin(a) * sp * k * 1.4 - 4.5 * k * k;
              return <Glow key={j} pos={[x, Math.max(-0.2, y), (random(`spz${i}${j}`) - 0.5) * 1.5]} s={0.5} tex={tx.white} op={(1 - k / 1.2) * 0.5} />;
            })}
          </group>
        );
      })}

      {/* brormand (forsvinder i lys på "tomt") */}
      {broIn > 0 && broGone < 1 && (
        <group position={[0.75, 0.64, zb]} rotation={[0, Math.PI - 0.08, 0]} scale={[1, 1 - broGone * 0.0, 1]}>
          <group visible={broGone < 0.35}>
            <Gilli t={t + 3} pose={{ bro: true, walk: zb * 4.6, walkAmt: 1 - clamp((t - bror - 1.1) / 0.4), arms: "pockets", armsMix: 0.8, yaw: t > bror + 1.2 && t < alt ? -0.35 : 0 }} />
          </group>
        </group>
      )}
      {t > tomt - 0.05 && t < tomt + 1.6 && Array.from({ length: 40 }).map((_, i) => {
        const k = t - tomt;
        return <Glow key={i} pos={[0.75 + (random(`dx${i}`) - 0.5) * 0.5 + k * (0.4 + random(`dv${i}`)), 0.8 + random(`dy${i}`) * 1.8 + k * 0.8, zg + (random(`dz${i}`) - 0.5) * 0.4 - k * 0.6]} s={0.18} tex={tx.sun} op={(1 - k / 1.6) * 0.9} />;
      })}

      {/* lommen er tom: lidt lysstøv blæser ud af hånden */}
      {t > lom - 0.05 && t < lom + 1.8 && Array.from({ length: 24 }).map((_, i) => {
        const k = t - lom;
        return <Glow key={i} pos={[-0.25 + k * (0.6 + random(`lx${i}`)), 1.55 - random(`ly${i}`) * 0.2 + k * 0.4, zg - 0.05 + (random(`lz${i}`) - 0.5) * 0.3]} s={0.06} tex={tx.sun} op={(1 - k / 1.8) * 0.9} />;
      })}

      <group position={[0, 0.64, zg]} rotation={[0, Math.PI, 0]}>
        <Gilli t={t} pose={pose} />
      </group>
    </group>
  );
};
