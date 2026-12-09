import { Scene } from "./types";
import { HOOK } from "./hook";
import { HOOK2 } from "./hook2";
import { VERSE1 } from "./verse";
import { VERSE2 } from "./verse2";
import { Painted } from "../paint/engine";
import { brushPath, wetEdge } from "./wipe";
import { clamp, ease } from "../paint/util";

export const SCENES: Scene[] = [...HOOK, ...HOOK2, ...VERSE1, ...VERSE2];
export const TOTAL = 59.0;

const TW = 0.42; // varighed af penselstrøgs-overgang

export const makeFrame = (t: number, fx: { zoom: number; sx: number; sy: number }): Painted => {
  let i = SCENES.findIndex((s) => t >= s.from && t < s.to);
  if (i < 0) i = t < SCENES[0].from ? 0 : SCENES.length - 1;
  const cur = SCENES[i];
  const nxt = SCENES[i + 1];
  // overgang ind i næste scene starter TW før dens start
  let trans: { a: Scene; b: Scene; k: number } | null = null;
  if (nxt && (nxt.inT ?? "brush") === "brush" && t > nxt.from - TW) trans = { a: cur, b: nxt, k: ease(clamp((t - (nxt.from - TW)) / TW)) };
  const prev = SCENES[i - 1];
  if (!trans && prev && (cur.inT ?? "brush") === "brush" && t < cur.from) trans = null;
  const cam = (ctx: CanvasRenderingContext2D) => { ctx.translate(540 + fx.sx, 960 + fx.sy); ctx.scale(fx.zoom, fx.zoom); ctx.translate(-540, -960); };
  return {
    paint: cur.paint ?? 1,
    detail: cur.detail ?? 1,
    base: (ctx) => {
      ctx.save(); cam(ctx);
      cur.base(ctx, t, t - cur.from);
      ctx.restore();
      if (trans) {
        ctx.save();
        cam(ctx);
        const dir = trans.b.dir ?? 1;
        const pts = brushPath(ctx, trans.k, dir, Math.round(trans.b.from * 10));
        ctx.save(); ctx.clip();
        trans.b.base(ctx, t, t - trans.b.from);
        ctx.restore();
        wetEdge(ctx, pts, trans.b.band ?? "#f4b52e", 0.9);
        ctx.restore();
      }
    },
    top: (ctx) => {
      ctx.save(); cam(ctx);
      if (trans) {
        ctx.save(); brushPath(ctx, trans.k, trans.b.dir ?? 1, Math.round(trans.b.from * 10)); ctx.rect(-200, -200, 1480, 2320); ctx.clip("evenodd");
        cur.top?.(ctx, t, t - cur.from);
        ctx.restore();
        ctx.save(); brushPath(ctx, trans.k, trans.b.dir ?? 1, Math.round(trans.b.from * 10)); ctx.clip();
        trans.b.top?.(ctx, t, t - trans.b.from);
        ctx.restore();
      } else cur.top?.(ctx, t, t - cur.from);
      ctx.restore();
    },
  };
};

/** hvid lys-overgang/flash-niveau (til "flash"-overgange) */
export const flashAt = (t: number) => {
  let f = 0;
  for (const s of SCENES) if (s.inT === "flash") f = Math.max(f, Math.exp(-Math.abs(t - s.from) * 9) * (t > s.from - 0.15 ? 1 : 0));
  return f;
};
