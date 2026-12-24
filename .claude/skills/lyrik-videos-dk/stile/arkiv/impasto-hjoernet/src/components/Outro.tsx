import React from "react";
import { Key } from "./Lyrics";
import { swash } from "./paintTex";
import { clamp, backOut, easeOut } from "../paint/util";

const ANTON = "Anton, Impact, sans-serif";
const PLAY = "Playfair, Georgia, serif";

const Heart = () => (
  <svg width="74" height="74" viewBox="0 0 24 24"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2.1 0 3.6 1.2 4.3 2.4h2c.7-1.2 2.2-2.4 4.3-2.4 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z" fill="#d9472b" stroke="#f1e7d2" strokeWidth="1.2" /></svg>
);
const Check = () => (
  <svg width="74" height="74" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="#2f7a5e" stroke="#f1e7d2" strokeWidth="1.2" /><path d="M7 12.4l3.2 3.2L17.2 8.6" fill="none" stroke="#f1e7d2" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round" /></svg>
);
const Bubble = () => (
  <svg width="74" height="74" viewBox="0 0 24 24"><path d="M4 4.5h16a1.8 1.8 0 0 1 1.8 1.8v9.4a1.8 1.8 0 0 1-1.8 1.8H10l-4.6 3.8v-3.8H4a1.8 1.8 0 0 1-1.8-1.8V6.3A1.8 1.8 0 0 1 4 4.5z" fill="#f4b52e" stroke="#f1e7d2" strokeWidth="1.2" /><circle cx="8" cy="11" r="1.3" fill="#1a1220" /><circle cx="12" cy="11" r="1.3" fill="#1a1220" /><circle cx="16" cy="11" r="1.3" fill="#1a1220" /></svg>
);

const Row: React.FC<{ now: number; at: number; icon: React.ReactNode; big: string; small: string }> = ({ now, at, icon, big, small }) => {
  const k = clamp((now - at) / 0.3);
  if (k <= 0) return null;
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 26, opacity: easeOut(k), transform: `translateX(${(1 - easeOut(k)) * -60}px) scale(${0.9 + backOut(k) * 0.1})`, marginBottom: 18 }}>
      {icon}
      <span style={{ fontFamily: ANTON, fontSize: 92, color: "#f4ead6", textShadow: "0 4px 0 rgba(10,8,14,.6)" }}>{big}</span>
      <span style={{ fontFamily: PLAY, fontStyle: "italic", fontWeight: 700, fontSize: 56, color: "#f6c35a", textShadow: "0 3px 10px rgba(0,0,0,.7)" }}>{small}</span>
    </div>
  );
};

/** Outro: kunstner + titel øverst, LIKE/FØLG/SKRIV på et mørkt penselstrøg forneden. */
export const Outro: React.FC<{ now: number; at: number }> = ({ now, at }) => {
  if (now < at) return null;
  const a = clamp((now - at) / 0.35);
  const panel = clamp((now - at - 0.2) / 0.4);
  return (
    <>
      <div style={{ position: "absolute", left: 40, right: 40, top: 190, textAlign: "center", opacity: a }}>
        <div style={{ fontFamily: ANTON, fontSize: 66, letterSpacing: "0.06em", color: "#f4ead6", textShadow: "0 4px 0 rgba(10,8,14,.6), 0 10px 24px rgba(0,0,0,.6)" }}>BENNY JAMZ &amp; NOAH CARTER</div>
        <div style={{ marginTop: 6 }}><Key w={{ w: "Outside", t: at + 0.15, key: true } as never} now={now} seed={91} /></div>
      </div>
      <div style={{ position: "absolute", left: 40, right: 40, top: 985, height: 520, opacity: panel }}>
        <div style={{ position: "absolute", inset: "-30px -60px", backgroundImage: `url(${swash("#0b1220", 5)})`, backgroundSize: "100% 100%", opacity: 0.88, WebkitMaskImage: `linear-gradient(90deg,#000 ${panel * 115 - 10}%, transparent ${panel * 115}%)` }} />
        <div style={{ position: "relative", padding: "40px 40px 0 70px" }}>
          <Row now={now} at={at + 0.45} icon={<Heart />} big="LIKE" small="hvis den ramte" />
          <Row now={now} at={at + 0.7} icon={<Check />} big="FØLG" small="for mere" />
          <Row now={now} at={at + 0.95} icon={<Bubble />} big="SKRIV" small="hvad du synes" />
          {now > at + 1.25 && (
            <div style={{ fontFamily: PLAY, fontStyle: "italic", fontWeight: 700, fontSize: 54, color: "#f1e7d2", marginTop: 8, marginLeft: 6, opacity: easeOut(clamp((now - at - 1.25) / 0.3)), textShadow: "0 3px 10px rgba(0,0,0,.7)" }}>
              …og ønsk det næste nummer
            </div>
          )}
        </div>
      </div>
    </>
  );
};
