import React, { useMemo } from "react";
import * as THREE from "three";

/**
 * Generisk sølv naked-motorcykel (intet logo). Front mod -x, højde ~1.1 m, længde ~2.1 m.
 * light = forlygte (0..1), rpm = speedometer-nål 0..1, spin = hjulrotation (rad).
 */
export const Bike: React.FC<{ light: number; rpm?: number; spin?: number; dial?: THREE.Texture | null }> = ({ light, rpm = 0, spin = 0, dial = null }) => {
  const m = useMemo(
    () => ({
      paint: new THREE.MeshPhysicalMaterial({ color: "#b9c0cc", metalness: 0.85, roughness: 0.18, clearcoat: 1, clearcoatRoughness: 0.06 }),
      chrome: new THREE.MeshStandardMaterial({ color: "#e6e9ef", metalness: 1, roughness: 0.08 }),
      alu: new THREE.MeshStandardMaterial({ color: "#9aa0aa", metalness: 1, roughness: 0.3 }),
      dark: new THREE.MeshStandardMaterial({ color: "#1a1c22", metalness: 0.6, roughness: 0.45 }),
      tire: new THREE.MeshStandardMaterial({ color: "#0a0a0c", roughness: 0.85 }),
      seat: new THREE.MeshPhysicalMaterial({ color: "#0c0c0e", roughness: 0.5, clearcoat: 0.4 }),
      blue: new THREE.MeshStandardMaterial({ color: "#2a5aff", metalness: 0.7, roughness: 0.3 }),
      red: new THREE.MeshBasicMaterial({ color: "#ff2a2a", toneMapped: false }),
    }),
    [],
  );
  const wheel = (x: number) => (
    <group position={[x, 0.31, 0]} rotation={[0, 0, spin]}>
      <mesh material={m.tire}><torusGeometry args={[0.27, 0.06, 18, 48]} /></mesh>
      <mesh rotation={[Math.PI / 2, 0, 0]} material={m.alu}><cylinderGeometry args={[0.215, 0.215, 0.03, 40, 1, true]} /></mesh>
      {Array.from({ length: 6 }).map((_, i) => (
        <mesh key={i} rotation={[0, 0, (i / 6) * Math.PI * 2]} position={[0, 0, 0]} material={m.alu}>
          <boxGeometry args={[0.02, 0.42, 0.016]} />
        </mesh>
      ))}
      <mesh rotation={[Math.PI / 2, 0, 0]} material={m.chrome}><cylinderGeometry args={[0.04, 0.04, 0.12, 16]} /></mesh>
      {/* bremseskive */}
      <mesh position={[0, 0, 0.05]} rotation={[Math.PI / 2, 0, 0]} material={m.chrome}><cylinderGeometry args={[0.15, 0.15, 0.006, 32]} /></mesh>
    </group>
  );
  return (
    <group>
      {wheel(-0.72)}
      {wheel(0.7)}
      {/* forgaffel */}
      {[-1, 1].map((s) => (
        <mesh key={s} position={[-0.6, 0.66, s * 0.09]} rotation={[0, 0, -0.42]} material={m.chrome}><cylinderGeometry args={[0.024, 0.026, 0.78, 14]} /></mesh>
      ))}
      <mesh position={[-0.47, 0.98, 0]} rotation={[Math.PI / 2, 0, 0]} material={m.dark}><cylinderGeometry args={[0.03, 0.03, 0.22, 12]} /></mesh>
      {/* styr */}
      <mesh position={[-0.42, 1.06, 0]} rotation={[Math.PI / 2, 0, 0]} material={m.chrome}><cylinderGeometry args={[0.012, 0.012, 0.72, 10]} /></mesh>
      {[-1, 1].map((s) => (
        <group key={s}>
          <mesh position={[-0.42, 1.06, s * 0.33]} rotation={[Math.PI / 2, 0, 0]} material={m.seat}><cylinderGeometry args={[0.02, 0.02, 0.11, 10]} /></mesh>
          <mesh position={[-0.48, 1.16, s * 0.2]} rotation={[0, 0, 0.3]} material={m.chrome}><cylinderGeometry args={[0.006, 0.006, 0.18, 6]} /></mesh>
          <mesh position={[-0.52, 1.25, s * 0.22]} scale={[0.02, 0.035, 0.05]} material={m.dark}><sphereGeometry args={[1, 12, 8]} /></mesh>
          {/* blå bremsegreb (som på fotoet) */}
          <mesh position={[-0.47, 1.05, s * 0.26]} rotation={[0.3 * s, 0.4, 0]} material={m.blue}><boxGeometry args={[0.012, 0.012, 0.15]} /></mesh>
        </group>
      ))}
      {/* instrument + forlygte */}
      <group position={[-0.56, 1.05, 0]} rotation={[0, 0, 0.5]}>
        <mesh rotation={[0, 0, Math.PI / 2]} material={m.dark}><cylinderGeometry args={[0.075, 0.06, 0.06, 28]} /></mesh>
        <mesh position={[0.031, 0, 0]} rotation={[0, Math.PI / 2, 0]}>
          <circleGeometry args={[0.064, 32]} />
          <meshBasicMaterial map={dial} color={dial ? "#ffffff" : "#1a2a4a"} toneMapped={false} />
        </mesh>
        <mesh position={[0.034, 0, 0]} rotation={[-(rpm * 4.2 - 2.1) - Math.PI / 2, 0, 0]}>
          <group rotation={[0, 0, 0]}>
            <mesh position={[0, 0.026, 0]}><boxGeometry args={[0.003, 0.05, 0.004]} /><meshBasicMaterial color="#ff4a2a" toneMapped={false} /></mesh>
          </group>
        </mesh>
      </group>
      <group position={[-0.7, 0.9, 0]}>
        <mesh rotation={[0, 0, Math.PI / 2]} material={m.chrome}><cylinderGeometry args={[0.1, 0.085, 0.1, 32]} /></mesh>
        <mesh position={[-0.052, 0, 0]} rotation={[0, -Math.PI / 2, 0]}>
          <circleGeometry args={[0.088, 32]} />
          <meshBasicMaterial color={light > 0.05 ? new THREE.Color("#fff8e8").multiplyScalar(0.4 + light * 0.9) : "#2a2e36"} toneMapped={false} />
        </mesh>
      </group>
      {/* tank */}
      <mesh position={[-0.12, 0.92, 0]} scale={[0.36, 0.17, 0.2]} rotation={[0, 0, 0.12]} material={m.paint}><sphereGeometry args={[1, 40, 24]} /></mesh>
      <mesh position={[-0.1, 1.08, 0]} rotation={[0, 0, 0]} material={m.chrome}><cylinderGeometry args={[0.04, 0.04, 0.012, 20]} /></mesh>
      {/* sæde + hale */}
      <mesh position={[0.36, 0.9, 0]} scale={[0.3, 0.06, 0.14]} rotation={[0, 0, -0.08]} material={m.seat}><sphereGeometry args={[1, 28, 14]} /></mesh>
      <mesh position={[0.72, 0.94, 0]} scale={[0.26, 0.07, 0.1]} rotation={[0, 0, -0.22]} material={m.paint}><sphereGeometry args={[1, 28, 14]} /></mesh>
      <mesh position={[0.97, 1.0, 0]} rotation={[0, 0, Math.PI / 2]} material={m.red}><boxGeometry args={[0.05, 0.02, 0.12]} /></mesh>
      {/* gitter-ramme (trellis) */}
      {[-1, 1].map((s) =>
        [
          [[-0.45, 0.95], [0.2, 0.62]],
          [[-0.45, 0.85], [0.1, 0.45]],
          [[0.2, 0.62], [0.55, 0.85]],
          [[0.1, 0.45], [0.2, 0.62]],
        ].map(([a, b], i) => {
          const A = new THREE.Vector3(a[0], a[1], s * 0.12), B = new THREE.Vector3(b[0], b[1], s * 0.12);
          const d = B.clone().sub(A);
          const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize());
          return <mesh key={`${s}${i}`} position={A.clone().add(B).multiplyScalar(0.5)} quaternion={q} material={m.paint}><cylinderGeometry args={[0.022, 0.022, d.length(), 10]} /></mesh>;
        }),
      )}
      {/* motor */}
      <mesh position={[-0.12, 0.5, 0]} material={m.dark}><boxGeometry args={[0.36, 0.3, 0.24]} /></mesh>
      {[-0.2, -0.04].map((x) => (
        <mesh key={x} position={[x, 0.68, 0]} rotation={[0, 0, 0.3]} material={m.alu}><boxGeometry args={[0.12, 0.16, 0.2]} /></mesh>
      ))}
      {Array.from({ length: 5 }).map((_, i) => (
        <mesh key={i} position={[-0.12, 0.6 + i * 0.03, 0]} rotation={[0, 0, 0.3]} material={m.chrome}><boxGeometry args={[0.2, 0.006, 0.245]} /></mesh>
      ))}
      <mesh position={[-0.12, 0.5, 0.13]} rotation={[Math.PI / 2, 0, 0]} material={m.chrome}><cylinderGeometry args={[0.08, 0.08, 0.02, 28]} /></mesh>
      {/* udstødning */}
      <mesh position={[0.18, 0.32, 0.16]} rotation={[0, 0, 1.35]} material={m.chrome}><cylinderGeometry args={[0.025, 0.025, 0.6, 12]} /></mesh>
      <mesh position={[0.62, 0.48, 0.18]} rotation={[0, 0, 1.2]} material={m.chrome}><cylinderGeometry args={[0.065, 0.06, 0.42, 24]} /></mesh>
      <mesh position={[0.83, 0.56, 0.18]} rotation={[0, 0, 1.2]} material={m.dark}><cylinderGeometry args={[0.04, 0.04, 0.02, 16]} /></mesh>
      {/* bagsvinge + støddæmper */}
      <mesh position={[0.42, 0.42, 0.1]} rotation={[0, 0, 1.75]} material={m.alu}><boxGeometry args={[0.05, 0.56, 0.04]} /></mesh>
      <mesh position={[0.4, 0.62, 0]} rotation={[0, 0, -0.5]} material={m.blue}><cylinderGeometry args={[0.03, 0.03, 0.26, 12]} /></mesh>
      {/* forskærm */}
      <mesh position={[-0.72, 0.31, 0]} rotation={[0, 0, 0.3]} scale={[1, 1, 0.12 / 0.3]} material={m.paint}>
        <torusGeometry args={[0.32, 0.018, 6, 24, Math.PI * 0.55]} />
      </mesh>
      {/* forlygte-lys */}
      <spotLight position={[-0.8, 0.9, 0]} target-position={[-6, 0.2, 0]} angle={0.42} penumbra={0.5} intensity={40 * light} distance={16} decay={1.5} color="#fff2dc" />
    </group>
  );
};
