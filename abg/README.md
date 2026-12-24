# Quando Rondo – ABG (Opslaget)

54,53 s = 1636 billeder ved 30 fps, 1080×1920, sømløst loop på 20 takter (88 BPM). Udsnit af sangen: 1:29,8–2:24,3, fra "Ray Bans" til "my clip filled up".

**Idé:** ABG betyder "anybody can get it". Videoen er et opslag på en mur om natten med 17 strimler, som alle kan rive af. De 17 er også "seventeen times", og til sidst er opslaget fyldt op igen. Det er første billede. Linje for linje: skillets `references/scene-opskrifter.md` §AX.

## Sådan bygges den

1. `./opsaet.sh`: henter muren og gaden (Poly Haven), tre billeder fra musikvideoen og pressefotoet. Sangen og billeder af rigtige mennesker ligger ikke i repoet.
2. Læg sangen som `lyd/sang.wav` (48 kHz), og kør `python3 kode/lyd.py lyd/sang.wav lyd/loop.wav`.
3. `mkdir -p st && ABG_ROD=$PWD python3 kode/film.py stills st 91.2 100.75` giver billeder i fuld størrelse. Tiderne er sekunder i sangen.
4. `./render.sh`: 12 bidder, fire ad gangen, ca. 4 minutter på 4 kerner. `./render.sh 1 2` renderer kun de to om.
5. `./saml.sh film.mp4`: samler, lægger lyden på og koder.

`kode/` er en genvej til `.claude/skills/lyrik-videos-dk/template/lys/opslag/abg/`. `ord.py` har teksten og ordtiderne, `motiv.py` alle tryk, `film.py` scenerne og lyset.

## Kilder

- Mur og gade: Poly Haven (CC0). Skrifter: Anton, Inter og Caveat (OFL).
- Pressefotoet er fra Deezer, og to billeder er fra den officielle musikvideo (https://youtu.be/CaW5JW8NXRo). **Ikke fri: kun til brugerens egen fan-edit.** Rettighederne er fotografens og pladeselskabets.
- Mærkerne er de ægte og tilhører firmaerne: Jordan, Rolex, Glock, Google Maps og Instagram. Ray-Ban og New Era er skrevet som tekst, fordi deres logoer ikke kunne hentes.
