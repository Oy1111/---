import sys,json;sys.argv=['x','voc16.wav'];exec(open('tb.py').read().split("if __name__")[0])
OFF=13.0
W=json.load(open('words_snap.json'))
keys=set("bedst' snak' været; baglommen i hurtige bane langsomt jeg' årtier foran manden barndom holder tilbage stop' kommer bunden top-dollar dryp krop skoldkopper hvæs lunge capri-sun kopholder origami: papir foldet de lagde imitere holdet og varm tiden solen vinder klart skoldet tryk kobling fordobling bilen hop dagen penge shopping stress småting (har".split())
for i,(w,t,li,t0) in enumerate(W):
    k=w.strip(',.;:?!').lower()
    if k in keys or w.lower() in keys or (i==0 or W[i-1][2]!=li):
        print(f'{t:7.3f} L{li:<2} {w:<12} | {run(t-0.03-OFF,t+0.65-OFF)}',flush=True)
