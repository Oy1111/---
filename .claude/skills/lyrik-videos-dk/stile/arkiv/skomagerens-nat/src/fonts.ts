import { loadFont } from "@remotion/fonts";
import { staticFile } from "remotion";

loadFont({ family: "Anton", url: staticFile("Anton.woff2") });
loadFont({ family: "Playfair", url: staticFile("PlayfairItalic.woff2"), style: "italic" });
loadFont({ family: "PlayfairB", url: staticFile("PlayfairBoldItalic.woff2"), style: "italic", weight: "700" });
loadFont({ family: "SpaceMonoB", url: staticFile("SpaceMonoBold.woff2") });
