// Genbrugelig bro mellem Remotion og vores canvas-scener (samme kontrakt som render.mjs: renderAt(t), TOTAL, ready).
// Scriptsene hentes fra public/ med staticFile() én gang pr. side; scenen tegner hver frame i useLayoutEffect.
import React, { useEffect, useLayoutEffect, useRef, useState } from "react";
import { AbsoluteFill, cancelRender, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig } from "remotion";

export type Scene = { TOTAL: number; ready: Promise<unknown>; renderAt: (t: number) => void };
type Factory = (canvas: HTMLCanvasElement, opt: { scale: number; base: string; cfg?: Record<string, unknown> }) => Scene;
type Win = Window & { __lyrikScripts?: Record<string, Promise<void>> } & Record<string, unknown>;

const loadScript = (src: string): Promise<void> => {
  const w = window as unknown as Win;
  const reg = (w.__lyrikScripts ??= {});
  return (reg[src] ??= new Promise<void>((res, rej) => {
    const s = document.createElement("script");
    s.src = src;
    s.onload = () => res();
    s.onerror = () => rej(new Error("Kunne ikke indlæse " + src));
    document.head.appendChild(s);
  }));
};

export const CanvasScene: React.FC<{ scripts: string[]; factory: string; cfg?: Record<string, unknown> }> = ({ scripts, factory, cfg }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const ref = useRef<HTMLCanvasElement>(null);
  const done = useRef(false);
  const [scene, setScene] = useState<Scene | null>(null);
  const [handle] = useState(() => delayRender("Indlæser canvas-scene", { timeoutInMilliseconds: 120000 }));

  useEffect(() => {
    let alive = true;
    (async () => {
      for (const s of scripts) await loadScript(staticFile(s));
      const make = (window as unknown as Win)[factory] as Factory | undefined;
      if (!make) throw new Error(`Scenen ${factory} blev ikke fundet i ${scripts.join(", ")}`);
      const first = scripts[0];
      const base = staticFile(first).slice(0, -first.length);
      const sc = make(ref.current!, { scale: width / 1080, base, cfg });
      await sc.ready;
      if (!alive) return;
      setScene(sc);
      if (!done.current) { done.current = true; continueRender(handle); }
    })().catch((e) => cancelRender(e));
    return () => { alive = false; };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useLayoutEffect(() => {
    scene?.renderAt(frame / fps);
  }, [scene, frame, fps]);

  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <canvas ref={ref} style={{ width: "100%", height: "100%" }} />
    </AbsoluteFill>
  );
};
