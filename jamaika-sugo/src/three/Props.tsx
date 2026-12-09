import React, { useMemo } from "react";
import * as THREE from "three";
import { random } from "remotion";
import { billTex, chipSideTex, chipTex, dieTex, facadeTex, glowTex, labelTex, phoneTex, signTex } from "./tex";
import { clamp, easeOut, smooth } from "../lib";

type V3 = [number, number, number];

/* ---------- små hjælpere ---------- */
export const useGlow = () => useMemo(() => glowTex(), []);

export const Glow: React.FC<{ pos: V3; s: number; color: string; op: number; tex: THREE.Texture }> = ({ pos, s, color, op, tex }) =>
  op <= 0.001 ? null : (
    <sprite position={pos} scale={[s, s, s]}>
      <spriteMaterial map={tex} color={color} transparent opacity={op} depthWrite={false} blending={THREE.AdditiveBlending} toneMapped={false} />
    </sprite>
  );

/* ---------- boligblok ---------- */
export const Slab: React.FC<{
  pos: V3; size: V3; rotY?: number; cols: number; rows: number; seed: string; lit: number; litFrac?: number;
}> = ({ pos, size, rotY = 0, cols, rows, seed, lit, litFrac = 0.5 }) => {
  const mats = useMemo(() => {
    const fFront = facadeTex(cols, rows, seed + "f", false);
    const eFront = facadeTex(cols, rows, seed + "f", true, litFrac);
    const sideCols = Math.max(2, Math.round((cols * size[2]) / size[0]));
    const fSide = facadeTex(sideCols, rows, seed + "s", false);
    const eSide = facadeTex(sideCols, rows, seed + "s", true, litFrac * 0.8);
    const fBack = facadeTex(cols, rows, seed + "b", false);
    const eBack = facadeTex(cols, rows, seed + "b", true, litFrac);
    const mk = (m: THREE.Texture, e: THREE.Texture) =>
      new THREE.MeshStandardMaterial({ map: m, emissiveMap: e, emissive: new THREE.Color("#ffffff"), emissiveIntensity: 1.6, roughness: 0.9 });
    const roof = new THREE.MeshStandardMaterial({ color: "#2b2b2e", roughness: 1 });
    return [mk(fSide, eSide), mk(fSide, eSide), roof, roof, mk(fFront, eFront), mk(fBack, eBack)];
  }, [cols, rows, seed, size, litFrac]);
  mats.forEach((m) => {
    if (m.emissiveMap) m.emissiveIntensity = 1.7 * lit;
  });
  const [w, h, d] = size;
  return (
    <group position={pos} rotation={[0, rotY, 0]}>
      <mesh position={[0, h / 2, 0]} material={mats} castShadow receiveShadow>
        <boxGeometry args={[w, h, d]} />
      </mesh>
      {/* tagkant + tag-ting */}
      <mesh position={[0, h + 0.03, 0]} castShadow>
        <boxGeometry args={[w + 0.06, 0.06, d + 0.06]} />
        <meshStandardMaterial color="#5e5a54" roughness={0.9} />
      </mesh>
      {Array.from({ length: Math.max(2, Math.round(w / 1.4)) }).map((_, i) => (
        <mesh key={i} position={[-w / 2 + 0.5 + i * 1.4, h + 0.15, (random(seed + "r" + i) - 0.5) * d * 0.5]} castShadow>
          <boxGeometry args={[0.22, 0.24, 0.22]} />
          <meshStandardMaterial color="#47464a" roughness={0.9} />
        </mesh>
      ))}
      {/* parabol-skåle */}
      {Array.from({ length: 3 }).map((_, i) => (
        <mesh key={"p" + i} position={[-w / 2 + 0.4 + random(seed + "pa" + i) * (w - 0.8), h * (0.3 + 0.5 * random(seed + "pb" + i)), d / 2 + 0.05]} rotation={[0.3, 0, 0]}>
          <sphereGeometry args={[0.07, 12, 8, 0, Math.PI * 2, 0, 1.1]} />
          <meshStandardMaterial color="#cfcfd2" roughness={0.5} side={THREE.DoubleSide} />
        </mesh>
      ))}
    </group>
  );
};

/* ---------- lille figur (modelbane-mand) ---------- */
export const Person: React.FC<{ pos: V3; rotY?: number; col?: string; hood?: boolean; walk?: number; arm?: number; s?: number }> = ({
  pos, rotY = 0, col = "#1d1f26", hood = true, walk = 0, arm = 0, s = 1,
}) => {
  const sw = Math.sin(walk * Math.PI * 2) * 0.5;
  return (
    <group position={pos} rotation={[0, rotY, 0]} scale={[s, s, s]}>
      {[-1, 1].map((k) => (
        <mesh key={k} position={[k * 0.028, 0.06, 0]} rotation={[k * sw, 0, 0]} castShadow>
          <capsuleGeometry args={[0.022, 0.09, 4, 8]} />
          <meshStandardMaterial color="#14151a" roughness={0.8} />
        </mesh>
      ))}
      <mesh position={[0, 0.17, 0]} castShadow>
        <capsuleGeometry args={[0.05, 0.09, 4, 10]} />
        <meshStandardMaterial color={col} roughness={0.75} />
      </mesh>
      {[-1, 1].map((k) => (
        <mesh key={"a" + k} position={[k * 0.062, 0.18 + (k === 1 ? arm * 0.05 : 0), 0]} rotation={[-k * sw * 0.8 - (k === 1 ? arm * 2.4 : 0), 0, k * 0.12]} castShadow>
          <capsuleGeometry args={[0.017, 0.08, 4, 8]} />
          <meshStandardMaterial color={col} roughness={0.75} />
        </mesh>
      ))}
      <mesh position={[0, 0.28, 0]} castShadow>
        <sphereGeometry args={[0.038, 14, 12]} />
        <meshStandardMaterial color={hood ? col : "#7a4f35"} roughness={0.7} />
      </mesh>
      {hood && (
        <mesh position={[0, 0.278, 0.022]}>
          <sphereGeometry args={[0.026, 12, 10]} />
          <meshStandardMaterial color="#0a0a0c" roughness={0.9} />
        </mesh>
      )}
    </group>
  );
};

/* ---------- legetøjsbil ---------- */
export const Car: React.FC<{ pos: V3; rotY: number; col: string; police?: number; t: number; lights?: number }> = ({ pos, rotY, col, police = 0, t, lights = 1 }) => {
  const flip = Math.floor(t * 8) % 2;
  return (
    <group position={pos} rotation={[0, rotY, 0]}>
      <mesh position={[0, 0.07, 0]} castShadow>
        <boxGeometry args={[0.2, 0.08, 0.42]} />
        <meshPhysicalMaterial color={col} metalness={0.5} roughness={0.3} clearcoat={1} />
      </mesh>
      <mesh position={[0, 0.135, -0.02]} castShadow>
        <boxGeometry args={[0.17, 0.06, 0.22]} />
        <meshPhysicalMaterial color={police ? "#f2f2f2" : "#0b0d12"} metalness={0.6} roughness={0.15} />
      </mesh>
      {[-1, 1].map((x) =>
        [-1, 1].map((z) => (
          <mesh key={`${x}${z}`} position={[x * 0.1, 0.035, z * 0.13]} rotation={[0, 0, Math.PI / 2]}>
            <cylinderGeometry args={[0.035, 0.035, 0.03, 12]} />
            <meshStandardMaterial color="#080808" />
          </mesh>
        )),
      )}
      {[-1, 1].map((x) => (
        <mesh key={"h" + x} position={[x * 0.065, 0.075, 0.212]}>
          <boxGeometry args={[0.04, 0.02, 0.01]} />
          <meshBasicMaterial color={lights ? "#fff6dc" : "#555"} toneMapped={false} />
        </mesh>
      ))}
      {[-1, 1].map((x) => (
        <mesh key={"b" + x} position={[x * 0.07, 0.075, -0.212]}>
          <boxGeometry args={[0.04, 0.02, 0.01]} />
          <meshBasicMaterial color="#ff2030" toneMapped={false} />
        </mesh>
      ))}
      {police > 0 && (
        <>
          <mesh position={[-0.04, 0.175, -0.02]}>
            <boxGeometry args={[0.07, 0.025, 0.04]} />
            <meshBasicMaterial color={flip ? "#ff1a2a" : "#3a0508"} toneMapped={false} />
          </mesh>
          <mesh position={[0.04, 0.175, -0.02]}>
            <boxGeometry args={[0.07, 0.025, 0.04]} />
            <meshBasicMaterial color={flip ? "#08104a" : "#2a5cff"} toneMapped={false} />
          </mesh>
          <mesh position={[0, 0.07, 0]}>
            <boxGeometry args={[0.202, 0.025, 0.3]} />
            <meshStandardMaterial color="#1a3fd0" />
          </mesh>
        </>
      )}
    </group>
  );
};

/* ---------- sjetong-stak ---------- */
export const ChipStack: React.FC<{ pos: V3; n: number; col: string; val: string; drop?: number; tilt?: number }> = ({ pos, n, col, val, drop = 0, tilt = 0 }) => {
  const mats = useMemo(() => {
    const side = new THREE.MeshStandardMaterial({ map: chipSideTex(col), roughness: 0.45 });
    const top = new THREE.MeshStandardMaterial({ map: chipTex(col, val), roughness: 0.4 });
    return [side, top, top];
  }, [col, val]);
  const H = 0.16;
  const full = Math.floor(n);
  const frac = n - full;
  return (
    <group position={pos} rotation={[0, 0, tilt]}>
      {Array.from({ length: full + (frac > 0 ? 1 : 0) }).map((_, i) => {
        const falling = i === full ? (1 - frac) * 3 : 0;
        const jx = (random(val + col + i) - 0.5) * 0.06;
        const jz = (random(val + col + "z" + i) - 0.5) * 0.06;
        return (
          <mesh key={i} position={[jx, H / 2 + i * H + falling + drop, jz]} rotation={[0, random(col + i) * 6, 0]} material={mats} castShadow receiveShadow>
            <cylinderGeometry args={[0.72, 0.72, H * 0.96, 40]} />
          </mesh>
        );
      })}
    </group>
  );
};

/* ---------- terning ---------- */
export const Die: React.FC<{ pos: V3; rot: V3; s?: number }> = ({ pos, rot, s = 1 }) => {
  const mats = useMemo(
    () => [3, 4, 6, 1, 2, 5].map((n) => new THREE.MeshPhysicalMaterial({ map: dieTex(n), roughness: 0.25, clearcoat: 1 })),
    [],
  );
  return (
    <mesh position={pos} rotation={rot} scale={[s, s, s]} material={mats} castShadow>
      <boxGeometry args={[1, 1, 1]} />
    </mesh>
  );
};

/* ---------- telefon fladt på filtet ---------- */
export const Phone: React.FC<{ pos: V3; rotY: number; on: number; buzz: number }> = ({ pos, rotY, on, buzz }) => {
  const scr = useMemo(() => phoneTex(), []);
  const jit = buzz * Math.sin(buzz * 400) * 0.03;
  return (
    <group position={[pos[0] + jit, pos[1], pos[2]]} rotation={[0, rotY, 0]}>
      <mesh position={[0, 0.09, 0]} castShadow receiveShadow>
        <boxGeometry args={[2.2, 0.18, 4.5]} />
        <meshPhysicalMaterial color="#15161a" metalness={0.8} roughness={0.25} clearcoat={1} />
      </mesh>
      <mesh position={[0, 0.183, 0]} rotation={[-Math.PI / 2, 0, 0]}>
        <planeGeometry args={[2.04, 4.3]} />
        <meshStandardMaterial color="#000" emissive="#ffffff" emissiveMap={scr} emissiveIntensity={on * 1.2} roughness={0.15} metalness={0.4} />
      </mesh>
    </group>
  );
};

/* ---------- pengeregn ---------- */
export const NoteRain: React.FC<{ t: number; t0: number; n: number; center: V3; spread: number; seed: string }> = ({ t, t0, n, center, spread, seed }) => {
  const mats = useMemo(() => [0, 1, 2].map((h) => new THREE.MeshStandardMaterial({ map: billTex(h), emissiveMap: billTex(h), emissive: new THREE.Color('#ffffff'), emissiveIntensity: 0.35, side: THREE.DoubleSide, roughness: 0.8 })), []);
  const d = t - t0;
  if (d < 0) return null;
  return (
    <group>
      {Array.from({ length: n }).map((_, i) => {
        const r = (k: string) => random(seed + k + i);
        const delay = r("d") * 1.2;
        const dd = Math.max(0, d - delay);
        if (d < delay) return null;
        const fallT = 1.8 + r("f") * 0.8;
        const k = Math.min(1, dd / fallT);
        const y0 = 7 + r("y") * 3;
        const yl = 0.02 + r("l") * 0.12;
        const y = y0 + (yl - y0) * k;
        const sway = (1 - k) * Math.sin(dd * (3 + r("s") * 2) + i) * 0.5;
        const x = center[0] + (r("x") - 0.5) * spread + sway;
        const z = center[2] + (r("z") - 0.5) * spread + Math.cos(dd * 2.4 + i) * 0.3 * (1 - k);
        const spin = (1 - k) * dd * (4 + r("r") * 4);
        return (
          <mesh key={i} position={[x, center[1] + y, z]} rotation={k < 1 ? [spin, r("ry") * 6 + dd, spin * 0.6, "XYZ"] : [-Math.PI / 2, r("ry") * 6, 0, "YXZ"]} material={mats[i % 3]} castShadow>
            <planeGeometry args={[0.7, 0.35]} />
          </mesh>
        );
      })}
    </group>
  );
};

/* ---------- seddel-tårn ---------- */
export const CashTower: React.FC<{ pos: V3; n: number }> = ({ pos, n }) => {
  const mats = useMemo(() => {
    const top = new THREE.MeshStandardMaterial({ map: billTex(0), roughness: 0.8 });
    const side = new THREE.MeshStandardMaterial({ color: "#b6c4a2", roughness: 0.9, emissive: "#56604a", emissiveIntensity: 0.6 });
    const band = new THREE.MeshStandardMaterial({ color: "#c8a24a", roughness: 0.5, metalness: 0.4 });
    return { top, side, band };
  }, []);
  const H = 0.26;
  return (
    <group position={pos}>
      {Array.from({ length: Math.ceil(n) }).map((_, i) => {
        const fr = Math.min(1, n - i);
        const lift = (1 - easeOut(fr)) * 1.5;
        const row = i % 2;
        return (
          <group key={i} position={[0, H / 2 + i * H + lift, 0]} rotation={[0, row ? Math.PI / 2 : 0, 0]}>
            {[-0.38, 0.38].map((x) => (
              <group key={x} position={[x, 0, 0]}>
                <mesh material={[mats.side, mats.side, mats.top, mats.side, mats.side, mats.side]} castShadow receiveShadow>
                  <boxGeometry args={[0.72, H * 0.95, 1.44]} />
                </mesh>
                <mesh material={mats.band}>
                  <boxGeometry args={[0.73, H * 0.97, 0.18]} />
                </mesh>
              </group>
            ))}
          </group>
        );
      })}
    </group>
  );
};

/* ---------- champagneflaske ---------- */
export const Champagne: React.FC<{ pos: V3; tilt: number; cork: number; corkT: number }> = ({ pos, tilt, cork }) => {
  const geo = useMemo(() => {
    const pts: THREE.Vector2[] = [];
    const prof: [number, number][] = [[0, 0], [0.62, 0], [0.66, 0.1], [0.66, 2.6], [0.6, 2.95], [0.36, 3.4], [0.22, 3.9], [0.22, 4.5], [0.26, 4.6], [0.25, 4.7], [0, 4.7]];
    for (const [r, y] of prof) pts.push(new THREE.Vector2(r, y));
    return new THREE.LatheGeometry(pts, 48);
  }, []);
  const lbl = useMemo(() => labelTex(), []);
  const flew = cork > 0;
  const cy = 4.75 + cork * 6 + cork * cork * -2;
  return (
    <group position={pos} rotation={[0, 0.5, tilt]}>
      <mesh geometry={geo} castShadow>
        <meshPhysicalMaterial color="#0d2416" metalness={0.2} roughness={0.08} clearcoat={1} transmission={0} />
      </mesh>
      <mesh position={[0, 4.35, 0]}>
        <cylinderGeometry args={[0.235, 0.24, 0.8, 32]} />
        <meshStandardMaterial color="#c9a24a" metalness={1} roughness={0.25} />
      </mesh>
      <mesh position={[0, 1.6, 0]}>
        <cylinderGeometry args={[0.675, 0.675, 1.3, 48, 1, true]} />
        <meshStandardMaterial map={lbl} roughness={0.5} />
      </mesh>
      <group position={[flew ? -cork * 1.5 : 0, cy, 0]} rotation={[cork * 9, 0, cork * 5]}>
        <mesh>
          <cylinderGeometry args={[0.2, 0.17, 0.42, 20]} />
          <meshStandardMaterial color="#d8b886" roughness={0.8} />
        </mesh>
      </group>
    </group>
  );
};

/* ---------- partikel-sprut (champagne/fyrværkeri/konfetti) ---------- */
export const Burst: React.FC<{
  t: number; t0: number; origin: V3; n: number; speed: number; colors: string[]; seed: string; dur?: number; grav?: number; size?: number; dir?: V3; cone?: number; tex: THREE.Texture; trail?: number;
}> = ({ t, t0, origin, n, speed, colors, seed, dur = 1.8, grav = 2.5, size = 0.35, dir, cone = 1, tex, trail = 0 }) => {
  const d = t - t0;
  if (d < 0 || d > dur + 0.2) return null;
  // raket-spor op til origin
  const rise = trail > 0 ? Math.min(1, d / trail) : 1;
  if (rise < 1) {
    const y = origin[1] - (1 - easeOut(rise)) * 6;
    return <Glow pos={[origin[0], y, origin[2]]} s={0.6} color={colors[0]} op={1} tex={tex} />;
  }
  const dd = d - trail;
  const fade = 1 - clamp(dd / dur);
  return (
    <group>
      {Array.from({ length: n }).map((_, i) => {
        const r = (k: string) => random(seed + k + i);
        let vx: number, vy: number, vz: number;
        if (dir) {
          vx = dir[0] + (r("x") - 0.5) * cone;
          vy = dir[1] + (r("y") - 0.5) * cone;
          vz = dir[2] + (r("z") - 0.5) * cone;
        } else {
          const th = r("t") * Math.PI * 2;
          const ph = Math.acos(2 * r("p") - 1);
          vx = Math.sin(ph) * Math.cos(th);
          vy = Math.cos(ph);
          vz = Math.sin(ph) * Math.sin(th);
        }
        const sp = speed * (0.6 + 0.4 * r("s"));
        const drag = (1 - Math.exp(-dd * 2.2)) / 2.2;
        const p: V3 = [origin[0] + vx * sp * drag, origin[1] + vy * sp * drag - grav * dd * dd * 0.5, origin[2] + vz * sp * drag];
        const tw = 0.6 + 0.4 * Math.sin(dd * 30 + i);
        return <Glow key={i} pos={p} s={size * (0.7 + 0.6 * r("q"))} color={colors[i % colors.length]} op={fade * tw} tex={tex} />;
      })}
    </group>
  );
};

/* ---------- skilt (lysende plan) ---------- */
export const Sign: React.FC<{ pos: V3; txt: string; w: number; h: number; op: number; col?: string; rot?: V3; font?: number; bg?: string }> = ({ pos, txt, w, h, op, col = "#ffd36a", rot = [0, 0, 0], font = 110, bg }) => {
  const tex = useMemo(() => signTex(txt, col, bg ?? "rgba(0,0,0,0)", 512, Math.round((512 * h) / w), font), [txt, col, w, h, font, bg]);
  if (op <= 0.001) return null;
  return (
    <mesh position={pos} rotation={rot}>
      <planeGeometry args={[w, h]} />
      <meshBasicMaterial map={tex} transparent opacity={op} depthWrite={false} toneMapped={false} side={THREE.DoubleSide} />
    </mesh>
  );
};

/* ---------- gade-lygte ---------- */
export const Lamp: React.FC<{ pos: V3; on: number; tex: THREE.Texture }> = ({ pos, on, tex }) => (
  <group position={pos}>
    <mesh position={[0, 0.25, 0]} castShadow>
      <cylinderGeometry args={[0.012, 0.016, 0.5, 6]} />
      <meshStandardMaterial color="#222" />
    </mesh>
    <mesh position={[0, 0.51, 0]}>
      <sphereGeometry args={[0.03, 10, 8]} />
      <meshBasicMaterial color={on > 0.5 ? "#ffd28a" : "#333"} toneMapped={false} />
    </mesh>
    <Glow pos={[0, 0.51, 0]} s={0.55} color="#ffb860" op={on * 0.8} tex={tex} />
  </group>
);

/* ---------- fængsels-bur ---------- */
export const Cage: React.FC<{ pos: V3; lift: number }> = ({ pos, lift }) => {
  const S = 1.5;
  const bars = 9;
  return (
    <group position={[pos[0], pos[1] + lift * 3.5, pos[2]]}>
      <mesh position={[0, S, 0]} castShadow>
        <boxGeometry args={[S + 0.1, 0.08, S + 0.1]} />
        <meshStandardMaterial color="#3a3a3e" metalness={0.8} roughness={0.35} />
      </mesh>
      {[0, 1, 2, 3].map((side) =>
        Array.from({ length: bars }).map((_, i) => {
          const a = -S / 2 + (i * S) / (bars - 1);
          const x = side === 0 ? a : side === 1 ? S / 2 : side === 2 ? -a : -S / 2;
          const z = side === 0 ? S / 2 : side === 1 ? a : side === 2 ? -S / 2 : -a;
          return (
            <mesh key={`${side}_${i}`} position={[x, S / 2, z]} castShadow>
              <cylinderGeometry args={[0.022, 0.022, S, 8]} />
              <meshStandardMaterial color="#55565c" metalness={0.9} roughness={0.3} />
            </mesh>
          );
        }),
      )}
    </group>
  );
};

/* ---------- facader til baggrundens kasino-rum (bokeh) ---------- */
export const RoomBokeh: React.FC<{ tex: THREE.Texture; t: number }> = ({ tex, t }) => (
  <group>
    {Array.from({ length: 40 }).map((_, i) => {
      const r = (k: string) => random("bk" + k + i);
      const a = r("a") * Math.PI * 2;
      const R = 26 + r("r") * 14;
      const cols = ["#ffb347", "#ff4a5a", "#ffd88a", "#c070ff", "#ff8a3a"];
      return (
        <Glow key={i} pos={[Math.cos(a) * R, 3 + r("y") * 12, Math.sin(a) * R]} s={2 + r("s") * 4} color={cols[i % cols.length]} op={0.35 + 0.25 * Math.sin(t * (0.5 + r("f")) + i)} tex={tex} />
      );
    })}
  </group>
);

export const _unused = smooth;
export const FacadeTexHelper = facadeTex;
