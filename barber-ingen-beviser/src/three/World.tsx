import React, { useMemo } from "react";
import * as THREE from "three";
import { random } from "remotion";

/* Parkeringstaget P5 i København om natten. Enheder: meter. Dæk ved y=0, kameraet kigger mod -z (havnen). */

const concreteTex = (seed: number, lines: boolean) => {
  const S = 1024;
  const c = document.createElement("canvas"); c.width = S; c.height = S;
  const g = c.getContext("2d")!;
  g.fillStyle = "#3a3a3e"; g.fillRect(0, 0, S, S);
  for (let i = 0; i < 22000; i++) {
    const v = random(`c${seed}${i}`);
    g.fillStyle = `rgba(${v < 0.5 ? "0,0,0" : "255,255,255"},${0.03 + random(`ca${seed}${i}`) * 0.06})`;
    g.fillRect(random(`cx${seed}${i}`) * S, random(`cy${seed}${i}`) * S, 1 + random(`cw${seed}${i}`) * 4, 1 + random(`ch${seed}${i}`) * 3);
  }
  // pletter / olie / revner
  for (let i = 0; i < 26; i++) {
    const x = random(`ox${seed}${i}`) * S, y = random(`oy${seed}${i}`) * S, r = 20 + random(`or${seed}${i}`) * 70;
    const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, "rgba(10,10,14,0.35)"); gr.addColorStop(1, "rgba(10,10,14,0)");
    g.fillStyle = gr; g.fillRect(x - r, y - r, r * 2, r * 2);
  }
  g.strokeStyle = "rgba(0,0,0,0.35)"; g.lineWidth = 1.2;
  for (let i = 0; i < 14; i++) {
    let x = random(`rx${seed}${i}`) * S, y = random(`ry${seed}${i}`) * S; g.beginPath(); g.moveTo(x, y);
    for (let k = 0; k < 12; k++) { x += (random(`r1${seed}${i}${k}`) - 0.5) * 40; y += (random(`r2${seed}${i}${k}`) - 0.5) * 40; g.lineTo(x, y); }
    g.stroke();
  }
  if (lines) {
    // fuger (betonplader)
    g.strokeStyle = "rgba(0,0,0,0.5)"; g.lineWidth = 3;
    for (let k = 0; k <= S; k += 256) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k, S); g.stroke(); g.beginPath(); g.moveTo(0, k); g.lineTo(S, k); g.stroke(); }
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8;
  return t;
};

const facadeTex = (seed: number) => {
  const W = 256, H = 512;
  const c = document.createElement("canvas"); c.width = W; c.height = H;
  const e = document.createElement("canvas"); e.width = W; e.height = H;
  const g = c.getContext("2d")!, ge = e.getContext("2d")!;
  g.fillStyle = ["#2a2c34", "#3a2a26", "#262a30", "#34302a"][seed % 4]; g.fillRect(0, 0, W, H);
  ge.fillStyle = "#000"; ge.fillRect(0, 0, W, H);
  const cols = 5 + (seed % 3), rows = 14;
  for (let r = 0; r < rows; r++)
    for (let k = 0; k < cols; k++) {
      const x = 10 + k * ((W - 20) / cols), y = 10 + r * ((H - 20) / rows), w = (W - 20) / cols - 10, h = (H - 20) / rows - 12;
      const lit = random(`fl${seed}${r}${k}`) < 0.34;
      g.fillStyle = lit ? "#ffd08a" : "#10141c"; g.fillRect(x, y, w, h);
      if (lit) { ge.fillStyle = random(`fw${seed}${r}${k}`) < 0.8 ? "#ffb45a" : "#9cc4ff"; ge.fillRect(x, y, w, h); }
    }
  const t1 = new THREE.CanvasTexture(c); t1.colorSpace = THREE.SRGBColorSpace;
  const t2 = new THREE.CanvasTexture(e); t2.colorSpace = THREE.SRGBColorSpace;
  return { map: t1, emissive: t2 };
};

export const PARKING_SPOTS: [number, number][] = [];
for (let i = -3; i <= 4; i++) PARKING_SPOTS.push([i * 2.6 - 0.6, -13.8]);

/** Selve taget: beton, P-striber, brystning, lygtepæle, trappetårn. lamps = 0..1 pr. lygte (kæde der slukker). */
export const Deck: React.FC<{ t: number; lampOn: (i: number) => number; route: number; lampHue: string }> = ({ lampOn, route, lampHue }) => {
  const floor = useMemo(() => {
    const m = new THREE.MeshStandardMaterial({ map: concreteTex(1, true), roughness: 0.38, metalness: 0.1, color: "#d8d8e0" });
    m.map!.repeat.set(8, 8);
    return m;
  }, []);
  const wall = useMemo(() => {
    const m = new THREE.MeshStandardMaterial({ map: concreteTex(2, false), roughness: 0.9, color: "#8a8a90" });
    m.map!.repeat.set(4, 1);
    return m;
  }, []);
  const paint = useMemo(() => new THREE.MeshStandardMaterial({ color: "#e8e2cc", roughness: 0.6 }), []);
  const yellow = useMemo(() => new THREE.MeshStandardMaterial({ color: "#e8b41a", roughness: 0.6 }), []);
  const pole = useMemo(() => new THREE.MeshStandardMaterial({ color: "#2a2e36", metalness: 0.6, roughness: 0.4 }), []);
  const lamps: [number, number][] = [[-6.5, 1], [6.5, 1], [-6.5, -6], [6.5, -6], [-6.5, -13], [6.5, -13], [0.5, -17.2]];
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -6]} material={floor} receiveShadow>
        <planeGeometry args={[40, 40]} />
      </mesh>
      {/* P-båse mod havnen */}
      {PARKING_SPOTS.map(([x, z], i) => (
        <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[x - 1.3, 0.004, z]} material={paint}>
          <planeGeometry args={[0.1, 5]} />
        </mesh>
      ))}
      {/* kørebane-pile og gule kantstriber */}
      {[-1, 1].map((s) => (
        <mesh key={s} rotation={[-Math.PI / 2, 0, 0]} position={[s * 7.0, 0.004, -6]} material={yellow}>
          <planeGeometry args={[0.14, 26]} />
        </mesh>
      ))}
      {/* "beregnet" rute – lysende linjer der tegnes på gulvet */}
      {route > 0 &&
        [
          [[-2.6, -6.4], [-2.6, -3.0], [2.4, -3.0], [2.4, -8.0], [5.8, -8.0], [5.8, -15.5]],
          [[-2.6, -6.4], [0.4, -9.6], [0.4, -15.5]],
        ].map((path, pi) => {
          const segs: React.ReactNode[] = [];
          let acc = 0;
          const tot = path.slice(1).reduce((s, p, i) => s + Math.hypot(p[0] - path[i][0], p[1] - path[i][1]), 0);
          const drawn = route * tot;
          for (let i = 1; i < path.length; i++) {
            const [x0, z0] = path[i - 1], [x1, z1] = path[i];
            const L = Math.hypot(x1 - x0, z1 - z0);
            const vis = Math.max(0, Math.min(L, drawn - acc));
            acc += L;
            if (vis <= 0) continue;
            const ux = (x1 - x0) / L, uz = (z1 - z0) / L;
            segs.push(
              <mesh key={i} position={[x0 + (ux * vis) / 2, 0.012, z0 + (uz * vis) / 2]} rotation={[-Math.PI / 2, 0, Math.atan2(ux, uz)]}>
                <planeGeometry args={[0.16, vis]} />
                <meshBasicMaterial color={pi ? "#ff4fb8" : "#7af0ff"} toneMapped={false} />
              </mesh>,
            );
          }
          return <group key={pi}>{segs}</group>;
        })}
      {/* brystning ud mod byen + sidevægge */}
      <mesh position={[0, 0.55, -18]} material={wall}><boxGeometry args={[18, 1.1, 0.3]} /></mesh>
      <mesh position={[0, 1.12, -18]} material={pole}><boxGeometry args={[18, 0.05, 0.08]} /></mesh>
      <mesh position={[-8, 0.55, -6]} material={wall}><boxGeometry args={[0.3, 1.1, 24]} /></mesh>
      {/* "den anden væg": ventilationshus i højre side */}
      <mesh position={[8.2, 1.7, -10]} material={wall}><boxGeometry args={[1.4, 3.4, 12]} /></mesh>
      {/* lygtepæle */}
      {lamps.map(([x, z], i) => {
        const on = lampOn(i);
        const s = x > 0 ? -1 : 1;
        return (
          <group key={i} position={[x, 0, z]}>
            <mesh position={[0, 3, 0]} material={pole}><cylinderGeometry args={[0.06, 0.09, 6, 12]} /></mesh>
            <mesh position={[s * 0.45, 5.95, 0]} material={pole}><boxGeometry args={[1, 0.08, 0.08]} /></mesh>
            <mesh position={[s * 0.9, 5.85, 0]}><boxGeometry args={[0.5, 0.1, 0.24]} /><meshBasicMaterial color={on > 0.5 ? lampHue : "#1a1814"} toneMapped={false} /></mesh>
            {i < 6 && <spotLight position={[s * 0.9, 5.8, 0]} target-position={[x + s * 2.4, 0, z]} angle={0.9} penumbra={0.7} intensity={140 * on} distance={18} decay={1.5} color={lampHue} />}
          </group>
        );
      })}
    </group>
  );
};

/** Trappe/elevatortårn med dør, keypad og etage-display. */
export const Tower: React.FC<{ door: number; keypad: THREE.Texture; level: THREE.Texture; doorLight: number; levelDim?: number }> = ({ door, keypad, level, doorLight, levelDim = 1 }) => {
  const wall = useMemo(() => {
    const m = new THREE.MeshStandardMaterial({ map: concreteTex(3, false), roughness: 0.85, color: "#b0aca4" });
    m.map!.repeat.set(2, 2);
    return m;
  }, []);
  const steel = useMemo(() => new THREE.MeshPhysicalMaterial({ color: "#5a6270", metalness: 0.8, roughness: 0.35, clearcoat: 0.4 }), []);
  return (
    <group position={[-2.6, 0, -11]}>
      <mesh position={[0, 1.7, 0]} material={wall}><boxGeometry args={[4.2, 3.4, 4]} /></mesh>
      <mesh position={[0, 3.46, 0]}><boxGeometry args={[4.4, 0.12, 4.2]} /><meshStandardMaterial color="#1a1c20" /></mesh>
      {/* dørkarm */}
      <mesh position={[0, 1.15, 2.02]}><boxGeometry args={[1.3, 2.35, 0.04]} /><meshStandardMaterial color="#0a0a0c" /></mesh>
      {/* indvendigt lys */}
      <mesh position={[0, 1.1, 2.0]}><planeGeometry args={[1.12, 2.2]} /><meshBasicMaterial color="#ffe6b8" toneMapped={false} /></mesh>
      <pointLight position={[0, 1.5, 2.6]} intensity={6 * doorLight} distance={6} decay={1.6} color="#ffd8a0" />
      {/* døren svinger op omkring hængslet */}
      <group position={[-0.56, 0, 2.06]} rotation={[0, -door * 1.6, 0]}>
        <mesh position={[0.56, 1.1, 0]} material={steel}><boxGeometry args={[1.12, 2.2, 0.06]} /></mesh>
        <mesh position={[1.0, 1.05, 0.05]} material={steel}><boxGeometry args={[0.04, 0.3, 0.04]} /></mesh>
        <mesh position={[0.56, 1.8, 0.035]}><planeGeometry args={[0.5, 0.18]} /><meshBasicMaterial color="#c8202a" /></mesh>
      </group>
      {/* etage-display over døren */}
      <mesh position={[0, 2.62, 2.03]}><planeGeometry args={[0.7, 0.35]} /><meshBasicMaterial map={level} toneMapped={false} color={new THREE.Color(levelDim, levelDim, levelDim)} /></mesh>
      {/* keypad */}
      <group position={[1.05, 1.32, 2.03]}>
        <mesh position={[0, 0, -0.01]}><boxGeometry args={[0.24, 0.36, 0.03]} /><meshStandardMaterial color="#121418" metalness={0.6} roughness={0.3} /></mesh>
        <mesh position={[0, 0, 0.007]}><planeGeometry args={[0.2, 0.32]} /><meshBasicMaterial map={keypad} toneMapped={false} /></mesh>
      </group>
      {/* skilt */}
      <mesh position={[-1.5, 2.62, 2.02]}><planeGeometry args={[0.7, 0.35]} /><meshBasicMaterial color="#1a4aa8" /></mesh>
    </group>
  );
};

/** Skyline + havn (MOLO) bag brystningen. */
export const Skyline: React.FC<{ glow: number; police: number; t: number }> = ({ glow, police, t }) => {
  const texes = useMemo(() => Array.from({ length: 6 }).map((_, i) => facadeTex(i)), []);
  const mats = useMemo(() => texes.map((x) => new THREE.MeshStandardMaterial({ map: x.map, emissiveMap: x.emissive, emissive: new THREE.Color("#ffffff"), emissiveIntensity: 1.2, roughness: 0.9 })), [texes]);
  mats.forEach((m) => (m.emissiveIntensity = 1.2 * glow));
  const blds = useMemo(
    () =>
      Array.from({ length: 34 }).map((_, i) => {
        const row = i % 2;
        const x = -60 + (i / 34) * 120 + (random(`bx${i}`) - 0.5) * 4;
        const z = -45 - row * 22 - random(`bz${i}`) * 8;
        const h = 18 + random(`bh${i}`) * 26 + (Math.abs(x) < 12 ? 10 : 0);
        const w = 5 + random(`bw${i}`) * 6;
        return { x, z, h, w, m: i % 6 };
      }),
    [],
  );
  return (
    <group>
      {blds.map((b, i) => (
        <mesh key={i} position={[b.x, b.h / 2 - 26, b.z]} material={mats[b.m]}>
          <boxGeometry args={[b.w, b.h, 5]} />
        </mesh>
      ))}
      {/* havnevand */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -24, -38]}>
        <planeGeometry args={[200, 30]} />
        <meshStandardMaterial color="#05080e" roughness={0.08} metalness={0.9} />
      </mesh>
      {/* havnekraner */}
      {[-22, 18].map((x, i) => (
        <group key={i} position={[x, -24, -40 - i * 6]}>
          <mesh position={[0, 15, 0]}><boxGeometry args={[0.8, 30, 0.8]} /><meshStandardMaterial color="#1a1c24" /></mesh>
          <mesh position={[i ? -6 : 6, 29, 0]}><boxGeometry args={[16, 0.8, 0.8]} /><meshStandardMaterial color="#1a1c24" /></mesh>
          <mesh position={[i ? -13 : 13, 29.6, 0]}><sphereGeometry args={[0.4, 10, 8]} /><meshBasicMaterial color={Math.sin(t * 3 + i) > 0 ? "#ff2a2a" : "#3a0a0a"} toneMapped={false} /></mesh>
        </group>
      ))}
      {/* politilys nedefra gaden */}
      {police > 0 && (
        <>
          <pointLight position={[-4, -2, -22]} intensity={60 * police * (Math.sin(t * 18) > 0 ? 1 : 0.1)} distance={30} decay={1.4} color="#2a5aff" />
          <pointLight position={[5, -2, -22]} intensity={60 * police * (Math.sin(t * 18) > 0 ? 0.1 : 1)} distance={30} decay={1.4} color="#ff2a3a" />
        </>
      )}
    </group>
  );
};

/** Sort sedan "Mercer" (kun tekst, intet logo) med bagagerum + anlæg. */
export const Sedan: React.FC<{ pos: [number, number, number]; trunk: number; bass: number; lights: number; sweep: number; brake: number }> = ({ pos, trunk, bass, lights, sweep, brake }) => {
  const paint = useMemo(() => new THREE.MeshPhysicalMaterial({ color: "#3a4256", metalness: 0.55, roughness: 0.28, clearcoat: 1, clearcoatRoughness: 0.08 }), []);
  const glass = useMemo(() => new THREE.MeshPhysicalMaterial({ color: "#04060a", metalness: 0.9, roughness: 0.04 }), []);
  const chrome = useMemo(() => new THREE.MeshStandardMaterial({ color: "#dfe3ec", metalness: 1, roughness: 0.1 }), []);
  const cone = useMemo(() => new THREE.MeshStandardMaterial({ color: "#1a1a1e", roughness: 0.6 }), []);
  return (
    <group position={pos}>
      {/* karosseri: lav, lang sedan, front mod -z */}
      <mesh position={[0, 0.62, 0]} material={paint}><boxGeometry args={[1.9, 0.6, 4.9]} /></mesh>
      <mesh position={[0, 0.55, -2.35]} material={paint} rotation={[0.25, 0, 0]}><boxGeometry args={[1.86, 0.36, 0.5]} /></mesh>
      <mesh position={[0, 1.13, 0.15]} material={paint}><boxGeometry args={[1.7, 0.46, 2.4]} /></mesh>
      <mesh position={[0, 1.12, -1.2]} rotation={[0.7, 0, 0]} material={glass}><boxGeometry args={[1.62, 0.04, 0.8]} /></mesh>
      <mesh position={[0, 1.12, 1.5]} rotation={[-0.75, 0, 0]} material={glass}><boxGeometry args={[1.62, 0.04, 0.72]} /></mesh>
      {[-1, 1].map((s) => <mesh key={s} position={[s * 0.86, 1.14, 0.15]} material={glass}><boxGeometry args={[0.02, 0.38, 2.2]} /></mesh>)}
      {/* lys-sweep hen over lakken */}
      {sweep > 0 && sweep < 1 && (
        <mesh position={[0.96, 0.75, 2.6 - sweep * 5.2]}><boxGeometry args={[0.01, 0.6, 0.35]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.8} toneMapped={false} /></mesh>
      )}
      {/* hjul med fælge */}
      {[-1, 1].map((x) => [-1.55, 1.5].map((z) => (
        <group key={`${x}${z}`} position={[x * 0.92, 0.36, z]}>
          <mesh rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.36, 0.36, 0.26, 32]} /><meshStandardMaterial color="#050505" roughness={0.85} /></mesh>
          {Array.from({ length: 5 }).map((_, k) => (
            <mesh key={k} position={[x * 0.135, 0, 0]} rotation={[(k / 5) * Math.PI * 2, 0, 0]} material={chrome}><boxGeometry args={[0.02, 0.4, 0.05]} /></mesh>
          ))}
        </group>
      )))}
      {/* forlygter */}
      {[-0.7, 0.7].map((x) => (
        <mesh key={x} position={[x, 0.72, -2.46]}><boxGeometry args={[0.4, 0.08, 0.02]} /><meshBasicMaterial color={lights > 0.2 ? "#f4f8ff" : "#555"} toneMapped={false} /></mesh>
      ))}
      <spotLight position={[0, 0.8, -2.6]} target-position={[pos[0] * 0 + 0, 0, -12]} angle={0.5} penumbra={0.5} intensity={40 * lights} distance={20} decay={1.4} color="#eef4ff" />
      {/* baglygter (bjælke) */}
      <mesh position={[0, 0.82, 2.46]}><boxGeometry args={[1.7, 0.07, 0.02]} /><meshBasicMaterial color={brake > 0.3 ? "#ff2030" : "#6a0a10"} toneMapped={false} /></mesh>
      <pointLight position={[0, 0.8, 2.9]} intensity={3 + brake * 6} distance={4} color="#ff2a30" />
      {/* "MERCER" tekst på bagklappen (ingen logo) */}
      {/* bagklap + anlæg */}
      <group position={[0, 0.93, 1.9]} rotation={[-trunk * 1.25, 0, 0]}>
        <mesh position={[0, 0, 0.3]} material={paint}><boxGeometry args={[1.7, 0.05, 0.62]} /></mesh>
      </group>
      {trunk > 0.05 && (
        <group position={[0, 0.78, 1.95]}>
          <mesh position={[0, 0, -0.15]}><boxGeometry args={[1.6, 0.34, 0.08]} /><meshStandardMaterial color="#141416" roughness={0.8} /></mesh>
          {[-0.5, 0, 0.5].map((x, i) => (
            <group key={x} position={[x, 0, -0.1]}>
              <mesh rotation={[Math.PI / 2, 0, 0]} material={cone}><cylinderGeometry args={[0.14, 0.14, 0.02, 32]} /></mesh>
              <mesh position={[0, 0, 0.01 + bass * 0.03 * (i === 1 ? 1.4 : 1)]} rotation={[Math.PI / 2, 0, 0]} material={chrome}><cylinderGeometry args={[0.05, 0.05, 0.02, 20]} /></mesh>
              <mesh position={[0, 0, 0.012]} rotation={[0, 0, 0]}><ringGeometry args={[0.13, 0.145, 32]} /><meshBasicMaterial color="#7af0ff" transparent opacity={0.3 + bass * 0.7} toneMapped={false} /></mesh>
            </group>
          ))}
          <pointLight position={[0, 0.2, 0.4]} intensity={2 + bass * 5} distance={3} color="#7af0ff" />
        </group>
      )}
    </group>
  );
};

/** Faldende fjer (InstancedMesh). */
export const Feathers: React.FC<{ t: number; t0: number; amount: number; center: [number, number, number] }> = ({ t, t0, amount, center }) => {
  const N = 90;
  const geo = useMemo(() => {
    const s = new THREE.Shape();
    s.moveTo(0, -0.09); s.quadraticCurveTo(0.035, -0.02, 0.012, 0.09); s.quadraticCurveTo(0, 0.1, -0.012, 0.09); s.quadraticCurveTo(-0.03, -0.02, 0, -0.09);
    return new THREE.ShapeGeometry(s, 8);
  }, []);
  const mat = useMemo(() => new THREE.MeshBasicMaterial({ color: "#eef4ff", side: THREE.DoubleSide, transparent: true, opacity: 0.92, toneMapped: false }), []);
  const mesh = useMemo(() => new THREE.InstancedMesh(geo, mat, N), [geo, mat]);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), p = new THREE.Vector3(), sc = new THREE.Vector3(1.6, 1.6, 1.6);
  for (let i = 0; i < N; i++) {
    const k = t - t0 - random(`fd${i}`) * 1.6;
    const on = i < N * amount && k > 0;
    const fall = k * (0.45 + random(`fs${i}`) * 0.3);
    p.set(center[0] + (random(`fx${i}`) - 0.5) * 4 + Math.sin(k * 2.1 + i) * 0.25, center[1] + 3.2 - fall, center[2] + (random(`fz${i}`) - 0.5) * 3);
    e.set(Math.sin(k * 2 + i) * 0.9, k * 1.3 + i, Math.cos(k * 1.7 + i) * 0.8); q.setFromEuler(e);
    m.compose(on && p.y > 0.02 ? p : p.set(0, -99, 0), q, sc);
    mesh.setMatrixAt(i, m);
  }
  mesh.instanceMatrix.needsUpdate = true;
  return <primitive object={mesh} />;
};

/** Evidens-markører 1–16 (gule skilte). vis(i) = 0..1 skala. */
export const Markers: React.FC<{ texes: THREE.Texture[]; vis: (i: number) => number; spin: number; t: number }> = ({ texes, vis, spin, t }) => (
  <group>
    {texes.map((tx, i) => {
      const v = vis(i);
      if (v <= 0.001) return null;
      const x = -1.4 + (i % 4) * 1.25, z = -2.2 - Math.floor(i / 4) * 1.15;
      return (
        <group key={i} position={[x, 0, z]} scale={v} rotation={[0, spin * Math.sin(t * 2 + i) * 0.8 + (random(`mr${i}`) - 0.5) * 0.5, 0]}>
          {[-1, 1].map((s) => (
            <mesh key={s} position={[0, 0.13, s * 0.06]} rotation={[s * 0.42, s > 0 ? 0 : Math.PI, 0]}>
              <planeGeometry args={[0.2, 0.28]} />
              <meshStandardMaterial map={tx} roughness={0.5} side={THREE.DoubleSide} emissive={new THREE.Color("#3a2a00")} />
            </mesh>
          ))}
        </group>
      );
    })}
  </group>
);

/** Jenga-tårn af "pinde" der vælter. */
export const Jenga: React.FC<{ fall: number; pos: [number, number, number] }> = ({ fall, pos }) => {
  const wood = useMemo(() => new THREE.MeshStandardMaterial({ color: "#d8b07a", roughness: 0.7 }), []);
  const items: React.ReactNode[] = [];
  for (let lv = 0; lv < 12; lv++)
    for (let k = 0; k < 3; k++) {
      const rot = lv % 2 ? Math.PI / 2 : 0;
      const off = (k - 1) * 0.052;
      const f = Math.max(0, fall - lv * 0.02);
      const dx = f * f * (0.5 + random(`jx${lv}${k}`)) * (lv / 12) * 1.4;
      const dy = -f * f * lv * 0.052 * 0.9;
      items.push(
        <mesh key={`${lv}${k}`} material={wood} position={[(rot ? off : 0) + dx, 0.016 + lv * 0.032 + dy * (1 - 0.02), (rot ? 0 : off) + f * (random(`jz${lv}${k}`) - 0.5) * 0.4]} rotation={[f * random(`ja${lv}${k}`) * 2, rot + f * random(`jb${lv}${k}`) * 2, f * (lv / 12) * 1.4]}>
          <boxGeometry args={[0.15, 0.03, 0.05]} />
        </mesh>,
      );
    }
  return <group position={pos} scale={1.6}>{items}</group>;
};

/** Stativ med jakker på bøjler, der svinger. */
export const Rack: React.FC<{ t: number; swing: number; pos: [number, number, number] }> = ({ t, swing, pos }) => {
  const metal = useMemo(() => new THREE.MeshStandardMaterial({ color: "#c8ccd4", metalness: 1, roughness: 0.2 }), []);
  const cols = ["#d8d4cc", "#1a1a20", "#7a1a22", "#2a3a5a"];
  return (
    <group position={pos}>
      {[-0.7, 0.7].map((x) => <mesh key={x} position={[x, 0.85, 0]} material={metal}><cylinderGeometry args={[0.02, 0.02, 1.7, 8]} /></mesh>)}
      <mesh position={[0, 1.7, 0]} rotation={[0, 0, Math.PI / 2]} material={metal}><cylinderGeometry args={[0.02, 0.02, 1.5, 8]} /></mesh>
      {cols.map((c, i) => (
        <group key={i} position={[-0.5 + i * 0.33, 1.7, 0]} rotation={[0, 0.2, Math.sin(t * 4 + i * 1.3) * 0.25 * swing]}>
          <mesh position={[0, -0.05, 0]} material={metal}><torusGeometry args={[0.04, 0.006, 6, 16, Math.PI]} /></mesh>
          <mesh position={[0, -0.42, 0]} scale={[1, 1, 0.45]}><cylinderGeometry args={[0.13, 0.2, 0.62, 24]} /><meshPhysicalMaterial color={c} roughness={0.5} sheen={0.6} clearcoat={0.2} /></mesh>
          <mesh position={[0, -0.12, 0]} scale={[1, 0.4, 0.45]}><sphereGeometry args={[0.15, 20, 10]} /><meshPhysicalMaterial color={c} roughness={0.5} sheen={0.6} /></mesh>
        </group>
      ))}
    </group>
  );
};
