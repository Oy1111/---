export type Draw = (ctx: CanvasRenderingContext2D, t: number, lt: number) => void;
export type Scene = {
  name: string;
  from: number;
  to: number;
  base: Draw;
  top?: Draw;
  /** overgang IND i denne scene: penselstrøg (default), hårdt klip, hvid lys-overgang */
  inT?: "brush" | "cut" | "flash";
  dir?: number; // retning på penselstrøget (+1 venstre→højre, -1 højre→venstre)
  band?: string; // farve på den våde malingskant
  paint?: number;
  detail?: number;
};
