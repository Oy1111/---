import { staticFile } from "remotion";
import { loadFont } from "@remotion/fonts";

loadFont({ family: "Anton", url: staticFile("fonts/anton-latin-400-normal.woff2") });
loadFont({ family: "Playfair", url: staticFile("fonts/playfair-display-latin-400-italic.woff2"), style: "italic" });
loadFont({ family: "SpaceMono", url: staticFile("fonts/space-mono-latin-700-normal.woff2") });
