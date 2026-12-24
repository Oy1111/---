"""stierne samlet ét sted. SK = skillets template-mappe, HA = projektmappen med lyd/, foto/ og hent/ (miljøvariablen HAJDE, ellers hajde/ i repoets rod)"""
import os,sys
_h=os.path.dirname(os.path.realpath(__file__));MOTOR=os.path.dirname(_h);SK=os.path.dirname(os.path.dirname(MOTOR))
def _rod(p):
    while os.path.dirname(p)!=p:
        if os.path.isdir(os.path.join(p,'.claude')): return p
        p=os.path.dirname(p)
HA=os.path.abspath(os.environ.get('HAJDE') or os.path.join(_rod(_h) or os.getcwd(),'hajde'));TING=SK+'/ting'
os.environ.setdefault('LYS_ROD',HA);sys.path[:0]=[MOTOR,TING]
