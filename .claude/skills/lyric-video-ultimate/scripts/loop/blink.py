"""blink.py VIDEO.mp4 [graense] – finder korte blink: 1-4 billeder, der afviger kraftigt fra billederne både før og efter, mens før og efter ligner hinanden.
Typisk fejl: en flade flyver bag om kameraet og dækker skærmen i ét billede, en overgang viser et forkert billede, eller et lag mangler.
Overgange og ord, der lander, er ikke blink (før og efter er forskellige). Se de fundne steder igennem; nogle er med vilje (blitz)."""
import sys,subprocess,numpy as np
V=sys.argv[1];G=float(sys.argv[2]) if len(sys.argv)>2 else 14.;w,h=54,96
fps=eval(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=avg_frame_rate','-of','csv=p=0',V],capture_output=True,text=True).stdout.strip().strip(','))
F=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',f'scale={w}:{h}:flags=area,format=gray','-f','rawvideo','-'],capture_output=True,check=True).stdout,np.uint8).reshape(-1,h*w).astype(np.float32);n=len(F)
d=lambda a,b:float(np.abs(F[a%n]-F[b%n]).mean());o=[];i=0
while i<n:
    for L in(1,2,3,4):
        foer,efter=i-1,i+L;ud=min(min(d(foer,j),d(efter,j)) for j in range(i,i+L));ens=d(foer,efter)
        if ud>G and ud>2.2*ens: o.append((i,L,ud,ens));i+=L;break
    i+=1
print(f'{n} billeder, {len(o)} blink')
for i,L,u,e in o: print(f'{i/fps:7.3f} s (billede {i}), {L} billede(r), afviger {u:.0f}, før/efter kun {e:.0f}')
