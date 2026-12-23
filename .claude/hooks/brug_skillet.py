#!/usr/bin/env python3
"""UserPromptSubmit-hook: brugeren vil ikke skrive kommandoer (2026-12-23), saa naar en besked ligner en sang eller et edit, mindes Claude om skillet lyrik-videos-dk.
Laeser kun beskeden, skriver kun en paamindelse til Claude, og stopper aldrig noget."""
import json, re, sys
TEGN = (r'\.(mp3|m4a|wav|aac|flac|ogg|opus|mp4|mov|webm)\b', r'youtu\.?be|soundcloud|spotify|tiktok\.com', r'\b\d+\s*-?\s*(sec|sek|sekund|second)',
        r'\b(lyrik|lyrics?|edits?|sangtekst|sangen|sang|cover|coveret|rapper|rapperen|omkv.d|vers|rapfradk|musicframes|vandm.rke|loop|referencevideo|musikvideo)\b',
        r'\bny(e)? (stil|id)', r'\b(artist|title|kunstner|titel)\s*:')
TEKST = '''Beskeden ligner en opgave til skillet `lyrik-videos-dk` (brugeren skal aldrig skrive en kommando). Brug det uden at spoerge:
1. Laes `.claude/skills/lyrik-videos-dk/SKILL.md` (repoets udgave, plugin-udgaven kan vaere aeldre) og toppen af `HUKOMMELSE.md`. Er de allerede laest i denne samtale, saa gaa videre.
2. Find foerst de nyeste regler paa claude/*-grenene (SKILL.md afsnit 0b).
3. Er det en sang: link.py, vaelg_stil.py, ny ide fra sangen selv, og koer hele vejen til den faerdige video.
4. Er det et oenske eller referencer: gem det i skillet samme dag (afsnit 0c).
5. Gem alt nyt i skillet bagefter, commit og push til arbejds-grenen.'''
def ligner(p):
    if len(re.findall(r'\S+', re.sub(r'\S*(tool loaded|image:)\S*', '', p, flags=re.I))) < 2 and not re.search(TEGN[0] + '|' + TEGN[1], p, re.I): return False
    if any(re.search(t, p, re.I) for t in TEGN): return True
    l = [x for x in p.splitlines() if x.strip()]                                   # en ren sangtekst: mange korte linjer
    return len(l) >= 12 and sum(len(x) for x in l) / len(l) < 70
if __name__ == '__main__':
    p = str(json.load(sys.stdin).get('prompt') or '')
    if ligner(p): print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': TEKST}}))
