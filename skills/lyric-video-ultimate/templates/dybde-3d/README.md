# Dybde-3D + vilde overgange (fra "Larry - 16" v2)

Ægte 2,5D/3D i Remotion UDEN WebGL: CSS-perspektiv på roden + hver scene som 3 lag (div'er) i dybden.
Se `Video2.eksempel.tsx` (komplet, virker) – kopiér `SceneStack`, `Layer`, kamera og overgangs-blokken.

## Opbygning
- Rod: `<AbsoluteFill style={{ perspective: 1600, perspectiveOrigin: "540px 900px" }}>`.
- Alle mellemliggende div'er: `transformStyle: "preserve-3d"`.
- `Layer z`: `translateZ(z) scale((P - z) / P * 1.14)` → laget fylder stadig billedet (1.14 = overscan, så kanter ikke ses når kameraet drejer).
  - z −520: papir + scenens baggrund + en stor langsomt drejende guilloche/mønster (giver parallakse-holdepunkt).
  - z 0: motivet (graveret/tegnet).
  - z +70: farve/guld/lys-overlays.
  - z +260…+520: forgrunds-ting (sedler/mønter/blade/røg) der drejer i 3D (`rotateY` på egen div) – rigtig 3D-dybde.
- Scenen returnerer `{ bg, eng, over }` – adskil baggrunden fra motivet, ellers er der ingen parallakse.
- Kamera (på en wrapper-div): `translateZ(push) rotateX(pitch) rotateY(yaw)` – yaw ±7°, pitch ±4°, push-in 0→110 px pr. scene, punch på nøgleord, beat-puls, rystelse.
- Tekst i eget lag OVEN på 3D-verdenen med 40 % af kameraets rotation (læselig, men lever med).

## Overgange (vælg forskellige, mindst 4 typer pr. video; tabel `TRANS[k] = [type, portalX, portalY]`)
| type | hvad der sker | brug når |
|---|---|---|
| portal | kameraet dykker IND i et objekt (taske, sprække, linse, pære, øregang, display): `transformOrigin` = objektets skærmpunkt, `scale 1→23` (p^2.6) + let rotation → mørk blæk-vignet → ny scene folder ud fra z −1400 | der er en åbning/et hul/en skærm i scenen |
| flip | hele billedet vendes som en seddel/mønt/kort: `rotateY 0→90`, så ny `-90→0`, let skalering ned midt i | sektionsskift, "two-face", vende noget |
| curl | siden hænges i toppen og løftes væk: `transformOrigin: top`, `rotateX 0→105°` med skygge; ny scene kommer frem bagved fra z −300 | rolige skift |
| strips | tællemaskine/bladring: 6 lodrette strimler (`clipPath: inset`) flyver op og vender `rotateY -95°` med forsinkelse 0,07 | tælle, penge, kort |
| stamp | et stort segl/stempel/objekt slår ned fra z +1300 og dækker skærmen; scenen skiftes under det; det flyver væk (z −2200, rotateY 70) | på et hårdt slag/nøgleord |
| dolly | kameraet flyver gennem den gamle scene (`translateZ → +1450`, fade) mens den nye kommer fra z −2600 | lange pauser, "rejse" |
- Varighed: fra b−0,32 s til b+0,36 s omkring linjeskiftet b. Ud-scenen fryses på `min(t, b)`, ind-scenen starter på `max(t, b)`.
- Ydelse: ~0,5–1 s/frame; strips renderer scenen 6×, men kun i 0,7 s.
- Fælder: `clipPath`/`opacity` på en preserve-3d-div flader den ud (ok kortvarigt). Skalering 20× af et SVG-lag bliver blødt – det ligner bevægelsessløring, men læg evt. en mørk vignet over til sidst.
- **VIGTIGT 1:** I et lag-system bliver hvide flader GENNEMSIGTIGE med gravure-filteret (hvid = ingen blæk). Giv filteret `paper` (EngraveDefs `paper=`), så hvidt bliver papirfarve inden for motivets form – ellers forsvinder månen, glas, sedler osv.
- **VIGTIGT 2:** Gradient-fill (`url(#…)`) i baggrundslaget (z −520) blev ikke tegnet i Chromes 3D-render → baggrunden blev gennemsigtig. Brug faste farver i baggrundslaget (gradienter virker fint i motiv-laget).
