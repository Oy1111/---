#!/usr/bin/env python3
"""henter det, nummer 7-12 er lavet af: LYS_ROD=arbejdsmappe python3 materiale.py   (fra repoets rod, ca. 60 MB)
Materialer: Poly Haven og ambientCG (CC0). Sangene: brugerens egne, fra videoernes mapper på arbejdsgrenen.
Fotos af Branco (kun nummer 7) hentes med: python3 stile/rapper.py "Branco" ARBEJDSMAPPE/rap/branco   og coveret til 4x4 lægges som rap/x/branco4x4.jpg"""
import sti, os, sys, subprocess, shutil
UD = sti.ROD + '/hent'; subprocess.run([sys.executable, sti.HER + '/../hent.py', UD, 'tex:white_plaster_02:2k', 'acg:Metal009', 'acg:Fabric061', 'acg:Paper001'], check=True)
for navn in os.listdir(UD + '/z'):                       # ambientCG får samme navne som Poly Haven
    for fra, til in (('Color', 'diff'), ('NormalGL', 'nor'), ('Roughness', 'rough'), ('Displacement', 'disp')):
        for f in os.listdir(f'{UD}/z/{navn}'):
            if f.endswith(f'_{fra}.jpg'): os.makedirs(UD + '/t', exist_ok=True); shutil.copy(f'{UD}/z/{navn}/{f}', f'{UD}/t/{navn}_{til}.jpg')
S = dict(branco='branco-3d/public/branco.mp3', gertrud='gigis-gertrud/public/gertrud.mp3', lamin='lamin-100/public/lamin.mp3', node='node-pull-up/public/pullup.mp3', will='will-saetter-sig-fast/public/will.mp3', zira='videoer/zira-jovina/Zira - Jovina.mp4'); os.makedirs(sti.ROD + '/lyd', exist_ok=True)
for k, f in S.items():
    if not os.path.exists(f): print('mangler', f, '-> git fetch origin claude/wizardly-keller-wr68uf && git checkout FETCH_HEAD --', os.path.dirname(f).removesuffix('/public')); continue
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-vn', '-ar', '48000', '-ac', '2', f'{sti.ROD}/lyd/{k}.wav'], check=True)
print('klar i', sti.ROD)
