import { continueRender, delayRender, staticFile } from "remotion";

const h = delayRender("fonts");
const faces = [
  new FontFace("Anton", `url(${staticFile("fonts/anton-latin-400-normal.woff2")})`),
  new FontFace("Playfair", `url(${staticFile("fonts/playfair-display-latin-400-italic.woff2")})`, { style: "italic", weight: "400" }),
  new FontFace("Playfair", `url(${staticFile("fonts/playfair-display-latin-700-italic.woff2")})`, { style: "italic", weight: "700" }),
  new FontFace("SpaceMono", `url(${staticFile("fonts/space-mono-latin-700-normal.woff2")})`, { weight: "700" }),
];
Promise.all(faces.map((f) => f.load().then((ff) => document.fonts.add(ff))))
  .then(() => continueRender(h))
  .catch((e) => {
    console.error(e);
    continueRender(h);
  });
