import React from "react";

/** Globale SVG-filtre til airbrush-looket (blødhed i flere trin + glød). */
export const Defs: React.FC = () => (
  <defs>
    {[1, 2, 4, 8, 14, 24, 40].map((s) => (
      <filter key={s} id={`b${s}`} x="-60%" y="-60%" width="220%" height="220%" colorInterpolationFilters="sRGB">
        <feGaussianBlur stdDeviation={s} />
      </filter>
    ))}
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%" colorInterpolationFilters="sRGB">
      <feGaussianBlur in="SourceGraphic" stdDeviation="10" result="g" />
      <feMerge>
        <feMergeNode in="g" />
        <feMergeNode in="g" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
    <filter id="soft" x="-20%" y="-20%" width="140%" height="140%" colorInterpolationFilters="sRGB">
      <feGaussianBlur stdDeviation="1.6" />
    </filter>
    <radialGradient id="rGlowW">
      <stop offset="0" stopColor="#fff" stopOpacity="1" />
      <stop offset="0.25" stopColor="#fff" stopOpacity="0.45" />
      <stop offset="1" stopColor="#fff" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rGlowP">
      <stop offset="0" stopColor="#ff9ccc" stopOpacity="0.9" />
      <stop offset="0.4" stopColor="#ff5fa2" stopOpacity="0.35" />
      <stop offset="1" stopColor="#ff5fa2" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rGlowB">
      <stop offset="0" stopColor="#bfe3ff" stopOpacity="0.9" />
      <stop offset="0.4" stopColor="#4fa3ff" stopOpacity="0.35" />
      <stop offset="1" stopColor="#4fa3ff" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rGlowR">
      <stop offset="0" stopColor="#ffd0c8" stopOpacity="1" />
      <stop offset="0.3" stopColor="#ff2d4a" stopOpacity="0.55" />
      <stop offset="1" stopColor="#ff2d4a" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rGlowA">
      <stop offset="0" stopColor="#fff3d6" stopOpacity="1" />
      <stop offset="0.3" stopColor="#ffb36b" stopOpacity="0.5" />
      <stop offset="1" stopColor="#ffb36b" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rGlowV">
      <stop offset="0" stopColor="#e7b8ff" stopOpacity="0.95" />
      <stop offset="0.4" stopColor="#9b4fe0" stopOpacity="0.4" />
      <stop offset="1" stopColor="#9b4fe0" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="rShadow">
      <stop offset="0" stopColor="#000" stopOpacity="0.75" />
      <stop offset="1" stopColor="#000" stopOpacity="0" />
    </radialGradient>
  </defs>
);
