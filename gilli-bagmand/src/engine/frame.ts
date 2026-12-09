import {engrave, toneCss, EngLayer} from './engrave';
import {assets, NW, NH, WIN, PAL, mk} from './paper';
import {drawNoteDeco, drawLineText} from './note';
import {beatCam, nearest} from './beat';
import {transition, TransKind, TransOpt} from './trans';
import {BEATS} from '../data/timing';

export type Cam = {x: number; y: number; s: number; r?: number};
export type Mode = {uv?: number; back?: number; flash?: number; dark?: number};
export type Scene = {
  id: string; start: number; end: number; serial?: string;
  cam: (lt: number, t: number) => Cam;
  draw: (F: F) => void;          // inde i vignet-vinduet (klippet)
  free?: (F: F) => void;         // uden klip (ting der stikker ud af rammen)
  under?: (F: F) => void;        // farvet undertryk i U (klippet til vinduet)
  mode?: (lt: number, t: number) => Mode;
  text?: boolean;                // false = ingen sangtekst (fx outro)
  uvText?: boolean;              // teksten trykkes også med fluorescerende blæk
  deco?: boolean;                // true = hel seddel med ramme (outro); ellers fylder scenen hele skærmen
  denom?: string;
  postNote?: (c: CanvasRenderingContext2D, camM: DOMMatrix, t: number) => void; // efterbehandling af færdig seddel
  preO?: (c: CanvasRenderingContext2D, camM: DOMMatrix, t: number) => void; // på det graverede lag før konturer/folie (fx negativ)
  trans?: TransKind; topt?: TransOpt; // overgang IND i scenen
  move?: Move;                   // kamerabevægelse hen over scenen (2,5D: virker med parallakse i view())
};
export type Move = 'push' | 'pull' | 'panL' | 'panR' | 'rise' | 'drop' | 'orbit' | 'none';
export type MV = {x: number; y: number; z: number; r: number};
const sm = (x: number) => { x = x < 0 ? 0 : x > 1 ? 1 : x; return x * x * (3 - 2 * x); };
export function moveAt(kind: Move | undefined, lt: number, dur: number): MV {
  const u = sm(lt / Math.max(0.5, dur)), m: MV = {x: 0, y: 0, z: 0, r: 0};
  switch (kind) {
    case 'push': m.z = 0.2 * u; m.y = -20 * u; break;
    case 'pull': m.z = 0.22 * (1 - u); break;
    case 'panL': m.x = 150 - 300 * u; m.z = 0.1; break;
    case 'panR': m.x = -150 + 300 * u; m.z = 0.1; break;
    case 'rise': m.y = 170 - 230 * u; m.z = 0.06 + 0.1 * u; break;
    case 'drop': m.y = -150 + 200 * u; m.z = 0.12; break;
    case 'orbit': m.x = -Math.cos(u * Math.PI) * 150; m.z = 0.06 + 0.12 * u; m.r = (u - 0.5) * 0.035; break;
  }
  m.z += 0.09 * Math.exp(-Math.max(0, lt) / 0.22); // snap-zoom når scenen lander
  return m;
}
// scenens verden (vignetten 52..1028 x 640..1708) skaleres op og fylder hele skærmen; teksten ligger øverst ovenpå
export const BASE = new DOMMatrix().translate(540, 1100).scale(1.12).translate(-540, -1174);
export type F = {
  t: number; lt: number; sc: Scene; cam: Cam; camM: DOMMatrix;
  S: CanvasRenderingContext2D; U: CanvasRenderingContext2D; O: CanvasRenderingContext2D;
  Fl: CanvasRenderingContext2D; M: CanvasRenderingContext2D;
  li: number; // aktuelt engraver-lag
  mv: MV; inScene: boolean;
  T: (tone: number, ang: number, pat?: number, prm?: number) => string;
  layer: (i: number, inner?: DOMMatrix, period?: number) => void;
  center: (i: number, x: number, y: number) => void; // ring-centrum (i lag-koordinater)
};

let B: any = null;
function bufs() {
  if (B) return B;
  const c = (w = NW, h = NH) => mk(w, h).getContext('2d', {willReadFrequently: true})!;
  B = {S: c(), U: c(), O: c(), Fl: c(), M: c(), out: c(), A: c(), B: c(), tmp: c(), small: mk(270, 480).getContext('2d')!};
  B.img = B.out.createImageData(NW, NH);
  return B;
}

export const camMatrix = (c: Cam) => new DOMMatrix().translate(NW / 2, NH / 2).rotate(((c.r || 0) * 180) / Math.PI).scale(c.s).translate(-c.x, -c.y);

// Renderer én seddel (scene) ind i target-canvas (1080x1920)
export function renderNote(target: CanvasRenderingContext2D, sc: Scene, t: number) {
  const A = assets(), b = bufs();
  const lt = t - sc.start;
  const cam = sc.cam(lt, t);
  const bc = beatCam(t);
  const mv = moveAt(sc.move, lt, sc.end - sc.start);
  const G = new DOMMatrix().translate(NW / 2 + bc.x, NH / 2 + bc.y).rotate(((bc.r + mv.r) * 180) / Math.PI).scale(1 + bc.z).translate(-NW / 2, -NH / 2);
  const camM = G.multiply(camMatrix(cam));
  const mode = (sc.mode ? sc.mode(lt, t) : {}) as Mode;
  const {S, U, O, Fl, M} = b;
  const all = [S, U, O, Fl, M];
  for (const c of all) { c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; }
  // U: bord + papir + undertryk
  U.drawImage(A.table, 0, 0, NW, NH);
  U.setTransform(camM);
  if (sc.deco !== true) U.drawImage(A.paper, -260, -420, NW + 520, NH + 840);
  else {
    U.save(); U.shadowColor = 'rgba(0,0,0,0.7)'; U.shadowBlur = 40 * cam.s; U.shadowOffsetY = 14 * cam.s;
    U.fillStyle = '#000'; U.fillRect(4, 4, NW - 8, NH - 8); U.restore();
    U.drawImage(A.paper, 0, 0);
  }
  if (sc.deco === true) U.drawImage(A.deco, 0, 0, NW, NH);
  S.fillStyle = 'rgb(255,0,0)'; S.fillRect(0, 0, NW, NH);
  O.clearRect(0, 0, NW, NH); Fl.clearRect(0, 0, NW, NH);
  M.fillStyle = '#fff'; M.fillRect(0, 0, NW, NH);

  const layers: EngLayer[] = [];
  const centers: number[][] = [];
  const setL = (i: number, m: DOMMatrix, period = 7) => {
    for (const c of all) c.setTransform(m);
    const inv = m.inverse();
    layers[i] = {inv: [inv.a, inv.b, inv.c, inv.d, inv.e, inv.f], period, px: Math.sqrt(Math.abs(inv.a * inv.d - inv.b * inv.c))};
  };
  const F: F = {
    t, lt, sc, cam, camM, S, U, O, Fl, M, li: 0, mv, inScene: false,
    T: (tone, ang, pat = 0, prm = 0) => toneCss(tone, ang, pat, F.li, prm),
    layer: (i, inner, period) => {
      F.li = i;
      if (!F.inScene) return setL(i, inner ? camM.multiply(inner) : camM, period);
      // scene-lag: BASE (fuld skærm) + evt. view(); uden view() bruges kamerabevægelsen direkte
      const own = inner || new DOMMatrix().translate(540, 1174).scale(1 + mv.z).translate(-540 - mv.x, -1174 - mv.y);
      setL(i, camM.multiply(BASE).multiply(own), period);
    },
    center: (i, x, y) => { centers[i] = [x, y]; },
  };
  // lag 3 = selve sedlen (tekst/dekor)
  F.layer(3); F.li = 3;
  if (sc.deco === true) drawNoteDeco(F);
  // scenen, klippet til vinduet
  F.inScene = sc.deco !== true;
  F.layer(0);
  const clip = sc.deco === true;
  for (const c of all) { c.save(); if (clip) { c.beginPath(); c.rect(WIN.x, WIN.y, WIN.w, WIN.h); c.clip(); } }
  if (sc.under) { F.layer(0); sc.under(F); }
  F.layer(0);
  sc.draw(F);
  for (const c of all) c.restore();
  if (sc.free) { F.layer(0); sc.free(F); }
  F.inScene = false;
  // sangtekst
  if (sc.text !== false) { F.layer(3); drawLineText(F); }
  if (!layers[0]) F.layer(0);
  // gravering
  const sImg = S.getImageData(0, 0, NW, NH), uImg = U.getImageData(0, 0, NW, NH);
  const inkCol = PAL.ink;
  const LL = [0, 1, 2, 3].map((k) => layers[k] || layers[3] || layers[0]);
  engrave(sImg, uImg, b.img, LL, centers, inkCol, 0.93);
  target.setTransform(1, 0, 0, 1, 0, 0);
  target.globalCompositeOperation = 'source-over'; target.globalAlpha = 1;
  target.putImageData(b.img, 0, 0);
  if (sc.preO) { target.save(); sc.preO(target, camM, t); target.restore(); target.setTransform(1, 0, 0, 1, 0, 0); target.globalAlpha = 1; target.globalCompositeOperation = 'source-over'; }
  target.drawImage(O.canvas, 0, 0);
  if (sc.postNote) { target.save(); sc.postNote(target, camM, t); target.restore(); target.setTransform(1, 0, 0, 1, 0, 0); target.globalAlpha = 1; target.globalCompositeOperation = 'source-over'; }
  // fluorescerende blæk er næsten usynligt i normalt lys
  const uv = mode.uv || 0, back = mode.back || 0;
  target.globalAlpha = 0.06 * (1 - uv); target.drawImage(Fl.canvas, 0, 0); target.globalAlpha = 1;
  if (back > 0) {
    // lys bagfra: papiret gløder varmt, vandmærket og bagsiden skinner igennem
    target.save();
    target.globalCompositeOperation = 'multiply'; target.globalAlpha = back;
    target.drawImage(M.canvas, 0, 0);
    target.globalAlpha = 0.18 * back; target.setTransform(-1, 0, 0, 1, NW, 0); target.drawImage(O.canvas, 0, 0);
    target.setTransform(1, 0, 0, 1, 0, 0);
    target.globalCompositeOperation = 'screen'; target.globalAlpha = 1;
    target.setTransform(camM);
    const g = target.createRadialGradient(540, 1150, 50, 540, 1150, 1100);
    g.addColorStop(0, `rgba(255,214,150,${0.55 * back})`); g.addColorStop(1, `rgba(255,170,90,${0.12 * back})`);
    target.fillStyle = g; target.fillRect(0, 0, NW, NH);
    target.restore();
  }
  if (uv > 0) {
    target.save();
    target.globalCompositeOperation = 'multiply';
    const k = uv, mix = (a: number, b2: number) => Math.round(a + (b2 - a) * k);
    target.fillStyle = `rgb(${mix(255, 62)},${mix(255, 44)},${mix(255, 140)})`; target.fillRect(0, 0, NW, NH);
    target.globalCompositeOperation = 'lighter'; target.globalAlpha = k;
    target.drawImage(Fl.canvas, 0, 0);
    target.setTransform(camM); target.globalAlpha = 0.75 * k; target.drawImage(A.uvFib, 0, 0);
    target.restore();
  }
  return {cam, camM, mode, bc};
}

// overgangens midtpunkt: scenestart, snappet til nærmeste beat hvis det ligger tæt på
const PRE = 0.2, POST = 0.22;
const mids = new Map<Scene, number>();
export function transMid(sc: Scene) {
  if (!mids.has(sc)) {
    const b = nearest(BEATS, sc.start);
    mids.set(sc, b >= sc.start - 0.2 && b <= sc.start + 0.06 ? b : sc.start);
  }
  return mids.get(sc)!;
}
// Hele billedet: aktuel scene, evt. overgang til/fra naboscenen, lampe + post
export function renderFrame(ctx: CanvasRenderingContext2D, scenes: Scene[], t: number, post: (ctx: CanvasRenderingContext2D, t: number, info: any) => void) {
  const b = bufs();
  let i = scenes.findIndex((s) => t >= s.start && t < s.end);
  if (i < 0) i = t < scenes[0].start ? 0 : scenes.length - 1;
  // find en aktiv overgang (enten ind i scene i eller ind i scene i+1)
  let j = -1;
  for (const k of [i, i + 1]) {
    const sc = scenes[k];
    if (!sc || k === 0 || sc.trans === 'cut') continue;
    const m = transMid(sc);
    if (t >= m - PRE && t < m + POST) j = k;
  }
  let info: any;
  if (j > 0) {
    const sc = scenes[j], m = transMid(sc), p = (t - (m - PRE)) / (PRE + POST);
    renderNote(b.A, scenes[j - 1], Math.min(t, scenes[j - 1].end + POST));
    info = renderNote(b.B, sc, t);
    transition(ctx, sc.trans || 'flip', b.A.canvas, b.B.canvas, p, sc.topt);
    info = {...info, trans: sc.trans, tp: p};
  } else {
    info = renderNote(ctx, scenes[i], t);
  }
  post(ctx, t, {...info, sc: scenes[i], i});
}
