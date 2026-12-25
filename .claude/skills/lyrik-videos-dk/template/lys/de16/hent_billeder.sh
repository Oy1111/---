#!/bin/bash
# henter billederne fra kunstnernes egne musikvideoer til de 16 klip:  bash hent_billeder.sh FOTOMAPPE      (kør bagefter klippene med FOTO=FOTOMAPPE)
# De tilhører filmholdet og pladeselskabet. Læg dem aldrig i repoet. Beskær altid logoer i hjørnerne (VEVO, SBS MEDIA).
H=$(dirname "$(realpath "$0")")/../../../stile/hent_yt.py; H=$(realpath "$H"); M=$(realpath -m "$1")
h() { mkdir -p "$M/$1"; (cd "$M/$1" && shift && python3 "$H" "$@" > log.txt 2>&1); }
h yt_gilli   tidligt=X6w1gvQqCTo kolde=8VloiH4ywUU dag=Pqc9SqIJ-7w ti5=WfeB3-SUNu8 vai=w-DGrJSUawM allin=Kxwxm7TtJ78 &
h yt_nikjay  hot=YPV8LqSRSDg boing=liOcZ4hbU34 laekker=GZL4oZI2Ro0 pop=hNCMVeWsYOE dag=_JgbyISzmjQ love=CO0BXaawfZ0 kommer=jXMsVIDNO8k &
h yt_topgunn nj=gKGaLsh3f8Q dejlig=FzOfhuBRjU0 tilbud=dEDGex2J_fs kongen=endzf4013qc liter=TJecnYlqng4 ingen=edWmSF26Dwc hemlig=KXjZ7grjWUI &
h yt_benny   balou=uWoJZ3pK_Fc wood=PE_CJ2xbh3g fly=i7J6LpGseOY blod=7oO2gCAQuMg pilot=nyLJ39xOjv0 gelato=JViWkH64eoE spark=Ouu8C71C4L8 &
h yt_jamaika prob=L7_Brsa6w00 blod=m2tfOmtn-YY champ=ExzxBP6Dxzk abu=R2n7JseMS6Q side=RWFgbMITZ_4 gode=whgGbKeLZqQ &
h yt_merro   to=lVSypWtaC0U demon=3Y--Dik67tA &
wait; ls -d "$M"/yt_*
