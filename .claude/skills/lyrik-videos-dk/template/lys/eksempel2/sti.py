"""stierne til eksempel2 (nummer 7-12). LYS_ROD = arbejdsmappen med hent/ (materialer), rap/ (fotos), lyd/ (sangene) og ud/"""
import os, sys
HER = os.path.dirname(os.path.realpath(__file__)); ROD = os.path.abspath(os.environ.get('LYS_ROD', os.getcwd())); os.environ['LYS_ROD'] = ROD; os.environ.setdefault('LYS_HENT', os.path.join(ROD, 'hent'))
for p in (os.path.join(HER, '..', '..', 'ting'), os.path.join(HER, '..', 'skygge'), os.path.join(HER, '..'), HER):
    if p not in sys.path: sys.path.insert(0, p)
