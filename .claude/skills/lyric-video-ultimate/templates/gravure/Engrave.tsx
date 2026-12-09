import { staticFile } from "remotion";
// Gravure-filter: gråtone-illustration -> kobberstik-linjer i én blækfarve.
// Lyse toner = tynde/ingen linjer, mørke = tykke linjer + krydsskravering.
export const EngraveDefs: React.FC<{ id: string; ink: string; w?: number; h?: number; paper?: string }> = ({ id, ink, w = 1080, h = 1920, paper }) => {
  const c = hex(ink);
  return (
    <filter id={id} x={0} y={0} width={w} height={h} filterUnits="userSpaceOnUse" colorInterpolationFilters="sRGB">
      <feColorMatrix in="SourceGraphic" type="matrix" values="0.3 0.59 0.11 0 0  0.3 0.59 0.11 0 0  0.3 0.59 0.11 0 0  0 0 0 1 0" result="g0" />
      <feFlood floodColor="#ffffff" result="white" />
      <feComposite in="g0" in2="white" operator="over" result="L" />
      <feImage href={staticFile("screen1.png")} x={0} y={0} width={1080} height={1920} preserveAspectRatio="none" result="s1" />
      <feImage href={staticFile("screen2.png")} x={0} y={0} width={1080} height={1920} preserveAspectRatio="none" result="s2" />
      <feComposite in="L" in2="s1" operator="arithmetic" k1={0} k2={1} k3={-1} k4={0.5} result="v1" />
      <feComponentTransfer in="v1" result="o1">
        <feFuncR type="linear" slope={9} intercept={-4} /><feFuncG type="linear" slope={9} intercept={-4} /><feFuncB type="linear" slope={9} intercept={-4} />
      </feComponentTransfer>
      <feComposite in="L" in2="s2" operator="arithmetic" k1={0} k2={1} k3={-0.45} k4={0.5 - 0.0} result="v2" />
      <feComponentTransfer in="v2" result="o2">
        <feFuncR type="linear" slope={9} intercept={-4.2} /><feFuncG type="linear" slope={9} intercept={-4.2} /><feFuncB type="linear" slope={9} intercept={-4.2} />
      </feComponentTransfer>
      <feBlend in="o1" in2="o2" mode="multiply" result="o" />
      <feColorMatrix in="o" type="matrix" values={`0 0 0 0 ${c[0]}  0 0 0 0 ${c[1]}  0 0 0 0 ${c[2]}  -1 0 0 0 1`} result="inked" />
      {paper ? <feFlood floodColor={paper} result="pp" /> : null}
      {paper ? <feComposite in="inked" in2="pp" operator="over" result="inked2" /> : null}
      <feComposite in={paper ? "inked2" : "inked"} in2="SourceAlpha" operator="in" />
    </filter>
  );
};
export const hex = (h: string) => {
  const n = parseInt(h.slice(1), 16);
  return [((n >> 16) & 255) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255];
};
