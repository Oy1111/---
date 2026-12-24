# Bygger ../timing.js. Ordtider = CTC forced alignment (omnilingual 1B) på vokal (ctc_voc.json), tjekket mod mix (ctc_mix.json).
# Markup: *ord = nøgleord, !ord = accent (rød), | = ny tekstbid efter ordet, ord@t = mp3-tid.
# Sang: Gilli, Amina – Winter Season. 110 BPM (0,5455 s), nedslag (kick) på mp3 1,381 + k·2,182.
# Klip: slag 12 → 112 (100 slag) = mp3 6,836 → 61,386. Videoen er 1636 frames = 54,533 s.
import json
P=0.5455;PH=0.29;N0=12;NB=100
S0=round(PH+N0*P,4);TOTAL=1636/30;OUTRO=51.9
M="""det@7.921 må@8.121 ha'@8.341 krævet@8.481 lidt@8.862 *øvelse@9.082
du@9.962 kigger@10.163 på@10.543 mig@10.663 | som@10.923 et@11.083 !spøgelse@11.203
jeg@12.144 så@12.284 dig@12.544 i@12.745 *action@12.925 | på@13.245 !Bryggen@13.425
tror@14.106 du@14.326 ikk'@14.486 jeg@14.686 ka'@14.786 kend'@14.986 dig@15.206 | fra@15.347 !ryggen?@15.587
men@16.307 det'@16.467 *okay@16.728
det'@17.508 !caadi@17.848
snak@18.809 til@19.129 mig@19.27 | når@19.45 I@19.67 *to'@19.83 færdig'@20.09
lige@20.791 pludselig@21.051 | du@21.471 synes@21.631 du@21.892 er@22.072 !særlig@22.212
du@23.15 misted'@23.233 alt@23.693 | det@23.813 der@24.033 var@24.193 !ærligt@24.514
du@26.475 vil@26.655 *tilbag'@26.915 | du@27.556 vil@27.756 *tilbag'@28.016
havde@28.677 det@28.897 så@29.037 !stramt@29.197 | men@29.517 nu@29.657 vil@29.798 du@29.998 *tilbag'@30.198
du@30.858 vil@31.039 *tilbag'@31.299 | du@31.919 vil@32.119 !tilbag'@32.38
!velkommen@34.081 !winter@34.642 !season@35.182 |
"klædt@36.244 i@36.664 helt@36.804 !sort"@37.145 season@37.345
slide@38.386 tilbag'@38.686 i@39.107 min@39.267 !DM@39.527 nu@40.088 |
føler@40.628 dig@41.069 helt@41.289 !alene@41.609 nu@42.25
"pas@43.091 dig@43.351 selv"@43.632 *season@43.932 |
"luk@45.033 dig@45.273 selv@45.514 ind'"@45.914 *season@46.114
jeg@47.235 var@47.436 væk@47.596 hel'@47.996 !sommeren@48.277 |
"men@49.378 nu'@49.638 jeg@49.918 !tilbage"@50.199 season@50.819
!habibti@51.862 det'@52.423 *caadi@52.643
glem@53.725 ogs'@54.026 *folk@54.146 | for@54.426 de@54.587 kan@54.807 ikk'@55.188 !bli'@55.348
ligesom@55.889 *os@56.35 | for@56.57 vi'@56.73 !family@56.971
du'@58.073 min@58.233 !wife@58.534 | og@58.834 du@58.954 skal@59.155 ogs'@59.576 *bli'@59.776
(skal@60.08 ogs'@60.6 bli')@61.0"""
lines=[]
for raw in M.split('\n'):
    ws=[]
    for tk in raw.split():
        if tk=='|':ws[-1][2]|=2;continue
        f=0
        while tk[0] in '*!':
            f|=1 if tk[0]=='*' else 5
            tk=tk[1:]
        w,t=tk.rsplit('@',1)
        ws.append([w,round(float(t)-S0,3),f])
    lines.append({'w':ws})
BEATS=[round(k*P,3) for k in range(NB+1)]
js=("// AUTO-GENERERET af timing-tools/mk.py – videotid i sekunder. Gilli, Amina – Winter Season, sang-offset "
 f"S0={S0}s (mp3-tid = videotid + S0). {NB} slag à {P} s (110 BPM); nedslag (kick) på slag 2, 6, 10 … (videotid 1,091 + k·2,182).\n"
 f"const S0={S0},TOTAL={TOTAL},OUTRO={OUTRO},BEAT={P};\nconst BEATS={json.dumps(BEATS)};\nconst DOWN={json.dumps([round((2+4*k)*P,3) for k in range(25)])};\n"
 f"const LINES={json.dumps(lines,ensure_ascii=False)};\n")
open('../timing.js','w').write(js)
for L in lines:print(' '.join(f"{w}@{t:.2f}" for w,t,f in L['w']))
print('S0',S0,'TOTAL',TOTAL)
