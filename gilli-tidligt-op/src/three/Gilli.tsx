import React, { useMemo } from "react";
import * as THREE from "three";
import { random } from "remotion";

/**
 * Original 3D-karakter med små hints fra kunstnerens foto (ikke en kopi af ansigtet):
 * kort fade med krøllet, mørk top, kraftig kæbe med skægstubbe, sort nylon-windbreaker med
 * hætte liggende på skuldrene og lynlås, guld-ur på venstre håndled, mørke bukser, sorte sneakers.
 * Enheder: meter, fødder ved y=0, front = +z.
 */

export type Pose = {
  walk?: number; // gang-fase (radianer); undefined = står stille
  walkAmt?: number; // 0..1
  arms?: "down" | "crossed" | "phone" | "pockets" | "watch";
  armsMix?: number; // 0..1 mellem "down" og arms
  yaw?: number; // hoved-drej
  pitch?: number; // hoved-nik (+ = ned)
  eyes?: number; // 1 åbne, 0 lukkede
  smile?: number;
  breathe?: number;
  phoneTex?: THREE.Texture | null;
  watchGlint?: number;
  watchTime?: number; // timer (0..12)
  bro?: boolean; // brormand: grå jakke, hætten oppe
  legs?: boolean; // false = ingen ben (under dynen)
};

const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const gauss = (dx: number, dy: number, dz: number, s: number) => Math.exp(-(dx * dx + dy * dy + dz * dz) / (2 * s * s));
const sstep = (a: number, b: number, x: number) => {
  const t = Math.min(1, Math.max(0, (x - a) / (b - a)));
  return t * t * (3 - 2 * t);
};

/* ---------- hoved: deformeret kugle med vertex-farver (hud, skægstub, fade) ---------- */
const HR = [0.079, 0.106, 0.097];
/** form-funktion for et punkt på enhedskuglen → lokalt punkt (uden skala) */
const shape = (x0: number, y0: number, z0: number) => {
  let x = x0, y = y0, z = z0;
  // firkantet kæbe: smal først helt nede ved hagen, fyldig baghoved, flad pande
  const jaw = sstep(-0.55, -1, y);
  x *= 1 - 0.28 * jaw + 0.05 * sstep(-0.2, -0.6, y) * sstep(-0.2, 0.6, z);
  z *= 1 + 0.1 * sstep(0.1, 0.9, y) * sstep(0.2, -0.8, z);
  let d = 0;
  d += 0.1 * gauss(x, y + 0.86, z - 0.5, 0.22); // hage
  d += 0.07 * gauss(Math.abs(x) - 0.72, y + 0.62, z - 0.25, 0.2); // kæbevinkel
  d += 0.045 * gauss(Math.abs(x) - 0.6, y + 0.05, z - 0.72, 0.18); // kindben
  d += 0.05 * gauss(x * 0.5, y - 0.24, z - 0.92, 0.1); // brynbue
  d -= 0.07 * gauss(Math.abs(x) - 0.36, y - 0.1, z - 0.9, 0.11); // øjenhuler
  const nx = Math.exp(-(x * x) / (2 * 0.075 * 0.075));
  const ny = sstep(0.16, 0.0, y) * sstep(-0.47, -0.33, y);
  d += 0.27 * nx * ny * sstep(0.62, 0.95, z) * (0.45 + 0.55 * sstep(0.08, -0.34, y)); // næse
  d += 0.035 * gauss(Math.abs(x) - 0.11, y + 0.38, z - 0.9, 0.06); // næsefløje
  d += 0.04 * gauss(x * 0.6, y + 0.55, z - 0.95, 0.06); // overlæbe
  d += 0.03 * gauss(x * 0.6, y + 0.64, z - 0.93, 0.05); // underlæbe
  d -= 0.025 * gauss(x * 0.5, y + 0.59, z - 0.96, 0.025);
  return { x, y, z, s: 1 + d };
};
const headGeo = () => {
  const g = new THREE.SphereGeometry(1, 128, 96);
  const p = g.attributes.position as THREE.BufferAttribute;
  const col = new Float32Array(p.count * 3);
  const skin = new THREE.Color("#c18e6c");
  const skinWarm = new THREE.Color("#cf977a");
  const lip = new THREE.Color("#a8695e");
  const stub = new THREE.Color("#7a6050");
  const fade = new THREE.Color("#3a2e26");
  const c = new THREE.Color();
  for (let i = 0; i < p.count; i++) {
    const { x, y, z, s } = shape(p.getX(i), p.getY(i), p.getZ(i));
    p.setXYZ(i, x * s * HR[0], y * s * HR[1], z * s * HR[2]);
    c.copy(skin).lerp(skinWarm, 0.5 * gauss(Math.abs(x) - 0.55, y + 0.15, z - 0.7, 0.25) + 0.3 * gauss(x, y + 0.3, z - 1, 0.15));
    const lipK = gauss(x * 0.55, y + 0.59, z - 0.95, 0.07);
    c.lerp(lip, Math.min(0.8, lipK * 1.2));
    const stubK = sstep(-0.35, -0.6, y) * sstep(-0.5, 0.1, z) * (1 - lipK) + 0.25 * gauss(x * 0.6, y + 0.47, z - 0.95, 0.07) * (1 - lipK);
    c.lerp(stub, Math.min(0.42, stubK * 0.42));
    const sideK = sstep(-0.05, 0.4, y) * sstep(0.62, 0.2, z);
    c.lerp(fade, Math.min(0.9, sideK));
    col[i * 3] = c.r; col[i * 3 + 1] = c.g; col[i * 3 + 2] = c.b;
  }
  g.setAttribute("color", new THREE.BufferAttribute(col, 3));
  g.computeVertexNormals();
  return g;
};

/** hårskal: samme form, skubbet udad i hårzonen (krøllet, mest volumen fortil), indad ellers */
const hairGeo = () => {
  const g = new THREE.SphereGeometry(1, 160, 120);
  const p = g.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i < p.count; i++) {
    const x0 = p.getX(i), y0 = p.getY(i), z0 = p.getZ(i);
    const line = 0.42 + 0.16 * sstep(0.2, 0.85, z0) - 0.2 * sstep(0.2, -0.8, z0);
    const zone = sstep(line - 0.05, line + 0.08, y0);
    const curl = Math.sin(x0 * 31 + y0 * 9) * Math.sin(z0 * 27 - x0 * 13) * 0.5 + Math.sin(x0 * 53 - z0 * 41 + y0 * 20) * 0.35;
    const th = zone * (0.12 + 0.14 * sstep(-0.4, 0.8, z0) + 0.06 * curl) - (1 - zone) * 0.06;
    const { x, y, z, s } = shape(x0, y0, z0);
    const k = s + th;
    p.setXYZ(i, x * k * HR[0], y * k * HR[1], z * k * HR[2]);
  }
  g.computeVertexNormals();
  return g;
};

/** små krølle-klumper oven på skallen (tekstur) */
const hairInstances = () => {
  const list: { p: THREE.Vector3; s: THREE.Vector3; q: THREE.Quaternion }[] = [];
  for (let i = 0; i < 1400 && list.length < 520; i++) {
    const u = random(`hu${i}`), v = random(`hv${i}`);
    const th = Math.acos(1 - 2 * u), ph = v * Math.PI * 2;
    const x = Math.sin(th) * Math.cos(ph), y = Math.cos(th), z = Math.sin(th) * Math.sin(ph);
    const line = 0.5 + 0.16 * Math.max(0, z);
    if (y < line || z > 0.82) continue;
    const r = 1.1 + 0.12 * Math.max(0, z + 0.3);
    const p = V(x * HR[0] * r, y * HR[1] * r, z * HR[2] * r);
    const nrm = V(x, y, z).normalize();
    const dir = V(0, 0.4, -0.7).add(nrm.clone().multiplyScalar(0.5)).add(V((random(`hx${i}`) - 0.5), (random(`hy${i}`) - 0.5), (random(`hz${i}`) - 0.5))).normalize();
    const q = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), dir);
    const sz = 0.005 + random(`hs${i}`) * 0.004;
    list.push({ p, s: V(sz, sz * 1.7, sz), q });
  }
  return list;
};

/* ---------- krop ---------- */
const torsoGeo = () => {
  const pts: THREE.Vector2[] = [];
  const y0 = 0.88, y1 = 1.53, n = 90;
  for (let i = 0; i <= n; i++) {
    const u = i / n;
    const y = y0 + (y1 - y0) * u;
    // hofte → talje → bryst → skulder → hals
    let r = 0.19 + 0.012 * Math.sin(u * 9) * (1 - u);
    r += 0.03 * Math.sin(Math.min(1, u / 0.7) * Math.PI * 0.55);
    if (u > 0.82) r -= 0.75 * (u - 0.82) * (u - 0.82) * 6;
    pts.push(new THREE.Vector2(Math.max(0.065, r), y));
  }
  pts.push(new THREE.Vector2(0.06, y1 + 0.01));
  const g = new THREE.LatheGeometry(pts, 80);
  // nylon-folder
  const p = g.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i);
    const a = Math.atan2(z, x);
    const w = 0.004 * Math.sin(a * 7 + y * 30) * Math.sin(y * 18 + a * 2) + 0.003 * Math.sin(a * 13 - y * 44);
    const k = 1 + w / Math.max(0.05, Math.hypot(x, z));
    p.setXYZ(i, x * k, y, z * k);
  }
  g.computeVertexNormals();
  return g;
};

/** segment med længde 1 langs +y (skaleres), r0→r1, svage folder */
const segGeo = (r0: number, r1: number, wr = 0.006, folds = 5) => {
  const pts: THREE.Vector2[] = [];
  const n = 40;
  for (let i = 0; i <= n; i++) {
    const u = i / n;
    pts.push(new THREE.Vector2(r0 + (r1 - r0) * u + wr * Math.max(0, Math.sin(u * Math.PI * folds)) * Math.sin(u * Math.PI), u));
  }
  const g = new THREE.LatheGeometry(pts, 28);
  g.computeVertexNormals();
  return g;
};

const Seg: React.FC<{ a: THREE.Vector3; b: THREE.Vector3; geo: THREE.BufferGeometry; mat: THREE.Material; flatZ?: number }> = ({ a, b, geo, mat }) => {
  const d = b.clone().sub(a);
  const q = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), d.clone().normalize());
  return <mesh geometry={geo} material={mat} position={a} quaternion={q} scale={[1, d.length(), 1]} castShadow />;
};
const Ball: React.FC<{ p: THREE.Vector3; r: number; mat: THREE.Material; s?: [number, number, number] }> = ({ p, r, mat, s = [1, 1, 1] }) => (
  <mesh position={p} scale={[r * s[0], r * s[1], r * s[2]]} material={mat} castShadow>
    <sphereGeometry args={[1, 24, 16]} />
  </mesh>
);

/** to-leds IK: albue/knæ ud fra rod, mål og bøje-retning */
const ik = (root: THREE.Vector3, target: THREE.Vector3, l1: number, l2: number, pole: THREE.Vector3) => {
  const d = target.clone().sub(root);
  const L = Math.min(d.length(), l1 + l2 - 1e-4);
  const dir = d.clone().normalize();
  const a = (l1 * l1 + L * L - l2 * l2) / (2 * l1 * L);
  const h = Math.sqrt(Math.max(0, l1 * l1 - (a * l1) * (a * l1)));
  const side = pole.clone().sub(dir.clone().multiplyScalar(pole.dot(dir))).normalize();
  const mid = root.clone().add(dir.clone().multiplyScalar(a * l1)).add(side.multiplyScalar(h));
  const end = root.clone().add(dir.multiplyScalar(L));
  return { mid, end };
};

export const Gilli: React.FC<{ t: number; pose: Pose }> = ({ t, pose }) => {
  const bro = !!pose.bro;
  const mats = useMemo(
    () => ({
      skin: new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.52, sheen: 0.4, sheenColor: new THREE.Color("#ff9a7a"), sheenRoughness: 0.5, clearcoat: 0.08 }),
      skinFlat: new THREE.MeshPhysicalMaterial({ color: "#c4906c", roughness: 0.55, sheen: 0.4, sheenColor: new THREE.Color("#ff9a7a") }),
      ear: new THREE.MeshPhysicalMaterial({ color: "#bb8668", roughness: 0.6, sheen: 0.5, sheenColor: new THREE.Color("#ff8a6a") }),
      hair: new THREE.MeshPhysicalMaterial({ color: "#1c1511", roughness: 0.55, sheen: 0.6, sheenColor: new THREE.Color("#8a6a50"), sheenRoughness: 0.4 }),
      brow: new THREE.MeshStandardMaterial({ color: "#241a14", roughness: 0.9 }),
      eyeW: new THREE.MeshPhysicalMaterial({ color: "#d2c8bc", roughness: 0.1, clearcoat: 1 }),
      iris: new THREE.MeshPhysicalMaterial({ color: "#4a4632", roughness: 0.1, clearcoat: 1 }),
      pupil: new THREE.MeshBasicMaterial({ color: "#050505" }),
      jacket: new THREE.MeshPhysicalMaterial({ side: THREE.DoubleSide, color: bro ? "#55585e" : "#1a1c1e", roughness: 0.58, metalness: 0.02, clearcoat: 0.18, clearcoatRoughness: 0.5, sheen: 0.5, sheenColor: new THREE.Color("#4a5a5a"), sheenRoughness: 0.45 }),
      lining: new THREE.MeshStandardMaterial({ color: "#2c3a36", roughness: 0.8 }),
      zip: new THREE.MeshStandardMaterial({ color: "#3a3c40", metalness: 0.9, roughness: 0.3 }),
      pants: new THREE.MeshStandardMaterial({ color: "#121318", roughness: 0.85 }),
      shoe: new THREE.MeshPhysicalMaterial({ color: "#0d0d0f", roughness: 0.4, clearcoat: 0.5 }),
      sole: new THREE.MeshStandardMaterial({ color: "#e8e4dc", roughness: 0.7 }),
      gold: new THREE.MeshStandardMaterial({ color: "#e6b85c", metalness: 1, roughness: 0.18 }),
      dial: new THREE.MeshPhysicalMaterial({ color: "#f2ead8", roughness: 0.2, clearcoat: 1 }),
      phone: new THREE.MeshPhysicalMaterial({ color: "#111114", metalness: 0.7, roughness: 0.22, clearcoat: 1 }),
    }),
    [bro],
  );
  const head = useMemo(() => headGeo(), []);
  const hairShell = useMemo(() => hairGeo(), []);
  const hair = useMemo(() => hairInstances(), []);
  const hairMesh = useMemo(() => {
    const m = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 8, 6), mats.hair, hair.length);
    const M = new THREE.Matrix4();
    hair.forEach((h, i) => { M.compose(h.p, h.q, h.s); m.setMatrixAt(i, M); });
    m.instanceMatrix.needsUpdate = true;
    return m;
  }, [hair, mats.hair]);
  const torso = useMemo(() => torsoGeo(), []);
  const G = useMemo(
    () => ({ up: segGeo(0.062, 0.054, 0.007, 4), lo: segGeo(0.054, 0.046, 0.006, 4), th: segGeo(0.085, 0.066, 0.004, 3), sh: segGeo(0.062, 0.048, 0.004, 3) }),
    [],
  );

  /* ---------- pose ---------- */
  const wa = pose.walkAmt ?? 0;
  const ph = pose.walk ?? 0;
  const am = pose.armsMix ?? 0;
  const arms = pose.arms ?? "down";
  const bob = wa * Math.abs(Math.sin(ph)) * 0.025;
  const br = Math.sin(t * 1.7) * 0.004 * (pose.breathe ?? 1);
  const L1 = 0.3, L2 = 0.28; // overarm / underarm
  const sh = [V(-0.215, 1.45 + br, -0.01), V(0.215, 1.45 + br, -0.01)];
  const handTarget = (s: number) => {
    const i = s < 0 ? 0 : 1;
    const swing = Math.sin(ph + (s < 0 ? 0 : Math.PI)) * 0.2 * wa;
    const down = V(0.25 * s, 0.9, 0.04 + swing);
    let alt = down;
    if (arms === "crossed") alt = s < 0 ? V(0.05, 1.18, 0.19) : V(-0.05, 1.21, 0.2);
    if (arms === "phone") alt = s < 0 ? V(-0.04, 1.2, 0.3) : V(0.26, 0.9, 0.05);
    if (arms === "pockets") alt = V(0.17 * s, 0.98, 0.1);
    if (arms === "watch") alt = s < 0 ? V(0.08, 1.22, 0.25) : down;
    void i;
    return down.clone().lerp(alt, am);
  };
  const armData = [-1, 1].map((s, i) => {
    const target = handTarget(s);
    const pole = arms === "crossed" && am > 0.5 ? V(s * 1, -1.2, 0.4) : arms === "watch" && s < 0 && am > 0.5 ? V(-1, -1, 0.2) : V(s * 0.3, -0.2, -1);
    const { mid, end } = ik(sh[i], target, L1, L2, pole);
    return { s, root: sh[i], el: mid, wr: end };
  });
  const hip = [V(-0.1, 0.92, 0), V(0.1, 0.92, 0)];
  const legData = [-1, 1].map((s, i) => {
    const p = ph + (s < 0 ? Math.PI : 0);
    const fz = Math.sin(p) * 0.26 * wa;
    const lift = Math.max(0, Math.cos(p)) * 0.09 * wa;
    const foot = V(0.11 * s, 0.085 + lift, fz + 0.03);
    const { mid, end } = ik(hip[i].clone().add(V(0, bob, 0)), foot, 0.44, 0.44, V(0, 0, 1));
    return { s, hip: hip[i].clone().add(V(0, bob, 0)), knee: mid, ankle: end, roll: Math.sin(p) * 0.3 * wa };
  });
  const yaw = (pose.yaw ?? 0) + Math.sin(t * 0.5) * 0.03;
  const pitch = (pose.pitch ?? 0) + Math.sin(t * 0.8) * 0.015;
  const eyes = pose.eyes ?? 1;
  const blink = (t % 3.7) < 0.12 ? 0.1 : 1;
  const lid = Math.min(eyes, blink);

  const hand = (a: typeof armData[0]) => {
    const dir = a.wr.clone().sub(a.el).normalize();
    const q = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), dir);
    const c = a.wr.clone().add(dir.clone().multiplyScalar(0.055));
    return (
      <group>
        <mesh position={c} quaternion={q} scale={[0.04, 0.06, 0.022]} material={mats.skinFlat} castShadow><sphereGeometry args={[1, 20, 14]} /></mesh>
        {[0, 1, 2, 3].map((f) => (
          <mesh key={f} position={c.clone().add(dir.clone().multiplyScalar(0.06)).add(V((f - 1.5) * 0.018 * a.s, 0, 0).applyQuaternion(q))} quaternion={q} material={mats.skinFlat}>
            <capsuleGeometry args={[0.0085, 0.04, 4, 8]} />
          </mesh>
        ))}
      </group>
    );
  };

  const watchArm = armData[0]; // venstre arm (karakterens venstre = -x set forfra er hans højre… vi lægger uret på arm 0)
  const wDir = watchArm.wr.clone().sub(watchArm.el).normalize();
  const wQ = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), wDir);
  const wPos = watchArm.wr.clone().add(wDir.clone().multiplyScalar(0.018));

  return (
    <group position={[0, bob, 0]}>
      {/* ben */}
      {pose.legs !== false && legData.map((l) => (
        <group key={l.s}>
          <Seg a={l.hip} b={l.knee} geo={G.th} mat={mats.pants} />
          <Ball p={l.knee} r={0.066} mat={mats.pants} />
          <Seg a={l.knee} b={l.ankle} geo={G.sh} mat={mats.pants} />
          <group position={l.ankle} rotation={[l.roll, 0, 0]}>
            <mesh position={[0, -0.035, 0.05]} scale={[0.055, 0.05, 0.14]} material={mats.shoe} castShadow><sphereGeometry args={[1, 20, 14]} /></mesh>
            <mesh position={[0, -0.075, 0.05]} scale={[0.058, 0.018, 0.145]} material={mats.sole}><sphereGeometry args={[1, 20, 10]} /></mesh>
          </group>
        </group>
      ))}
      {/* hofte */}
      <mesh position={[0, 0.94, 0]} scale={[1, 1, 0.66]} material={mats.pants}><cylinderGeometry args={[0.18, 0.18, 0.14, 32]} /></mesh>
      {/* torso */}
      <group position={[0, br, 0]}>
        <mesh geometry={torso} scale={[1, 1, 0.64]} material={mats.jacket} castShadow />
        {/* elastik-kant forneden */}
        <mesh position={[0, 0.885, 0]} scale={[1, 1, 0.64]} rotation={[Math.PI / 2, 0, 0]} material={mats.jacket}><torusGeometry args={[0.182, 0.008, 8, 64]} /></mesh>
        {/* lynlås */}
        <mesh position={[0.004, 1.2, 0.137]} rotation={[-0.08, 0, 0]} material={mats.zip}><boxGeometry args={[0.01, 0.62, 0.006]} /></mesh>
        <mesh position={[0.004, 1.34, 0.135]} material={mats.zip}><boxGeometry args={[0.016, 0.035, 0.01]} /></mesh>
        {/* brystlomme-lynlås */}
        <mesh position={[0.1, 1.32, 0.122]} rotation={[0, 0.35, -0.12]} material={mats.zip}><boxGeometry args={[0.11, 0.006, 0.005]} /></mesh>
        {/* krave + hætte på skuldrene */}
        <mesh position={[0, 1.54, 0]} scale={[1, 1, 0.85]} material={mats.jacket}><cylinderGeometry args={[0.07, 0.1, 0.07, 40, 1, true]} /></mesh>
        <mesh position={[0, 1.5, -0.07]} rotation={[1.25, 0, Math.PI * -0.05]} scale={[1.15, 1, 0.55]} material={mats.jacket}>
          <torusGeometry args={[0.105, 0.026, 12, 40, Math.PI * 1.1]} />
        </mesh>
        {/* snøre */}
        {[-1, 1].map((s) => (
          <mesh key={s} position={[0.04 * s, 1.47, 0.1]} rotation={[0.15, 0, 0]} material={mats.lining}><cylinderGeometry args={[0.003, 0.003, 0.12, 6]} /></mesh>
        ))}
        {/* skuldre */}
        {sh.map((p, i) => <Ball key={i} p={p} r={1} s={[0.07, 0.055, 0.075]} mat={mats.jacket} />)}
      </group>
      {/* arme */}
      {armData.map((a) => (
        <group key={a.s}>
          <Seg a={a.root} b={a.el} geo={G.up} mat={mats.jacket} />
          <Ball p={a.el} r={0.056} mat={mats.jacket} />
          <Seg a={a.el} b={a.wr} geo={G.lo} mat={mats.jacket} />
          {/* elastik-manchet */}
          <mesh position={a.wr} quaternion={new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), a.wr.clone().sub(a.el).normalize())} material={mats.jacket}>
            <cylinderGeometry args={[0.04, 0.047, 0.03, 20]} />
          </mesh>
          {pose.legs !== false && hand(a)}
        </group>
      ))}
      {/* guld-ur */}
      <group position={wPos} quaternion={wQ}>
        <mesh rotation={[0, 0, 0]} scale={[1, 1, 0.8]} material={mats.gold}><cylinderGeometry args={[0.036, 0.036, 0.02, 28, 1, true]} /></mesh>
        <group position={[0, 0, 0.03]} rotation={[Math.PI / 2, 0, 0]}>
          <mesh material={mats.gold}><cylinderGeometry args={[0.02, 0.02, 0.01, 32]} /></mesh>
          <mesh position={[0, 0.0055, 0]} material={mats.dial}><cylinderGeometry args={[0.016, 0.016, 0.002, 32]} /></mesh>
          {[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map((i) => (
            <mesh key={i} position={[Math.sin((i / 12) * Math.PI * 2) * 0.0135, 0.0068, -Math.cos((i / 12) * Math.PI * 2) * 0.0135]} rotation={[0, -(i / 12) * Math.PI * 2, 0]} material={mats.gold}><boxGeometry args={[0.0012, 0.0008, i % 3 ? 0.002 : 0.0035]} /></mesh>
          ))}
          {[[(pose.watchTime ?? 10.2) / 12, 0.0085, 0.0016], [((pose.watchTime ?? 10.2) % 1), 0.0125, 0.0011]].map(([f, len, w], i) => (
            <group key={i} position={[0, 0.0078 + i * 0.0006, 0]} rotation={[0, -f * Math.PI * 2, 0]}>
              <mesh position={[0, 0, -len / 2]}><boxGeometry args={[w * 1.4, 0.0008, len]} /><meshStandardMaterial color="#1a1410" metalness={0.6} roughness={0.3} /></mesh>
            </group>
          ))}
        </group>
        {(pose.watchGlint ?? 0) > 0 && <pointLight position={[0, 0, 0.06]} intensity={0.25 * (pose.watchGlint ?? 0)} distance={0.4} color="#ffe2a0" />}
      </group>
      {/* telefon */}
      {arms === "phone" && am > 0.3 && (
        <group position={armData[0].wr.clone().add(V(0.03, 0.07, 0.02))} rotation={[0.65, Math.PI - 0.15, 0]}>
          <mesh material={mats.phone}><boxGeometry args={[0.074, 0.152, 0.009]} /></mesh>
          <mesh position={[0, 0, 0.0048]}><planeGeometry args={[0.068, 0.145]} /><meshBasicMaterial color="#ffffff" map={pose.phoneTex ?? null} toneMapped={false} /></mesh>
          <pointLight position={[0, 0, 0.12]} intensity={0.15 * am} distance={0.6} color="#bcd0ff" />
        </group>
      )}
      {/* hals */}
      <mesh position={[0, 1.6 + br, 0.005]} material={mats.skinFlat}><cylinderGeometry args={[0.056, 0.064, 0.15, 24]} /></mesh>
      {/* hoved */}
      <group position={[0, 1.705 + br, 0.012]} rotation={[pitch, yaw, 0]}>
        <mesh geometry={head} material={mats.skin} castShadow />
        {!bro && <mesh geometry={hairShell} material={mats.hair} castShadow />}
        {!bro && <primitive object={hairMesh} />}
        {bro && (
          <group>
            <mesh position={[0, 0.012, -0.012]} scale={[0.112, 0.128, 0.122]} material={mats.jacket}><sphereGeometry args={[1, 40, 28, Math.PI * 0.68, Math.PI * 1.64]} /></mesh>
            <mesh position={[0, 0.0, 0.07]} rotation={[0.12, 0, 0]} scale={[1, 1.2, 1]} material={mats.jacket}><torusGeometry args={[0.094, 0.013, 12, 48]} /></mesh>
          </group>
        )}
        {/* ører */}
        {[-1, 1].map((s) => (
          <group key={s} position={[0.077 * s, -0.01, -0.01]} rotation={[0, 0.3 * s, 0.08 * s]}>
            <mesh scale={[0.009, 0.027, 0.017]} material={mats.ear}><sphereGeometry args={[1, 16, 12]} /></mesh>
            <mesh position={[0.004 * s, 0, 0.002]} scale={[0.004, 0.018, 0.01]} material={mats.brow}><sphereGeometry args={[1, 10, 8]} /></mesh>
          </group>
        ))}
        {/* øjne */}
        {[-1, 1].map((s) => (
          <group key={s} position={[0.028 * s, 0.009, 0.0775]}>
            <mesh scale={0.0112} material={mats.eyeW}><sphereGeometry args={[1, 20, 14]} /></mesh>
            <mesh position={[0, 0, 0.009]} scale={[0.0074, 0.0074, 0.003]} material={mats.iris}><sphereGeometry args={[1, 14, 10]} /></mesh>
            <mesh position={[0, 0, 0.0113]} scale={[0.0034, 0.0034, 0.0012]} material={mats.pupil}><sphereGeometry args={[1, 10, 8]} /></mesh>
            {/* øjenlåg (hud) – lukker ned over øjet */}
            <mesh rotation={[0.8 + (1 - lid) * 0.85, 0, 0]} scale={0.0122} material={mats.skinFlat}>
              <sphereGeometry args={[1, 20, 12, 0, Math.PI * 2, 0, Math.PI * 0.5]} />
            </mesh>
            {/* bryn */}
            <mesh position={[0.002 * s, 0.019, 0.01]} rotation={[0.2, 0, -0.08 * s]} scale={[0.018, 0.0032, 0.006]} material={mats.brow}><sphereGeometry args={[1, 12, 8]} /></mesh>
          </group>
        ))}
        {/* mund-linje */}
        <mesh position={[0, -0.062, 0.0915]} rotation={[0, 0, 0]} scale={[0.02 + (pose.smile ?? 0) * 0.004, 0.0016, 0.004]} material={mats.brow}><sphereGeometry args={[1, 12, 8]} /></mesh>
      </group>
    </group>
  );
};
