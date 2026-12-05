import React, { useMemo } from "react";
import * as THREE from "three";
import { random } from "remotion";
import { billTex } from "./tex";
import { clamp } from "../lib";

export const Glow: React.FC<{ pos: [number, number, number]; s: number; tex: THREE.Texture; op: number }> = ({ pos, s, tex, op }) =>
  op <= 0.001 ? null : (
    <sprite position={pos} scale={[s, s, s]}>
      <spriteMaterial map={tex} transparent opacity={op} depthWrite={false} blending={THREE.AdditiveBlending} toneMapped={false} />
    </sprite>
  );

export const Panel: React.FC<{ pos: [number, number, number]; w: number; h: number; tex: THREE.Texture; op?: number; rot?: [number, number, number]; lit?: boolean; add?: boolean }> = ({ pos, w, h, tex, op = 1, rot = [0, 0, 0], lit = true, add = false }) =>
  op <= 0.001 ? null : (
    <mesh position={pos} rotation={rot}>
      <planeGeometry args={[w, h]} />
      {lit ? (
        <meshBasicMaterial map={tex} transparent opacity={op} toneMapped={false} side={THREE.DoubleSide} depthWrite={false} blending={add ? THREE.AdditiveBlending : THREE.NormalBlending} />
      ) : (
        <meshStandardMaterial map={tex} transparent opacity={op} side={THREE.DoubleSide} roughness={0.7} />
      )}
    </mesh>
  );

const metal = new THREE.MeshStandardMaterial({ color: "#c9341f", metalness: 0.4, roughness: 0.45 });
const steel = new THREE.MeshStandardMaterial({ color: "#9aa0a8", metalness: 0.85, roughness: 0.3 });
const wood = new THREE.MeshStandardMaterial({ color: "#5a3a22", roughness: 0.8 });

/** Karrusel (legeplads-drejeskive). */
export const Roundabout: React.FC<{ pos: [number, number, number]; angle: number }> = ({ pos, angle }) => (
  <group position={pos}>
    <mesh position={[0, 0.06, 0]}><cylinderGeometry args={[0.25, 0.3, 0.12, 16]} /><meshStandardMaterial color="#2a2a2e" /></mesh>
    <group rotation={[0, angle, 0]}>
      <mesh position={[0, 0.28, 0]} material={metal}><cylinderGeometry args={[1.5, 1.5, 0.08, 48]} /></mesh>
      <mesh position={[0, 0.33, 0]}><cylinderGeometry args={[1.42, 1.42, 0.02, 48]} /><meshStandardMaterial color="#d9c27a" roughness={0.6} /></mesh>
      {Array.from({ length: 4 }).map((_, i) => {
        const a = (i / 4) * Math.PI * 2;
        return (
          <group key={i} rotation={[0, a, 0]}>
            <mesh position={[0.7, 0.75, 0]} rotation={[0, 0, 0.25]} material={steel}><cylinderGeometry args={[0.03, 0.03, 0.95, 10]} /></mesh>
            <mesh position={[1.25, 0.62, 0]} rotation={[Math.PI / 2, 0, 0]} material={steel}><torusGeometry args={[0.28, 0.03, 8, 20, Math.PI]} /></mesh>
          </group>
        );
      })}
      <mesh position={[0, 1.2, 0]} material={steel}><sphereGeometry args={[0.1, 16, 10]} /></mesh>
    </group>
  </group>
);

/** Gynge-stativ med to gynger; swing = vinkel-amplitude pr. gynge. */
export const Swings: React.FC<{ pos: [number, number, number]; rotY?: number; t: number; amp: [number, number] }> = ({ pos, rotY = 0, t, amp }) => (
  <group position={pos} rotation={[0, rotY, 0]}>
    {[-1.4, 1.4].map((x) => [-0.5, 0.5].map((z) => (
      <mesh key={`${x}${z}`} position={[x, 1.2, z * 0.8]} rotation={[z * 0.5, 0, 0]} material={steel}><cylinderGeometry args={[0.05, 0.05, 2.6, 10]} /></mesh>
    )))}
    <mesh position={[0, 2.4, 0]} rotation={[0, 0, Math.PI / 2]} material={steel}><cylinderGeometry args={[0.05, 0.05, 3, 10]} /></mesh>
    {[-0.65, 0.65].map((x, i) => (
      <group key={x} position={[x, 2.4, 0]} rotation={[Math.sin(t * 2.3 + i * 1.3) * amp[i], 0, 0]}>
        {[-0.22, 0.22].map((dx) => (
          <mesh key={dx} position={[dx, -0.85, 0]} material={steel}><cylinderGeometry args={[0.008, 0.008, 1.7, 6]} /></mesh>
        ))}
        <mesh position={[0, -1.7, 0]}><boxGeometry args={[0.5, 0.05, 0.2]} /><meshStandardMaterial color="#1a1a1e" /></mesh>
      </group>
    ))}
  </group>
);

export const Bench: React.FC<{ pos: [number, number, number]; rotY?: number }> = ({ pos, rotY = 0 }) => (
  <group position={pos} rotation={[0, rotY, 0]}>
    {[0, 1, 2].map((i) => <mesh key={i} position={[0, 0.45, -0.15 + i * 0.15]} material={wood}><boxGeometry args={[2, 0.05, 0.12]} /></mesh>)}
    {[0, 1].map((i) => <mesh key={i} position={[0, 0.7 + i * 0.16, -0.24]} rotation={[-0.15, 0, 0]} material={wood}><boxGeometry args={[2, 0.12, 0.04]} /></mesh>)}
    {[-0.85, 0.85].map((x) => <mesh key={x} position={[x, 0.22, 0]} material={steel}><boxGeometry args={[0.06, 0.45, 0.45]} /></mesh>)}
  </group>
);

/** Banknoter der kredser i en ring (antal styres af n, 0..N). */
export const BillRing: React.FC<{ center: [number, number, number]; t: number; n: number; r: number; speed: number; fall?: number }> = ({ center, t, n, r, speed, fall = 0 }) => {
  const tex = useMemo(() => billTex(), []);
  const N = 18;
  return (
    <group position={center}>
      {Array.from({ length: N }).map((_, i) => {
        const vis = clamp(n * N - i);
        if (vis <= 0) return null;
        const a = (i / N) * Math.PI * 2 + t * speed;
        const y = Math.sin(t * 2 + i) * 0.15 + (random(`by${i}`) - 0.5) * 0.4 - fall * (1 + random(`bf${i}`)) * 2;
        return (
          <mesh key={i} position={[Math.cos(a) * r, y, Math.sin(a) * r]} rotation={[0.3 + Math.sin(t * 3 + i) * 0.4, -a, Math.sin(t * 2 + i) * 0.5]} scale={vis}>
            <planeGeometry args={[0.36, 0.18]} />
            <meshStandardMaterial map={tex} side={THREE.DoubleSide} emissive="#6a5aa0" emissiveIntensity={0.25} />
          </mesh>
        );
      })}
    </group>
  );
};

/** Glødende slange der snor sig hen over asfalten. path: start/slut + bølge. */
export const Snake: React.FC<{ t: number; t0: number; from: [number, number]; to: [number, number]; color: string; op: number }> = ({ t, t0, from, to, color, op }) => {
  const k = clamp((t - t0) / 1.6);
  const seg = 26;
  const pts = useMemo(() => Array.from({ length: seg }), []);
  if (op <= 0 || t < t0) return null;
  const dir = new THREE.Vector2(to[0] - from[0], to[1] - from[1]);
  const len = dir.length();
  dir.normalize();
  const nrm = new THREE.Vector2(-dir.y, dir.x);
  return (
    <group>
      {pts.map((_, i) => {
        const u = k * len - i * 0.11;
        if (u < 0) return null;
        const w = Math.sin(u * 3.2 - t * 6) * 0.28;
        const x = from[0] + dir.x * u + nrm.x * w;
        const z = from[1] + dir.y * u + nrm.y * w;
        const r = i === 0 ? 0.085 : 0.07 * (1 - i / seg) + 0.02;
        return (
          <mesh key={i} position={[x, r, z]} scale={i === 0 ? [1, 0.8, 1.4] : 1}>
            <sphereGeometry args={[r, 12, 8]} />
            <meshStandardMaterial color="#0a2a12" emissive={color} emissiveIntensity={1.4} transparent opacity={op} roughness={0.3} />
          </mesh>
        );
      })}
    </group>
  );
};

/** Lille plante der vokser op gennem en revne i asfalten. */
export const Sprout: React.FC<{ pos: [number, number, number]; g: number }> = ({ pos, g }) =>
  g <= 0 ? null : (
    <group position={pos} scale={g}>
      <mesh position={[0, 0.12, 0]}><cylinderGeometry args={[0.008, 0.012, 0.24, 6]} /><meshStandardMaterial color="#5ab04a" emissive="#1a5a10" /></mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * 0.05, 0.2, 0]} rotation={[0, 0, -s * 0.9]} scale={[0.05, 0.012, 0.03]}><sphereGeometry args={[1, 10, 6]} /><meshStandardMaterial color="#6ad05a" emissive="#2a7a1a" /></mesh>
      ))}
      <mesh position={[0, 0.27, 0]}><sphereGeometry args={[0.035, 12, 8]} /><meshStandardMaterial color="#ffd23a" emissive="#ff9a1a" emissiveIntensity={0.8} /></mesh>
    </group>
  );

/** Ungdomsklub-pavillon med dør der kan sparkes op. door: 0 lukket .. 1 åben. */
export const Club: React.FC<{ pos: [number, number, number]; door: number; inside: number; signOn: THREE.Texture; signOff: THREE.Texture; sign: number; notice: THREE.Texture; closed: THREE.Texture; closedOp: number; lock: number }> = ({ pos, door, inside, signOn, signOff, sign, notice, closed, closedOp, lock }) => (
  <group position={pos}>
    <mesh position={[0, 1.6, -2.5]}><boxGeometry args={[8, 3.2, 5]} /><meshStandardMaterial color="#5a4a3e" roughness={0.9} /></mesh>
    <mesh position={[0, 3.3, -2.5]}><boxGeometry args={[8.4, 0.2, 5.4]} /><meshStandardMaterial color="#1a1a1e" /></mesh>
    {/* bræddede vinduer */}
    {[-2.6, 2.6].map((x) => (
      <group key={x} position={[x, 1.6, 0.02]}>
        <mesh><planeGeometry args={[1.8, 1.2]} /><meshStandardMaterial color="#0e1218" /></mesh>
        {[-0.3, 0, 0.3].map((y, i) => <mesh key={i} position={[0, y, 0.03]} rotation={[0, 0, (i - 1) * 0.08]}><boxGeometry args={[2.0, 0.22, 0.03]} /><meshStandardMaterial color="#7a5a3a" roughness={0.9} /></mesh>)}
      </group>
    ))}
    {/* skilt */}
    <mesh position={[0, 2.75, 0.06]}><planeGeometry args={[4.4, 1.1]} /><meshBasicMaterial map={signOff} toneMapped={false} /></mesh>
    <mesh position={[0, 2.75, 0.08]}><planeGeometry args={[4.4, 1.1]} /><meshBasicMaterial map={signOn} transparent opacity={sign} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} /></mesh>
    {/* lys indefra */}
    <mesh position={[0, 1.1, 0.012]}><planeGeometry args={[1.2, 2.2]} /><meshBasicMaterial color={new THREE.Color("#ffd9a0").multiplyScalar(0.05 + inside)} toneMapped={false} /></mesh>
    {/* dør (hængslet i venstre side) */}
    <group position={[-0.6, 1.1, 0.04]} rotation={[0, door * 1.7, 0]}>
      <mesh position={[0.6, 0, 0]}><boxGeometry args={[1.2, 2.2, 0.06]} /><meshStandardMaterial color="#3a4048" metalness={0.5} roughness={0.4} /></mesh>
      <mesh position={[0.6, 0.15, 0.04]}><planeGeometry args={[0.55, 0.73]} /><meshStandardMaterial map={notice} roughness={0.8} /></mesh>
      <mesh position={[1.05, -0.05, 0.06]}><boxGeometry args={[0.04, 0.2, 0.04]} /><meshStandardMaterial color="#c0c4cc" metalness={1} roughness={0.2} /></mesh>
      {/* kæde + hængelås */}
      {lock > 0 && (
        <group position={[1.05, -0.25, 0.1]} scale={lock}>
          <mesh rotation={[0, 0, 0.3]}><torusGeometry args={[0.18, 0.015, 6, 20]} /><meshStandardMaterial color="#b0b4bc" metalness={1} roughness={0.25} /></mesh>
          <mesh position={[0, -0.22, 0]}><boxGeometry args={[0.14, 0.12, 0.05]} /><meshStandardMaterial color="#c9a23a" metalness={1} roughness={0.25} /></mesh>
          <mesh position={[0, -0.14, 0]}><torusGeometry args={[0.045, 0.01, 6, 14, Math.PI]} /><meshStandardMaterial color="#b0b4bc" metalness={1} /></mesh>
        </group>
      )}
    </group>
    <Panel pos={[0, 2.05, 0.12]} w={1.6} h={0.5} tex={closed} op={closedOp} rot={[0, 0, -0.08]} lit={false} />
    {/* lysstråle ud af døren */}
    <mesh position={[0, 0.02, 2.2]} rotation={[-Math.PI / 2, 0, 0]}>
      <planeGeometry args={[1.6 + door * 1.2, 4.4]} />
      <meshBasicMaterial color="#ffcf8a" transparent opacity={0.35 * door * inside} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} />
    </mesh>
    <pointLight position={[0, 1.4, 1.0]} intensity={8 * door * inside} distance={8} decay={1.6} color="#ffcf8a" />
  </group>
);

/** Politibil (generisk, ingen logo – kun "POLITI" som tekst). */
export const PoliceCar: React.FC<{ pos: [number, number, number]; rotY: number; t: number; bar: number; text: THREE.Texture }> = ({ pos, rotY, t, bar, text }) => {
  const paint = useMemo(() => new THREE.MeshPhysicalMaterial({ color: "#e8eaee", metalness: 0.4, roughness: 0.3, clearcoat: 1 }), []);
  const blue = useMemo(() => new THREE.MeshPhysicalMaterial({ color: "#123a9a", metalness: 0.3, roughness: 0.3, clearcoat: 1 }), []);
  const glass = useMemo(() => new THREE.MeshPhysicalMaterial({ color: "#05070c", metalness: 0.9, roughness: 0.05 }), []);
  const ph = Math.floor(t * 8) % 2;
  return (
    <group position={pos} rotation={[0, rotY, 0]}>
      <mesh position={[0, 0.6, 0]} material={paint}><boxGeometry args={[1.85, 0.7, 4.6]} /></mesh>
      <mesh position={[0, 0.55, 0]} material={blue}><boxGeometry args={[1.87, 0.2, 4.3]} /></mesh>
      <mesh position={[0, 1.15, -0.3]} material={paint}><boxGeometry args={[1.65, 0.5, 2.4]} /></mesh>
      <mesh position={[0, 1.15, 0.92]} rotation={[-0.5, 0, 0]} material={glass}><boxGeometry args={[1.55, 0.5, 0.04]} /></mesh>
      {[-1, 1].map((s) => <mesh key={s} position={[s * 0.83, 1.15, -0.3]} material={glass}><boxGeometry args={[0.02, 0.42, 2.2]} /></mesh>)}
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * 0.94, 0.72, 0]} rotation={[0, (s * Math.PI) / 2, 0]}>
          <planeGeometry args={[2.4, 0.4]} />
          <meshBasicMaterial map={text} transparent toneMapped={false} />
        </mesh>
      ))}
      {[-0.85, 0.85].map((x) => [-1.45, 1.45].map((z) => (
        <mesh key={`${x}${z}`} position={[x, 0.33, z]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.33, 0.33, 0.25, 20]} /><meshStandardMaterial color="#060606" /></mesh>
      )))}
      {/* lysbjælke */}
      <mesh position={[0, 1.45, -0.3]}><boxGeometry args={[1.2, 0.1, 0.25]} /><meshStandardMaterial color="#1a1a1e" /></mesh>
      {[-1, 1].map((s) => (
        <mesh key={s} position={[s * 0.32, 1.53, -0.3]}>
          <boxGeometry args={[0.5, 0.1, 0.22]} />
          <meshBasicMaterial color={(ph === 0) === s > 0 && bar > 0 ? "#3a7aff" : "#0a1840"} toneMapped={false} />
        </mesh>
      ))}
      {/* forlygter */}
      {[-0.65, 0.65].map((x) => (
        <mesh key={x} position={[x, 0.7, 2.31]}><circleGeometry args={[0.13, 16]} /><meshBasicMaterial color="#fff6dc" toneMapped={false} /></mesh>
      ))}
      <mesh position={[0, 0.7, -2.31]} rotation={[0, Math.PI, 0]}><planeGeometry args={[1.6, 0.1]} /><meshBasicMaterial color="#ff2a3a" toneMapped={false} /></mesh>
    </group>
  );
};

/** Indgangsskiltet på to stolper. */
export const EstateSign: React.FC<{ pos: [number, number, number]; rotY?: number; tex: THREE.Texture; glow: number }> = ({ pos, rotY = 0, tex, glow }) => (
  <group position={pos} rotation={[0, rotY, 0]}>
    {[-1.3, 1.3].map((x) => <mesh key={x} position={[x, 1.0, -0.05]}><cylinderGeometry args={[0.05, 0.05, 2.0, 10]} /><meshStandardMaterial color="#6a6e76" metalness={0.8} roughness={0.35} /></mesh>)}
    <mesh position={[0, 1.75, 0]}><boxGeometry args={[3.0, 1.5, 0.06]} /><meshStandardMaterial color="#0a1e40" /></mesh>
    <mesh position={[0, 1.75, 0.035]}><planeGeometry args={[2.9, 1.42]} /><meshStandardMaterial map={tex} emissiveMap={tex} emissive="#ffffff" emissiveIntensity={0.15 + glow * 0.9} roughness={0.5} /></mesh>
    <pointLight position={[0, 1.8, 1.2]} intensity={3 * glow} distance={4} decay={2} color="#9ac0ff" />
  </group>
);
