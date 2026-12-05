import React, { useMemo } from "react";
import * as THREE from "three";
import { random } from "remotion";
import { concreteTex, letterTex, letterGlowTex, asphaltTex, grassTex, glowTex } from "./tex";

/**
 * Boligafdelingen om natten. Gården er centreret i (0,0,0).
 * Blok A: bagerst (facade mod +z ved z=-16). Blok B: venstre (facade mod +x ved x=-14), gavl "B" mod +z ved z=6.
 * Blok C: højre (facade mod -x ved x=14), gavl "C" mod +z ved z=6. Indgang/vej foran (z≈+10..+14).
 */

export type WinFn = (row: number, col: number) => number; // 0 = mørk, 0.4 = alm. tændt, 1 = fuld, >1 = guld
export const BLOCK_A = { x: 0, z: -16, L: 34, floors: 6, cols: 18 };

const FLOOR_H = 2.9;

const Block: React.FC<{
  pos: [number, number, number];
  rotY: number;
  L: number;
  D: number;
  floors: number;
  cols: number;
  wall: string;
  seed: number;
  win: WinFn;
  gable?: { letter: string; fill: string; side: -1 | 1; glow: number; color: string };
  balcony?: boolean;
}> = ({ pos, rotY, L, D, floors, cols, wall, seed, win, gable, balcony = true }) => {
  const H = floors * FLOOR_H + 0.6;
  const tex = useMemo(() => {
    const t = concreteTex(wall, seed, 4, 6);
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.repeat.set(L / 8, H / 8);
    return t;
  }, [wall, seed, L, H]);
  const wallMat = useMemo(() => new THREE.MeshStandardMaterial({ map: tex, roughness: 0.92 }), [tex]);
  const roofMat = useMemo(() => new THREE.MeshStandardMaterial({ color: "#16171b", roughness: 0.9 }), []);
  const N = floors * cols;
  const dx = L / cols;
  const winGeo = useMemo(() => new THREE.PlaneGeometry(dx * 0.56, 1.45), [dx]);
  const frameGeo = useMemo(() => new THREE.PlaneGeometry(dx * 0.56 + 0.16, 1.6), [dx]);
  const winMat = useMemo(() => new THREE.MeshBasicMaterial({ color: "#ffffff", toneMapped: false }), []);
  const frameMat = useMemo(() => new THREE.MeshStandardMaterial({ color: "#d9d4c8", roughness: 0.6 }), []);
  const wins = useMemo(() => new THREE.InstancedMesh(winGeo, winMat, N), [winGeo, winMat, N]);
  const frames = useMemo(() => {
    const m = new THREE.InstancedMesh(frameGeo, frameMat, N);
    const M = new THREE.Matrix4();
    for (let r = 0; r < floors; r++) for (let c = 0; c < cols; c++) {
      M.makeTranslation(-L / 2 + dx * (c + 0.5), 1.3 + r * FLOOR_H + 0.9, 0.015);
      m.setMatrixAt(r * cols + c, M);
    }
    m.instanceMatrix.needsUpdate = true;
    return m;
  }, [frameGeo, frameMat, N, floors, cols, L, dx]);
  const slabMat = useMemo(() => new THREE.MeshStandardMaterial({ color: "#8e8a82", roughness: 0.8 }), []);
  const railMat = useMemo(() => new THREE.MeshPhysicalMaterial({ color: "#3a4a5a", roughness: 0.15, metalness: 0.2, transparent: true, opacity: 0.55 }), []);
  const slabGeo = useMemo(() => new THREE.BoxGeometry(dx * 1.7, 0.14, 1.1), [dx]);
  const railGeo = useMemo(() => new THREE.BoxGeometry(dx * 1.7, 0.95, 0.04), [dx]);
  const balc = useMemo(() => {
    if (!balcony) return null;
    const nb = Math.floor(cols / 2) * (floors - 1);
    const s = new THREE.InstancedMesh(slabGeo, slabMat, nb);
    const r = new THREE.InstancedMesh(railGeo, railMat, nb);
    const M = new THREE.Matrix4();
    let i = 0;
    for (let f = 1; f < floors; f++) for (let c = 0; c + 1 < cols; c += 2) {
      const x = -L / 2 + dx * (c + 1);
      const y = 0.25 + f * FLOOR_H;
      M.makeTranslation(x, y, 0.55); s.setMatrixAt(i, M);
      M.makeTranslation(x, y + 0.52, 1.08); r.setMatrixAt(i, M);
      i++;
    }
    s.instanceMatrix.needsUpdate = true; r.instanceMatrix.needsUpdate = true;
    return { s, r };
  }, [balcony, cols, floors, slabGeo, slabMat, railGeo, railMat, L, dx]);

  // vindues-lys pr. frame
  const M = new THREE.Matrix4();
  const col = new THREE.Color();
  for (let r = 0; r < floors; r++)
    for (let c = 0; c < cols; c++) {
      const i = r * cols + c;
      M.makeTranslation(-L / 2 + dx * (c + 0.5), 1.3 + r * FLOOR_H + 0.9, 0.03);
      wins.setMatrixAt(i, M);
      const v = win(r, c);
      const warm = random(`wc${seed}${i}`) < 0.86;
      if (v <= 0.02) col.set("#0b1220").lerp(new THREE.Color("#1e2c48"), random(`wg${seed}${i}`) * 0.6);
      else if (v > 1) col.setRGB(1.6 * Math.min(v, 2), 1.25 * Math.min(v, 2), 0.55 * Math.min(v, 2));
      else col.set(warm ? "#ffb35c" : "#8fb4ff").multiplyScalar(0.25 + v * 0.9);
      wins.setColorAt(i, col);
    }
  wins.instanceMatrix.needsUpdate = true;
  if (wins.instanceColor) wins.instanceColor.needsUpdate = true;

  const gl = useMemo(() => (gable ? { paint: letterTex(gable.letter, gable.fill, wall), glow: letterGlowTex(gable.letter, gable.color) } : null), [gable?.letter, gable?.fill, gable?.color, wall]);
  return (
    <group position={pos} rotation={[0, rotY, 0]}>
      <mesh position={[0, H / 2, -D / 2]} material={wallMat}>
        <boxGeometry args={[L, H, D]} />
      </mesh>
      <mesh position={[0, H + 0.15, -D / 2]} material={roofMat}>
        <boxGeometry args={[L + 0.3, 0.3, D + 0.3]} />
      </mesh>
      {/* sokkel */}
      <mesh position={[0, 0.35, 0.02]}>
        <boxGeometry args={[L, 0.7, 0.08]} />
        <meshStandardMaterial color="#3a3836" roughness={0.9} />
      </mesh>
      <primitive object={frames} />
      <primitive object={wins} />
      {balc && <primitive object={balc.s} />}
      {balc && <primitive object={balc.r} />}
      {/* opgange (glasdøre med lys) */}
      {[-0.3, 0.3].map((u) => (
        <group key={u} position={[u * L, 0, 0.05]}>
          <mesh position={[0, 1.2, 0]}><planeGeometry args={[1.6, 2.4]} /><meshBasicMaterial color="#ffd9a0" toneMapped={false} /></mesh>
          <mesh position={[0, 2.6, 0.3]}><boxGeometry args={[2.2, 0.12, 0.7]} /><meshStandardMaterial color="#2a2a2e" /></mesh>
        </group>
      ))}
      {gable && gl && (
        <group position={[(gable.side * L) / 2 + gable.side * 0.02, 0, -D / 2]} rotation={[0, (gable.side * Math.PI) / 2, 0]}>
          <mesh position={[0, H / 2, 0]}><planeGeometry args={[D, H]} /><meshStandardMaterial map={gl.paint} roughness={0.9} /></mesh>
          <mesh position={[0, H / 2, 0.03]}><planeGeometry args={[D, H]} /><meshBasicMaterial map={gl.glow} transparent opacity={gable.glow} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} /></mesh>
        </group>
      )}
    </group>
  );
};

/* ---------------- gadelygte ---------------- */
export const Lamp: React.FC<{ pos: [number, number, number]; on: number; glow: THREE.Texture }> = ({ pos, on, glow }) => (
  <group position={pos}>
    <mesh position={[0, 2.1, 0]}><cylinderGeometry args={[0.05, 0.07, 4.2, 10]} /><meshStandardMaterial color="#1a1c22" metalness={0.6} roughness={0.4} /></mesh>
    <mesh position={[0, 4.25, 0]}><cylinderGeometry args={[0.28, 0.18, 0.18, 16]} /><meshStandardMaterial color="#1a1c22" metalness={0.5} roughness={0.4} /></mesh>
    <mesh position={[0, 4.14, 0]} rotation={[Math.PI / 2, 0, 0]}><circleGeometry args={[0.2, 20]} /><meshBasicMaterial color={on > 0.5 ? "#ffe2b0" : "#2a2622"} toneMapped={false} side={THREE.DoubleSide} /></mesh>
    <sprite position={[0, 4.0, 0]} scale={[2.6, 2.6, 2.6]}>
      <spriteMaterial map={glow} transparent opacity={0.75 * on} depthWrite={false} blending={THREE.AdditiveBlending} toneMapped={false} />
    </sprite>
    {/* lyspøl på jorden */}
    <mesh position={[0, 0.02, 0]} rotation={[-Math.PI / 2, 0, 0]}>
      <circleGeometry args={[3.2, 32]} />
      <meshBasicMaterial map={glow} transparent opacity={0.35 * on} depthWrite={false} blending={THREE.AdditiveBlending} toneMapped={false} />
    </mesh>
  </group>
);

export const LAMPS: [number, number, number][] = [
  [-3, 0, 3], [3.5, 0, 2.5], [-8, 0, -3], [8, 0, -4], [-3, 0, -10], [4, 0, -11], [0, 0, 8], [-9, 0, 7.5], [9, 0, 7.5],
];

/* ---------------- verden ---------------- */
export const Estate: React.FC<{
  t: number;
  winA: WinFn;
  winB: WinFn;
  winC: WinFn;
  glowB: number;
  glowC: number;
  lampOn: (i: number) => number;
}> = ({ t, winA, winB, winC, glowB, glowC, lampOn }) => {
  const tx = useMemo(() => {
    const a = asphaltTex(); a.repeat.set(14, 14);
    const g = grassTex(); g.repeat.set(4, 4);
    return { a, g, glow: glowTex("#ffc27a") };
  }, []);
  const ground = useMemo(() => new THREE.MeshStandardMaterial({ map: tx.a, roughness: 0.35, metalness: 0.15, color: "#9a9aa4" }), [tx.a]);
  const grass = useMemo(() => new THREE.MeshStandardMaterial({ map: tx.g, roughness: 1 }), [tx.g]);
  const tile = useMemo(() => new THREE.MeshStandardMaterial({ color: "#5a5852", roughness: 0.7 }), []);
  return (
    <group>
      {/* jord */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -5]} material={ground}>
        <planeGeometry args={[120, 120]} />
      </mesh>
      {/* græsfelter */}
      {[[-8.5, -9, 7, 8], [8.5, 1, 6, 7], [-9, 2.5, 5, 6]].map(([x, z, w, d], i) => (
        <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[x, 0.01, z]} material={grass}>
          <planeGeometry args={[w, d]} />
        </mesh>
      ))}
      {/* fliser: sti fra indgang ind i gården */}
      {Array.from({ length: 22 }).map((_, i) => (
        <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.012, 9 - i * 1.0]} material={tile}>
          <planeGeometry args={[2.4, 0.94]} />
        </mesh>
      ))}
      {/* vej foran */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.006, 15]}>
        <planeGeometry args={[120, 7]} />
        <meshStandardMaterial color="#111216" roughness={0.18} metalness={0.4} />
      </mesh>
      {Array.from({ length: 20 }).map((_, i) => (
        <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[-50 + i * 5.5, 0.012, 15]}>
          <planeGeometry args={[2.4, 0.14]} />
          <meshStandardMaterial color="#cfcabd" />
        </mesh>
      ))}
      {/* kantsten */}
      <mesh position={[0, 0.08, 11.4]}><boxGeometry args={[120, 0.16, 0.3]} /><meshStandardMaterial color="#6a6862" /></mesh>

      <Block pos={[BLOCK_A.x, 0, BLOCK_A.z]} rotY={0} L={BLOCK_A.L} D={11} floors={BLOCK_A.floors} cols={BLOCK_A.cols} wall="#a89a7c" seed={1} win={winA} />
      <Block pos={[-14, 0, -4]} rotY={Math.PI / 2} L={20} D={10} floors={4} cols={10} wall="#9b8f78" seed={2} win={winB} gable={{ letter: "B", fill: "#2f6fd0", side: -1, glow: glowB, color: "#5aa0ff" }} />
      <Block pos={[14, 0, -4]} rotY={-Math.PI / 2} L={20} D={10} floors={4} cols={10} wall="#9b8f78" seed={3} win={winC} gable={{ letter: "C", fill: "#2fa06a", side: 1, glow: glowC, color: "#5affb0" }} />

      {/* baggrunds-skyline (andre afdelinger) */}
      {Array.from({ length: 7 }).map((_, i) => (
        <mesh key={i} position={[-45 + i * 15, 10 + (i % 3) * 4, -45 - (i % 2) * 8]}>
          <boxGeometry args={[12, 20 + (i % 3) * 8, 8]} />
          <meshStandardMaterial color="#0e1220" roughness={1} />
        </mesh>
      ))}

      {LAMPS.map((p, i) => (
        <Lamp key={i} pos={p} on={lampOn(i)} glow={tx.glow} />
      ))}
      {/* faste lyskilder (samme antal hele tiden) */}
      {LAMPS.slice(0, 6).map((p, i) => (
        <pointLight key={i} position={[p[0], 4.0, p[2]]} intensity={14 * lampOn(i)} distance={13} decay={1.7} color="#ffbf78" />
      ))}
      {/* skrald/cykelstativ-detaljer */}
      {[[-11, 8.5], [-10.3, 8.5]].map(([x, z], i) => (
        <mesh key={i} position={[x, 0.55, z]}><boxGeometry args={[0.6, 1.1, 0.7]} /><meshStandardMaterial color={i ? "#2a4a2a" : "#2a2a30"} roughness={0.6} /></mesh>
      ))}
      {Array.from({ length: 6 }).map((_, i) => (
        <mesh key={i} position={[10 + i * 0.5, 0.4, 9]} rotation={[0, 0, Math.PI / 2]}><torusGeometry args={[0.35, 0.025, 6, 20, Math.PI]} /><meshStandardMaterial color="#8a8e96" metalness={0.8} roughness={0.3} /></mesh>
      ))}
      {/* tid til tåge-partikler/regn styres i Scene */}
      <group visible={t < 0} />
    </group>
  );
};
