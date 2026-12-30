#!/bin/bash
# alt råmaterialet til Uden for billedet:  bash hent.sh ARBEJDSMAPPE YOUTUBE-LINK sang.mp3   (ca. 250 MB, fem minutter). Bagefter: export ROD=ARBEJDSMAPPE/rod LYS_HENT=ARBEJDSMAPPE/hent HUSK=2
set -e; H=$(dirname "$(realpath "$0")"); T=$(realpath "$H/../../.."); R=$(realpath "$T/../stile"); mp3=$(realpath "$3"); mkdir -p "$1"/{foto,fri,link,rod,hent}; cd "$1"
px() { [ -s foto/$1.jpg ] || for e in jpeg jpg; do curl -sf -m 60 -A 'Mozilla/5.0' -o foto/$1.jpg "https://images.pexels.com/photos/$2/pexels-photo-$2.$e?auto=compress&cs=tinysrgb&w=$3" && return 0; done; [ -s foto/$1.jpg ] || echo "FEJL $1"; }      # Pexels. Bredden skal passe: udsnittene i verdener.py er i px
sg() { [ -s foto/$1.jpg ] || curl -sf -m 60 -A 'Mozilla/5.0' -o foto/$1.jpg "https://cdn.stocksnap.io/img-thumbs/960w/$2.jpg" || echo "FEJL $1"; }     # StockSnap, CC0
px toilet 17318732 3600; px napoli 19863280 2600; px bokse 9685255 2800; px boks2 21792435 2200; px mini 1386353 3000; px rum 10557067 3600; px seng 33753444 3400; px spritz 39215057 2400; px spritz2 39215055 2400; px plan 5805489 3600; px palme 7193661 3000; px koekken2 20374786 3000; px ring 1927260 1800
px paris 1461974 1600; px venedig 12954046 1600; px milano 9825648 1600; px jakker 7790205 4000; px hat 5698420 2600; px tinsel 10477128 2400; px lob1 4065510 3600; px lob2 4065512 3600; px tv 17552445 3000; px hav 9292848 2600; px hav2 29597083 2200; px cola 4113685 3600; px cola2 4113684 3600
sg vinge UFJYJULCKH; sg dyne SAKL1LQWRI
python3 "$T/lys/hent.py" "$PWD/hent" acg:Terrazzo003 acg:Tiles074 acg:WoodFloor051 tex:white_plaster_02
python3 "$R/link.py" "$2" link; [ -s link/cover_uden_kant.jpg ] || cp link/cover.jpg link/cover_uden_kant.jpg
python3 "$H/klip.py"; ffmpeg -v error -y -i "$mp3" -ar 44100 -ac 2 fuld.wav; python3 "$H/lyd.py"
