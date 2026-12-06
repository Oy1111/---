import React from "react";
import * as THREE from "three";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import { Gilli, Pose } from "./three/Gilli";

const Cam: React.FC<{ p: [number, number, number]; l: [number, number, number]; fov: number }> = ({ p, l, fov }) => {
  const { camera } = useThree();
  camera.position.set(...p);
  (camera as THREE.PerspectiveCamera).fov = fov;
  camera.lookAt(new THREE.Vector3(...l));
  (camera as THREE.PerspectiveCamera).updateProjectionMatrix();
  return null;
};
const VIEWS: { p: [number, number, number]; l: [number, number, number]; fov: number; pose: Pose }[] = [
  { p: [0, 1.4, 1.6], l: [0, 1.25, 0], fov: 40, pose: { arms: "crossed", armsMix: 1 } },
  { p: [1.2, 1.4, 0.8], l: [0, 1.25, 0], fov: 40, pose: { arms: "crossed", armsMix: 1 } },
  { p: [0, 1.3, 1.2], l: [0, 1.2, 0], fov: 40, pose: { arms: "watch", armsMix: 1, watchTime: 2.8 } },
  { p: [0.03, 1.24, 0.5], l: [0.03, 1.21, 0.27], fov: 24, pose: { arms: "watch", armsMix: 1, watchTime: 2.8 } },
  { p: [0, 1.2, 1.4], l: [0, 1.2, 0], fov: 40, pose: { arms: "pockets", armsMix: 1 } },
  { p: [0, 1.6, -1.3], l: [0, 1.25, 0.35], fov: 36, pose: { arms: "phone", armsMix: 1 } },
];
export const Lab: React.FC = () => {
  const f = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const v = VIEWS[Math.min(VIEWS.length - 1, f)];
  return (
    <AbsoluteFill style={{ background: "#334" }}>
      <ThreeCanvas width={width} height={height} gl={{ antialias: true, preserveDrawingBuffer: true }} camera={{ fov: 30, position: [0, 1.7, 1], near: 0.01, far: 100 }}>
        <Cam {...v} />
        <hemisphereLight args={["#bcd4ff", "#2a2018", 0.8]} />
        <directionalLight position={[2, 3, 2]} intensity={2.2} color="#ffe6cc" />
        <directionalLight position={[-2, 2, -2]} intensity={1.6} color="#6ab0ff" />
        <Gilli t={0} pose={v.pose} />
        <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[10, 10]} /><meshStandardMaterial color="#444" /></mesh>
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
