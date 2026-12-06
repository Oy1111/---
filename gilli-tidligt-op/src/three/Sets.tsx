import React, { useMemo } from "react";
import * as THREE from "three";
import { random } from "remotion";
import { RoundedBox } from "@react-three/drei";
import { clamp } from "../lib";
import { billTex, clockTex, floorTex, glowTex, maskTex, nightCityTex, plankTex, shoreTex, wallTex, waterNormal } from "./tex";

/* ---------------- små byggeklodser ---------------- */
export const Glow: React.FC<{ pos: [number, number, number] | THREE.Vector3; s: number | [number, number]; tex: THREE.Texture; op: number; rot?: number }> = ({ pos, s, tex, op, rot = 0 }) =>
  op <= 0.001 ? null : (
    <sprite position={pos} scale={typeof s === "number" ? [s, s, 1] : [s[0], s[1], 1]}>
      <spriteMaterial map={tex} transparent opacity={op} depthWrite={false} blending={THREE.AdditiveBlending} toneMapped={false} rotation={rot} fog={false} />
    </sprite>
  );

export const Panel: React.FC<{ pos: [number, number, number]; w: number; h: number; tex: THREE.Texture; op?: number; rot?: [number, number, number]; emissive?: boolean }> = ({ pos, w, h, tex, op = 1, rot = [0, 0, 0], emissive = true }) => (
  <mesh position={pos} rotation={rot}>
    <planeGeometry args={[w, h]} />
    {emissive ? <meshBasicMaterial map={tex} transparent opacity={op} toneMapped={false} side={THREE.DoubleSide} depthWrite={false} /> : <meshStandardMaterial map={tex} transparent opacity={op} side={THREE.DoubleSide} roughness={0.6} />}
  </mesh>
);

/** spotlys hvis mål faktisk er med i scenen (ellers peger det mod origo) */
export const Spot: React.FC<{ position: [number, number, number]; target: [number, number, number]; angle?: number; penumbra?: number; intensity?: number; distance?: number; decay?: number; color?: string }> = ({ position, target, angle = 0.6, penumbra = 0.7, intensity = 1, distance = 10, decay = 2, color = "#ffffff" }) => {
  const sl = useMemo(() => new THREE.SpotLight(), []);
  sl.position.set(...position);
  sl.target.position.set(...target);
  sl.angle = angle; sl.penumbra = penumbra; sl.intensity = intensity; sl.distance = distance; sl.decay = decay; sl.color.set(color);
  return (
    <>
      <primitive object={sl} />
      <primitive object={sl.target} />
    </>
  );
};

/* ---------------- himmel (gradient-kuppel med sol-glød) ---------------- */
export const Sky: React.FC<{ top: string; hor: string; sunDir: THREE.Vector3; sunCol: string; sunAmt: number }> = ({ top, hor, sunDir, sunCol, sunAmt }) => {
  const mat = useMemo(
    () =>
      new THREE.ShaderMaterial({
        side: THREE.BackSide,
        depthWrite: false,
        fog: false,
        uniforms: { top: { value: new THREE.Color() }, hor: { value: new THREE.Color() }, sunDir: { value: new THREE.Vector3() }, sunCol: { value: new THREE.Color() }, sunAmt: { value: 0 } },
        vertexShader: "varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }",
        fragmentShader: `uniform vec3 top; uniform vec3 hor; uniform vec3 sunDir; uniform vec3 sunCol; uniform float sunAmt; varying vec3 vP;
        void main(){ float h = clamp(vP.y, -0.2, 1.0); vec3 c = mix(hor, top, pow(max(h,0.0), 0.55));
          float d = max(dot(normalize(vP), normalize(sunDir)), 0.0);
          c += sunCol * sunAmt * (pow(d, 6.0) * 0.6 + pow(d, 60.0) * 0.8) * (1.0 - smoothstep(0.0, 0.5, h) * 0.5);
          c *= mix(0.35, 1.0, smoothstep(-0.15, 0.02, vP.y));
          gl_FragColor = vec4(c, 1.0); }`,
      }),
    [],
  );
  mat.uniforms.top.value.set(top);
  mat.uniforms.hor.value.set(hor);
  mat.uniforms.sunDir.value.copy(sunDir);
  mat.uniforms.sunCol.value.set(sunCol);
  mat.uniforms.sunAmt.value = sunAmt;
  return (
    <mesh material={mat} renderOrder={-10}>
      <sphereGeometry args={[400, 48, 24]} />
    </mesh>
  );
};

/* ---------------- sedler der blæser og brænder ---------------- */
export const Bills: React.FC<{ t: number; t0: number; burn?: number; n?: number; center?: [number, number, number]; spread?: number; fallTo?: number }> = ({ t, t0, burn = 99, n = 34, center = [0, 0, 0], spread = 2, fallTo = 0 }) => {
  const tex = billTex();
  return (
    <group position={center}>
      {Array.from({ length: n }).map((_, i) => {
        const k = t - t0 - random(`bd${i}`) * 0.5;
        if (k < 0) return null;
        const a = random(`ba${i}`) * Math.PI * 2 + k * (1.6 + random(`bw${i}`));
        const r = 0.5 + random(`br${i}`) * spread * 0.5;
        const y = Math.max(fallTo, 2.6 + random(`by${i}`) * 0.8 - k * (0.7 + random(`bs${i}`) * 0.5));
        const b = clamp((t - burn - random(`bb${i}`) * 0.45) / 0.7);
        if (b >= 1) return null;
        return (
          <group key={i} position={[Math.cos(a) * r, y, Math.sin(a) * r]} rotation={[k * 3 * (random(`r1${i}`) - 0.5) + 1, k * 2 + i, k * 2.4 * (random(`r2${i}`) - 0.5)]}>
            <mesh scale={1 - b * 0.5}>
              <planeGeometry args={[0.2, 0.1]} />
              <meshStandardMaterial map={tex} side={THREE.DoubleSide} color={b > 0 ? new THREE.Color().setHSL(0.07, 0.7, 0.5 - b * 0.45) : "#ffffff"} emissive={b > 0 ? "#ff6a10" : "#000000"} emissiveIntensity={b > 0 ? (1 - b) * 3 : 0} transparent opacity={1 - b} />
            </mesh>
          </group>
        );
      })}
    </group>
  );
};

/* ---------------- falske mennesker: hættefigur med smile-maske, kan blive glas og splintres ---------------- */
export const MaskMan: React.FC<{ t: number; pos: [number, number, number]; face: number; appear: number; glass: number; shatter: number; seed: number }> = ({ t, pos, face, appear, glass, shatter, seed }) => {
  const mask = maskTex();
  const solid = useMemo(() => new THREE.MeshStandardMaterial({ color: "#0c0d12", roughness: 0.85, transparent: true }), []);
  const glassM = useMemo(() => new THREE.MeshPhysicalMaterial({ color: "#bfe6ff", roughness: 0.05, metalness: 0.1, transparent: true, opacity: 0.25, clearcoat: 1, emissive: new THREE.Color("#6ab8ff"), emissiveIntensity: 0.25, depthWrite: false }), []);
  if (appear <= 0.001) return null;
  if (shatter > 0) {
    // splinter
    return (
      <group position={pos}>
        {Array.from({ length: 46 }).map((_, i) => {
          const s = shatter;
          const dir = new THREE.Vector3(random(`sx${seed}${i}`) - 0.5, random(`sy${seed}${i}`) * 0.8, random(`sz${seed}${i}`) - 0.5).normalize();
          const p0 = new THREE.Vector3((random(`px${seed}${i}`) - 0.5) * 0.5, 0.3 + random(`py${seed}${i}`) * 1.5, (random(`pz${seed}${i}`) - 0.5) * 0.3);
          const p = p0.add(dir.multiplyScalar(s * 2.4));
          p.y -= s * s * 4.5;
          if (p.y < -2) return null;
          return (
            <mesh key={i} position={p} rotation={[s * 9 * random(`ra${seed}${i}`), s * 7, s * 11 * random(`rb${seed}${i}`)]} material={glassM}>
              <tetrahedronGeometry args={[0.05 + random(`ss${seed}${i}`) * 0.07, 0]} />
            </mesh>
          );
        })}
      </group>
    );
  }
  const m = glass > 0.5 ? glassM : solid;
  solid.opacity = appear;
  const sway = Math.sin(t * 1.3 + seed) * 0.03;
  return (
    <group position={[pos[0], pos[1] - (1 - appear) * 0.4, pos[2]]} rotation={[0, face + sway, 0]}>
      <mesh position={[0, 1.05, 0]} scale={[1, 1, 0.65]} material={m}><capsuleGeometry args={[0.23, 0.9, 8, 20]} /></mesh>
      <mesh position={[0, 1.67, 0.01]} scale={[0.13, 0.15, 0.14]} material={m}><sphereGeometry args={[1, 24, 16]} /></mesh>
      {/* maske */}
      <mesh position={[0, 1.66, 0.12]} rotation={[0.05, 0, 0]}>
        <planeGeometry args={[0.17, 0.2]} />
        <meshBasicMaterial map={mask} transparent opacity={appear * (1 - glass * 0.7)} toneMapped={false} depthWrite={false} />
      </mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[0.25 * s, 1.15, 0.02]} rotation={[0, 0, 0.12 * s]} scale={[1, 1, 0.8]} material={m}><capsuleGeometry args={[0.07, 0.55, 6, 12]} /></mesh>
      ))}
    </group>
  );
};

/* ---------------- soveværelset ---------------- */
export const ROOM = { w: 5, d: 5, h: 2.8 };
export const Bedroom: React.FC<{ t: number; clock: string; alarm: number; lamp: number; blinds: number; night: number; dawn: number; sweep: number }> = ({ t, clock, alarm, lamp, blinds, night, dawn, sweep }) => {
  const tx = useMemo(() => ({ wall: wallTex(), floor: floorTex(), city: nightCityTex(), warm: glowTex("#ffb56a"), blue: glowTex("#8ab4ff") }), []);
  const mats = useMemo(
    () => ({
      wall: new THREE.MeshStandardMaterial({ map: tx.wall, roughness: 0.95, side: THREE.BackSide }),
      floor: new THREE.MeshStandardMaterial({ map: tx.floor, roughness: 0.55 }),
      wood: new THREE.MeshStandardMaterial({ color: "#3a2618", roughness: 0.6 }),
      sheet: new THREE.MeshPhysicalMaterial({ color: "#d8d4cc", roughness: 0.9, sheen: 1, sheenColor: new THREE.Color("#ffffff") }),
      duvet: new THREE.MeshPhysicalMaterial({ color: "#2a3140", roughness: 0.95, sheen: 1, sheenColor: new THREE.Color("#8a9ab8") }),
      frame: new THREE.MeshStandardMaterial({ color: "#e8e4dc", roughness: 0.5 }),
      slat: new THREE.MeshStandardMaterial({ color: "#d8d2c6", roughness: 0.6 }),
      metal: new THREE.MeshStandardMaterial({ color: "#1a1a1e", metalness: 0.7, roughness: 0.35 }),
    }),
    [tx],
  );
  const W = ROOM.w / 2, D = ROOM.d / 2, H = ROOM.h;
  const shake = alarm > 0 ? Math.sin(t * 90) * 0.006 * alarm : 0;
  return (
    <group>
      {/* rum (indvendige vægge) */}
      <mesh position={[0, H / 2, 0]} material={mats.wall}><boxGeometry args={[ROOM.w, H, ROOM.d]} /></mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.002, 0]} material={mats.floor}><planeGeometry args={[ROOM.w, ROOM.d]} /></mesh>
      {/* vindue mod gaden (x = -W) – kameraet kommer ind her */}
      <group position={[-W + 0.01, 1.5, 0.6]} rotation={[0, Math.PI / 2, 0]}>
        <mesh position={[0, 0, -0.005]}><planeGeometry args={[1.3, 1.6]} /><meshBasicMaterial map={tx.city} toneMapped={false} /></mesh>
        {[[0, 0.82, 1.42, 0.08], [0, -0.82, 1.42, 0.08], [-0.68, 0, 0.08, 1.7], [0.68, 0, 0.08, 1.7], [0, 0, 0.05, 1.6], [0, 0.1, 1.3, 0.05]].map(([x, y, w, h], i) => (
          <mesh key={i} position={[x, y, 0.02]} material={mats.frame}><boxGeometry args={[w, h, 0.06]} /></mesh>
        ))}
      </group>
      {/* vindue mod havet (z = -D) med persienner */}
      <group position={[0.2, 1.5, -D + 0.01]}>
        <mesh position={[0, 0, -0.02]}>
          <planeGeometry args={[1.6, 1.7]} />
          <meshBasicMaterial color={new THREE.Color("#0a1030").lerp(new THREE.Color("#ffe8c8"), dawn)} toneMapped={false} />
        </mesh>
        {Array.from({ length: 22 }).map((_, i) => (
          <mesh key={i} position={[0, 0.82 - i * 0.078 + blinds * (0.78 - i * 0.0) * 0, 0.06]} rotation={[-(Math.PI / 2) * (0.1 + 0.85 * blinds) + 0.15, 0, 0]} material={mats.slat}>
            <boxGeometry args={[1.6, 0.07, 0.006]} />
          </mesh>
        ))}
        {[[0, 0.9, 1.75, 0.1], [0, -0.9, 1.75, 0.1], [-0.84, 0, 0.1, 1.85], [0.84, 0, 0.1, 1.85]].map(([x, y, w, h], i) => (
          <mesh key={i} position={[x, y, 0.03]} material={mats.frame}><boxGeometry args={[w, h, 0.08]} /></mesh>
        ))}
        {/* lys ind gennem persiennerne */}
        <Spot position={[0, 0.4, 0.3]} target={[0.6, -1.5, 3]} angle={0.9} penumbra={0.5} intensity={(4 + blinds * 60) * (0.15 + dawn)} distance={9} decay={1.4} color={dawn > 0.5 ? "#ffd8a8" : "#9ab8ff"} />
      </group>
      {/* seng: hovedgærde mod x = +W */}
      <group position={[1.2, 0, 0]}>
        <mesh position={[1.22, 0.75, 0]} material={mats.wood}><boxGeometry args={[0.08, 1.1, 1.75]} /></mesh>
        <mesh position={[0, 0.2, 0]} material={mats.wood}><boxGeometry args={[2.4, 0.3, 1.7]} /></mesh>
        <RoundedBox args={[2.3, 0.24, 1.6]} radius={0.08} position={[0, 0.45, 0]} material={mats.sheet} />
        <RoundedBox args={[0.5, 0.17, 0.85]} radius={0.08} smoothness={4} position={[0.9, 0.66, 0.05]} rotation={[0, 0, 0.12]} material={mats.sheet} />
        <RoundedBox args={[1.72, 0.3, 1.68]} radius={0.12} smoothness={4} position={[-0.32, 0.82, 0]} material={mats.duvet} />
      </group>
      {/* natbord + flip-ur + lampe */}
      <group position={[2.05, 0, -1.35]}>
        <mesh position={[0, 0.27, 0]} material={mats.wood}><boxGeometry args={[0.55, 0.54, 0.45]} /></mesh>
        <group position={[0 + shake, 0.62, 0.05]} rotation={[0, -1.25, 0]}>
          <RoundedBox args={[0.3, 0.14, 0.11]} radius={0.02} material={mats.metal} />
          <mesh position={[0, 0, 0.056]}><planeGeometry args={[0.27, 0.105]} /><meshBasicMaterial map={clockTex(clock, alarm > 0.3)} toneMapped={false} /></mesh>
          <pointLight position={[0, 0, 0.15]} intensity={0.25 + alarm * 1.2} distance={1.6} color={alarm > 0.3 ? "#ff5a4a" : "#ffe6c8"} />
        </group>
        <mesh position={[0.05, 0.56, -0.12]} material={mats.metal}><cylinderGeometry args={[0.012, 0.06, 0.04, 16]} /></mesh>
        <mesh position={[0.05, 0.75, -0.12]} material={mats.metal}><cylinderGeometry args={[0.008, 0.008, 0.38, 8]} /></mesh>
        <mesh position={[0.05, 0.98, -0.12]}><cylinderGeometry args={[0.08, 0.13, 0.17, 24, 1, true]} /><meshStandardMaterial color="#e8dcc0" emissive="#ffb35a" emissiveIntensity={lamp * 1.4} side={THREE.DoubleSide} /></mesh>
        <pointLight position={[0.05, 0.95, -0.1]} intensity={lamp * 3.5} distance={5} decay={1.6} color="#ffb870" />
      </group>
      {/* tid-forløb: måneskin der fejer hen over rummet */}
      <directionalLight position={[Math.cos(sweep) * 3 - 2, 3, Math.sin(sweep) * 2]} intensity={night * 0.9} color="#7a9aff" />
      <pointLight position={[-W + 0.4, 1.6, 0.6]} intensity={0.8 * (1 - dawn)} distance={4} color="#6a8aff" />
    </group>
  );
};

/* ---------------- havnen: mole, vand, kyst ---------------- */
export const PIER_END = -16;
export const Harbor: React.FC<{ t: number; lamps: number; env: THREE.Texture; waterCol: string; shoreLit: number }> = ({ t, lamps, waterCol, shoreLit }) => {
  const tx = useMemo(() => ({ plank: plankTex(), shore: shoreTex(), wn: waterNormal(), lamp: glowTex("#ffc27a") }), []);
  const mats = useMemo(
    () => ({
      water: new THREE.MeshPhysicalMaterial({ color: "#0a1424", roughness: 0.06, metalness: 0.55, normalMap: tx.wn, normalScale: new THREE.Vector2(0.35, 0.35), clearcoat: 1, clearcoatRoughness: 0.05 }),
      plank: new THREE.MeshStandardMaterial({ map: tx.plank, roughness: 0.75 }),
      post: new THREE.MeshStandardMaterial({ color: "#2a1e16", roughness: 0.9 }),
      iron: new THREE.MeshStandardMaterial({ color: "#1a1c20", metalness: 0.6, roughness: 0.4 }),
      shore: new THREE.MeshBasicMaterial({ map: tx.shore, transparent: true, toneMapped: false, fog: false }),
    }),
    [tx],
  );
  mats.water.color.set(waterCol);
  tx.wn.offset.set(t * 0.012, t * 0.02);
  mats.shore.opacity = 1;
  mats.shore.color.setScalar(0.25 + 0.75 * shoreLit);
  const L = 60;
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -50]} material={mats.water}><planeGeometry args={[700, 700]} /></mesh>
      {/* mole */}
      <mesh position={[0, 0.55, PIER_END + L / 2]} material={mats.plank}>
        <boxGeometry args={[3, 0.18, L]} />
      </mesh>
      {Array.from({ length: 31 }).map((_, i) => [-1.4, 1.4].map((x) => (
        <mesh key={`${i}${x}`} position={[x, 0.1, PIER_END + i * 2]} material={mats.post}><cylinderGeometry args={[0.13, 0.15, 1.2, 12]} /></mesh>
      )))}
      {/* rækværk med lav kant */}
      {[-1.45, 1.45].map((x) => (
        <mesh key={x} position={[x, 0.7, PIER_END + L / 2]} material={mats.post}><boxGeometry args={[0.1, 0.12, L]} /></mesh>
      ))}
      {/* pullerter */}
      {Array.from({ length: 8 }).map((_, i) => [-1.25, 1.25].map((x) => (
        <group key={`${i}${x}`} position={[x, 0.64, PIER_END + 1.5 + i * 7]}>
          <mesh material={mats.iron}><cylinderGeometry args={[0.09, 0.11, 0.28, 16]} /></mesh>
          <mesh position={[0, 0.15, 0]} material={mats.iron}><sphereGeometry args={[0.11, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2]} /></mesh>
        </group>
      )))}
      {/* lygtepæle langs molen */}
      {Array.from({ length: 6 }).map((_, i) => {
        const z = PIER_END + 4 + i * 9;
        return (
          <group key={i} position={[-1.35, 0.64, z]}>
            <mesh position={[0, 1.7, 0]} material={mats.iron}><cylinderGeometry args={[0.035, 0.05, 3.4, 10]} /></mesh>
            <mesh position={[0, 3.45, 0]}><sphereGeometry args={[0.13, 16, 12]} /><meshBasicMaterial color={lamps > 0.05 ? "#ffd8a0" : "#3a342c"} toneMapped={false} /></mesh>
            <Glow pos={[0, 3.45, 0]} s={1.4} tex={tx.lamp} op={lamps * 0.8} />
            {i < 3 && <pointLight position={[0.3, 3.3, 0]} intensity={6 * lamps} distance={9} decay={1.6} color="#ffbe7a" />}
          </group>
        );
      })}
      {/* platform for enden */}
      <mesh position={[0, 0.55, PIER_END - 1.5]} material={mats.plank}><boxGeometry args={[5, 0.18, 3]} /></mesh>
      {Array.from({ length: 4 }).map((_, i) => (
        <mesh key={i} position={[-2.2 + i * 1.47, 0.1, PIER_END - 2.8]} material={mats.post}><cylinderGeometry args={[0.13, 0.15, 1.2, 12]} /></mesh>
      ))}
      {/* kysten bag (by i silhuet) */}
      <mesh position={[0, 14, 160]} rotation={[0, Math.PI, 0]} material={mats.shore}><planeGeometry args={[420, 52]} /></mesh>
      <mesh position={[-160, 10, 0]} rotation={[0, Math.PI / 2, 0]} material={mats.shore}><planeGeometry args={[420, 40]} /></mesh>
      <mesh position={[160, 10, 40]} rotation={[0, -Math.PI / 2, 0]} material={mats.shore}><planeGeometry args={[420, 40]} /></mesh>
    </group>
  );
};

/* ---------------- måger der letter ---------------- */
export const Birds: React.FC<{ t: number; t0: number; center: [number, number, number]; n?: number; col?: string }> = ({ t, t0, center, n = 14, col = "#0a0a10" }) => {
  const k = t - t0;
  if (k < 0 || k > 4) return null;
  return (
    <group position={center}>
      {Array.from({ length: n }).map((_, i) => {
        const d = k - random(`bdl${i}`) * 0.4;
        if (d < 0) return null;
        const x = (random(`bx${i}`) - 0.5) * 6 + d * (2 + random(`bv${i}`) * 3) * (random(`bdir${i}`) < 0.5 ? -1 : 1);
        const y = random(`by${i}`) * 3 + d * (1.5 + random(`bu${i}`) * 2);
        const z = (random(`bz${i}`) - 0.5) * 6;
        const flap = Math.sin(t * 18 + i * 2) * 0.7;
        const s = 0.35 + random(`bs${i}`) * 0.25;
        return (
          <group key={i} position={[x, y, z]} scale={s}>
            {[-1, 1].map((sd) => (
              <mesh key={sd} position={[0.28 * sd, 0, 0]} rotation={[0, 0, sd * flap]}>
                <planeGeometry args={[0.55, 0.14]} />
                <meshBasicMaterial color={col} side={THREE.DoubleSide} fog={false} />
              </mesh>
            ))}
            <mesh scale={[0.06, 0.06, 0.2]}><sphereGeometry args={[1, 8, 6]} /><meshBasicMaterial color={col} fog={false} /></mesh>
          </group>
        );
      })}
    </group>
  );
};
