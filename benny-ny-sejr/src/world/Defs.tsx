import React from "react";

export const GlobalDefs: React.FC = () => (
  <defs>
    {[3, 6, 12, 24, 40].map((b) => (
      <filter key={b} id={`fBlur${b}`} x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation={b} />
      </filter>
    ))}
    <linearGradient id="gGold" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#fff6d0" />
      <stop offset="0.3" stopColor="#f6cf6a" />
      <stop offset="0.65" stopColor="#b07a1c" />
      <stop offset="1" stopColor="#ffe08a" />
    </linearGradient>
    <radialGradient id="gGoldR" cx="0.38" cy="0.35" r="0.7">
      <stop offset="0" stopColor="#fffbe6" />
      <stop offset="0.3" stopColor="#f6cf6a" />
      <stop offset="0.8" stopColor="#a8701e" />
      <stop offset="1" stopColor="#6b4510" />
    </radialGradient>
    <radialGradient id="gSteel" cx="0.35" cy="0.3" r="0.8">
      <stop offset="0" stopColor="#ffffff" />
      <stop offset="0.35" stopColor="#c9cfdb" />
      <stop offset="0.75" stopColor="#6a7284" />
      <stop offset="1" stopColor="#2a2f3a" />
    </radialGradient>
    <linearGradient id="gRose" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#ffe2d6" />
      <stop offset="0.4" stopColor="#e3a088" />
      <stop offset="0.8" stopColor="#9a5a48" />
      <stop offset="1" stopColor="#f2c0aa" />
    </linearGradient>
    <radialGradient id="gMoon" cx="0.4" cy="0.38" r="0.65">
      <stop offset="0" stopColor="#fffdf2" />
      <stop offset="0.6" stopColor="#e9e4d2" />
      <stop offset="1" stopColor="#b8b4a6" />
    </radialGradient>
    <radialGradient id="gGlowW" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#fff" stopOpacity="0.9" />
      <stop offset="1" stopColor="#fff" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gGlowGold" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#ffe9a8" stopOpacity="1" />
      <stop offset="0.4" stopColor="#ffb347" stopOpacity="0.5" />
      <stop offset="1" stopColor="#ff8a3a" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gGlowBlue" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#cfe0ff" stopOpacity="0.8" />
      <stop offset="1" stopColor="#6a8cff" stopOpacity="0" />
    </radialGradient>
  </defs>
);
