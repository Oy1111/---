import React from "react";

/**
 * Nøgleord med krom-gradient og en rislende vand-spejling under (fra D1ma - Offline).
 * Læg <RippleFilter/> én gang i tekstlaget; seed skifter hver 2. frame, så vandet lever på "2'ere".
 */
export const CHROME = "linear-gradient(180deg,#ffffff 0%,#e9f1fb 30%,#9db4d2 50%,#f4f8fd 56%,#c3d2e6 76%,#7d95b5 100%)";

export const chromeText = (grad = CHROME): React.CSSProperties => ({
  backgroundImage: grad,
  WebkitBackgroundClip: "text",
  backgroundClip: "text",
  color: "transparent",
  filter: "drop-shadow(0 6px 14px rgba(0,0,0,.6))",
});

export const RippleFilter: React.FC<{ t: number; frame: number }> = ({ t, frame }) => (
  <svg width={0} height={0} style={{ position: "absolute" }}>
    <filter id="ripple" x="-10%" y="-30%" width="120%" height="160%">
      <feTurbulence type="fractalNoise" baseFrequency={`0.004 ${0.06 + 0.01 * Math.sin(t * 2)}`} numOctaves={2} seed={Math.floor(frame / 2) % 50} result="n" />
      <feDisplacementMap in="SourceGraphic" in2="n" scale={26} xChannelSelector="R" yChannelSelector="G" />
    </filter>
  </svg>
);

/** Læg samme tekst som children; k = 0..1 (fade ind med ordet). Forælderen skal være position: relative. */
export const Spejling: React.FC<{ children: React.ReactNode; t: number; k: number }> = ({ children, t, k }) => (
  <div
    style={{
      position: "absolute",
      left: 0,
      right: 0,
      top: "88%",
      transform: `scaleY(-0.62) skewX(${Math.sin(t * 1.3) * 3}deg)`,
      transformOrigin: "50% 0%",
      opacity: 0.32 * k,
      filter: "url(#ripple) blur(1.2px)",
      WebkitMaskImage: "linear-gradient(0deg, rgba(0,0,0,0) 8%, rgba(0,0,0,.9) 100%)",
      maskImage: "linear-gradient(0deg, rgba(0,0,0,0) 8%, rgba(0,0,0,.9) 100%)",
      pointerEvents: "none",
    }}
  >
    {children}
  </div>
);
