// Indlæser fonte og billeder. url(p) giver den rigtige sti (dev.html: "public/"+p, Remotion: staticFile(p)).
// Læg filerne i public/fonts og public/img. Fonte: `npm pack @fontsource/<navn>` → files/<navn>-latin-*.woff2 (latin dækker æøå).
export const FONTS = [
  // ["Cinzel", "fonts/cinzel-latin-900-normal.woff2", { weight: "900" }],
  // ["Playfair Display", "fonts/playfair-display-latin-700-italic.woff2", { weight: "700", style: "italic" }],
  // ["Space Mono", "fonts/space-mono-latin-700-normal.woff2", { weight: "700" }],
];
export const IMAGES = {
  // rapper: "img/rapper_engr.png",
};

export async function loadAll(url) {
  await Promise.all(FONTS.map(async ([fam, p, desc]) => { const f = new FontFace(fam, `url(${url(p)})`, desc); await f.load(); document.fonts.add(f); }));
  const imgs = {};
  await Promise.all(Object.entries(IMAGES).map(([k, p]) => new Promise((res, rej) => {
    const im = new Image();
    im.onload = () => { imgs[k] = im; res(); };
    im.onerror = () => rej(new Error("billede mangler: " + p));
    im.src = url(p);
  })));
  return imgs;
}
