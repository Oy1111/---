#!/bin/bash
# henter alt, der ikke ligger i repoet, til arbejdsmappen (VASK, ellers kode/arbejde)
cd "$(dirname "$0")"; export VASK="${VASK:-$PWD/arbejde}"; mkdir -p "$VASK"/{ph,pl,seq,cache,toej,tex,tg,ud} log
cp -r ttf "$VASK/"
for m in pl seq toej; do cp --update=none ../plader/$m/* "$VASK/$m/"; done        # de faerdige plader (maskinen, tromlen, rummet, elevatoren), saa Blender ikke skal koere (ca. 2 timer)
(cd "$VASK/tg" && npm pack three-globe@2.45.7 --silent && tar xzf three-globe-*.tgz)          # jordkloden: dag, nat, skyer, hav
[ "$1" = blender ] || { echo "klar. Skal der bygges NYE ting i Blender: ./opsaet.sh blender"; exit 0; }
python3 hent.py blue_metal_plate,concrete_floor_02,concrete_floor_painted,concrete_wall_006,cotton_jersey,denim_fabric,jersey_melange,knitted_fleece,painted_concrete,painted_plaster_wall,plastered_wall_04,polar_fleece,rough_linen,terry_cloth,waffle_pique_cotton all_purpose_cleaner,bleach_bottle,fire_alarm,football,garden_hose_wall_mounted_01,industrial_pastic_container,metal_stool_01,modular_pipes,mounted_fluorescent_lights,multi_cleaner_5_litre,plastic_broom,plastic_crate_01,plastic_monobloc_chair_01,power_box_01
