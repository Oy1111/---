import sys,os
sys.argv=[sys.argv[0]]+sys.argv[1:]
import tb
W={"helt":81.47,"drømme":82.65,"skulder":83.23,"tung":83.51,"barndom":84.21,"vidste":85.45,"lave":86.36,"endte":86.90,"tit":87.28,"ballade":88.01,"folk":90.33,"dengang":91.05,"gerne":91.75,"nu":92.11,"ballade2":92.85,"startede":93.27,"navn":94.06,"gaden":94.80,"tager":95.15,"graven":95.83,
"verden":96.34,"vender":96.82,"morgen":97.28,"morgen2":99.09,"græd":100.03,"sidste":100.53,"tårer":100.97,"inden":101.69,"vender3":102.28,"om":102.79,"verdenB":103.71,"grædB":107.42,"tårerB":108.33,"indenB":109.10,"omB":110.15,"klart":112.02,"ind":112.81,"en":113.63,"ny":113.83,"stil":114.19,"holdet":117.11,"stabilt":117.69,"holdet2":124.50,"stabilt2":125.01}
k=int(sys.argv[1]);it=list(W.items())[k::4]
for w,t in it: print(f"{t:7.2f} {w:9s}| {tb.run(t-.03,t+.75)[:40]!r} | {tb.run(t-.25,t+.5)[:40]!r}",flush=True)
