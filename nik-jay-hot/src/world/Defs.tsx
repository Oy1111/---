import React from "react";

export const Defs: React.FC = () => (
  <defs>
    <filter id="fBlur2" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2" /></filter>
    <filter id="fBlur8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" /></filter>
    <filter id="fBlur20" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="20" /></filter>
    <filter id="fFog" x="-10%" y="-10%" width="120%" height="120%">
      <feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="3" seed="4" result="n" />
      <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.85  0 0 0 0 0.88  0 0 0 0 0.94  0 0 0 0.9 0.15" result="c" />
      <feComposite in="c" in2="SourceGraphic" operator="in" result="m" />
      <feGaussianBlur in="SourceGraphic" stdDeviation="3" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="m" /></feMerge>
    </filter>
    <radialGradient id="gLampGlow">
      <stop offset="0" stopColor="#fff6dc" stopOpacity="0.95" />
      <stop offset="0.2" stopColor="#ffd890" stopOpacity="0.45" />
      <stop offset="1" stopColor="#ffb050" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gFlare">
      <stop offset="0" stopColor="#ffffff" stopOpacity="0.9" />
      <stop offset="0.3" stopColor="#a8d0ff" stopOpacity="0.35" />
      <stop offset="1" stopColor="#6aa0ff" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gRadio">
      <stop offset="0" stopColor="#5ad0ff" stopOpacity="0.55" />
      <stop offset="1" stopColor="#5ad0ff" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gHot">
      <stop offset="0" stopColor="#ff6a3a" stopOpacity="0.8" />
      <stop offset="1" stopColor="#ff2a1a" stopOpacity="0" />
    </radialGradient>
  </defs>
);
