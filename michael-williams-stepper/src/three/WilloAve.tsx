import React, { useMemo } from "react";
import * as THREE from "three";
import { random } from "remotion";
import { canvasTex } from "./tex";

/**
 * "Willo Ave" – villavej om natten (inspireret af Stepper-coveret, ikke kopieret):
 * høj liguster-hæk, stort fyrretræ der hænger ud over vejen, gadelampe med natrium-lys,
 * gadeskilt, villaer bag hækken, indkørsel med garage (= studiet), kantsten, rist, våd asfalt.
 * Hovedpersonen står i (0,0,0) og kigger mod +z (vejen).
 */

export const SpotT: React.FC<{ pos: [number, number, number]; target: [number, number, number]; color: string; intensity: number; angle?: number; penumbra?: number; distance?: number; decay?: number }> = ({ pos, target, color, intensity, angle = 0.6, penumbra = 0.6, distance = 14, decay = 1.6 }) => {
  const tgt = useMemo(() => new THREE.Object3D(), []);
  tgt.position.set(...target);
  return (
    <group>
      <primitive object={tgt} />
      <spotLight position={pos} target={tgt} color={color} intensity={intensity} angle={angle} penumbra={penumbra} distance={distance} decay={decay} />
    </group>
  );
};

const noiseTex = (w: number, h: number, base: string, dots: [string, number, number][], n: number, seed: string, repeat: [number, number]) => {
  const t = canvasTex(w, h, (g) => {
    g.fillStyle = base; g.fillRect(0, 0, w, h);
    for (let i = 0; i < n; i++) {
      const [c, a, s] = dots[i % dots.length];
      g.globalAlpha = a * (0.5 + random(`${seed}a${i}`) * 0.5);
      g.fillStyle = c;
      const r = s * (0.4 + random(`${seed}s${i}`));
      g.beginPath(); g.ellipse(random(`${seed}x${i}`) * w, random(`${seed}y${i}`) * h, r, r * (0.5 + random(`${seed}e${i}`) * 0.6), random(`${seed}r${i}`) * 3, 0, Math.PI * 2); g.fill();
    }
    g.globalAlpha = 1;
  });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat);
  return t;
};

/** Villa-facade med vinduer (map + emissive). */
const villaTex = (seed: number, fam: boolean) => {
  const W = 512, H = 256;
  const c = document.createElement("canvas"); c.width = W; c.height = H;
  const e = document.createElement("canvas"); e.width = W; e.height = H;
  const g = c.getContext("2d")!, ge = e.getContext("2d")!;
  g.fillStyle = ["#6a5a4a", "#4a4e56", "#7a6a5a"][seed % 3]; g.fillRect(0, 0, W, H);
  ge.fillStyle = "#000"; ge.fillRect(0, 0, W, H);
  for (let y = 0; y < H; y += 10) for (let x = ((y / 10) % 2) * 12; x < W; x += 24) { g.fillStyle = `rgba(0,0,0,${0.08 + random(`vb${seed}${x}${y}`) * 0.12})`; g.fillRect(x, y, 22, 8); }
  const wins = [[60, 70], [200, 70], [340, 70], [440, 140]];
  wins.forEach(([x, y], i) => {
    const lit = fam ? i === 1 || i === 3 : random(`vl${seed}${i}`) < 0.6;
    g.fillStyle = "#d8d2c6"; g.fillRect(x - 5, y - 5, 90, 110);
    g.fillStyle = lit ? "#ffcf86" : "#141c2c"; g.fillRect(x, y, 80, 100);
    if (lit) {
      ge.fillStyle = "#ffb257"; ge.fillRect(x, y, 80, 100);
      g.fillStyle = "#a8502a"; g.fillRect(x, y, 14, 100); g.fillRect(x + 66, y, 14, 100);
      ge.fillStyle = "#5a2208"; ge.fillRect(x, y, 14, 100); ge.fillRect(x + 66, y, 14, 100);
    }
    g.fillStyle = "#d8d2c6"; g.fillRect(x + 38, y, 4, 100); ge.fillStyle = "#000"; ge.fillRect(x + 38, y, 4, 100);
  });
  const a = new THREE.CanvasTexture(c); a.colorSpace = THREE.SRGBColorSpace;
  const b = new THREE.CanvasTexture(e); b.colorSpace = THREE.SRGBColorSpace;
  return { map: a, em: b };
};

export type WorldState = {
  t: number;
  lamp: number; // gadelampe 0..1
  windows: number; // villavinduer 0..1
  garage: number; // garageport 0 = lukket, 1 = åben
  studio: number; // studielys 0..1
  rec: number; // REC-lampe 0..1
  wet: number;
  pulse: number; // lampe-puls
};

export const WilloAve: React.FC<WorldState> = ({ t, lamp, windows, garage, studio, rec, wet, pulse }) => {
  const tx = useMemo(() => {
    const leaf = noiseTex(512, 512, "#1d3a1a", [["#3e6a2a", 0.6, 10], ["#0c1e0c", 0.7, 12], ["#6a9a3a", 0.35, 6], ["#2a4a1e", 0.6, 14]], 5200, "hk", [6, 1]);
    const leafB = noiseTex(512, 512, "#1d3a1a", [["#3e6a2a", 0.6, 10], ["#0c1e0c", 0.7, 12], ["#6a9a3a", 0.35, 6]], 4000, "hk2", [1, 1]);
    const asph = noiseTex(512, 512, "#17191d", [["#2a2c32", 0.5, 2], ["#0a0b0e", 0.6, 3], ["#3a3c42", 0.3, 1.5]], 9000, "as", [8, 8]);
    const walk = noiseTex(512, 512, "#3a3630", [["#4a463e", 0.5, 2], ["#2a2620", 0.6, 3], ["#5a564c", 0.3, 1.5]], 8000, "wk", [10, 2]);
    const bark = noiseTex(128, 512, "#3a2a1e", [["#1a120c", 0.7, 6], ["#5a4632", 0.5, 4]], 1600, "bk", [1, 2]);
    const foam = canvasTex(256, 256, (g) => {
      g.fillStyle = "#1a1a1e"; g.fillRect(0, 0, 256, 256);
      for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) {
        const gr = g.createLinearGradient(x * 32, y * 32, x * 32 + 32, y * 32 + 32);
        const v = (x + y) % 2;
        gr.addColorStop(0, v ? "#3a3a44" : "#121216"); gr.addColorStop(1, v ? "#121216" : "#3a3a44");
        g.fillStyle = gr; g.fillRect(x * 32 + 1, y * 32 + 1, 30, 30);
      }
    });
    foam.wrapS = foam.wrapT = THREE.RepeatWrapping; foam.repeat.set(3, 2);
    const sign = canvasTex(512, 112, (g) => {
      g.fillStyle = "#1e4a5a"; g.beginPath(); g.roundRect(0, 0, 512, 112, 10); g.fill();
      g.strokeStyle = "#e8eef0"; g.lineWidth = 5; g.beginPath(); g.roundRect(8, 8, 496, 96, 8); g.stroke();
      g.fillStyle = "#f2f4f0"; g.font = "bold 64px Anton, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("13TH WILLO AVE.", 256, 60);
    });
    const recT = canvasTex(256, 96, (g) => {
      g.fillStyle = "#200404"; g.fillRect(0, 0, 256, 96);
      g.fillStyle = "#ff2a2a"; g.beginPath(); g.arc(52, 48, 22, 0, Math.PI * 2); g.fill();
      g.font = "bold 64px Anton, sans-serif"; g.textBaseline = "middle"; g.fillText("REC", 92, 52);
    });
    const v = [0, 1, 2].map((i) => villaTex(i, i === 1));
    return { leaf, leafB, asph, walk, bark, foam, sign, recT, v };
  }, []);

  const mats = useMemo(
    () => ({
      hedge: new THREE.MeshStandardMaterial({ map: tx.leaf, roughness: 0.95, color: "#ffffff" }),
      bush: new THREE.MeshStandardMaterial({ map: tx.leafB, roughness: 0.95 }),
      road: new THREE.MeshStandardMaterial({ map: tx.asph, roughness: 0.55, metalness: 0.15 }),
      walk: new THREE.MeshStandardMaterial({ map: tx.walk, roughness: 0.8 }),
      curb: new THREE.MeshStandardMaterial({ color: "#6a6860", roughness: 0.8 }),
      pole: new THREE.MeshStandardMaterial({ color: "#5a6068", metalness: 0.8, roughness: 0.35 }),
      bark: new THREE.MeshStandardMaterial({ map: tx.bark, roughness: 1 }),
      pine: new THREE.MeshStandardMaterial({ color: "#16301e", roughness: 0.9 }),
      pine2: new THREE.MeshStandardMaterial({ color: "#2a4a26", roughness: 0.9 }),
      roof: new THREE.MeshStandardMaterial({ color: "#1a1a20", roughness: 0.7 }),
      garage: new THREE.MeshStandardMaterial({ color: "#c8c4ba", roughness: 0.8 }),
      door: new THREE.MeshStandardMaterial({ color: "#d6d4ce", roughness: 0.6, metalness: 0.2 }),
      foam: new THREE.MeshStandardMaterial({ map: tx.foam, roughness: 1 }),
      grate: new THREE.MeshStandardMaterial({ color: "#121316", metalness: 0.7, roughness: 0.5 }),
    }),
    [tx],
  );
  mats.road.roughness = 0.5 - wet * 0.38;
  mats.road.metalness = 0.15 + wet * 0.35;
  const villaMats = useMemo(() => tx.v.map((v) => new THREE.MeshStandardMaterial({ map: v.map, emissiveMap: v.em, emissive: new THREE.Color("#ffffff"), emissiveIntensity: 1, roughness: 0.85 })), [tx]);
  villaMats.forEach((m) => (m.emissiveIntensity = 0.05 + windows * 1.1));

  // hæk-blade (instanser for volumen)
  const leaves = useMemo(() => {
    const geo = new THREE.IcosahedronGeometry(0.11, 0);
    const im = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ color: "#2e5424", roughness: 0.9, flatShading: true }), 1400);
    const m = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(), p = new THREE.Vector3(), c = new THREE.Color();
    for (let i = 0; i < 1400; i++) {
      let x = -12 + random(`lx${i}`) * 26;
      if (x > 2.6 && x < 4.4) x = 2.6 - random(`lq${i}`) * 0.3;
      const y = random(`ly${i}`) * 2.35;
      p.set(x, y, -1.6 + (random(`lz${i}`) - 0.3) * 0.12);
      q.setFromEuler(new THREE.Euler(random(`a${i}`) * 3, random(`b${i}`) * 3, 0));
      const k = 0.6 + random(`ls${i}`) * 0.9; s.set(k, k * 0.8, k);
      m.compose(p, q, s); im.setMatrixAt(i, m);
      c.setHSL(0.26 + random(`lh${i}`) * 0.06, 0.45, 0.14 + random(`ll${i}`) * 0.14); im.setColorAt(i, c);
    }
    return im;
  }, []);

  // fyrretræ: grene-klumper
  const pine = useMemo(() => {
    const geo = new THREE.SphereGeometry(1, 10, 6);
    const n = 160;
    const im = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ color: "#ffffff", roughness: 0.9, flatShading: true }), n);
    const m = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(), p = new THREE.Vector3(), c = new THREE.Color();
    for (let i = 0; i < n; i++) {
      const layer = i % 4;
      const ang = random(`pa${i}`) * Math.PI * 2;
      const r = 1 + random(`pr${i}`) * 4.2;
      p.set(-4.2 + Math.cos(ang) * r * 1.2 + 1.2, 5.4 + layer * 0.9 + random(`py${i}`) * 0.6 - r * 0.12, -3.2 + Math.sin(ang) * r * 0.9 + 0.8);
      q.setFromEuler(new THREE.Euler(0, ang, (random(`pz${i}`) - 0.5) * 0.3));
      s.set(0.9 + random(`ps${i}`) * 0.9, 0.22 + random(`pt${i}`) * 0.18, 0.7 + random(`pu${i}`) * 0.6);
      m.compose(p, q, s); im.setMatrixAt(i, m);
      c.setHSL(0.33 + random(`ph${i}`) * 0.05, 0.35, 0.09 + random(`pl${i}`) * 0.12); im.setColorAt(i, c);
    }
    return im;
  }, []);

  const lampC = new THREE.Color("#ffc46a").multiplyScalar(0.25 + lamp * (1 + pulse * 0.6));
  const doorY = garage * 2.2;
  return (
    <group>
      {/* vej, kantsten, fortov */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 6]} material={mats.road}><planeGeometry args={[60, 12]} /></mesh>
      <mesh position={[0, 0.06, 0.72]} material={mats.curb}><boxGeometry args={[60, 0.13, 0.16]} /></mesh>
      <mesh position={[0, 0.06, -0.45]} material={mats.walk}><boxGeometry args={[60, 0.12, 2.2]} /></mesh>
      {/* indkørsel */}
      <mesh position={[3.5, 0.065, -1.9]} material={mats.walk}><boxGeometry args={[1.8, 0.12, 1.6]} /></mesh>
      {/* rist i rendestenen */}
      <group position={[1.5, 0.004, 0.95]}>
        <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[0.5, 0.36]} /><meshBasicMaterial color="#020203" /></mesh>
        {Array.from({ length: 7 }).map((_, i) => (
          <mesh key={i} position={[-0.21 + i * 0.07, 0.01, 0]} material={mats.grate}><boxGeometry args={[0.025, 0.02, 0.36]} /></mesh>
        ))}
      </group>
      {/* hæk (to stykker med hul til indkørslen) */}
      <mesh position={[-4.7, 1.18, -2.0]} material={mats.hedge}><boxGeometry args={[14.6, 2.36, 0.8]} /></mesh>
      <mesh position={[9.2, 1.18, -2.0]} material={mats.hedge}><boxGeometry args={[9.6, 2.36, 0.8]} /></mesh>
      <primitive object={leaves} />
      {/* fyrretræ */}
      <group>
        <mesh position={[-4.2, 2.8, -3.2]} rotation={[0, 0, 0.06]} material={mats.bark}><cylinderGeometry args={[0.22, 0.34, 5.8, 14]} /></mesh>
        <mesh position={[-3.0, 5.3, -2.9]} rotation={[0.2, 0, -1.0]} material={mats.bark}><cylinderGeometry args={[0.07, 0.14, 2.8, 8]} /></mesh>
        <mesh position={[-5.4, 5.6, -3.3]} rotation={[0, 0, 1.1]} material={mats.bark}><cylinderGeometry args={[0.06, 0.12, 2.4, 8]} /></mesh>
        <primitive object={pine} />
      </group>
      {/* villaer bag hækken */}
      {[[-7, 0], [-0.5, 1], [9, 2]].map(([x, i]) => (
        <group key={i} position={[x, 0, -10]}>
          <mesh position={[0, 2.4, 0]} material={villaMats[i]}><boxGeometry args={[7, 4.8, 5]} /></mesh>
          <mesh position={[0, 5.6, 0]} rotation={[0, Math.PI / 4, 0]} scale={[1, 1, 1]} material={mats.roof}><coneGeometry args={[5.2, 2.0, 4]} /></mesh>
          <mesh position={[1.8, 5.8, 0.6]} material={mats.roof}><boxGeometry args={[0.5, 1.4, 0.5]} /></mesh>
        </group>
      ))}
      {/* garage = studie */}
      <group position={[3.5, 0, -4.42]}>
        <mesh position={[0, 1.4, -1.0]} material={mats.garage}><boxGeometry args={[3.2, 2.8, 0.2]} /></mesh>
        {[-1, 1].map((s) => (
          <mesh key={s} position={[s * 1.55, 1.4, 0.4]} material={mats.garage}><boxGeometry args={[0.2, 2.8, 2.8]} /></mesh>
        ))}
        <mesh position={[0, 2.9, 0.4]} material={mats.roof}><boxGeometry args={[3.5, 0.2, 3.1]} /></mesh>
        {/* indre: skum-vægge, mikrofon, REC */}
        <mesh position={[0, 1.4, -0.88]} material={mats.foam}><planeGeometry args={[2.9, 2.6]} /></mesh>
        {[-1, 1].map((s) => (
          <mesh key={s} position={[s * 1.43, 1.4, 0.4]} rotation={[0, -s * Math.PI / 2, 0]} material={mats.foam}><planeGeometry args={[2.6, 2.6]} /></mesh>
        ))}
        <group position={[0, 0, 0.2]}>
          <mesh position={[0, 0.8, 0]} material={mats.pole}><cylinderGeometry args={[0.015, 0.015, 1.6, 8]} /></mesh>
          <mesh position={[0, 0.02, 0]} material={mats.pole}><cylinderGeometry args={[0.2, 0.2, 0.02, 3]} /></mesh>
          <mesh position={[0, 1.62, 0.06]} rotation={[0.3, 0, 0]} material={mats.pole}><capsuleGeometry args={[0.045, 0.12, 6, 16]} /></mesh>
          <mesh position={[0, 1.62, 0.2]} rotation={[0.2, 0, 0]}><circleGeometry args={[0.12, 28]} /><meshStandardMaterial color="#101012" transparent opacity={0.6} side={THREE.DoubleSide} /></mesh>
          <mesh position={[0, 1.62, 0.2]} rotation={[0.2, 0, 0]}><torusGeometry args={[0.12, 0.006, 6, 28]} /><meshStandardMaterial color="#222" /></mesh>
        </group>
        <mesh position={[0, 2.45, -0.86]}><planeGeometry args={[0.6, 0.22]} /><meshBasicMaterial map={tx.recT} color={new THREE.Color("#ffffff").multiplyScalar(0.25 + rec * 0.9)} toneMapped={false} /></mesh>
        <pointLight position={[0, 2.2, 0.2]} intensity={6 * studio} distance={5} decay={2} color="#ff3a4a" />
        <pointLight position={[0, 1.5, 1.4]} intensity={3 * studio} distance={4} decay={2} color="#ffb070" />
        {/* rulleport */}
        {Array.from({ length: 8 }).map((_, i) => {
          const y = 0.15 + i * 0.32 + doorY;
          if (y > 2.9) return null;
          return <mesh key={i} position={[0, y, 1.78]} material={mats.door}><boxGeometry args={[2.9, 0.3, 0.05]} /></mesh>;
        })}
        <mesh position={[0, 2.75, 1.78]} material={mats.roof}><boxGeometry args={[3.1, 0.3, 0.15]} /></mesh>
        <pointLight position={[0, 2.7, 2.2]} intensity={1.5} distance={4} color="#ffd8a0" />
      </group>
      {/* gadelampe */}
      <group position={[2.9, 0, 0.45]}>
        <mesh position={[0, 2.8, 0]} material={mats.pole}><cylinderGeometry args={[0.05, 0.08, 5.6, 12]} /></mesh>
        <mesh position={[0, 5.55, 0.25]} rotation={[0.9, 0, 0]} material={mats.pole}><cylinderGeometry args={[0.03, 0.03, 0.7, 8]} /></mesh>
        <mesh position={[0, 5.72, 0.55]} material={mats.pole}><boxGeometry args={[0.22, 0.08, 0.42]} /></mesh>
        <mesh position={[0, 5.67, 0.55]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[0.18, 0.36]} /><meshBasicMaterial color={lampC} toneMapped={false} /></mesh>
        <SpotT pos={[0, 5.6, 0.55]} target={[-0.6, 0, 0.8]} color="#ffbf66" intensity={70 * lamp * (1 + pulse * 0.6)} angle={0.85} penumbra={0.7} distance={16} decay={1.5} />
      </group>
      {/* gadeskilt */}
      <group position={[-2.7, 0, 0.45]}>
        <mesh position={[0, 1.4, 0]} material={mats.pole}><cylinderGeometry args={[0.03, 0.03, 2.8, 10]} /></mesh>
        <mesh position={[0.62, 2.62, 0.02]}><planeGeometry args={[1.25, 0.27]} /><meshStandardMaterial map={tx.sign} roughness={0.4} metalness={0.3} side={THREE.DoubleSide} /></mesh>
      </group>
      {/* buske/små planter i fronten af hækken */}
      {[-6, -1.6, 2.2, 7].map((x, i) => (
        <mesh key={i} position={[x, 0.3, -1.25]} scale={[0.6, 0.4, 0.3]} material={mats.bush}><sphereGeometry args={[1, 12, 8]} /></mesh>
      ))}
    </group>
  );
};
