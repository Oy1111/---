#!/bin/bash
# alt råmaterialet til Hotelfacaden:  ROD=arbejdsmappe bash hent.sh   (ca. 120 MB, 15 minutter, mest Blender). Bagefter: lyd/loop.wav (lav.py), net.npz (net.py) og filmen
set -e; H=$(dirname "$(realpath "$0")"); L=$(realpath "$H/../.."); mkdir -p "$ROD"/{fo,fri,st,kundo,ttf,lyd,stil,kilde,log}; cd "$ROD"
sg() { [ -f fo/$1.jpg ] || curl -sf -m 60 -A 'lyric-tool/1.0' -o fo/$1.jpg "https://cdn.stocksnap.io/img-thumbs/960w/$2.jpg" || echo "FEJL $1"; }           # StockSnap, CC0
bu() { [ -f fo/$1.jpg ] || curl -sf -m 60 -A 'lyric-tool/1.0' -o fo/$1.jpg "https://burst.shopifycdn.com/photos/$2.jpg?width=1400&format=pjpg&exif=0&iptc=0" || echo "FEJL $1"; }   # Burst
sg tiger ARCVR3GFHW; sg telefon VEQY2MMJYL; sg maane JQG2VEJN6M; sg stjerner PLNRWGV0XW; sg skyline SC8D1GTUNJ; sg arbejder 3A5FXM89OG; sg skyer 9NRF8XPDPJ; sg by 7AVEXUYJHQ
sg r1 DGBAEIS339; sg r2 EGXWIV409M; sg r3 59STCX8DC4; sg r4 WKMVXACB6C; sg r5 NNZ04PGNFD; sg r6 XVTMPEYKEE; sg r7 QCNTAJYHGG; sg r8 ORRHZ1VULX; sg r9 AIL2PEQAY9; sg r10 C26E1DKA02; bu r11 loft-style-bedroom; bu r12 copper-light-in-bedroom     # værelserne
bu p1 professional-man-portrait; bu p2 woman-surprised; bu p3 woman-glasses-ponytail-blue-wall; bu p4 old-man-stroking-beard-and-thinking; bu p5 young-woman-in-orange-shirt-with-pomegranate-tattoo; bu p6 woman-models-against-blue-sky; sg p7 YXWIOQNMOT; sg p8 EY14Q1PSN6; sg p9 EDZW9PBAZX     # gæsterne
python3 "$L/hent.py" "$ROD/hent" tex:concrete_wall_008:2k tex:asphalt_02:2k tex:concrete_panels:2k                       # Poly Haven, CC0
for u in ofl/anton/Anton-Regular apache/ultra/Ultra-Regular ofl/diplomatasc/DiplomataSC-Regular; do n=$(basename $u); [ $n = Anton-Regular ] && n=anton; [ -f ttf/$n.ttf ] || curl -sfL -m 60 -o ttf/$n.ttf https://raw.githubusercontent.com/google/fonts/main/$u.ttf || echo "FEJL $n"; done
V=${VIDEO:-knh8b-SxulA}; for k in maxresdefault maxres1 maxres3; do [ -f kundo/$V-$k.jpg ] || curl -sf -m 40 -o kundo/$V-$k.jpg https://i.ytimg.com/vi/$V/$k.jpg || echo "FEJL $k"; done            # rapperen fra hans egen musikvideo. Tilhører fotografen og pladeselskabet
export ROD; python3 "$H/fri.py" fo:p1; python3 "$H/fri.py" fo:p{2,3,4,5,6,7,8,9} fo:arbejder fo:telefon kundo:$V-maxres3
# pladerne (Blender, Cycles på CPU)
cd "$H/../st"; python3 -W ignore celle.py "$ROD/st"
for t in ude on; do for n in tag hotel lygte; do echo "skilte.py $ROD/st $ROD/ttf $n $t"; done; done | xargs -P2 -L1 python3 -W ignore > "$ROD/log/skilte.log" 2>&1
printf '%s\n' tv stol gondol sten | xargs -P2 -I{} python3 -W ignore ting_h.py "$ROD/st" {} > "$ROD/log/ting.log" 2>&1
python3 "$H/net.py"; ls "$ROD/st"
