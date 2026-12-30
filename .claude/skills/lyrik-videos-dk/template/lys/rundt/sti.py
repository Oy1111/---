"""stierne. SB_ROD = arbejdsmappen med hent/ (materialer), foto/, tx/ (etiketter), st/ (studiets billeder) og ud/. Uden SB_ROD bruges ./arbejde"""
import os, sys
HER = os.path.dirname(os.path.realpath(__file__)); SKILL = os.path.realpath(os.path.join(HER, '..', '..', '..')); TING = SKILL + '/template/ting'
ROD = os.environ.get('SB_ROD', os.path.join(os.getcwd(), 'arbejde')); os.environ.setdefault('LYS_HENT', ROD + '/hent')
for p in (TING, SKILL + '/template/lys', SKILL + '/stile', HER): sys.path.insert(0, p)
