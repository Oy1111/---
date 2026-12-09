import React from "react";
import { SceneProps } from "./types";
import { Cloud, Moon, Stars } from "../ab/parts";

export const mkPlaceholder = (label: string): React.FC<SceneProps> => {
  const P: React.FC<SceneProps> = ({ t, lt }) => (
    <g>
      <rect width={1080} height={1920} fill="#1d1645" />
      <Stars n={50} seed={label} w={1080} h={900} t={t} />
      <Moon x={540} y={900} r={120} />
      <Cloud n="cloud1" x={540 + lt * 20} y={1300} w={1400} />
      <text x={540} y={1700} textAnchor="middle" fontFamily="Anton" fontSize={60} fill="#fff" opacity={0.4}>{label}</text>
    </g>
  );
  return P;
};
