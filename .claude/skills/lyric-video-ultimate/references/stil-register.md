# Stil-register (alle stile lavet med lyric-video-ultimate)

Læs før hver ny stil, og tilføj en linje efter hver færdig video. En ny stil må ikke dele **medie + ramme** eller **palet + nøgleordsbehandling** med en linje herunder (eller med "Already used" i `viral-lyric-edit`).

Format:
`- <Kunstner - Titel> (<version>) · STIL: <navn> · KONCEPT: <én sætning> · MEDIE: … · RAMME: … · PALET: … · NØGLEORD: … · KAMERA: … · lærdom: …`

## Referencer (brugerens eksempler; bruges som niveau, ikke som færdige stile)
- R1 Plakat-noir · R2 Varm nat 2,5D · R3 Pastel-streg + landkort · R4 Navy blæk-streg 3D · R5 Projektor · R6 Rød dør graphic novel · R7 Y2K YouTube 2012 (se `stil-bibliotek.md`).

## Lavede videoer
- D1ma - Vågn op (v1, Remotion, ~58,6 s) · STIL: Papirteatret · KONCEPT: sønnen (D1MA) ser tilbage på morens nat som et papirteater, hvor papirmånen synker hele videoen og vender til sol på "VÅGN OP" · MEDIE: papir-klip (ru udklip, feDropShadow mellem lag, kornet papir) i React/SVG · RAMME: 13 scener med revet papir-wipe; dukketeater-dioramaer (facade, køkken, cutaway-lejlighed, celle, labyrint top-down, øje-nærbillede, vindue) · PALET: nat #0b1322/#111c31 · blå #24385a · creme #efe6d4 · lampe #f2c46d · rød #c8202a → morgen #f7b26a/#f6d9a0 · NØGLEORD: creme papirbogstaver der folder op (rotateX), røde nøgleord, Playfair italic småord, usungne ord svagt · KAMERA: langsom parallax-zoom pr. scene + rystelse på slag · lærdom: Whisper-scan i 0,8 s-vinduer kræver `max_tokens_per_second=25` (ellers afkortet); overlappende dialog må ordnes manuelt; slå ord op pr. linje (`atL(ord, linje)`) i stedet for n-te forekomst; italic-markup kun ét ord ad gangen; følsomme linjer (overgreb, selvmordstanker) vises kun symbolsk (revet foto, papirflager, skygge med horn).
