import React from "react";
import { clamp, easeOut, smooth, ramp } from "../lib";
import { TL } from "../data/events";
import { isRinging, phoneLight } from "./Yacht";

const SANS = "'Liberation Sans', Arial, Helvetica, sans-serif";
/** skærm i 390x844-koordinater, skaleret til en telefon på ~39x84 world units, liggende fladt (scaleY 0.62) */
const S = 0.1;

const Heart: React.FC<{ x: number; y: number; s: number; c?: string }> = ({ x, y, s, c = "#ff3b47" }) => (
  <path transform={`translate(${x},${y}) scale(${s})`} d="M0,4 C-6,-4 -14,0 -10,7 L0,16 L10,7 C14,0 6,-4 0,4Z" fill={c} />
);

/** hendes kontaktbillede: kvinde med langt hår og creoler */
export const HerFace: React.FC<{ r: number; big?: boolean }> = ({ r, big }) => (
  <g>
    <circle r={r} fill="#d9a0b8" />
    <circle r={r} fill="url(#gWallpaper)" opacity={0.55} />
    <g transform={`scale(${r / 100})`}>
      {/* hår bagved */}
      <path d="M-62,-20 C-70,-80 -20,-104 8,-100 C52,-96 74,-60 68,-10 C66,30 74,70 86,100 L-86,100 C-70,60 -58,30 -62,-20Z" fill="#1b1112" />
      {/* hals og skuldre */}
      <path d="M-16,40 L-14,70 C-40,76 -70,86 -80,104 L80,104 C70,86 40,76 14,70 L16,40Z" fill="#b07a5c" />
      <path d="M-60,104 C-40,84 40,84 60,104Z" fill="#2a1d24" />
      {/* ansigt */}
      <ellipse cx={0} cy={-6} rx={38} ry={50} fill="#c48a68" />
      <path d="M-38,-6 C-38,30 -16,46 0,46 C16,46 38,30 38,-6 C30,20 14,34 0,34 C-14,34 -30,20 -38,-6Z" fill="#9c6a50" opacity={0.5} />
      {/* bryn, øjne med vipper */}
      <path d="M-28,-22 Q-17,-30 -6,-24" stroke="#1b1112" strokeWidth={4} fill="none" strokeLinecap="round" />
      <path d="M6,-24 Q17,-30 28,-22" stroke="#1b1112" strokeWidth={4} fill="none" strokeLinecap="round" />
      <path d="M-26,-10 Q-17,-16 -8,-10 Q-17,-6 -26,-10Z" fill="#fff" />
      <path d="M8,-10 Q17,-16 26,-10 Q17,-6 8,-10Z" fill="#fff" />
      <circle cx={-17} cy={-10} r={4} fill="#2b1810" />
      <circle cx={17} cy={-10} r={4} fill="#2b1810" />
      <path d="M-28,-11 Q-17,-19 -6,-11" stroke="#120a0a" strokeWidth={3} fill="none" />
      <path d="M6,-11 Q17,-19 28,-11" stroke="#120a0a" strokeWidth={3} fill="none" />
      {/* næse */}
      <path d="M-2,-4 Q-6,12 -6,14 Q0,18 6,14" stroke="#8a5a42" strokeWidth={2.5} fill="none" />
      {/* glossy læber */}
      <path d="M-14,26 Q-6,20 0,23 Q6,20 14,26 Q6,33 0,33 Q-6,33 -14,26Z" fill="#b23a4e" />
      <ellipse cx={-3} cy={29} rx={4} ry={1.5} fill="#ffd0d8" opacity={0.8} />
      {/* hår foran (sidebena) */}
      <path d="M-40,-30 C-30,-70 30,-74 42,-30 C30,-52 4,-58 -10,-50 C-20,-46 -32,-40 -40,-30Z" fill="#1b1112" />
      <path d="M-40,-30 C-48,10 -46,50 -58,80 L-44,80 C-38,50 -40,10 -36,-12Z" fill="#1b1112" />
      <path d="M40,-30 C48,10 46,50 58,80 L44,80 C38,50 40,10 36,-12Z" fill="#1b1112" />
      {/* creoler */}
      <circle cx={-40} cy={18} r={11} fill="none" stroke="#e8c46a" strokeWidth={3.5} />
      <circle cx={40} cy={18} r={11} fill="none" stroke="#e8c46a" strokeWidth={3.5} />
      {big && <path d="M-30,-60 Q0,-80 30,-60" stroke="#5a3a3a" strokeWidth={3} fill="none" opacity={0.5} />}
    </g>
  </g>
);

const Bars: React.FC<{ n: number; x: number; y: number }> = ({ n, x, y }) => (
  <g transform={`translate(${x},${y})`}>
    {[0, 1, 2, 3].map((i) => (
      <rect key={i} x={i * 9} y={-6 - i * 4} width={6} height={6 + i * 4} rx={1.5} fill="#fff" opacity={i < n ? 1 : 0.28} />
    ))}
  </g>
);

const Notif: React.FC<{ y: number; title: string; body: string; k: number; red?: boolean; icon?: "msg" | "call" }> = ({ y, title, body, k, red, icon = "msg" }) => {
  if (k <= 0) return null;
  const e = easeOut(k);
  return (
    <g transform={`translate(0,${y + (1 - e) * -40})`} opacity={e}>
      <rect x={18} y={0} width={354} height={104} rx={24} fill="#f2f4f8" opacity={0.2} />
      <rect x={18} y={0} width={354} height={104} rx={24} fill="#1b2230" opacity={0.55} />
      <rect x={34} y={20} width={40} height={40} rx={10} fill={icon === "call" ? "#2bd46a" : "#2f9bff"} />
      {icon === "msg" ? (
        <path d="M44,32 h20 a4,4 0 0 1 4,4 v10 a4,4 0 0 1 -4,4 h-12 l-6,5 v-5 h-2 a4,4 0 0 1 -4,-4 v-10 a4,4 0 0 1 4,-4Z" fill="#fff" />
      ) : (
        <path d="M46,30 q-4,0 -3,6 q4,12 14,16 q6,1 6,-3 l-1,-4 l-6,-1 l-2,3 q-5,-3 -7,-7 l3,-2 l-1,-6Z" fill="#fff" />
      )}
      <text x={88} y={42} fontFamily={SANS} fontWeight={700} fontSize={26} fill="#fff">{title}</text>
      <Heart x={88 + title.length * 15.5 + 12} y={24} s={1.25} />
      <text x={88} y={82} fontFamily={SANS} fontSize={27} fill={red ? "#ff6a72" : "#e4e9f1"}>{body}</text>
      <text x={352} y={42} fontFamily={SANS} fontSize={20} fill="#aab4c4" textAnchor="end">nu</text>
    </g>
  );
};

export const Phone: React.FC<{ t: number; frame: number }> = ({ t }) => {
  const light = phoneLight(t);
  const bars = t < TL.landet ? 4 : t < TL.sejl ? 2 : t < TL.offline ? 1 : 0;
  const batt = t < TL.uhh ? 23 : t < TL.forstaa ? 9 : 1;
  const ringA = t > TL.hun - 0.2 && t < TL.fejl + 0.05;
  const failA = t >= TL.fejl && t < TL.fejl + 0.9;
  const ringB = t > TL.ringede - 0.15 && t < TL.ringede + 1.4;
  const baby = t > TL.baby - 0.15 && t < TL.naarjeg;
  const dead = t >= TL.naarjeg;
  const offK = ramp(t, TL.offline, 0.25);
  const silent = t > TL.sige - 0.1;
  const missed = t < TL.fejl ? 0 : t < TL.offline ? 3 : t < TL.ringede ? 7 : t < TL.baby ? 9 : 12;
  const showCall = (ringA && !failA) || ringB || baby;
  const pulse = isRinging(t) ? 0.5 + 0.5 * Math.sin(t * 14) : 0;

  return (
    <g transform="scale(1,0.62) rotate(-7)">
      {/* tykkelse / sidekant */}
      <rect x={-20.5} y={-40.5} width={41} height={85} rx={6} fill="#05070a" transform="translate(0,3)" />
      <rect x={-20.5} y={-42.5} width={41} height={85} rx={6} fill="url(#gPhoneBody)" />
      <rect x={-20.5} y={-42.5} width={41} height={85} rx={6} fill="none" stroke="#7d8aa0" strokeWidth={0.7} />
      {/* skærm */}
      <g transform={`translate(${-19.5},${-41.2}) scale(${S})`}>
        <defs>
          <clipPath id="scr">
            <rect x={0} y={0} width={390} height={824} rx={46} />
          </clipPath>
        </defs>
        <g clipPath="url(#scr)">
          <rect x={0} y={0} width={390} height={824} fill="#020304" />
          {!dead && (
            <g opacity={light}>
              {/* baggrund: måneskin over vand */}
              <rect x={0} y={0} width={390} height={824} fill="url(#gWallpaper)" />
              <circle cx={250} cy={300} r={60} fill="#e8eef8" opacity={0.85} />
              <circle cx={250} cy={300} r={140} fill="#9db3d1" opacity={0.18} />
              <rect x={0} y={520} width={390} height={304} fill="#0b1124" opacity={0.85} />
              <path d="M250,520 L232,824 L270,824Z" fill="#cfdcec" opacity={0.18} />
              {Array.from({ length: 7 }).map((_, i) => (
                <rect key={i} x={244 - i * 4} y={540 + i * 40} width={12 + i * 6} height={3} rx={1.5} fill="#e6eef8" opacity={0.55} />
              ))}
              {showCall && <rect x={0} y={0} width={390} height={824} fill="#06080e" opacity={0.72} />}

              {/* statuslinje */}
              <text x={40} y={44} fontFamily={SANS} fontWeight={700} fontSize={22} fill="#fff">03:47</text>
              <Bars n={bars} x={260} y={44} />
              {offK > 0 && (
                <g opacity={offK}>
                  <text x={262} y={44} fontFamily={SANS} fontWeight={700} fontSize={18} fill="#fff" opacity={0}>.</text>
                </g>
              )}
              {silent && (
                <g transform="translate(310,30)">
                  <path d="M0,-6 q6,0 6,8 l0,6 l3,3 l-18,0 l3,-3 l0,-6 q0,-8 6,-8Z" fill="#ff6a72" />
                  <line x1={-10} y1={-8} x2={10} y2={16} stroke="#ff6a72" strokeWidth={2.5} />
                </g>
              )}
              <g transform="translate(330,30)">
                <rect x={0} y={0} width={36} height={18} rx={5} fill="none" stroke="#fff" strokeWidth={2} opacity={0.8} />
                <rect x={3} y={3} width={Math.max(2, (30 * batt) / 100)} height={12} rx={2} fill={batt < 10 ? "#ff3b47" : "#fff"} />
                <rect x={37} y={6} width={3} height={6} rx={1} fill="#fff" opacity={0.8} />
              </g>

              {!showCall && (
                <g>
                  {/* låseskærm */}
                  <text x={195} y={130} textAnchor="middle" fontFamily={SANS} fontSize={26} fill="#e6ecf5">torsdag 11. december</text>
                  <text x={195} y={250} textAnchor="middle" fontFamily="Anton" fontSize={132} fill="#f4f7fb">03:47</text>
                  {/* beskeder */}
                  <Notif y={300} title="Baby" body="er du på vej??" k={ramp(t, TL.vej - 0.35, 0.25)} />
                  <Notif y={414} title="Baby" body="du SAGDE du var på vej" k={ramp(t, TL.sagde, 0.25)} />
                  <Notif y={300} title="Baby" body="det' DIN fejl" k={ramp(t, TL.fejl + 0.9, 0.2)} red />
                  <Notif y={414} title="Baby" body="føler du ingen skyld?!" k={ramp(t, TL.skyld - 0.1, 0.2)} red />
                  {missed > 0 && t > TL.fejl + 0.9 && (
                    <Notif y={528} title="Baby" body={`Ubesvarede opkald (${missed})`} k={1} icon="call" red />
                  )}
                  {silent && t < TL.offline && (
                    <g transform={`translate(195,${700 - easeOut(ramp(t, TL.sige - 0.1, 0.2)) * 20})`} opacity={1 - ramp(t, TL.sige + 2.2, 0.4)}>
                      <rect x={-130} y={-34} width={260} height={68} rx={34} fill="#1b2230" opacity={0.9} />
                      <path d="M-86,-10 q8,0 8,10 l0,8 l4,4 l-24,0 l4,-4 l0,-8 q0,-10 8,-10Z" fill="#ff6a72" transform="translate(4,0)" />
                      <line x1={-98} y1={-14} x2={-70} y2={18} stroke="#ff6a72" strokeWidth={3} />
                      <text x={-50} y={10} fontFamily={SANS} fontWeight={700} fontSize={26} fill="#fff">Lydløs til</text>
                    </g>
                  )}
                  {offK > 0 && (
                    <g transform={`translate(195,${700})`} opacity={offK}>
                      <rect x={-160} y={-40} width={320} height={80} rx={40} fill="#ff3b47" opacity={0.92} />
                      <path d="M-120,4 l18,-6 l-4,-22 l8,0 l12,20 l20,-6 l4,-8 l6,0 l-2,12 l2,12 l-6,0 l-4,-8 l-20,-6 l-12,20 l-8,0 l4,-22Z" fill="#fff" transform="translate(-4,4) scale(0.9)" />
                      <text x={-60} y={10} fontFamily={SANS} fontWeight={700} fontSize={27} fill="#fff">Ingen forbindelse</text>
                    </g>
                  )}
                </g>
              )}

              {showCall && (
                <g>
                  {/* opkaldsskærm */}
                  <text x={195} y={150} textAnchor="middle" fontFamily={SANS} fontSize={26} fill="#c9d3e2">{ringB && t > TL.offline ? "Ringer … ingen forbindelse" : baby ? "FaceTime-video" : "mobil"}</text>
                  <g transform={`translate(195,${baby ? 380 : 330})`}>
                    {[1, 2, 3].map((i) => (
                      <circle key={i} r={(baby ? 120 : 90) + i * 22 + pulse * 10} fill="none" stroke="#fff" strokeWidth={2} opacity={(0.25 - i * 0.06) * (0.5 + pulse)} />
                    ))}
                    <HerFace r={baby ? 120 : 90} big={baby} />
                  </g>
                  {ringB && t > TL.offline && (
                    <g transform="translate(195,580)">
                      <rect x={-150} y={-32} width={300} height={64} rx={32} fill="#ff3b47" opacity={0.92} />
                      <text x={0} y={10} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={26} fill="#fff">Ingen forbindelse</text>
                    </g>
                  )}
                  <text x={195} y={baby ? 580 : 490} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={54} fill="#fff">Baby</text>
                  <Heart x={195 + 74} y={baby ? 545 : 455} s={2} />
                  <g transform="translate(0,690)">
                    <circle cx={100} cy={0} r={40} fill="#ff3b47" />
                    <path d="M84,-6 q16,-10 32,0 l0,8 l-8,2 l-2,-6 q-6,-2 -12,0 l-2,6 l-8,-2Z" fill="#fff" />
                    <circle cx={290} cy={0} r={40} fill="#2bd46a" opacity={ringB && t > TL.offline ? 0.25 : 1} />
                    <path d="M276,-6 q16,-10 28,0 l0,6 l-8,2 l-2,-6 q-4,-2 -10,0 l-2,6 l-6,-2Z" fill="#fff" transform="rotate(-135,290,0)" />
                  </g>
                </g>
              )}
              {failA && (
                <g>
                  <rect x={0} y={0} width={390} height={824} fill="#06080e" opacity={0.75} />
                  <text x={195} y={420} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={36} fill="#ff6a72">Opkald mislykkedes</text>
                  <text x={195} y={470} textAnchor="middle" fontFamily={SANS} fontSize={26} fill="#c9d3e2">Baby</text>
                </g>
              )}
              {/* batteri-advarsel før den dør */}
              {t > TL.forstaa && t < TL.naarjeg && (
                <g transform="translate(195,770)">
                  <rect x={-150} y={-30} width={300} height={60} rx={30} fill="#1b2230" opacity={0.92} />
                  <text x={0} y={10} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={25} fill="#ff6a72">Batteri 1 %</text>
                </g>
              )}
            </g>
          )}
          {/* sluk-animation: lys der kollapser */}
          {t > TL.naarjeg && t < TL.naarjeg + 0.25 && (
            <rect x={0} y={412 - 400 * (1 - (t - TL.naarjeg) / 0.25)} width={390} height={800 * (1 - (t - TL.naarjeg) / 0.25)} fill="#fff" opacity={0.6} />
          )}
          {/* glas-refleks af månen */}
          <path d="M0,0 L180,0 L40,824 L0,824Z" fill="#fff" opacity={dead ? 0.07 : 0.035} />
          <ellipse cx={280} cy={160} rx={40} ry={26} fill="#e8eef8" opacity={dead ? 0.25 : 0.06} />
        </g>
      </g>
      {/* skærmlys på bordet når den vibrerer */}
      {clamp(smooth(0)) > 99 && null}
    </g>
  );
};
