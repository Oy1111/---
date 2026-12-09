import React, { useMemo } from "react";
import * as THREE from "three";
import { useThree } from "@react-three/fiber";
import { random } from "remotion";
import { feltTex, groundTex, leatherTex, rouletteTex } from "./tex";
import { Burst, Car, CashTower, Cage, Champagne, ChipStack, Die, Glow, Lamp, NoteRain, Person, Phone, RoomBokeh, Sign, Slab, useGlow } from "./Props";
import { EV } from "../data/events";
import { camAt } from "./camera";
import { clamp, easeOut, smooth, beatPulse, hitAmt } from "../lib";

type V3 = [number, number, number];
const ap = (t: number, a: number, d = 0.3) => easeOut((t - a) / d);
const win = (t: number, a: number, b: number, fi = 0.25, fo = 0.35) => clamp((t - a) / fi) * (1 - clamp((t - b) / fo));

const CameraRig: React.FC<{ t: number }> = ({ t }) => {
  const { camera } = useThree();
  const c = camAt(t);
  const hp = hitAmt(t);
  const shake = hp * 0.04;
  camera.position.set(c.pos[0] + Math.sin(t * 61) * shake, c.pos[1] + Math.cos(t * 53) * shake, c.pos[2]);
  (camera as THREE.PerspectiveCamera).fov = c.fov * (1 - beatPulse(t) * 0.012 - hp * 0.03);
  camera.lookAt(new THREE.Vector3(...c.look));
  (camera as THREE.PerspectiveCamera).updateProjectionMatrix();
  return null;
};

/* ---------- ring-vejen: position + retning for s ∈ [0,1) ---------- */
const RING = 4.1;
const ringPos = (s: number): { p: V3; rot: number } => {
  const L = RING * 2;
  let u = (((s % 1) + 1) % 1) * 4 * L;
  const side = Math.floor(u / L);
  u -= side * L;
  const a = -RING + u;
  // kører mod uret set ovenfra: front (z=+R) mod +x, højre (x=+R) mod -z, bag (z=-R) mod -x, venstre (x=-R) mod +z
  if (side === 0) return { p: [a, 0.3, RING], rot: Math.PI / 2 };
  if (side === 1) return { p: [RING, 0.3, -a], rot: Math.PI };
  if (side === 2) return { p: [-a, 0.3, -RING], rot: -Math.PI / 2 };
  return { p: [-RING, 0.3, a], rot: 0 };
};

export const Scene3D: React.FC<{ t: number }> = ({ t }) => {
  const glow = useGlow();
  const tex = useMemo(() => {
    const felt = feltTex();
    const ground = groundTex();
    const leather = leatherTex();
    const roul = rouletteTex();
    return { felt, ground, leather, roul };
  }, []);

  /* --- lys tændes i starten --- */
  const lampOn = ap(t, 0.15, 0.5);
  const windows = 0.25 + 0.75 * ap(t, EV.fordobler1, 0.6);
  const bp = beatPulse(t);

  /* --- fordobling: sjetonstakke (x2 på fordobler) --- */
  const dbl1 = ap(t, EV.fordobler1, 0.9);
  const dbl2 = ap(t, EV.fordobler2, 0.9);
  const stackA = 6 + 6 * dbl1 + 12 * dbl2;
  const stackB = 4 + 4 * dbl1 + 8 * dbl2;
  const stackC = 3 + 3 * dbl1 + 6 * dbl2;
  /* ALL IN: stakkene skubbes ind mod midten */
  const allin = ap(t, EV.allin, 0.6);

  /* --- terninger: kastes på fordobler2 og "dobblet" --- */
  const rollA = clamp((t - EV.fordobler2 + 0.2) / 1.1);
  const rollB = clamp((t - EV.dobblet + 0.25) / 1.0);
  const dieState = (k: number, seed: number, home: V3, from: V3): { p: V3; r: V3 } => {
    const e = easeOut(k);
    const hop = Math.abs(Math.sin(e * Math.PI * 3)) * (1 - e) * 1.6;
    const p: V3 = [from[0] + (home[0] - from[0]) * e, home[1] + hop + (1 - e) * 0.5, from[2] + (home[2] - from[2]) * e];
    const spin = (1 - e) * (8 + seed);
    return { p, r: [spin * 1.3, spin * 0.7, spin] };
  };
  const useB = t >= EV.dobblet - 0.25;
  const dk = useB ? rollB : t >= EV.fordobler2 - 0.2 ? rollA : 1;
  const d1 = dieState(dk, 1, [6.2, 0.5, 5.6], [10, 0.5, 9]);
  const d2 = dieState(dk, 2.3, [7.5, 0.5, 4.9], [11.5, 0.5, 8]);

  /* --- telefon (Sverige) --- */
  const phoneOn = Math.max(win(t, EV.kontakt1 - 0.3, EV.liv3, 0.2, 0.5), win(t, EV.kontakt2 - 0.3, EV.liv7, 0.2, 0.5));
  const buzz = phoneOn > 0.5 ? (Math.floor(t * 6) % 3 === 0 ? 1 : 0) * (1 - clamp((t - EV.sverige1) / 2)) : 0;

  /* --- roulette --- */
  const spinStart = EV.casino - 0.6;
  const wheelRot = t < spinStart ? t * 0.15 : spinStart * 0.15 + (t - spinStart) * 2.2 * Math.exp(-(t - spinStart) * 0.12);
  const ballA = t < spinStart ? 0 : -(t - spinStart) * 5.5 * Math.exp(-(t - spinStart) * 0.25);
  const ballR = 1.12 - clamp((t - spinStart - 3) / 1.5) * 0.3;

  /* --- biler på ringen --- */
  const fart = ap(t, EV.fart1, 0.6);
  const carS = (off: number, base: number) => base * t * 0.04 + off + fart * (t - EV.fart1) * 0.11;
  const policeOn = ap(t, EV.taskforce - 0.3, 0.4);
  const policeChase = ap(t, EV.sirener - 0.2, 0.4);

  /* --- STOP-barriere --- */
  const barrierDown = win(t, EV.taskforce, EV.ikk, 0.25, 0.3);
  const stopSign = win(t, EV.stop - 0.05, EV.goremal + 0.4, 0.15, 0.3);

  /* --- champagne --- */
  const corkK = clamp((t - EV.champagne) / 1.1);
  const bottleTilt = 0.25 + ap(t, EV.champagne - 0.5, 0.4) * 0.35;

  /* --- bur (habez) --- */
  const cageLift = ap(t, EV.udenfor2, 0.6);
  const prisoner = t >= EV.udenfor2 ? clamp((t - EV.udenfor2) / 1.2) : 0;

  /* --- fyrværkeri-farver --- */
  const SW = ["#2a7bff", "#ffd21a", "#ffe98a", "#5aa0ff"];
  const GOLD = ["#ffd36a", "#fff2c0", "#ffb347"];

  return (
    <>
      <CameraRig t={t} />
      <color attach="background" args={["#040306"]} />
      <fog attach="fog" args={["#06040a", 28, 60]} />

      {/* LYS – fast antal lys (ingen shader-genkompilering) */}
      <hemisphereLight args={["#3a3550", "#0a0805", 0.35 + 0.25 * lampOn]} />
      <spotLight
        position={[1.5, 18, 6]}
        angle={0.62}
        penumbra={0.75}
        intensity={(900 + bp * 60) * lampOn}
        decay={1.6}
        distance={60}
        color="#ffd9a6"
        castShadow
        shadow-mapSize-width={2048}
        shadow-mapSize-height={2048}
        shadow-bias={-0.0004}
        shadow-camera-near={4}
        shadow-camera-far={40}
      />
      <directionalLight position={[-12, 6, -10]} intensity={0.55} color="#6a8cff" />
      {/* politi-lys */}
      <pointLight position={[0, 1.2, 3.5]} intensity={(Math.floor(t * 8) % 2 ? 14 : 0) * policeOn} distance={7} color="#ff2a3a" />
      <pointLight position={[0, 1.2, 3.5]} intensity={(Math.floor(t * 8) % 2 ? 0 : 16) * policeOn} distance={7} color="#3060ff" />
      {/* fyrværkeri / champagne */}
      <pointLight position={[9, 6, -1]} intensity={Math.max(win(t, EV.skjuta1 + 0.4, EV.skjuta1 + 1.6, 0.05, 0.8), win(t, EV.skjuta2 + 0.4, EV.skjuta2 + 2, 0.05, 0.8)) * 60} distance={18} color="#ffe2a0" />
      <pointLight position={[0, 1.6, 0.6]} intensity={6 + 4 * windows} distance={6} color="#ffb257" />

      {/* BORDET */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[32, 32]} />
        <meshStandardMaterial map={tex.felt} roughness={1} />
      </mesh>
      {[0, 1, 2, 3].map((i) => (
        <mesh key={i} position={[i === 0 ? 0 : i === 1 ? 16.4 : i === 2 ? 0 : -16.4, 0.35, i === 0 ? 16.4 : i === 2 ? -16.4 : 0]} rotation={[0, (i * Math.PI) / 2, 0]} receiveShadow castShadow>
          <boxGeometry args={[33.6, 0.7, 0.8]} />
          <meshStandardMaterial map={tex.leather} roughness={0.55} />
        </mesh>
      ))}
      <RoomBokeh tex={glow} t={t} />

      {/* PLINTH + BLOKKEN */}
      <mesh position={[0, 0.15, 0]} castShadow receiveShadow>
        <boxGeometry args={[9.4, 0.3, 9.4]} />
        <meshStandardMaterial color="#1c1c20" roughness={0.9} />
      </mesh>
      <mesh position={[0, 0.302, 0]} rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[9.4, 9.4]} />
        <meshStandardMaterial map={tex.ground} roughness={0.95} />
      </mesh>
      <Slab pos={[0, 0.3, -2.8]} size={[6.4, 3.0, 1.2]} cols={18} rows={8} seed="A" lit={windows} />
      <Slab pos={[-3.0, 0.3, 0.6]} size={[1.2, 2.3, 4.2]} cols={4} rows={6} seed="B" lit={windows} litFrac={0.4} rotY={0} />
      <Slab pos={[2.9, 0.3, 0.9]} size={[1.5, 5.2, 1.5]} cols={4} rows={14} seed="C" lit={windows} litFrac={0.55} />
      {/* skilt på tårnet */}
      <Sign pos={[2.9, 5.85, 1.66]} txt="SUGO" w={1.4} h={0.45} op={0.4 + 0.6 * ap(t, EV.sugo, 0.2) + 0.1 * bp} col="#ff4a5a" font={120} />
      {/* opgang (dør) */}
      <mesh position={[0, 0.55, -2.19]}>
        <planeGeometry args={[0.36, 0.5]} />
        <meshBasicMaterial color="#ffcf8a" toneMapped={false} />
      </mesh>
      <Glow pos={[0, 0.6, -2.1]} s={1.2} color="#ffb860" op={0.6} tex={glow} />

      {/* gade-lygter */}
      {[[-3.6, 3.6], [3.6, 3.6], [-3.6, -1], [3.6, -3.6], [0, 3.6], [-1.8, -3.6]].map(([x, z], i) => (
        <Lamp key={i} pos={[x, 0.3, z]} on={ap(t, 0.4 + i * 0.12, 0.1)} tex={glow} />
      ))}

      {/* ROULETTE i gården */}
      <group position={[0, 0.3, 0.6]}>
        <mesh position={[0, 0.06, 0]} castShadow receiveShadow>
          <cylinderGeometry args={[1.45, 1.55, 0.12, 64]} />
          <meshStandardMaterial color="#2a140a" roughness={0.6} />
        </mesh>
        <mesh position={[0, 0.125, 0]} rotation={[-Math.PI / 2, 0, wheelRot]} receiveShadow>
          <circleGeometry args={[1.32, 64]} />
          <meshStandardMaterial map={tex.roul} roughness={0.35} metalness={0.2} />
        </mesh>
        <mesh position={[0, 0.2, 0]} rotation={[0, wheelRot, 0]} castShadow>
          <cylinderGeometry args={[0.05, 0.12, 0.16, 16]} />
          <meshStandardMaterial color="#e3c06a" metalness={1} roughness={0.2} />
        </mesh>
        <mesh position={[Math.cos(ballA) * ballR, 0.17, Math.sin(ballA) * ballR]} castShadow>
          <sphereGeometry args={[0.05, 16, 12]} />
          <meshStandardMaterial color="#ffffff" roughness={0.1} />
        </mesh>
      </group>

      {/* FIGURER i gården – en gruppe + walaal-dap */}
      {(() => {
        const dap = ap(t, EV.walaal - 0.15, 0.25) * (1 - ap(t, EV.walaal + 0.9, 0.3));
        return (
          <>
            <Person pos={[-1.75 + dap * 0.05, 0.3, 2.6]} rotY={Math.PI / 2} col="#23252e" arm={dap} />
            <Person pos={[-1.45 - dap * 0.05, 0.3, 2.6]} rotY={-Math.PI / 2} col="#5a1f22" arm={dap} />
            <Person pos={[1.6, 0.3, 2.9]} rotY={-0.6} col="#2f3b2a" />
            <Person pos={[1.85, 0.3, 2.75]} rotY={-1.9} col="#1d1f26" hood={false} />
            {/* fyren der går ud af døren */}
            <Person pos={[0, 0.3, -2.05 + clamp(t / 3) * 1.4]} rotY={0} col="#14161c" walk={t * 1.4} />
          </>
        );
      })()}

      {/* BILER på ringvejen */}
      {[0, 0.27, 0.55].map((off, i) => {
        const r = ringPos(carS(off, 1 + i * 0.2));
        return <Car key={i} pos={r.p} rotY={r.rot} col={["#b3141f", "#e8e2d4", "#16181e"][i]} t={t} />;
      })}
      {/* politi: holder ved barrieren, jager derefter */}
      {[0, 1].map((i) => {
        let p: V3 = [i ? 1.0 : -1.0, 0.3, RING + 0.05];
        let rot = i ? -Math.PI / 2.4 : Math.PI / 2.4;
        if (policeChase > 0) {
          const r = ringPos(carS(0.55, 1.4) - 0.06 - i * 0.05);
          p = [p[0] + (r.p[0] - p[0]) * policeChase, 0.3, p[2] + (r.p[2] - p[2]) * policeChase];
          rot = rot + (r.rot - rot) * policeChase;
        }
        if (policeOn <= 0) p = [p[0] + 20, p[1], p[2]];
        return <Car key={"pol" + i} pos={p} rotY={rot} col="#f2f2f2" police={1} t={t + i * 0.06} />;
      })}
      {/* barriere-bom */}
      <group position={[-0.5, 0.3, RING + 0.45]}>
        <mesh position={[0, 0.12, 0]}><boxGeometry args={[0.06, 0.24, 0.06]} /><meshStandardMaterial color="#333" /></mesh>
        <group position={[0, 0.22, 0]} rotation={[0, 0, (1 - barrierDown) * 1.4]}>
          {Array.from({ length: 6 }).map((_, i) => (
            <mesh key={i} position={[0.1 + i * 0.16, 0, 0]}>
              <boxGeometry args={[0.16, 0.035, 0.035]} />
              <meshStandardMaterial color={i % 2 ? "#fff" : "#d01020"} emissive={i % 2 ? "#000" : "#400"} />
            </mesh>
          ))}
        </group>
      </group>
      <Sign pos={[0.35, 0.62, RING + 0.5]} txt="STOP" w={0.5} h={0.5} op={stopSign} col="#ffffff" bg="#c8101e" font={190} />

      {/* SJETONSTAKKE (giganter) */}
      <ChipStack pos={[6.4 - allin * 2.2, 0, -1.6 + allin * 0.6]} n={stackA} col="#b3141f" val="1K" />
      <ChipStack pos={[7.9 - allin * 3.0, 0, -0.1]} n={stackB} col="#14161c" val="5K" />
      <ChipStack pos={[-6.4 + allin * 2.2, 0, -2.2 + allin * 0.8]} n={stackC} col="#1a5fb4" val="10K" />
      <Sign pos={[6.4 - allin * 2.2, 2.6 + stackA * 0.16, -1.6]} txt="×2" w={1.6} h={0.9} op={win(t, EV.fordobler1 + 0.1, EV.peng1 + 1.2, 0.15, 0.3) + win(t, EV.fordobler2 + 0.1, EV.fordobler2 + 1.6, 0.15, 0.3)} col="#ffe08a" font={140} />

      {/* TERNINGER */}
      <Die pos={d1.p} rot={d1.r} />
      <Die pos={d2.p} rot={d2.r} />

      {/* TELEFON fra Sverige */}
      <Phone pos={[-7.2, 0, 4.6]} rotY={0.35} on={0.08 + phoneOn} buzz={buzz} />

      {/* BROEN til Sverige (mod højre bordkant) + vand */}
      <mesh position={[11.5, 0.012, 1.0]} rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[13, 3.2]} />
        <meshStandardMaterial color="#0b2a4a" roughness={0.15} metalness={0.6} />
      </mesh>
      <group position={[4.7, 0, 1.0]}>
        <mesh position={[6.6, 0.55, 0]} castShadow receiveShadow>
          <boxGeometry args={[13.2, 0.12, 0.8]} />
          <meshStandardMaterial color="#9aa0a8" roughness={0.6} />
        </mesh>
        {[3.4, 9.2].map((x) => (
          <group key={x} position={[x, 0, 0]}>
            {[-0.32, 0.32].map((z) => (
              <mesh key={z} position={[0, 1.7, z]} castShadow>
                <boxGeometry args={[0.14, 3.4, 0.14]} />
                <meshStandardMaterial color="#c3c7cc" roughness={0.5} />
              </mesh>
            ))}
            {Array.from({ length: 6 }).map((_, k) => {
              const dx = (k + 1) * 0.42;
              return [-1, 1].map((sgn) => {
                const len = Math.hypot(dx, 3.0 - 0.6);
                const ang = Math.atan2(3.0 - 0.6, dx);
                return (
                  <mesh key={`${k}${sgn}`} position={[(sgn * dx) / 2, (3.0 + 0.6) / 2, 0]} rotation={[0, 0, sgn > 0 ? Math.PI / 2 - ang : -(Math.PI / 2 - ang)]}>
                    <cylinderGeometry args={[0.008, 0.008, len, 4]} />
                    <meshStandardMaterial color="#e8e8ea" />
                  </mesh>
                );
              });
            })}
            <mesh position={[0, 3.4, 0]}>
              <sphereGeometry args={[0.06, 8, 6]} />
              <meshBasicMaterial color="#ff3040" toneMapped={false} />
            </mesh>
          </group>
        ))}
      </group>
      <Sign pos={[12.6, 1.4, 2.0]} txt="SVERIGE" w={2.6} h={0.75} op={0.35 + 0.65 * Math.max(ap(t, EV.sverige1, 0.2) * (1 - ap(t, EV.liv3 + 1, 0.5)), ap(t, EV.sverige2, 0.2) * (1 - ap(t, EV.liv7 + 1, 0.5)))} col="#ffd21a" font={120} rot={[0, -0.5, 0]} />

      {/* FYRVÆRKERI på "skjuta" (aldrig våben) */}
      {[0, 1, 2].map((k) => (
        <Burst key={"f1" + k} t={t} t0={EV.skjuta1 - 0.35 + k * 0.18} trail={0.4} origin={[8 + k * 1.4, 6.5 + k * 0.8, 0.5 - k * 0.6]} n={90} speed={5} colors={SW} seed={"fw1" + k} tex={glow} size={0.7} grav={1.2} />
      ))}
      {[0, 1, 2, 3, 4].map((k) => (
        <Burst key={"f2" + k} t={t} t0={EV.skjuta2 - 0.35 + k * 0.14} trail={0.4} origin={[6.5 + k * 1.3, 6.5 + (k % 2) * 1.2, 1.5 - k * 0.7]} n={90} speed={5.5} colors={k % 2 ? GOLD : SW} seed={"fw2" + k} tex={glow} size={0.7} grav={1.2} />
      ))}

      {/* PENGEREGN (skejs) + SEDDELTÅRN (lacag) */}
      <NoteRain t={t} t0={EV.skejs - 0.15} n={70} center={[0, 0.3, 0.6]} spread={6.4} seed="sk" />
      <NoteRain t={t} t0={EV.lacag2 - 0.15} n={40} center={[4.5, 0, 5.2]} spread={5} seed="lc" />
      <CashTower pos={[-4.0, 0, 6.2]} n={clamp((t - EV.lacag1 + 0.1) / 0.9) * 10 + clamp((t - EV.lacag2) / 0.9) * 6} />

      {/* CHAMPAGNE */}
      <Champagne pos={[6.6, 0, -6.2]} tilt={bottleTilt} cork={corkK} corkT={EV.champagne} />
      <Burst t={t} t0={EV.champagne + 0.02} origin={[3.9, 3.9, -6.2]} n={110} speed={6} colors={["#fff8e6", "#ffe7a8", "#ffffff"]} seed="foam" tex={glow} size={0.36} grav={3} dir={[-1.1, 0.9, 0.7]} cone={0.7} dur={1.6} />
      <Burst t={t} t0={EV.champagne + 0.25} origin={[0, 7, 0]} n={170} speed={5.5} colors={GOLD} seed="conf" tex={glow} size={0.3} grav={0.9} dur={3.6} />

      {/* SUGO: guld-lys sweep over blokken */}
      <Glow pos={[2.9, 6.2, 1.0]} s={6} color="#ff6a5a" op={win(t, EV.sugo - 0.05, EV.sugo + 1.0, 0.1, 0.6) * 0.8} tex={glow} />

      {/* HABEZ: bur på hjørnefeltet */}
      <group>
        <Cage pos={[-6.9, 0, -6.6]} lift={cageLift} />
        <Person pos={[-6.9 + prisoner * 1.6, 0, -6.6 + prisoner * 1.2]} rotY={0.9} col="#c46a1a" walk={prisoner * 3} s={3.2} />
      </group>
      <Sign pos={[-6.9, 2.4 + cageLift * 3.5, -5.8]} txt="HABEZ" w={2.0} h={0.6} op={win(t, EV.habez - 0.1, EV.udenfor2 + 0.6, 0.15, 0.4)} col="#ff8a4a" font={110} />
    </>
  );
};

export const _s = smooth;
export const _r = random;
