import React, { useMemo } from "react";
import * as THREE from "three";

/**
 * "Willy" – original 3D-figur med hints fra kunstnerens pressefoto: sort oversized zip-hættetrøje med hætten oppe,
 * vide sorte bukser, sorte sneakers, sølvur på venstre håndled. Tegnet ansigt (ikke et foto).
 * Enheder: meter, fødder i y=0, kigger mod +z.
 */
export type WillyPose = {
  t: number;
  step?: number; // 0..1 højre fod løftes (stomp ned når den går mod 0)
  arms?: "zip" | "down" | "hold" | "point" | "up" | "watch";
  yaw?: number; // hovedet drejer
  nod?: number;
  lean?: number; // læner sig bagud (mod motorcyklen)
  ghost?: number; // 0 = normal, >0 = gennemsigtig ekko-kopi
  tint?: string; // trøjefarve (crew-figurer)
  face?: boolean;
  blink?: number;
  smile?: number;
  anon?: boolean; // anonym crew-figur: ansigt i skygge
  walk?: number; // gangfase (rad); undefined = står stille
};

const sleeveGeo = (L: number, r0: number, r1: number, folds = 0.012) => {
  const pts: THREE.Vector2[] = [];
  const n = 40;
  for (let i = 0; i <= n; i++) {
    const u = i / n;
    const fold = folds * Math.max(0, Math.sin(u * 23)) * (0.5 + 0.5 * Math.sin(u * 7));
    pts.push(new THREE.Vector2(r0 + (r1 - r0) * u + fold, u * L));
  }
  const g = new THREE.LatheGeometry(pts, 28);
  g.computeVertexNormals();
  return g;
};

const torsoGeo = () => {
  const pts: THREE.Vector2[] = [];
  const y0 = 0.84, y1 = 1.5, n = 60;
  for (let i = 0; i <= n; i++) {
    const u = i / n;
    const sil = 0.215 + 0.018 * Math.sin(u * Math.PI) + (u > 0.84 ? -0.7 * (u - 0.84) : 0) - (u < 0.08 ? (0.08 - u) * 0.4 : 0);
    pts.push(new THREE.Vector2(sil, y0 + (y1 - y0) * u));
  }
  pts.push(new THREE.Vector2(0.06, y1 + 0.02));
  const g = new THREE.LatheGeometry(pts, 56);
  g.computeVertexNormals();
  return g;
};

const place = (a: THREE.Vector3, b: THREE.Vector3) => {
  const d = b.clone().sub(a);
  return { pos: a, q: new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize()), len: d.length() };
};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);

export const Willy: React.FC<WillyPose> = ({ t, step = 0, arms = "zip", yaw = 0, nod = 0, lean = 0, ghost = 0, tint, face = true, blink = 0, smile = 0, anon = false, walk }) => {
  const op = ghost > 0 ? 1 - ghost : 1;
  const tr = ghost > 0;
  const mats = useMemo(
    () => ({
      hood: new THREE.MeshPhysicalMaterial({ color: tint ?? "#121318", roughness: 0.92, sheen: 0.8, sheenColor: new THREE.Color("#3a4a6a"), sheenRoughness: 0.5, transparent: tr, opacity: op }),
      rib: new THREE.MeshStandardMaterial({ color: "#0b0c10", roughness: 1, transparent: tr, opacity: op }),
      pants: new THREE.MeshPhysicalMaterial({ color: "#0e0f14", roughness: 0.7, sheen: 0.5, sheenColor: new THREE.Color("#2a3448"), transparent: tr, opacity: op }),
      skin: new THREE.MeshPhysicalMaterial({ color: anon ? "#120c0a" : "#6e4430", roughness: 0.6, sheen: 0.3, sheenColor: new THREE.Color("#d08a60"), clearcoat: 0.08, transparent: tr, opacity: op }),
      skinD: new THREE.MeshStandardMaterial({ color: "#5a3524", roughness: 0.7, transparent: tr, opacity: op }),
      lip: new THREE.MeshPhysicalMaterial({ color: "#4a2a22", roughness: 0.35, clearcoat: 0.4, transparent: tr, opacity: op }),
      hair: new THREE.MeshStandardMaterial({ color: "#0a0806", roughness: 1, transparent: tr, opacity: op }),
      white: new THREE.MeshPhysicalMaterial({ color: "#e8e0d6", roughness: 0.15, clearcoat: 1, transparent: tr, opacity: op }),
      iris: new THREE.MeshPhysicalMaterial({ color: "#1a0e08", roughness: 0.1, clearcoat: 1, transparent: tr, opacity: op }),
      silver: new THREE.MeshStandardMaterial({ color: "#d9dde6", metalness: 1, roughness: 0.16, transparent: tr, opacity: op }),
      watchFace: new THREE.MeshStandardMaterial({ color: "#14243a", metalness: 0.4, roughness: 0.1, emissive: new THREE.Color("#2a4a7a"), emissiveIntensity: 0.4, transparent: tr, opacity: op }),
      shoe: new THREE.MeshPhysicalMaterial({ color: "#101014", roughness: 0.45, clearcoat: 0.5, transparent: tr, opacity: op }),
      sole: new THREE.MeshStandardMaterial({ color: "#d8d4cc", roughness: 0.6, transparent: tr, opacity: op }),
      glint: new THREE.MeshBasicMaterial({ color: "#ffffff", toneMapped: false, transparent: tr, opacity: op }),
    }),
    [tint, tr, op, anon],
  );
  const torso = useMemo(() => torsoGeo(), []);
  const breath = Math.sin(t * 1.6) * 0.005;

  // ben
  const legs = useMemo(() => {
    return [-1, 1].map((s) => {
      const lift = s === 1 ? step : 0;
      const sw = walk === undefined ? 0 : Math.sin(walk + (s > 0 ? Math.PI : 0));
      const wl = walk === undefined ? 0 : Math.max(0, Math.cos(walk + (s > 0 ? Math.PI : 0))) * 0.08;
      const hip = V(0.105 * s, 0.9, 0);
      const knee = V(0.115 * s, 0.5 + lift * 0.22 + wl, 0.02 + lift * 0.26 + sw * 0.16);
      const ankle = V(0.12 * s, 0.09 + lift * 0.24 + wl * 1.2, -0.02 + lift * 0.1 + sw * 0.3);
      const up = place(hip, knee), lo = place(knee, ankle);
      return { s, hip, knee, ankle, up, lo, upG: sleeveGeo(up.len, 0.105, 0.098, 0.006), loG: sleeveGeo(lo.len + 0.04, 0.1, 0.118, 0.016), lift };
    });
  }, [step, walk]);

  // arme
  const armSet = useMemo(() => {
    return [-1, 1].map((s) => {
      const sh = V(0.235 * s, 1.42, 0);
      let el = V(0.27 * s, 1.13, 0.02), ha = V(0.25 * s, 0.86, 0.05);
      if (arms === "zip") { el = V(0.27 * s, 1.14, 0.06); ha = V(0.05 * s, 1.22, 0.2); }
      if (arms === "hold" && s === 1) { el = V(0.27, 1.14, 0.12); ha = V(0.12, 1.28, 0.36); }
      if (arms === "hold" && s === -1) { el = V(-0.27, 1.14, 0.06); ha = V(-0.05, 1.22, 0.2); }
      if (arms === "point" && s === 1) { el = V(0.32, 1.32, 0.18); ha = V(0.3, 1.5, 0.48); }
      if (arms === "up") { el = V(0.36 * s, 1.62, 0.04); ha = V(0.3 * s, 1.9, 0.06); }
      if (arms === "watch" && s === -1) { el = V(-0.26, 1.16, 0.16); ha = V(-0.02, 1.32, 0.3); }
      if (arms === "watch" && s === 1) { el = V(0.27, 1.14, 0.06); ha = V(0.06, 1.2, 0.2); }
      const up = place(sh, el), lo = place(el, ha);
      return { s, sh, el, ha, up, lo, upG: sleeveGeo(up.len, 0.078, 0.07), loG: sleeveGeo(lo.len, 0.07, 0.064) };
    });
  }, [arms]);

  const blinkK = blink;
  return (
    <group position={[0, breath, 0]} rotation={[-lean * 0.12, 0, 0]}>
      {/* ben + sko */}
      {legs.map((l) => (
        <group key={l.s}>
          <mesh geometry={l.upG} position={l.up.pos} quaternion={l.up.q} material={mats.pants} castShadow />
          <mesh position={l.knee} scale={0.1} material={mats.pants}><sphereGeometry args={[1, 20, 12]} /></mesh>
          <mesh geometry={l.loG} position={l.lo.pos} quaternion={l.lo.q} material={mats.pants} castShadow />
          <group position={[l.ankle.x, l.ankle.y - 0.06, l.ankle.z + 0.06]} rotation={[l.lift * 0.5, l.s * 0.08, 0]}>
            <mesh scale={[0.06, 0.05, 0.15]} material={mats.shoe} castShadow><sphereGeometry args={[1, 24, 14]} /></mesh>
            <mesh position={[0, -0.03, 0]} scale={[0.064, 0.022, 0.155]} material={mats.sole}><sphereGeometry args={[1, 24, 10]} /></mesh>
          </group>
        </group>
      ))}
      {/* torso */}
      <mesh geometry={torso} scale={[1, 1, 0.64]} material={mats.hood} castShadow />
      <mesh position={[0, 0.86, 0]} scale={[1, 1, 0.64]} rotation={[Math.PI / 2, 0, 0]} material={mats.rib}><torusGeometry args={[0.2, 0.022, 10, 56]} /></mesh>
      {/* lynlås + lommer */}
      <mesh position={[0, 1.16, 0.142]} rotation={[-0.05, 0, 0]} material={mats.silver}><boxGeometry args={[0.008, 0.6, 0.006]} /></mesh>
      <mesh position={[0, 1.36 - (arms === "zip" ? 0.12 : 0), 0.15]} material={mats.silver}><boxGeometry args={[0.018, 0.034, 0.01]} /></mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[0.11 * s, 0.98, 0.135]} rotation={[0, 0, s * -0.5]} material={mats.rib}><boxGeometry args={[0.008, 0.14, 0.006]} /></mesh>
      ))}
      {/* skuldre */}
      {[-1, 1].map((s) => (
        <mesh key={s} position={[0.2 * s, 1.41, 0]} scale={[0.09, 0.058, 0.085]} material={mats.hood}><sphereGeometry args={[1, 28, 14]} /></mesh>
      ))}
      {/* arme */}
      {armSet.map((a) => (
        <group key={a.s}>
          <mesh geometry={a.upG} position={a.up.pos} quaternion={a.up.q} material={mats.hood} />
          <mesh position={a.el} scale={0.072} material={mats.hood}><sphereGeometry args={[1, 18, 10]} /></mesh>
          <mesh geometry={a.loG} position={a.lo.pos} quaternion={a.lo.q} material={mats.hood} />
          <mesh position={a.ha.clone().lerp(a.el, 0.06)} quaternion={a.lo.q} material={mats.rib}><cylinderGeometry args={[0.058, 0.058, 0.05, 20]} /></mesh>
          {/* hånd */}
          <group position={a.ha} quaternion={a.lo.q}>
            <mesh position={[0, 0.045, 0]} scale={[0.04, 0.05, 0.026]} material={mats.skin}><sphereGeometry args={[1, 18, 12]} /></mesh>
            {[0, 1, 2, 3].map((f) => (
              <mesh key={f} position={[(f - 1.5) * 0.017, 0.098, 0.006]} rotation={[0.5, 0, 0]} material={mats.skin}><capsuleGeometry args={[0.0085, 0.03, 4, 8]} /></mesh>
            ))}
            <mesh position={[a.s * -0.036, 0.055, 0.016]} rotation={[0.4, 0, a.s * 0.6]} material={mats.skin}><capsuleGeometry args={[0.009, 0.028, 4, 8]} /></mesh>
          </group>
          {/* sølvur på venstre håndled */}
          {a.s === -1 && (
            <group position={a.ha.clone().lerp(a.el, 0.1)} quaternion={a.lo.q}>
              <mesh rotation={[Math.PI / 2, 0, 0]} material={mats.silver}><torusGeometry args={[0.046, 0.009, 8, 28]} /></mesh>
              <mesh position={[0, 0, 0.05]} rotation={[Math.PI / 2, 0, 0]} material={mats.silver}><cylinderGeometry args={[0.022, 0.022, 0.012, 24]} /></mesh>
              <mesh position={[0, 0, 0.057]} rotation={[Math.PI / 2, 0, 0]} material={mats.watchFace}><cylinderGeometry args={[0.017, 0.017, 0.004, 24]} /></mesh>
            </group>
          )}
        </group>
      ))}
      {/* hals */}
      <mesh position={[0, 1.53, 0.01]} material={mats.skinD}><cylinderGeometry args={[0.045, 0.052, 0.1, 16]} /></mesh>
      {/* hoved */}
      <group position={[0, 1.66, 0.02]} rotation={[0.05 + nod * 0.2, yaw, 0]}>
        <mesh scale={[0.076, 0.1, 0.088]} material={mats.skin}><sphereGeometry args={[1, 40, 28]} /></mesh>
        {/* kæbe/hage */}
        <mesh position={[0, -0.056, 0.032]} scale={[0.052, 0.042, 0.052]} material={mats.skin}><sphereGeometry args={[1, 24, 16]} /></mesh>
        {/* kort hår under hætten */}
        <mesh position={[0, 0.03, -0.004]} scale={[0.082, 0.08, 0.092]} material={mats.hair}><sphereGeometry args={[1, 32, 20, 0, Math.PI * 2, 0, Math.PI * 0.42]} /></mesh>
        {face && !anon && (
          <group>
            {[-1, 1].map((s) => (
              <group key={s} position={[0.029 * s, 0.012, 0.079]} rotation={[0, 0.22 * s, 0]}>
                <mesh scale={[0.013, 0.0065 * (1 - blinkK), 0.005]} material={mats.white}><sphereGeometry args={[1, 16, 10]} /></mesh>
                {blinkK < 0.7 && <mesh position={[0, -0.0005, 0.004]} scale={[1, 1 - blinkK, 1]} material={mats.iris}><sphereGeometry args={[0.0054, 14, 10]} /></mesh>}
                {blinkK < 0.7 && <mesh position={[0.002, 0.002, 0.0085]} material={mats.glint}><sphereGeometry args={[0.0013, 6, 4]} /></mesh>}
                {/* øvre øjenlåg (tungt, cool blik) */}
                <mesh position={[0, 0.005, 0.002]} rotation={[0, 0, s * -0.12]} scale={[0.015, 0.0045 + blinkK * 0.006, 0.007]} material={mats.skin}><sphereGeometry args={[1, 14, 8]} /></mesh>
                <mesh position={[0, 0.0028 - blinkK * 0.004, 0.0062]} rotation={[0, 0, s * -0.1]} material={mats.hair}><boxGeometry args={[0.027, 0.0018, 0.002]} /></mesh>
                {/* bryn */}
                <mesh position={[0.002 * s, 0.021, 0.004]} rotation={[0, 0, s * -0.1]} material={mats.hair}><boxGeometry args={[0.028, 0.006, 0.006]} /></mesh>
              </group>
            ))}
            {/* næse */}
            <mesh position={[0, -0.008, 0.086]} scale={[0.008, 0.02, 0.009]} rotation={[-0.25, 0, 0]} material={mats.skin}><sphereGeometry args={[1, 16, 12]} /></mesh>
            <mesh position={[0, -0.025, 0.088]} scale={[0.014, 0.008, 0.009]} material={mats.skin}><sphereGeometry args={[1, 16, 10]} /></mesh>
            {[-1, 1].map((s) => (
              <mesh key={s} position={[0.007 * s, -0.029, 0.091]} material={mats.skinD}><sphereGeometry args={[0.0032, 8, 6]} /></mesh>
            ))}
            {/* overskæg (let) */}
            <mesh position={[0, -0.038, 0.087]} rotation={[0.1, 0, 0]} scale={[0.02, 0.003, 0.005]} material={mats.hair}><sphereGeometry args={[1, 14, 8]} /></mesh>
            {/* læber */}
            <mesh position={[0, -0.047 + smile * 0.002, 0.083]} scale={[0.017 + smile * 0.004, 0.0045, 0.007]} material={mats.lip}><sphereGeometry args={[1, 18, 10]} /></mesh>
            <mesh position={[0, -0.0545, 0.081]} scale={[0.015, 0.0052, 0.007]} material={mats.lip}><sphereGeometry args={[1, 18, 10]} /></mesh>
            <mesh position={[0, -0.0508, 0.0885]} material={mats.skinD}><boxGeometry args={[0.024 + smile * 0.008, 0.0012, 0.002]} /></mesh>
            {/* kindben-højlys */}
            {[-1, 1].map((s) => (
              <mesh key={s} position={[0.042 * s, -0.012, 0.062]} scale={[0.016, 0.01, 0.009]} material={mats.skin}><sphereGeometry args={[1, 12, 8]} /></mesh>
            ))}
          </group>
        )}
        {/* hætte: skal + tyk kant rundt om ansigtet */}
        <mesh position={[0, 0.028, -0.012]} scale={[0.122, 0.152, 0.14]} material={mats.hood}>
          <sphereGeometry args={[1, 48, 32, Math.PI * 0.72, Math.PI * 1.56]} />
        </mesh>
        <mesh position={[0, 0.026, -0.02]} scale={[0.125, 0.15, 0.14]} material={mats.hood}>
          <sphereGeometry args={[1, 48, 20, 0, Math.PI * 2, 0, Math.PI * 0.3]} />
        </mesh>
        <mesh position={[0, 0.014, 0.084]} rotation={[0.16, 0, 0]} scale={[0.98, 1.3, 1]} material={mats.hood}><torusGeometry args={[0.094, 0.014, 14, 48]} /></mesh>
        <mesh position={[0, 0.006, 0.076]} rotation={[0.16, 0, 0]} scale={[0.98, 1.3, 1]} material={mats.rib}><torusGeometry args={[0.083, 0.008, 8, 48]} /></mesh>
        {/* snore */}
        {[-1, 1].map((s) => (
          <group key={s}>
            <mesh position={[0.045 * s, -0.215, 0.13]} rotation={[0.12, 0, s * 0.04]} material={mats.rib}><cylinderGeometry args={[0.0035, 0.0035, 0.18, 6]} /></mesh>
            <mesh position={[0.049 * s, -0.31, 0.14]} material={mats.silver}><cylinderGeometry args={[0.0055, 0.0055, 0.024, 8]} /></mesh>
          </group>
        ))}
      </group>
    </group>
  );
};
