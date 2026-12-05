import React, { useMemo } from "react";
import * as THREE from "three";

/**
 * Original helfigur til "Afdeling A" (ikke kunstnerens ansigt):
 * sort/hvid træningsjakke med striber, sort kasket, sort halstørklæde (neck-gaiter) op over næsen,
 * kæde, cargo-bukser og hvide sneakers. Enheder: meter, fødder ved y=0, front mod +z.
 */
export type Look = {
  jacket: string;
  stripe?: string;
  pants?: string;
  skin?: string;
  cap?: boolean;
  hood?: boolean;
  gaiter?: boolean;
  chain?: boolean;
  shoes?: string;
  rim?: string;
  hair?: "long" | "short" | "none";
  quilt?: boolean;
};

const torsoGeo = (quilt: boolean) => {
  const pts: THREE.Vector2[] = [];
  const y0 = 0.86, y1 = 1.5, n = 80;
  for (let i = 0; i <= n; i++) {
    const u = i / n;
    const y = y0 + (y1 - y0) * u;
    const sil = 0.19 + 0.03 * Math.sin(u * Math.PI * 0.9) + (u > 0.86 ? -0.55 * (u - 0.86) : 0);
    const k = ((y - y0) / 0.08) % 1;
    pts.push(new THREE.Vector2(Math.max(0.06, sil + (quilt ? 0.014 * Math.sin(k * Math.PI) : 0)), y));
  }
  pts.push(new THREE.Vector2(0.06, y1 + 0.02));
  const g = new THREE.LatheGeometry(pts, 48);
  g.computeVertexNormals();
  return g;
};

const limbGeo = (L: number, r0: number, r1: number) => {
  const g = new THREE.CylinderGeometry(r1, r0, L, 20, 1);
  g.translate(0, L / 2, 0);
  return g;
};

const place = (a: THREE.Vector3, b: THREE.Vector3) => {
  const d = b.clone().sub(a);
  return { pos: a, q: new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize()), len: d.length() };
};

export type Pose = {
  /** 0..1 gang-cyklus fase (brug t*hastighed); walk=0 står stille */
  walk?: number;
  phase?: number;
  /** højre arm: 0 hænger, 1 frem (dap/håndtryk), 2 op (vinker), 3 hånd på hjerte, 4 telefon ved øret */
  rArm?: number;
  lArm?: number;
  nod?: number;
  turn?: number;
  sit?: number;
};

const armTarget = (mode: number, s: number, ph: number) => {
  // returner albue + hånd for en arm-tilstand (s = side ±1)
  const m = Math.round(mode);
  if (m === 1) return { el: new THREE.Vector3(0.28 * s, 1.18, 0.16), ha: new THREE.Vector3(0.14 * s, 1.2, 0.42) };
  if (m === 2) return { el: new THREE.Vector3(0.4 * s, 1.55, 0.05), ha: new THREE.Vector3(0.42 * s, 1.9, 0.1) };
  if (m === 3) return { el: new THREE.Vector3(0.27 * s, 1.15, 0.12), ha: new THREE.Vector3(-0.05 * s, 1.3, 0.2) };
  if (m === 4) return { el: new THREE.Vector3(0.3 * s, 1.35, 0.12), ha: new THREE.Vector3(0.12 * s, 1.62, 0.06) };
  const sw = Math.sin(ph) * 0.25 * s;
  return { el: new THREE.Vector3(0.25 * s, 1.12, sw * 0.4), ha: new THREE.Vector3(0.25 * s, 0.86, sw) };
};

export const Person: React.FC<{ t: number; look: Look; pose?: Pose; scale?: number; opacity?: number; phone?: THREE.Texture | null }> = ({ t, look, pose = {}, opacity = 1, phone = null }) => {
  const mats = useMemo(() => {
    const tr = opacity < 1;
    return {
      jacket: new THREE.MeshPhysicalMaterial({ color: look.jacket, roughness: 0.48, clearcoat: 0.3, clearcoatRoughness: 0.4, sheen: 0.4, sheenColor: new THREE.Color("#8a90a0"), transparent: tr, opacity }),
      stripe: new THREE.MeshStandardMaterial({ color: look.stripe ?? "#e8e6e0", roughness: 0.5, transparent: tr, opacity }),
      pants: new THREE.MeshStandardMaterial({ color: look.pants ?? "#16171c", roughness: 0.85, transparent: tr, opacity }),
      skin: new THREE.MeshStandardMaterial({ color: look.skin ?? "#7a4e34", roughness: 0.55, transparent: tr, opacity }),
      knit: new THREE.MeshStandardMaterial({ color: "#0d0d10", roughness: 0.95, transparent: tr, opacity }),
      cap: new THREE.MeshStandardMaterial({ color: "#0c0c0f", roughness: 0.7, transparent: tr, opacity }),
      gold: new THREE.MeshStandardMaterial({ color: "#e2b04a", metalness: 1, roughness: 0.22 }),
      shoe: new THREE.MeshStandardMaterial({ color: look.shoes ?? "#eceae4", roughness: 0.45, transparent: tr, opacity }),
      sole: new THREE.MeshStandardMaterial({ color: "#d8d4ca", roughness: 0.6 }),
      eye: new THREE.MeshStandardMaterial({ color: "#f2efe8", roughness: 0.2 }),
      iris: new THREE.MeshStandardMaterial({ color: "#120a06", roughness: 0.1, metalness: 0.2 }),
      hair: new THREE.MeshStandardMaterial({ color: "#120c08", roughness: 0.6 }),
    };
  }, [look.jacket, look.stripe, look.pants, look.skin, look.shoes, opacity]);
  const torso = useMemo(() => torsoGeo(!!look.quilt), [look.quilt]);
  const walk = pose.walk ?? 0;
  const ph = (pose.phase ?? t * 6) * (walk > 0 ? 1 : 0);
  const arms = [-1, 1].map((s) => {
    const mode = s > 0 ? (pose.rArm ?? 0) : (pose.lArm ?? 0);
    const sh = new THREE.Vector3(0.225 * s, 1.41, 0);
    const { el, ha } = armTarget(mode, s, ph * walk + (s > 0 ? Math.PI : 0));
    const up = place(sh, el), lo = place(el, ha);
    return { s, sh, el, ha, up, lo };
  });
  const legs = [-1, 1].map((s) => {
    const sw = walk * Math.sin(ph + (s > 0 ? 0 : Math.PI)) * 0.32;
    const hip = new THREE.Vector3(0.1 * s, 0.86, 0);
    const kneeLift = walk * Math.max(0, Math.sin(ph + (s > 0 ? 0 : Math.PI) + 1.2)) * 0.12;
    const knee = new THREE.Vector3(0.105 * s, 0.47 + kneeLift, sw * 0.6 + kneeLift * 0.6);
    const foot = new THREE.Vector3(0.11 * s, 0.07 + kneeLift * 0.6, sw);
    return { s, hip, knee, foot, a: place(hip, knee), b: place(knee, foot) };
  });
  const breath = Math.sin(t * 1.6) * 0.005;
  const nod = pose.nod ?? 0;
  return (
    <group position={[0, breath, 0]} rotation={[0, (pose.turn ?? 0) + Math.sin(t * 0.45) * 0.03, 0]}>
      {/* ben */}
      {legs.map((l) => (
        <group key={l.s}>
          <mesh geometry={limbGeo(l.a.len, 0.085, 0.07)} position={l.a.pos} quaternion={l.a.q} material={mats.pants} />
          <mesh position={l.knee} scale={0.072} material={mats.pants}><sphereGeometry args={[1, 14, 10]} /></mesh>
          <mesh geometry={limbGeo(l.b.len, 0.07, 0.062)} position={l.b.pos} quaternion={l.b.q} material={mats.pants} />
          {/* sneaker */}
          <group position={[l.foot.x, l.foot.y - 0.03, l.foot.z + 0.05]}>
            <mesh scale={[0.06, 0.045, 0.14]} material={mats.shoe}><sphereGeometry args={[1, 18, 12]} /></mesh>
            <mesh position={[0, -0.03, 0]} scale={[0.062, 0.016, 0.142]} material={mats.sole}><sphereGeometry args={[1, 18, 8]} /></mesh>
          </group>
        </group>
      ))}
      <mesh position={[0, 0.88, 0]} scale={[1, 1, 0.72]} material={mats.pants}><cylinderGeometry args={[0.18, 0.19, 0.16, 28]} /></mesh>
      {/* torso */}
      <mesh geometry={torso} scale={[1, 1, 0.66]} material={mats.jacket} />
      {/* striber på jakken (skuldre ned langs siderne) */}
      {[-1, 1].map((s) => (
        <mesh key={s} position={[0.196 * s, 1.16, 0]} scale={[1, 1, 0.66]} material={mats.stripe}>
          <boxGeometry args={[0.012, 0.6, 0.06]} />
        </mesh>
      ))}
      <mesh position={[0, 1.17, 0.13]} material={mats.stripe}><boxGeometry args={[0.008, 0.6, 0.006]} /></mesh>
      <mesh position={[0, 1.53, 0]} scale={[1, 1, 0.8]} material={mats.jacket}><cylinderGeometry args={[0.1, 0.125, 0.1, 32, 1, true]} /></mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[0.19 * s, 1.41, 0]} scale={[0.085, 0.066, 0.085]} material={mats.jacket}><sphereGeometry args={[1, 20, 12]} /></mesh>
      ))}
      {/* arme */}
      {arms.map((a) => (
        <group key={a.s}>
          <mesh geometry={limbGeo(a.up.len, 0.062, 0.056)} position={a.up.pos} quaternion={a.up.q} material={mats.jacket} />
          <mesh geometry={limbGeo(a.up.len * 0.98, 0.0635, 0.0575)} position={a.up.pos} quaternion={a.up.q} scale={[0.25, 1, 1.02]} material={mats.stripe} />
          <mesh position={a.el} scale={0.058} material={mats.jacket}><sphereGeometry args={[1, 14, 10]} /></mesh>
          <mesh geometry={limbGeo(a.lo.len, 0.055, 0.046)} position={a.lo.pos} quaternion={a.lo.q} material={mats.jacket} />
          <mesh position={a.ha} scale={[0.04, 0.05, 0.045]} material={mats.skin}><sphereGeometry args={[1, 14, 10]} /></mesh>
        </group>
      ))}
      {phone && (
        <group position={[arms[1].ha.x - 0.03, arms[1].ha.y + 0.02, arms[1].ha.z + 0.03]} rotation={[0, -0.5, 0.15]}>
          <mesh><boxGeometry args={[0.072, 0.15, 0.01]} /><meshPhysicalMaterial color="#121216" metalness={0.7} roughness={0.2} clearcoat={1} /></mesh>
          <mesh position={[0, 0, 0.0055]}><planeGeometry args={[0.066, 0.142]} /><meshBasicMaterial map={phone} toneMapped={false} /></mesh>
        </group>
      )}
      {/* hals + hoved */}
      <group position={[0, 1.66, 0.01]} rotation={[0.05 + nod * 0.2, 0, 0]}>
        <mesh position={[0, -0.1, 0]} material={look.gaiter ? mats.knit : mats.skin}><cylinderGeometry args={[0.055, 0.06, 0.1, 16]} /></mesh>
        <mesh scale={[0.082, 0.105, 0.095]} material={mats.skin}><sphereGeometry args={[1, 32, 22]} /></mesh>
        {/* øjne */}
        {[-1, 1].map((s) => (
          <group key={s} position={[0.03 * s, 0.018, 0.08]}>
            <mesh scale={[0.012, 0.007, 0.006]} material={mats.eye}><sphereGeometry args={[1, 12, 8]} /></mesh>
            <mesh position={[0, 0, 0.004]} scale={0.0055} material={mats.iris}><sphereGeometry args={[1, 10, 8]} /></mesh>
            <mesh position={[0, 0.013, 0.0]} rotation={[0, 0, -0.12 * s]} scale={[0.017, 0.004, 0.006]} material={mats.hair}><sphereGeometry args={[1, 10, 6]} /></mesh>
          </group>
        ))}
        {/* næse + mund (skjult af tørklæde hvis gaiter) */}
        <mesh position={[0, -0.01, 0.092]} scale={[0.014, 0.024, 0.018]} material={mats.skin}><sphereGeometry args={[1, 12, 8]} /></mesh>
        {[-1, 1].map((s) => (
          <mesh key={s} position={[0.083 * s, 0.0, 0]} scale={[0.012, 0.022, 0.016]} material={mats.skin}><sphereGeometry args={[1, 10, 8]} /></mesh>
        ))}
        {look.gaiter ? (
          <mesh position={[0, -0.045, 0.012]} scale={[0.09, 0.07, 0.096]} material={mats.knit}><sphereGeometry args={[1, 28, 16, 0, Math.PI * 2, Math.PI * 0.42, Math.PI * 0.58]} /></mesh>
        ) : (
          <mesh position={[0, -0.05, 0.08]} scale={[0.022, 0.006, 0.006]} material={mats.hair}><sphereGeometry args={[1, 10, 6]} /></mesh>
        )}
        {look.hair === "long" && (
          <group>
            <mesh position={[0, 0.02, -0.02]} scale={[0.092, 0.11, 0.1]} material={mats.hair}><sphereGeometry args={[1, 24, 16, 0, Math.PI * 2, 0, Math.PI * 0.55]} /></mesh>
            <mesh position={[0, -0.12, -0.05]} scale={[0.085, 0.2, 0.06]} material={mats.hair}><sphereGeometry args={[1, 18, 12]} /></mesh>
          </group>
        )}
        {look.hair === "short" && !look.cap && (
          <mesh position={[0, 0.03, -0.01]} scale={[0.086, 0.09, 0.098]} material={mats.hair}><sphereGeometry args={[1, 24, 16, 0, Math.PI * 2, 0, Math.PI * 0.45]} /></mesh>
        )}
        {look.cap && (
          <group position={[0, 0.045, 0]}>
            <mesh scale={[0.09, 0.075, 0.1]} material={mats.cap}><sphereGeometry args={[1, 28, 16, 0, Math.PI * 2, 0, Math.PI * 0.5]} /></mesh>
            <mesh position={[0, 0.0, 0.1]} rotation={[0.18, 0, 0]} scale={[0.08, 0.008, 0.07]} material={mats.cap}><cylinderGeometry args={[1, 1, 1, 24, 1, false, -Math.PI / 2, Math.PI]} /></mesh>
            <mesh position={[0, 0.075, 0]} scale={0.01} material={mats.cap}><sphereGeometry args={[1, 8, 6]} /></mesh>
          </group>
        )}
        {look.hood && (
          <mesh position={[0, 0.015, -0.02]} scale={[0.118, 0.135, 0.128]} material={mats.jacket}>
            <sphereGeometry args={[1, 36, 24, Math.PI * 0.66, Math.PI * 1.68]} />
          </mesh>
        )}
      </group>
      {look.chain && (
        <group>
          <mesh position={[0, 1.4, 0.03]} rotation={[1.25, 0, 0]} scale={[1, 1.25, 1]} material={mats.gold}><torusGeometry args={[0.1, 0.006, 8, 48, Math.PI]} /></mesh>
          <mesh position={[0, 1.3, 0.135]} rotation={[0.25, 0, Math.sin(t * 2) * 0.05]} material={mats.gold}><cylinderGeometry args={[0.022, 0.022, 0.006, 20]} /></mesh>
        </group>
      )}
    </group>
  );
};
