import React from "react";

/** Gradienter og filtre til måneverdenen (world units). Lyset kommer fra månen øverst til venstre. */
export const WorldDefs: React.FC = () => (
  <defs>
    <linearGradient id="gSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#010309" />
      <stop offset="0.45" stopColor="#050d1d" />
      <stop offset="0.8" stopColor="#0f2240" />
      <stop offset="0.96" stopColor="#24406a" />
      <stop offset="1" stopColor="#3a5a86" />
    </linearGradient>
    <radialGradient id="gMoonHalo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#dfe9f7" stopOpacity="0.55" />
      <stop offset="0.12" stopColor="#b9cbe4" stopOpacity="0.32" />
      <stop offset="0.35" stopColor="#6d8ab3" stopOpacity="0.12" />
      <stop offset="1" stopColor="#2b4a72" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gMoon" cx="0.42" cy="0.4" r="0.62">
      <stop offset="0" stopColor="#ffffff" />
      <stop offset="0.6" stopColor="#eef1ea" />
      <stop offset="1" stopColor="#c9d0cf" />
    </radialGradient>
    <linearGradient id="gSea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#1c3658" />
      <stop offset="0.05" stopColor="#0f2341" />
      <stop offset="0.35" stopColor="#081831" />
      <stop offset="1" stopColor="#020710" />
    </linearGradient>
    <linearGradient id="gHorizonGlow" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#5a7aa6" stopOpacity="0" />
      <stop offset="0.5" stopColor="#6a8ab5" stopOpacity="0.35" />
      <stop offset="1" stopColor="#5a7aa6" stopOpacity="0" />
    </linearGradient>
    <radialGradient id="gGlitter" cx="0.5" cy="0" r="1">
      <stop offset="0" stopColor="#c9dcf2" stopOpacity="0.35" />
      <stop offset="0.5" stopColor="#7f9fc8" stopOpacity="0.12" />
      <stop offset="1" stopColor="#3a5a86" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gFog" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#8ea6c6" stopOpacity="0.55" />
      <stop offset="0.55" stopColor="#6d86a8" stopOpacity="0.22" />
      <stop offset="1" stopColor="#4d6688" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gSoftDark" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#000" stopOpacity="0.6" />
      <stop offset="1" stopColor="#000" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gVig" cx="0.5" cy="0.5" r="0.7">
      <stop offset="0.55" stopColor="#000" stopOpacity="0" />
      <stop offset="1" stopColor="#000" stopOpacity="0.7" />
    </radialGradient>
    <radialGradient id="gWarmGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#ffd9a0" stopOpacity="0.9" />
      <stop offset="0.25" stopColor="#ffb766" stopOpacity="0.45" />
      <stop offset="1" stopColor="#ff8a3c" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gCoolGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#f2fbff" stopOpacity="0.95" />
      <stop offset="0.2" stopColor="#bfe6ff" stopOpacity="0.5" />
      <stop offset="1" stopColor="#6cc4ff" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gRedGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#ff6a72" stopOpacity="0.9" />
      <stop offset="0.3" stopColor="#ff3b47" stopOpacity="0.4" />
      <stop offset="1" stopColor="#ff3b47" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="gGreenGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#8dffb0" stopOpacity="0.9" />
      <stop offset="0.3" stopColor="#2bd46a" stopOpacity="0.4" />
      <stop offset="1" stopColor="#2bd46a" stopOpacity="0" />
    </radialGradient>

    {/* skrog: måneskin fra venstre/oven */}
    <linearGradient id="gHull" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#b9c8db" />
      <stop offset="0.3" stopColor="#8496b0" />
      <stop offset="0.8" stopColor="#4a5b76" />
      <stop offset="1" stopColor="#27344a" />
    </linearGradient>
    <linearGradient id="gHullSide" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#fff" stopOpacity="0.28" />
      <stop offset="0.4" stopColor="#fff" stopOpacity="0.04" />
      <stop offset="1" stopColor="#000" stopOpacity="0.38" />
    </linearGradient>
    <linearGradient id="gDeck" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#57524f" />
      <stop offset="0.5" stopColor="#3c3839" />
      <stop offset="1" stopColor="#232126" />
    </linearGradient>
    <linearGradient id="gCoach" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#b7c5d7" />
      <stop offset="0.6" stopColor="#8394ac" />
      <stop offset="1" stopColor="#56667f" />
    </linearGradient>
    <linearGradient id="gCoachSide" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#6f8099" />
      <stop offset="1" stopColor="#3a4860" />
    </linearGradient>
    <linearGradient id="gGlassDark" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#1f324d" />
      <stop offset="0.45" stopColor="#0a1426" />
      <stop offset="0.5" stopColor="#2c4466" />
      <stop offset="0.56" stopColor="#0a1426" />
      <stop offset="1" stopColor="#050a14" />
    </linearGradient>
    <linearGradient id="gSail" x1="0" y1="0" x2="1" y2="0.3">
      <stop offset="0" stopColor="#b9c7d9" />
      <stop offset="0.4" stopColor="#7f92ad" />
      <stop offset="1" stopColor="#3d4c66" />
    </linearGradient>
    <linearGradient id="gSailJib" x1="0" y1="0" x2="1" y2="0.2">
      <stop offset="0" stopColor="#e2eaf3" />
      <stop offset="0.6" stopColor="#9fb0c7" />
      <stop offset="1" stopColor="#5c6d88" />
    </linearGradient>
    <linearGradient id="gMast" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#f2f5f8" />
      <stop offset="0.5" stopColor="#9fb0c6" />
      <stop offset="1" stopColor="#4c5b72" />
    </linearGradient>
    <linearGradient id="gTeak" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#7a6656" />
      <stop offset="1" stopColor="#3d332d" />
    </linearGradient>
    <linearGradient id="gCushion" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#aab3bf" />
      <stop offset="1" stopColor="#5f6878" />
    </linearGradient>
    <linearGradient id="gSteel" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#f5f8fb" />
      <stop offset="0.35" stopColor="#9aa9bd" />
      <stop offset="0.55" stopColor="#e6edf5" />
      <stop offset="1" stopColor="#4d5b70" />
    </linearGradient>
    <linearGradient id="gPhoneBody" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#3a4250" />
      <stop offset="0.5" stopColor="#151a22" />
      <stop offset="1" stopColor="#07090d" />
    </linearGradient>
    <linearGradient id="gWallpaper" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#1b2d55" />
      <stop offset="0.55" stopColor="#3b2a5c" />
      <stop offset="1" stopColor="#0d0f24" />
    </linearGradient>
    <linearGradient id="gWater" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#0c1d36" />
      <stop offset="1" stopColor="#030810" />
    </linearGradient>
    <linearGradient id="gReflect" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#8fa6c4" stopOpacity="0.32" />
      <stop offset="1" stopColor="#8fa6c4" stopOpacity="0" />
    </linearGradient>
    <linearGradient id="gShadowDown" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#000" stopOpacity="0.55" />
      <stop offset="1" stopColor="#000" stopOpacity="0" />
    </linearGradient>
    <linearGradient id="gSheet" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#e9eef5" />
      <stop offset="0.6" stopColor="#aab7c9" />
      <stop offset="1" stopColor="#6c7a90" />
    </linearGradient>

    <filter id="fBlur4" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="4" />
    </filter>
    <filter id="fBlur10" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="10" />
    </filter>
    <filter id="fBlur24" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="24" />
    </filter>
    <filter id="fBlur2" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2" />
    </filter>
    <filter id="fSoftShadow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="6" />
    </filter>
  </defs>
);
