"""alle eksempler henter stierne her. LYS_ROD = arbejdsmappen med hent/ (materialer), rap/ (fotos af rapperen), tv/, koel/, ring/ (Blender-lag), lyd/ og ud/. Ellers den mappe, du står i"""
import os, sys
HER = os.path.dirname(os.path.realpath(__file__)); ROD = os.path.abspath(os.environ.get('LYS_ROD', os.getcwd())); TING = os.path.join(HER, '..', '..', 'ting')
os.environ['LYS_ROD'] = ROD; os.environ.setdefault('LYS_HENT', os.path.join(ROD, 'hent'))
for p in (TING, os.path.join(HER, '..'), HER):
    if p not in sys.path: sys.path.insert(0, p)
def plade(mappe, navn):
    """Blender-laget i arbejdsmappen, ellers det, der ligger klar i plader/"""
    for q in (f'{ROD}/{mappe}/{navn}.exr', f'{ROD}/{mappe}/{navn}_p.exr', f'{HER}/plader/{mappe}-{navn}.exr'):
        if os.path.exists(q): return q
    raise FileNotFoundError(f'{mappe}/{navn}.exr mangler. Lav den med {dict(tv="tvmur.py", koel="koel.py")[mappe]}')
