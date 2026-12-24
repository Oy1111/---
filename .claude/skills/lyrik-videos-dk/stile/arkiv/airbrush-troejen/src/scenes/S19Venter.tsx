import React from "react";
import { SceneProps } from "./types";
import { Sparkle, camT } from "../ab/parts";
import { HerProfile } from "../ab/People";
import { at, ap, clamp, easeOut, kf, pulse } from "../lib";

/** 19 · VENTER – "Hun siger, hun ikk' venter meget længere": hende ved telefonen, beskeder tikker ind; LÆNGERE = urets visere snurrer. */
export const S19Venter: React.FC<SceneProps> = ({ t, lt }) => {
  const tH = at("hun", 19);
  const tS = at("siger,", 19);
  const tV = at("venter", 19);
  const tL = at("længere", 19);
  const b1 = easeOut(clamp((t - tH) / 0.25));
  const typing = t > tS && t < tV;
  const b2 = easeOut(clamp((t - tV) / 0.25));
  const spin = Math.max(0, t - tL + 0.1);
  const minute = 12 + lt * 2 + spin * spin * 60;
  const hour = 3 + minute / 60;
  const talk = (t > tS && t < tL + 0.3 ? Math.abs(Math.sin(t * 16)) : 0) * 0.7;
  const z = kf(lt, [[0, 1.06], [2.0, 1.0]]) * (1 + pulse(t, tL, 0.4) * 0.04);
  const mm = String(Math.floor(minute) % 60).padStart(2, "0");
  const hh = String(Math.floor(hour) % 24).padStart(2, "0");
  return (
    <g>
      <defs>
        <radialGradient id="s19bg" cx="0.6" cy="0.6" r="0.8">
          <stop offset="0" stopColor="#3a1f6a" />
          <stop offset="1" stopColor="#0a0616" />
        </radialGradient>
        <linearGradient id="s19scr" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#1d1645" />
          <stop offset="1" stopColor="#0b0910" />
        </linearGradient>
      </defs>
      <rect width={1080} height={1920} fill="url(#s19bg)" />
      <g transform={camT(540, 1200, z, 0.5)}>
        {/* uret */}
        <g transform="translate(250,1640)">
          <circle r={190} fill="url(#rGlowV)" opacity={0.6} />
          <circle r={150} fill="#1a1030" stroke="#ffd27a" strokeWidth={10} />
          {Array.from({ length: 12 }).map((_, i) => (
            <line key={i} x1={0} y1={-128} x2={0} y2={-112} stroke="#ffe8b0" strokeWidth={6} transform={`rotate(${i * 30})`} />
          ))}
          <line x1={0} y1={0} x2={0} y2={-70} stroke="#ffd27a" strokeWidth={10} strokeLinecap="round" transform={`rotate(${hour * 30})`} />
          <line x1={0} y1={0} x2={0} y2={-110} stroke="#ff8fc8" strokeWidth={6} strokeLinecap="round" transform={`rotate(${minute * 6})`} />
          <circle r={10} fill="#fff" />
          {spin > 0 && <circle r={150} fill="none" stroke="#ff8fc8" strokeWidth={4} opacity={0.6} strokeDasharray="20 30" transform={`rotate(${spin * 720})`} />}
        </g>
      </g>
      <g transform={camT(540, 1200, z, 1)}>
        <circle cx={720} cy={1250} r={480} fill="url(#rGlowB)" opacity={0.4} />
        <HerProfile x={250} y={1000} s={1.12} t={t} talk={talk} id="s19her" rim="#9fd0ff" />
        {/* telefonen */}
        <g transform="translate(730,1270) rotate(7)">
          <rect x={-230} y={-430} width={460} height={860} rx={60} fill="#0a0812" stroke="#3a3048" strokeWidth={8} />
          <rect x={-212} y={-412} width={424} height={824} rx={46} fill="url(#s19scr)" />
          <rect x={-60} y={-402} width={120} height={26} rx={13} fill="#000" />
          <text x={-170} y={-350} fontFamily="Anton" fontSize={26} fill="#fff" opacity={0.85}>{hh}:{mm}</text>
          <circle cx={-150} cy={-280} r={34} fill="#ff6fae" />
          <text x={-150} y={-268} textAnchor="middle" fontFamily="Bagel" fontSize={34} fill="#fff">H</text>
          <text x={-100} y={-272} fontFamily="Anton" fontSize={34} fill="#fff">Hende</text>
          <line x1={-212} y1={-230} x2={212} y2={-230} stroke="#3a3048" strokeWidth={2} />
          {b1 > 0 && (
            <g opacity={b1} transform={`translate(0,${(1 - b1) * 30})`}>
              <rect x={-190} y={-200} width={300} height={84} rx={36} fill="#ff6fae" />
              <text x={-170} y={-146} fontFamily="Anton" fontSize={38} fill="#fff">kommer du??</text>
            </g>
          )}
          {typing && (
            <g>
              <rect x={-190} y={-100} width={130} height={64} rx={30} fill="#3a2a48" />
              {[0, 1, 2].map((i) => (
                <circle key={i} cx={-156 + i * 30} cy={-68} r={9} fill="#fff" opacity={0.4 + 0.6 * Math.abs(Math.sin(t * 8 - i))} />
              ))}
            </g>
          )}
          {b2 > 0 && (
            <g opacity={b2} transform={`translate(0,${(1 - b2) * 30})`}>
              <rect x={-190} y={-100} width={330} height={84} rx={36} fill="#ff6fae" />
              <text x={-170} y={-46} fontFamily="Anton" fontSize={38} fill="#fff">jeg venter ikk'</text>
              <rect x={-190} y={0} width={250} height={84} rx={36} fill="#ff6fae" opacity={ap(t, tL, 0.2)} />
              <text x={-170} y={54} fontFamily="Anton" fontSize={38} fill="#fff" opacity={ap(t, tL, 0.2)}>meget længere</text>
            </g>
          )}
          <rect x={-212} y={330} width={424} height={82} fill="#120c20" />
          <rect x={-190} y={348} width={330} height={48} rx={24} fill="#24183a" />
          <rect x={-212} y={-412} width={424} height={824} rx={46} fill="#fff" opacity={0.04} />
        </g>
        {pulse(t, tL, 0.5) > 0 && Array.from({ length: 6 }).map((_, i) => <Sparkle key={i} x={250 + Math.cos(i) * 230} y={1640 + Math.sin(i) * 230} s={30 * pulse(t, tL, 0.5)} rot={i * 30} />)}
      </g>
    </g>
  );
};
