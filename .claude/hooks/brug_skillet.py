#!/usr/bin/env python3
"""UserPromptSubmit-hook: brugeren vil ikke skrive kommandoer (2026-12-23), saa naar en besked ligner en sang eller et edit, mindes Claude om skillet lyrik-videos-dk.
Naevner beskeden en gemt stil ("brug 3D", "brug Pinataen", 2026-12-24), faar Claude ogsaa at vide, hvordan den hentes frem.
Laeser kun beskeden, skriver kun en paamindelse til Claude, og stopper aldrig noget."""
import json, os, re, sys
TEGN = (r'\.(mp3|m4a|wav|aac|flac|ogg|opus|mp4|mov|webm)\b', r'youtu\.?be|soundcloud|spotify|tiktok\.com', r'\b\d+\s*-?\s*(sec|sek|sekund|second)',
        r'\b(lyrik|lyrics?|edits?|sangtekst|sangen|sang|cover|coveret|rapper|rapperen|omkv.d|vers|rapfradk|musicframes|vandm.rke|loop|referencevideo|musikvideo)\b',
        r'\bny(e)? (stil|id)', r'\b(artist|title|kunstner|titel)\s*:', r'\b(stil|stilen|stile|stilene|style|videoer|videoen)\b', r'\bbruge? (den|det) (med|der|hvor|fra|i)\b')
TEKST = '''Beskeden ligner en opgave til skillet `lyrik-videos-dk` (brugeren skal aldrig skrive en kommando). Brug det uden at spoerge:
1. Laes `.claude/skills/lyrik-videos-dk/SKILL.md` (repoets udgave, plugin-udgaven kan vaere aeldre) og toppen af `HUKOMMELSE.md`. Er de allerede laest i denne samtale, saa gaa videre.
2. Find foerst de nyeste regler paa claude/*-grenene (SKILL.md afsnit 0b).
3. Er det en sang: link.py, vaelg_stil.py "Kunstner - Titel" (kender 62 sange med en faerdig ide), ny ide, nyt udseende OG ny opbygning, look_tjek.py paa tre proevebilleder, og koer hele vejen til den faerdige video.
4. Stilen er rigtige billeder og rigtigt lys: rapperens fotos eller musikvideo, rigtige ting, lampe, skygger og korn. Motoren og seks eksempler ligger i `template/lys/` (laes README der). Ikke flade tegninger. Lidt 3D er fint, og een ting maa vaere lavet i Blender, men en hel 3D-video kun, naar brugeren siger det.
5. Er det et oenske eller referencer: gem det i skillet samme dag (afsnit 0c).
6. Gem alt nyt i skillet bagefter, commit og push til arbejds-grenen.'''
TRED = '''Beskeden naevner 3D. Vil brugeren BRUGE 3D ("brug 3D", "jeg vil have 3D", "i 3D-stilen"), saa laes `.claude/skills/3d-lyric-stil/SKILL.md` og koer `python3 stile/vaelg_stil.py --brug "3d"`. Vil brugeren have MINDRE 3D ("ikke hele videoen"), saa lad hoejst een ting vaere 3D, og byg resten af rigtige fotos og rigtigt lys. Flade tegninger er heller ikke stilen. Gem oensket i HUKOMMELSE.md.'''
STIL = '''Beskeden naevner den gemte stil "%s". Vil brugeren have den, saa hent den med `python3 stile/vaelg_stil.py --brug "%s"` (kode, opskrift og preview), og find en ny ide fra den nye sang.'''
def ligner(p):
    if len(re.findall(r'\S+', re.sub(r'\S*(tool loaded|image:)\S*', '', p, flags=re.I))) < 2 and not re.search(TEGN[0] + '|' + TEGN[1], p, re.I): return False
    if any(re.search(t, p, re.I) for t in TEGN): return True
    l = [x for x in p.splitlines() if x.strip()]                                   # en ren sangtekst: mange korte linjer
    return len(l) >= 12 and sum(len(x) for x in l) / len(l) < 70
def stilnavn(p):
    """Navnet paa en gemt stil, hvis beskeden siger det sammen med et ord som brug/stil/lav (ellers ville en sangtekst med 'telefonen' slaa ud)."""
    ord_ = r'\b(brug|bruge|bruger|stil|stilen|style|skill|skillet|lav den i|ligesom)\b'
    if len(p.split()) < 13: ord_ += r'|\b(nr\.?|nummer|id[eé])\s*(nr\.?|nummer)?\s*\d{1,2}\b'          # en kort besked som 'nummer 3' eller 'ide 7' er nok. I en sangtekst er den ikke
    if not re.search(ord_, p, re.I): return None
    m = os.path.join(os.path.dirname(os.path.realpath(__file__)), '..', 'skills', 'lyrik-videos-dk', 'stile')
    try: K = json.load(open(os.path.join(m, 'kartotek.json'), encoding='utf-8')) + (json.load(open(os.path.join(m, 'klar.json'), encoding='utf-8')) if os.path.exists(os.path.join(m, 'klar.json')) else [])
    except Exception: return None
    kort = '\n'.join(l for l in p.splitlines() if re.search(ord_, l, re.I))
    fund = [q['navn'] for q in K if len(q['navn']) > 4 and re.search(r'(?<!\w)' + re.escape(q['navn']) + r'(?!\w)', kort, re.I)]
    t = re.search(r'\b(nr\.?|nummer|id[eé]|stil)\s*(?:nr\.?|nummer)?\s*(\d{1,2})\b', kort, re.I)           # 'nummer 3' og 'stil 3' = de tolv stile med rigtigt lys (nyeste ark), 'ide 3' = de 12 ideer. vaelg_stil.py --brug afgoer det
    t = t and 0 < int(t.group(2)) < 13 and '%s %s' % ('ide' if t.group(1)[:2].lower() == 'id' else 'stil' if t.group(1).lower() == 'stil' else 'nr', t.group(2))
    return max(fund, key=len) if fund else t or None
if __name__ == '__main__':
    p = str(json.load(sys.stdin).get('prompt') or ''); ud = []
    if re.match(r'\s*(\[SYSTEM NOTIFICATION|<task-notification>)', p): sys.exit()                 # automatisk besked fra systemet, ikke fra brugeren
    d3 = re.search(r'\b3\s?-?d\b', p, re.I); s = stilnavn(p)
    if ligner(p) or d3 or s: ud.append(TEKST)
    if d3: ud.append(TRED)
    if s: ud.append(STIL % (s, s))
    if ud: print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': '\n\n'.join(ud)}}))
