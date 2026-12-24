#!/bin/bash
# ./opsaet.sh ARBEJDSMAPPE : kopierer koden til ARBEJDSMAPPE/v, henter raakroppene (Human Base Meshes, Blender Studio, CC0, 51 MB) og bygger de 14 figurer.
# Koeres en gang, ca. 3 minutter paa 4 kerner. Kraever: python3 med bpy, numpy, opencv-python-headless, pillow, OpenEXR
set -e; HER=$(cd "$(dirname "$0")" && pwd); A=$1; [ -n "$A" ] || { echo "brug: ./opsaet.sh ARBEJDSMAPPE"; exit 2; }
mkdir -p "$A/v" "$A/dl/hbm"; A=$(cd "$A" && pwd); cp -r "$HER"/* "$A/v/"; cd "$A/v"; mkdir -p test lib fr/block fr/stage fr/final kw
if ! ls ../dl/hbm/*/human_base_meshes_bundle.blend > /dev/null 2>&1; then
  curl -sfL -m 300 -o ../dl/hbm.zip https://download.blender.org/demo/asset-bundles/human-base-meshes/human-base-meshes-bundle-v1.4.1.zip
  python3 -I -c "import zipfile;z=zipfile.ZipFile('../dl/hbm.zip');assert not [n for n in z.namelist() if n.startswith('/') or '..' in n];z.extractall('../dl/hbm')"
fi
for f in hero_boss hero_rise hero_sit hero_stand ace_stand ace_bars jay_relax jay_bars twi_relax cuz_stand cuz_sit old_bars arm_point arm_up; do [ -s lib/$f.blend ] || echo $f; done | xargs -r ./buildall.sh
echo "klar: $(ls lib/*.blend | wc -l) figurer. Proev: cd $A/v && ./stills.sh film.py 288x512x5 ark.jpg 4 \"4.7 11.0\" \"24.4 33.0\""
