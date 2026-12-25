#!/usr/bin/env python3
"""FILEN TIL KONTOEN: skillet, 3D-skillet og de stil-skills, der ellers kun ligger i repoet, i én fil (brugeren 2026-12-24: "du skal bare gemme 3D-skills og alle skills").

  python3 stile/konto_fil.py mappe        ->  mappe/lyrik-videos-dk.plugin

Send filen med SendUserFile (display='attach'). Brugeren trykker selv "Save plugin" på kortet, én gang på hver konto. Lav en ny, når skillet er blevet meget bedre.
Det tunge bliver i repoet: stile/arkiv, previews, kataloget, 3D-figurerne, lydprøver og to gamle eksempler. De 12 stil-skills, der allerede er på kontoen som egne plugins, er ikke med.
"""
import json,os,re,shutil,subprocess,sys,zipfile,datetime
SK=os.path.abspath(os.path.join(os.path.dirname(os.path.realpath(__file__)),'..'));ALLE=os.path.dirname(SK)
MED=('lyrik-videos-dk','3d-lyric-stil','gips-og-guld-lyric-stil','gradient-nat-lyric-stil','groen-ild-lyric-stil','jackpot-casino-lyric-stil','neon-avatar-lyric-stil','papir-collage-lyric-stil','papirklip-moerk-lyric-stil','seddel-gravure-lyric-stil','stil-overgange')
UDEN={'lyrik-videos-dk':('template/beat8.wav','template/foto-25d/','template/aegte-3d/','stile/preview/','stile/arkiv/','stile/Stil-katalog.pdf','stile/3d-stilene.jpg','template/lys/eksempel/plader/','assets/penge/originaler/','references/aegte-3d-preview.jpg','references/foto-25d-preview.jpg'),'3d-lyric-stil':('figurer/',),'stil-overgange':('template/beat.wav',)}
NOTE='''> **Kontoens kopi ({dato}).** Repoet `oy1111/---` har altid den nyeste udgave: ligger det i sessionen, så brug `.claude/skills/{navn}/` dér. {mangler}

'''
LAES='''# Lyrik-videoer DK

Laver lyrik-videoer til TikTok (9:16, sømløst loop) til danske og engelske sange. Send bare sangen, teksten eller et YouTube-link, så går det i gang af sig selv.

- **Hver video får en ny idé, et nyt udseende og en ny opbygning.** 3D kommer kun, når du siger "brug 3D".
- **Vil du have en gammel stil, så sig navnet:** "brug Piñataen", "den med ænderne", "brug TV-muren".
- **De 16 stile fra dine egne referencer har et nummer:** 1 Plakaten, 2 Neonbyen, 3 Duggen, 4 Tanken, 5 YouTube 2012, 6 Billedbogen, 7 Muren, 8 Projektoren, 9 Persiennen, 10 Lysbordet, 11 Navy streg, 12 To telefoner, 13 Natlejligheden, 14 Revet fotokopi, 15 Grøn ild, 16 Bagruden. Sig "brug nummer 3", "brug Duggen" eller "som Top Boy".
- **62 danske sange har en færdig idé.** De 12 bedste har også et nummer: "idé 7" er Kobra.
- Med i filen: skillet `lyrik-videos-dk` med regler, hukommelse, logoer, sedler og byggeklodser, 3D-skillet og ni stil-skills.
- Koden til de gamle videoer ligger i repoet `oy1111/---`, for den fylder for meget her.
'''
def pak(M):
    M=os.path.abspath(M);D=M+'/lyrik-videos-dk';shutil.rmtree(D,ignore_errors=True);n=b=0
    for navn in MED:
        S=ALLE+'/'+navn;u=UDEN.get(navn,())
        for f in subprocess.run(['git','ls-files','-co','--exclude-standard','.'],cwd=S,capture_output=True,text=True,check=True).stdout.split('\n'):
            f=json.loads(f) if f[:1]=='"' else f                                       # git skriver ae, oe og aa som \\303\\246
            if not f or f.startswith(u): continue
            q=os.path.join(D,'skills',navn,f);os.makedirs(os.path.dirname(q),exist_ok=True);shutil.copyfile(S+'/'+f,q);n+=1;b+=os.path.getsize(q)
        if navn in('lyrik-videos-dk','3d-lyric-stil'):
            p=D+'/skills/'+navn+'/SKILL.md';s=open(p,encoding='utf-8').read();i=s.index('\n## ')+1
            m='Kopien mangler det tunge: koden til de gamle videoer, previews og nogle store eksempler. De ligger i repoet, så bed om at få det med i sessionen, hvis en gammel stil skal bygges.' if navn=='lyrik-videos-dk' else 'Koden til 3D-stilene og de fire figurer ligger i repoet (de fylder for meget her), så bed om at få repoet med i sessionen, når en af dem skal bygges.'
            open(p,'w',encoding='utf-8').write(s[:i]+NOTE.format(dato=datetime.date.today(),navn=navn,mangler=m)+s[i:])
    open(D+'/README.md','w',encoding='utf-8').write(LAES);os.makedirs(D+'/.claude-plugin');json.dump(dict(name='lyrik-videos-dk',version='2.3.0',description='Lyrik-videoer til TikTok (9:16, sømløst loop) til danske og engelske sange. Bruges af sig selv, når du sender en sang, en tekst, et link eller en referencevideo. Ny idé og nyt udseende til hver edit. 85 gemte stile og 14 klar til brug: sig bare navnet, fx "brug Piñataen", "brug nummer 3" eller "brug 3D". Rigtige billeder og rigtigt lys. Ægte logoer, danske sedler og billeder af rapperen. Indeholder også 3D-skillet og ni stil-skills.'),open(D+'/.claude-plugin/plugin.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
    F=sorted((os.path.relpath(os.path.join(d,f),D) for d,_,fs in os.walk(D) for f in fs),key=lambda f:(not f.startswith('.claude-plugin'),f));ud=M+'/lyrik-videos-dk.plugin'
    with zipfile.ZipFile(ud,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z: [z.write(D+'/'+f,f) for f in F]
    print(len(MED),'skills,',len(F),'filer,',round(b/1e6,1),'MB ->',ud,round(os.path.getsize(ud)/1e6,1),'MB');return D
if __name__=='__main__':
    if len(sys.argv)<2: sys.exit(__doc__)
    pak(sys.argv[1])
