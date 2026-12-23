"""troejernes maal i snittet: samlet bredde og laengde"""
import json,os
F=os.environ.get('VASK',os.path.dirname(os.path.abspath(__file__))+'/arbejde')+'/toej/maal.json'
MAAL={k:tuple(v) for k,v in json.load(open(F)).items()} if os.path.exists(F) else {}
